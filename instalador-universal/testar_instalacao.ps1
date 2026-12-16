#requires -Version 5.1
<#
  Homologação do instalador no runner Windows (isolado) do GitHub Actions.
  Ciclo: instala versão anterior sintética -> atualiza para a atual (mesma pasta, dados preservados)
  -> tarefa de atualização registrada -> atualizador responde -> abre o programa (fumaça)
  -> downgrade bloqueado -> reparo -> desinstala (programa, tarefa e registro removidos; dados ficam).
#>
param(
    [Parameter(Mandatory)] [string]$Instalador,
    [Parameter(Mandatory)] [string]$Anterior,
    [Parameter(Mandatory)] [string]$Config,
    [Parameter(Mandatory)] [string]$Evidencias
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or $env:OS -ne 'Windows_NT') { throw 'Este teste instala e desinstala programas: só roda no runner Windows hospedado do GitHub Actions.' }

$cfg = Get-Content -LiteralPath $Config -Raw -Encoding UTF8 | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path $Evidencias | Out-Null
# O desinstalador se relança a partir de outra pasta; caminhos de log relativos podem impedir sua inicialização.
$Evidencias = (Resolve-Path -LiteralPath $Evidencias).Path
$chave = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$($cfg.app_id)_is1"
if (Test-Path $chave) { throw 'Já existe instalação deste programa no runner; teste abortado.' }
$destino = Join-Path $env:RUNNER_TEMP ("instalado-" + $cfg.pasta)
$dadosUsuario = $null
$relatorio = New-Object System.Collections.Generic.List[string]
$provasDados = @{}
$originaisDados = @{}
function Conferir-DadosPreservados([string]$Etapa) {
    foreach ($arquivo in $provasDados.Keys) {
        if (!(Test-Path -LiteralPath $arquivo -PathType Leaf) -or (Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash -ne $provasDados[$arquivo]) {
            throw "Dados preservados alterados em $($Etapa): $arquivo"
        }
    }
    if ($provasDados.Count) { Passo "dados preservados ($Etapa): $($provasDados.Count) arquivos com hash idêntico" }
}
function Passo([string]$Texto) { $relatorio.Add("OK  $Texto"); Write-Host "OK  $Texto" }

function Rodar-Setup([string]$Exe, [string]$Log, [string[]]$Extra = @(), [bool]$Sucesso = $true, [switch]$Desinstalacao) {
    $Exe = (Resolve-Path -LiteralPath $Exe).Path
    $logCompleto = Join-Path $Evidencias $Log
    $argumentos = @('/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', ('/LOG="' + $logCompleto + '"'))
    if (-not $Desinstalacao) { $argumentos += '/SP-' }
    $argumentos += $Extra
    $p = Start-Process -FilePath $Exe -ArgumentList $argumentos -WorkingDirectory $Evidencias -Wait -PassThru
    if ($Sucesso -and $p.ExitCode -ne 0) {
        if (Test-Path -LiteralPath $logCompleto) { Get-Content -LiteralPath $logCompleto -Tail 35 | Write-Host }
        throw "$Log falhou com código $($p.ExitCode)"
    }
    if (-not $Sucesso -and $p.ExitCode -eq 0) { throw "$Log deveria ter sido recusado" }
}
function Versao-Registrada { (Get-ItemProperty -LiteralPath $chave).DisplayVersion }
function Tarefa { Get-ScheduledTask -TaskPath '\Douglas Cavasso\' -TaskName "Atualizar $($cfg.nome)" -ErrorAction SilentlyContinue }

# 1) versão anterior
Rodar-Setup $Anterior '01-anterior.log' @(('/DIR="' + $destino + '"'))
if ((Versao-Registrada) -ne '0.0.0') { throw 'Versão anterior não registrada' }
if ((Get-Content -LiteralPath (Join-Path $destino 'versao.txt') -Raw).Trim() -ne '0.0.0') { throw 'Marcador da versão anterior incorreto' }
$configAnterior = Get-Content -LiteralPath (Join-Path $destino '_atualizador\atualizacao.json') -Raw | ConvertFrom-Json
if ($configAnterior.versao -ne '0.0.0') { throw 'Configuração do atualizador anterior incorreta' }
$dadosUsuario = Join-Path $destino 'dados-do-usuario-teste.txt'
Set-Content -LiteralPath $dadosUsuario -Value 'preservar' -Encoding ascii
foreach ($raiz in $cfg.dados_preservados) {
    $pastaDadosTeste = Join-Path $destino $raiz
    if (!(Test-Path -LiteralPath $pastaDadosTeste -PathType Container)) { throw "Diretório de dados não criado: $raiz" }
    $arquivo = Join-Path $pastaDadosTeste ('fixture-usuario-'+[guid]::NewGuid().ToString('N')+'.txt')
    Set-Content -LiteralPath $arquivo -Value 'arquivo-criado-pelo-usuario' -Encoding ascii
    $provasDados[$arquivo] = (Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash
}
foreach ($relativo in $cfg.teste_fumaca.arquivos_mutaveis) {
    $arquivo = Join-Path $destino $relativo
    if (!(Test-Path -LiteralPath $arquivo -PathType Leaf)) { throw "Seed ausente: $relativo" }
    $originaisDados[$arquivo] = [IO.File]::ReadAllBytes($arquivo)
    Set-Content -LiteralPath $arquivo -Value 'arquivo-do-usuario-modificado' -Encoding ascii
    $provasDados[$arquivo] = (Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash
}
Passo 'instalação da versão anterior (0.0.0)'

# 2) atualização sem /DIR: tem de reaproveitar a pasta
Rodar-Setup $Instalador '02-atualizacao.log'
if ((Versao-Registrada) -ne $cfg.versao) { throw "Registro com versão $(Versao-Registrada), esperado $($cfg.versao)" }
$exe = Join-Path $destino $cfg.executavel
if (-not (Test-Path $exe)) { throw "Executável não está na pasta original: $exe" }
if ((Get-Content -LiteralPath $dadosUsuario -Raw).Trim() -ne 'preservar') { throw 'Dados do usuário alterados na atualização' }
if (((Get-Content -LiteralPath (Join-Path $destino 'versao.txt') -Raw).Trim()) -ne $cfg.versao) { throw 'versao.txt do pacote divergente' }
$configAtual = Get-Content -LiteralPath (Join-Path $destino '_atualizador\atualizacao.json') -Raw | ConvertFrom-Json
if ($configAtual.versao -ne $cfg.versao) { throw 'Configuração do atualizador atual incorreta' }
$hashExe = (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
Conferir-DadosPreservados 'upgrade'
Passo "atualização 0.0.0 -> $($cfg.versao) na mesma pasta, dados preservados; versões internas coerentes"

# 3) atualizador
$tarefa = Tarefa
if (-not $tarefa) { throw 'Tarefa agendada de atualização não foi criada' }
$tipos = @($tarefa.Triggers | ForEach-Object { $_.CimClass.CimClassName })
if ('MSFT_TaskDailyTrigger' -notin $tipos -or 'MSFT_TaskLogonTrigger' -notin $tipos) { throw "Gatilhos incorretos: $tipos" }
$diario = @($tarefa.Triggers | Where-Object { $_.CimClass.CimClassName -eq 'MSFT_TaskDailyTrigger' })[0]
if ([datetime]::Parse([string]$diario.StartBoundary).ToString('HH:mm') -ne '12:30' -or $diario.DaysInterval -ne 1) { throw 'Tarefa não está configurada diariamente às 12:30' }
if (-not (@($tarefa.Actions | Where-Object { $_.Arguments -like '*-Silencioso*' -and $_.Arguments -like '*atualizador.ps1*' }).Count)) { throw 'Ação silenciosa da tarefa ausente' }
$tarefa | ConvertTo-Json -Depth 8 | Set-Content (Join-Path $Evidencias '03-tarefa.json')
Passo 'tarefa diária 12:30 + logon e ação silenciosa verificadas'
$atualizador = Join-Path $destino '_atualizador\atualizador.ps1'
# Exercita concorrência real com processos separados: consulta deve informar ocupado,
# mas o instalador filho precisa conseguir remover/recriar a tarefa mesmo com a trava ativa.
$travaTeste = New-Object System.Threading.Mutex($false, "Local\Atualizador.$($cfg.app_id)")
if (-not $travaTeste.WaitOne(0)) { $travaTeste.Dispose(); throw 'Trava de teste já ocupada.' }
try {
    $ocupado = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -SomenteVerificar
    $codigoOcupado = $LASTEXITCODE
    $estadoOcupado = ($ocupado | Select-Object -Last 1) | ConvertFrom-Json
    if ($codigoOcupado -ne 4 -or $estadoOcupado.estado -ne 'ocupado') { throw 'Consulta concorrente não informou ocupado.' }
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -Remover
    if ($LASTEXITCODE -ne 0 -or (Tarefa)) { throw 'Remoção da tarefa bloqueada pela trava do atualizador.' }
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -Registrar
    if ($LASTEXITCODE -ne 0 -or -not (Tarefa)) { throw 'Registro da tarefa bloqueado pela trava do atualizador.' }
    $ocupado | Set-Content (Join-Path $Evidencias '03-concorrencia.json')
    Passo 'concorrência: consulta ocupada; remoção e registro da tarefa permitidos durante update'
} finally {
    $travaTeste.ReleaseMutex()
    $travaTeste.Dispose()
}
$saida = $null
$codigo = -1
for ($tentativa = 1; $tentativa -le 3; $tentativa++) {
    $saida = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -SomenteVerificar
    $codigo = $LASTEXITCODE
    if ($codigo -ne 3 -or ($saida -join ' ') -notmatch '403|429|rate limit|502|503|504|timed out|tempo limite') { break }
    Write-Warning "Consulta temporariamente indisponível (tentativa $tentativa): $saida"
    if ($tentativa -lt 3) { Start-Sleep -Seconds (5 * $tentativa) }
}
$saida | Set-Content (Join-Path $Evidencias '03-atualizador.json')
$json = ($saida | Select-Object -Last 1) | ConvertFrom-Json
if ($codigo -ne 0 -or $json.estado -notin @('ok','sem_release')) { throw "Atualizador falhou ($codigo): $saida" }
if ($json.instalada -ne $cfg.versao) { throw "Atualizador leu versão instalada $($json.instalada)" }
Passo "atualizador respondeu ($($json.estado); publicada: $($json.disponivel))"

# 4) fumaça: o programa abre e não morre com erro
foreach ($arquivo in $originaisDados.Keys) { [IO.File]::WriteAllBytes($arquivo,$originaisDados[$arquivo]) }
$arg = [string]$cfg.teste_fumaca.argumentos
if ($cfg.modo -eq 'web') {
    $p = Start-Process -FilePath $exe -ArgumentList '--teste' -WorkingDirectory $destino -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw "Lançador web falhou no autoteste ($($p.ExitCode))" }
    Passo 'lançador web serviu a página inicial em 127.0.0.1'
} else {
    $inicio = @{ FilePath = $exe; WorkingDirectory = $destino; PassThru = $true }
    if ($arg) { $inicio.ArgumentList = $arg }
    $p = Start-Process @inicio
    $limite = [int]$cfg.teste_fumaca.espera_segundos
    if ($p.WaitForExit($limite * 1000)) {
        if ($p.ExitCode -ne 0) { throw "Programa encerrou com erro $($p.ExitCode) na abertura" }
        Passo "programa abriu e encerrou com código 0"
    } else {
        $p.Refresh()
        $titulo = $p.MainWindowTitle
        $janelas = @(Get-Process -Id $p.Id -ErrorAction SilentlyContinue | ForEach-Object { $_.MainWindowTitle })
        if (($titulo + ' ' + ($janelas -join ' ')) -match 'Unhandled exception|Failed to execute script|Traceback') { throw "Programa abriu com erro: $titulo" }
        Stop-Process -Id $p.Id -Force
        Get-Process -ErrorAction SilentlyContinue | Where-Object { try { $_.Path -and $_.Path.StartsWith($destino, [StringComparison]::OrdinalIgnoreCase) } catch { $false } } | Stop-Process -Force -ErrorAction SilentlyContinue
        Passo "programa ficou aberto ${limite}s sem erro (janela: '$titulo')"
    }
}
Start-Sleep -Seconds 2
foreach ($arquivo in $originaisDados.Keys) {
    Set-Content -LiteralPath $arquivo -Value 'arquivo-do-usuario-modificado' -Encoding ascii
}
Conferir-DadosPreservados 'antes do downgrade'

# 5) downgrade recusado
Rodar-Setup $Anterior '05-downgrade.log' @() $false
if ((Versao-Registrada) -ne $cfg.versao) { throw 'Downgrade alterou a versão' }
if ((Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -ne $hashExe) { throw 'Downgrade alterou o executável' }
if ((Get-Content -LiteralPath $dadosUsuario -Raw).Trim() -ne 'preservar') { throw 'Downgrade alterou dados' }
Conferir-DadosPreservados 'downgrade'
Passo 'downgrade bloqueado'

# 6) reparo (mesma versão, silencioso)
Remove-Item -LiteralPath $exe -Force
Rodar-Setup $Instalador '06-reparo.log'
if (-not (Test-Path $exe)) { throw 'Reparo não restaurou o executável' }
if ((Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -ne $hashExe) { throw 'Reparo restaurou executável divergente' }
if ((Get-Content -LiteralPath $dadosUsuario -Raw).Trim() -ne 'preservar') { throw 'Reparo alterou dados' }
Conferir-DadosPreservados 'reparo'
Passo 'reparo restaurou arquivo removido com SHA256 idêntico'

# 7) desinstalação
$unins = Get-ChildItem -LiteralPath $destino -Filter 'unins*.exe' | Select-Object -First 1
if (-not $unins) { throw 'Desinstalador ausente' }
Rodar-Setup $unins.FullName '07-desinstalacao.log' -Desinstalacao
for ($i = 0; $i -lt 30 -and ((Test-Path $exe) -or (Test-Path $chave)); $i++) { Start-Sleep -Seconds 1 }
if (Test-Path $exe) { throw 'Executável continua após desinstalar' }
if (Test-Path $chave) { throw 'Registro continua após desinstalar' }
if (Tarefa) { throw 'Tarefa agendada continua após desinstalar' }
if ((Get-Content -LiteralPath $dadosUsuario -Raw).Trim() -ne 'preservar') { throw 'Desinstalação apagou dados do usuário' }
Conferir-DadosPreservados 'desinstalação'
Passo 'desinstalação removeu programa, registro e tarefa; dados do usuário preservados'

$hash = (Get-FileHash -LiteralPath $Instalador -Algorithm SHA256).Hash.ToLowerInvariant()
$relatorio.Insert(0, "PASS: $($cfg.nome) $($cfg.versao)  sha256=$hash")
$relatorio | Set-Content -LiteralPath (Join-Path $Evidencias 'resultado.txt') -Encoding UTF8
Get-Content (Join-Path $Evidencias 'resultado.txt')
# O wrapper do Actions não deve herdar o código de um processo nativo anterior após homologação integral.
exit 0
