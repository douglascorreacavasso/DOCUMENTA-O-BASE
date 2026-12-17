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
    $padrao = '^(0|[1-9]\d{0,3})\.(0|[1-9]\d{0,3})\.(0|[1-9]\d{0,3})$'
    if ($Antiga -notmatch $padrao -or $Nova -notmatch $padrao) { throw 'Versões devem ser X.Y.Z estáveis.' }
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
function Validar-Pacote([string]$Versao,[string]$Diretorio) {
    $exe = Join-Path $Diretorio $nomeExe
    $hash = Validar-Hash $exe (Join-Path $Diretorio 'SHA256.txt') $nomeExe
    $fs = [IO.File]::OpenRead($exe)
    try { if ($fs.ReadByte() -ne 77 -or $fs.ReadByte() -ne 90) { throw 'Asset não é um executável Windows.' } }
    finally { $fs.Dispose() }
    $m = Get-Content -LiteralPath (Join-Path $Diretorio 'release.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($m.nome -cne 'New-API' -or $m.versao -cne $Versao -or $m.instalador -cne $nomeExe -or $m.sha256 -cne $hash -or
        [long]$m.bytes -ne (Get-Item -LiteralPath $exe).Length -or $m.arquitetura -cne 'x64' -or
        [string]$m.commit -notmatch '^[0-9a-f]{40}$' -or [string]$m.workflow_run -notmatch '^[1-9]\d*$') { throw "Manifesto divergente: v$Versao" }
    $linha = Get-Content -LiteralPath (Join-Path $Diretorio 'HOMOLOGACAO.txt') -Encoding UTF8 -TotalCount 1
    $esperado = '^PASS: New-API ' + [regex]::Escape($Versao) + '\s+sha256=' + $hash + '\s*$'
    if ($linha -cnotmatch $esperado) { throw "Homologação não corresponde à versão e ao binário: v$Versao" }
    return @{Hash=$hash;Manifesto=$m;Setup=$exe}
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
    $pacote = Validar-Pacote $Versao $Diretorio
    $m = $pacote.Manifesto
    $run = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/actions/runs/$($m.workflow_run)" -Headers $headers -TimeoutSec 60
    if ($run.status -ne 'completed' -or $run.conclusion -ne 'success' -or $run.event -ne 'push' -or
        $run.head_branch -ne 'main' -or $run.head_sha -ne $m.commit) { throw "CI da Release não corresponde ao manifesto: $tag" }
    $tagRef = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/ref/tags/$tag" -Headers $headers -TimeoutSec 60
    $obj = $tagRef.object
    for ($i=0; $i -lt 4 -and $obj.type -eq 'tag'; $i++) {
        $tagObj = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/tags/$($obj.sha)" -Headers $headers -TimeoutSec 60
        $obj = $tagObj.object
    }
    if ($obj.type -ne 'commit' -or $obj.sha -ne $m.commit) { throw "Tag não corresponde ao commit homologado: $tag" }
    $meta = [ordered]@{release=$r.id;tag=$tag;commit=$m.commit;workflow_run=$m.workflow_run;sha256=$pacote.Hash;assets=@($r.assets | Select-Object name,size,browser_download_url)}
    $meta | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $Evidencias "release-$Versao.json") -Encoding UTF8
    return @{Versao=$Versao;Hash=$pacote.Hash;Id=$r.id;Setup=$pacote.Setup}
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
        # Fixture de manifesto com bytes conhecidos e teste de adulteração de cada vínculo.
        [IO.File]::WriteAllBytes($f,[byte[]](77,90,1,2,3,4))
        $h=(Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLowerInvariant()
        Set-Content -LiteralPath $l -Value "$h  $nomeExe" -Encoding ascii
        $manifesto=[ordered]@{nome='New-API';versao='1.0.0';instalador=$nomeExe;sha256=$h;bytes=6;arquitetura='x64';commit=('a'*40);workflow_run='12345'}
        $mp=Join-Path $temp 'release.json';$hp=Join-Path $temp 'HOMOLOGACAO.txt'
        $manifesto | ConvertTo-Json | Set-Content -LiteralPath $mp -Encoding UTF8
        Set-Content -LiteralPath $hp -Value "PASS: New-API 1.0.0  sha256=$h" -Encoding UTF8
        $null=Validar-Pacote '1.0.0' $temp
        foreach($campo in @('nome','versao','instalador','sha256','bytes','arquitetura','commit','workflow_run')){
            $antes=$manifesto[$campo];$manifesto[$campo]=if($campo -eq 'bytes'){7}else{'invalido'}
            $manifesto|ConvertTo-Json|Set-Content -LiteralPath $mp -Encoding UTF8
            $rejeitado=$false
            try{$null=Validar-Pacote '1.0.0' $temp}catch{$rejeitado=$true}
            if(!$rejeitado){throw "Autoteste: manifesto adulterado aceito ($campo)."}
            $manifesto[$campo]=$antes
        }
        $manifesto|ConvertTo-Json|Set-Content -LiteralPath $mp -Encoding UTF8
        Set-Content -LiteralPath $hp -Value 'PASS: outro programa' -Encoding UTF8
        $rejeitado=$false
        try{$null=Validar-Pacote '1.0.0' $temp}catch{$rejeitado=$true}
        if(!$rejeitado){throw 'Autoteste: homologação de outro programa aceita.'}
        Write-Host 'PASS: autoteste de integridade, manifesto e ordem de versões (sem instalação/Release real).'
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
$arquivoDados = Join-Path $destino 'dados-prova-atualizacao.txt'
try {
    $a = Obter-Release $Anterior (Join-Path $download $Anterior)
    $b = Obter-Release $Atual (Join-Path $download $Atual)
    $relatorio.Add("OK Releases oficiais: $($a.Id) / $($b.Id); SHA256 anterior $($a.Hash); novo $($b.Hash); manifesto, CI e tag verificados")
    # Não transmitir a credencial do runner a programas instalados.
    Remove-Item Env:GH_TOKEN -ErrorAction SilentlyContinue
    $instalacaoIniciada=$true
    Rodar-Setup $a.Setup (Join-Path $Evidencias '01-instalar-anterior.log')
    $registro = Confirmar-Versao $Anterior
    if ($registro.InstallLocation.TrimEnd('\') -ne $destino.TrimEnd('\')) { throw 'Pasta de instalação inesperada.' }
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
    $cfgInstalada=Get-Content -LiteralPath (Join-Path $destino '_atualizador\atualizacao.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($cfgInstalada.versao -ne $Atual -or $cfgInstalada.repo -ne $repo) { throw 'Configuração do atualizador divergente.' }
    $logReal=Join-Path $env:LOCALAPPDATA 'New-API\atualizador\atualizador.log'
    $conteudoLog=Get-Content -LiteralPath $logReal -Raw -Encoding UTF8
    if ($conteudoLog -notmatch [regex]::Escape("SHA-256 verificado: $($b.Hash).") -or $conteudoLog -notmatch [regex]::Escape("Atualizado para $Atual.")) { throw 'Log não comprovou o hash oficial e a atualização.' }
    $tarefa=Tarefa
    $tipos=@($tarefa.Triggers|ForEach-Object {$_.CimClass.CimClassName})
    if('MSFT_TaskDailyTrigger' -notin $tipos -or 'MSFT_TaskLogonTrigger' -notin $tipos){throw 'Gatilhos da tarefa divergentes.'}
    $diario=@($tarefa.Triggers|Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskDailyTrigger'})[0]
    if([datetime]::Parse([string]$diario.StartBoundary).ToString('HH:mm') -ne '12:30' -or $diario.DaysInterval -ne 1){throw 'Horário da tarefa divergente.'}
    $tarefa|ConvertTo-Json -Depth 8|Set-Content (Join-Path $Evidencias '03-tarefa.json')
    $relatorio.Add("OK atualização silenciosa real $Anterior -> $Atual na mesma pasta; hash oficial, dados e tarefa preservados")
    $saida=& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $atualizador -SomenteVerificar
    $codigo=$LASTEXITCODE
    $saida | Set-Content -LiteralPath (Join-Path $Evidencias '03-consulta-depois.json')
    if ($codigo -ne 0) { throw 'Consulta após atualizar falhou.' }
    $j=($saida | Select-Object -Last 1) | ConvertFrom-Json
    if ($j.estado -ne 'ok' -or $j.instalada -ne $Atual -or $j.disponivel -ne $Atual -or $j.atualizar -ne $false) { throw 'Atualizador não reconhece versão em dia.' }
    $relatorio.Add('OK consulta posterior: atualizar=false')
    $p=Start-Process -FilePath (Join-Path $destino 'New-API.exe') -ArgumentList '--teste' -WorkingDirectory $destino -PassThru
    if (!$p.WaitForExit(60000)) { $p.Kill(); throw 'Fumaça expirou.' }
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
