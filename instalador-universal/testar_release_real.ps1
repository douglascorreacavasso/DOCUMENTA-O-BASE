#requires -Version 5.1
<#
Prova independente de ponta a ponta: duas Releases oficiais do New-API.
Executa apenas em runner Windows isolado do GitHub. O instalador novo é
baixado para conferência independente, mas quem instala a versão nova é
exclusivamente o atualizador que veio dentro da versão anterior.
#>
param(
    [string]$Anterior = '1.0.0',
    [string]$Atual = '1.0.1',
    [string]$Evidencias = 'evidencias-release-real',
    [switch]$Autoteste
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$repo = 'douglascorreacavasso/New-API'
$nomeExe = 'New-API-Setup-Windows-x64.exe'
$chave = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\DouglasCorreaCavasso.NewAPI_is1'

function Validar-Versoes([string]$Antiga,[string]$Nova) {
    if ($Antiga -notmatch '^\d+\.\d+\.\d+$' -or $Nova -notmatch '^\d+\.\d+\.\d+$') { throw 'Versões devem ser X.Y.Z.' }
    if ([version]$Nova -le [version]$Antiga) { throw 'A versão nova deve ser superior à anterior.' }
}
function Validar-Hash([string]$Arquivo,[string]$Lista,[string]$Nome) {
    $padrao = '^([0-9a-fA-F]{64})\s+\*?' + [regex]::Escape($Nome) + '\s*$'
    $linhas = @(Get-Content -LiteralPath $Lista | Where-Object { $_ -match $padrao })
    if ($linhas.Count -ne 1) { throw "SHA256.txt não tem exatamente uma linha para $Nome." }
    $esperado = [regex]::Match($linhas[0],$padrao).Groups[1].Value.ToLowerInvariant()
    $real = (Get-FileHash -LiteralPath $Arquivo -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($real -ne $esperado) { throw "SHA-256 divergente: $Nome." }
    return $real
}
function Obter-Release([string]$Versao,[string]$Diretorio) {
    $tag = "v$Versao"
    $headers = @{'User-Agent'='prova-release-real';'Accept'='application/vnd.github+json'}
    if ($env:GH_TOKEN) { $headers.Authorization = "Bearer $env:GH_TOKEN" }
    $r = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/releases/tags/$tag" -Headers $headers -TimeoutSec 60
    if ($r.tag_name -ne $tag -or $r.draft -or $r.prerelease) { throw "Release não é uma publicação estável oficial: $tag" }
    New-Item -ItemType Directory -Force -Path $Diretorio | Out-Null
    foreach ($nome in @($nomeExe,'SHA256.txt','release.json','HOMOLOGACAO.txt')) {
        $assets = @($r.assets | Where-Object { $_.name -eq $nome })
        if ($assets.Count -ne 1) { throw "Release $tag sem asset único: $nome" }
        $url = "https://github.com/$repo/releases/download/$tag/$nome"
        if ($assets[0].browser_download_url -ne $url) { throw "URL do asset inesperada: $nome" }
        $dest = Join-Path $Diretorio $nome
        Invoke-WebRequest -Uri $url -OutFile $dest -UseBasicParsing -TimeoutSec 900
        if ((Get-Item -LiteralPath $dest).Length -ne $assets[0].size) { throw "Tamanho divergente: $nome" }
    }
    $hash = Validar-Hash (Join-Path $Diretorio $nomeExe) (Join-Path $Diretorio 'SHA256.txt') $nomeExe
    $m = Get-Content -LiteralPath (Join-Path $Diretorio 'release.json') -Raw | ConvertFrom-Json
    if ($m.versao -ne $Versao -or $m.instalador -ne $nomeExe -or $m.sha256 -ne $hash) { throw "Manifesto divergente: $tag" }
    if (-not ((Get-Content -LiteralPath (Join-Path $Diretorio 'HOMOLOGACAO.txt') -Raw).TrimStart([char]0xFEFF).StartsWith('PASS:'))) { throw "Homologação ausente: $tag" }
    return @{Versao=$Versao;Hash=$hash;Id=$r.id;Setup=(Join-Path $Diretorio $nomeExe)}
}
function Confirmar-Versao([string]$Esperada) {
    $registro = Get-ItemProperty -LiteralPath $chave
    if ($registro.DisplayVersion -ne $Esperada) { throw "Registro: esperado $Esperada, encontrado $($registro.DisplayVersion)" }
    return $registro
}
function Rodar-Setup([string]$Exe,[string]$Log,[switch]$Desinstalar) {
    $argsSetup = @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART',('/LOG="'+$Log+'"'))
    if (-not $Desinstalar) { $argsSetup += '/SP-' }
    $p = Start-Process -FilePath $Exe -ArgumentList $argsSetup -WorkingDirectory $Evidencias -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw "Setup/desinstalador terminou com código $($p.ExitCode): $Log" }
}
function Tarefa {
    Get-ScheduledTask -TaskPath '\Douglas Cavasso\' -TaskName 'Atualizar New-API' -ErrorAction SilentlyContinue
}
Validar-Versoes $Anterior $Atual
if ($Autoteste) {
    $temp = Join-Path ([IO.Path]::GetTempPath()) ('prova-hash-'+[guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $temp | Out-Null
    try {
        $f = Join-Path $temp $nomeExe
        $l = Join-Path $temp 'SHA256.txt'
        Set-Content -LiteralPath $f -Value 'fixture' -Encoding ascii
        $h = (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLowerInvariant()
        Set-Content -LiteralPath $l -Value "$h  $nomeExe" -Encoding ascii
        if ((Validar-Hash $f $l $nomeExe) -ne $h) { throw 'Autoteste: hash correto recusado.' }
        Set-Content -LiteralPath $f -Value 'alterado' -Encoding ascii
        $rejeitado=$false
        try { $null=Validar-Hash $f $l $nomeExe } catch { $rejeitado=$true }
        if (-not $rejeitado) { throw 'Autoteste: hash adulterado aceito.' }
        $rejeitado=$false
        try { Validar-Versoes '1.0.1' '1.0.0' } catch { $rejeitado=$true }
        if (-not $rejeitado) { throw 'Autoteste: downgrade aceito.' }
        Write-Host 'PASS: autoteste de integridade e ordem de versões (sem instalação/Release real).'
    } finally { Remove-Item -LiteralPath $temp -Recurse -Force }
    exit 0
}

if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or $env:OS -ne 'Windows_NT') { throw 'Prova restrita ao runner Windows hospedado.' }
if (Test-Path -LiteralPath $chave) { throw 'Instalação existente; teste abortado.' }
$destino = Join-Path $env:LOCALAPPDATA 'Programs\New-API'
if (Test-Path -LiteralPath $destino) { throw 'Pasta já existente; teste abortado.' }
New-Item -ItemType Directory -Force -Path $Evidencias | Out-Null
$Evidencias = (Resolve-Path -LiteralPath $Evidencias).Path
$relatorio = New-Object System.Collections.Generic.List[string]
$download = Join-Path $env:RUNNER_TEMP ('new-api-releases-'+[guid]::NewGuid().ToString('N'))
$instalacaoIniciada = $false
try {
    $a = Obter-Release $Anterior (Join-Path $download $Anterior)
    $b = Obter-Release $Atual (Join-Path $download $Atual)
    $relatorio.Add("OK Releases oficiais: $($a.Id) / $($b.Id); SHA256 anterior $($a.Hash); novo $($b.Hash)")
    # Não transmitir a credencial do runner a programas instalados.
    Remove-Item Env:GH_TOKEN -ErrorAction SilentlyContinue
    $instalacaoIniciada=$true
    Rodar-Setup $a.Setup (Join-Path $Evidencias '01-instalar-anterior.log')
    $registro = Confirmar-Versao $Anterior
    if ($registro.InstallLocation.TrimEnd('\') -ne $destino.TrimEnd('\')) { throw 'Pasta de instalação inesperada.' }
    $arquivoDados = Join-Path $destino 'dados-prova-atualizacao.txt'
    Set-Content -LiteralPath $arquivoDados -Value 'dados-do-usuario-preservar' -Encoding ascii
    if (-not (Tarefa)) { throw 'Tarefa agendada não registrada pela versão anterior.' }
    $atualizador = Join-Path $destino '_atualizador\atualizador.ps1'
    if (-not (Test-Path -LiteralPath $atualizador)) { throw 'Atualizador não veio no instalador anterior.' }
    $atalho = Join-Path ([Environment]::GetFolderPath('Programs')) 'New-API - Verificar atualizações.lnk'
    if (-not (Test-Path -LiteralPath $atalho)) { throw 'Atalho de atualização não encontrado.' }
    $shell=New-Object -ComObject WScript.Shell
    $link=$shell.CreateShortcut($atalho)
    if ($link.Arguments -notlike '*atualizador.ps1*') { throw 'Atalho não aponta ao atualizador.' }
    $saida = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -SomenteVerificar
    $codigo=$LASTEXITCODE
    $saida | Set-Content -LiteralPath (Join-Path $Evidencias '02-consulta.json')
    if ($codigo -ne 0) { throw "Consulta do atualizador falhou ($codigo): $saida" }
    $j=($saida | Select-Object -Last 1) | ConvertFrom-Json
    if ($j.estado -ne 'ok' -or $j.instalada -ne $Anterior -or $j.disponivel -ne $Atual -or $j.atualizar -ne $true) { throw "Consulta não confirmou atualização real: $saida" }
    $relatorio.Add("OK consulta real: instalada=$Anterior; disponível=$Atual; atualizar=true")
    # Não executar o setup novo diretamente: o atualizador instalado deve baixá-lo e validá-lo.
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -Silencioso
    if ($LASTEXITCODE -ne 0) { throw "Atualizador silencioso falhou ($LASTEXITCODE)." }
    $registro = Confirmar-Versao $Atual
    if ($registro.InstallLocation.TrimEnd('\') -ne $destino.TrimEnd('\')) { throw 'Atualização mudou a pasta.' }
    if ((Get-Content -LiteralPath $arquivoDados -Raw).Trim() -ne 'dados-do-usuario-preservar') { throw 'Dados alterados.' }
    if (-not (Tarefa)) { throw 'Tarefa agendada perdeu-se durante a atualização.' }
    if ((Get-Content -LiteralPath (Join-Path $destino 'versao.txt') -Raw).Trim() -ne $Atual) { throw 'versao.txt divergente.' }
    $relatorio.Add("OK atualização silenciosa real $Anterior -> $Atual na mesma pasta; dados e tarefa preservados")
    $saida=& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -SomenteVerificar
    $codigo=$LASTEXITCODE
    $saida | Set-Content -LiteralPath (Join-Path $Evidencias '03-consulta-depois.json')
    if ($codigo -ne 0) { throw 'Consulta após atualizar falhou.' }
    $j=($saida | Select-Object -Last 1) | ConvertFrom-Json
    if ($j.estado -ne 'ok' -or $j.instalada -ne $Atual -or $j.disponivel -ne $Atual -or $j.atualizar -ne $false) { throw 'Atualizador não reconhece versão em dia.' }
    $relatorio.Add('OK consulta posterior: atualizar=false')
    $p=Start-Process -FilePath (Join-Path $destino 'New-API.exe') -ArgumentList '--teste' -WorkingDirectory $destino -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw 'Fumaça após atualização falhou.' }
    $relatorio.Add('OK fumaça HTTP da versão atualizada')
} finally {
    if ($instalacaoIniciada) {
        $logAtualizador=Join-Path $env:LOCALAPPDATA 'New-API\atualizador\atualizador.log'
        if (Test-Path -LiteralPath $logAtualizador) { Copy-Item -LiteralPath $logAtualizador -Destination $Evidencias }
        if (Test-Path -LiteralPath $chave) {
            $unins=Get-ChildItem -LiteralPath $destino -Filter 'unins*.exe' | Select-Object -First 1
            if (-not $unins) { throw 'Desinstalador não localizado.' }
            Rodar-Setup $unins.FullName (Join-Path $Evidencias '04-desinstalar.log') -Desinstalar
            if ((Test-Path -LiteralPath $chave) -or (Tarefa) -or (Test-Path -LiteralPath (Join-Path $destino 'New-API.exe'))) { throw 'Limpeza incompleta.' }
            if ((Test-Path -LiteralPath $arquivoDados) -and (Get-Content -LiteralPath $arquivoDados -Raw).Trim() -ne 'dados-do-usuario-preservar') { throw 'Dados alterados na desinstalação.' }
            $relatorio.Add('OK desinstalação: tarefa, registro e executável removidos')
        }
    }
    Remove-Item -LiteralPath $download -Recurse -Force -ErrorAction SilentlyContinue
}
if (-not (Test-Path -LiteralPath $arquivoDados)) { throw 'Desinstalação não preservou fixture de usuário.' }
$relatorio.Insert(0,"PASS: New-API atualização real $Anterior -> $Atual; SHA256=$($b.Hash)")
$relatorio | Set-Content -LiteralPath (Join-Path $Evidencias 'resultado.txt') -Encoding UTF8
Get-Content -LiteralPath (Join-Path $Evidencias 'resultado.txt')
exit 0
