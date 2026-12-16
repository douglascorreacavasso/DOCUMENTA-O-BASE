#requires -Version 5.1
<#
Bancada complementar: instaladores reais do exemplo-pronto, resposta GitHub e
download substituídos por fixture local. O atualizador INSTALADO não é editado.
Não publica Release; não substitui a prova real New-API 1.0.0 -> 1.0.1.
#>
param(
    [Parameter(Mandatory)][string]$Anterior,
    [Parameter(Mandatory)][string]$Atual,
    [Parameter(Mandatory)][string]$Config,
    [Parameter(Mandatory)][string]$Evidencias
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
if($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or $env:OS -ne 'Windows_NT'){throw 'Somente runner Windows hospedado.'}
$cfg=Get-Content -LiteralPath $Config -Raw | ConvertFrom-Json
if($cfg.app_id -ne 'DouglasCorreaCavasso.ExemploPronto' -or $env:GITHUB_REPOSITORY -ne 'douglascorreacavasso/DOCUMENTA-O-BASE'){throw 'Bancada restrita ao exemplo nativo central.'}
$chave="HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$($cfg.app_id)_is1"
if(Test-Path -LiteralPath $chave){throw 'Instalação existente; teste abortado.'}
$root=Join-Path $env:RUNNER_TEMP ('prova-local-'+[guid]::NewGuid().ToString('N'))
$dest=Join-Path $root 'app'
$fixture=Join-Path $root 'fixture'
New-Item -ItemType Directory -Force -Path $fixture,$Evidencias|Out-Null
$Evidencias=(Resolve-Path $Evidencias).Path
$Anterior=(Resolve-Path $Anterior).Path
$Atual=(Resolve-Path $Atual).Path
$setupLocal=Join-Path $fixture $cfg.instalador
Copy-Item -LiteralPath $Atual -Destination $setupLocal
$hash=(Get-FileHash -LiteralPath $setupLocal -Algorithm SHA256).Hash.ToLowerInvariant()
$hashFile=Join-Path $fixture 'SHA256.txt'
$trace=Join-Path $Evidencias 'downloads.txt'
$wrapper=Join-Path $root 'fixture-http.ps1'
$relatorio=New-Object System.Collections.Generic.List[string]
function Passo([string]$Mensagem){$relatorio.Add("OK: $Mensagem");Write-Host "OK: $Mensagem"}
function Versao { (Get-ItemProperty -LiteralPath $chave).DisplayVersion }
function Tarefa {Get-ScheduledTask -TaskPath '\Douglas Cavasso\' -TaskName "Atualizar $($cfg.nome)" -ErrorAction SilentlyContinue}
function Setup([string]$Arquivo,[string]$Log,[switch]$Uninstall){
    $argsSetup=@('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART',('/LOG="'+(Join-Path $Evidencias $Log)+'"'))
    if(!$Uninstall){$argsSetup+=@('/SP-',('/DIR="'+$dest+'"'))}
    $p=Start-Process -FilePath $Arquivo -ArgumentList $argsSetup -WorkingDirectory $root -Wait -PassThru
    if($p.ExitCode -ne 0){throw "Setup/desinstalação falhou: $($p.ExitCode)"}
}
# Funções HTTP interceptadas apenas no processo isolado de teste. O código
# original do atualizador é chamado pelo arquivo realmente instalado.
$codigoWrapper=@'
param([string]$Updater,[string]$Fixture,[string]$Trace,[string]$Mode)
$ErrorActionPreference='Stop'
$testConfig=Get-Content (Join-Path (Split-Path $Updater -Parent) 'atualizacao.json') -Raw | ConvertFrom-Json
$tag='v1.0.0'
$baseUrl="https://github.com/$($testConfig.repo)/releases/download/$tag"
function Invoke-RestMethod {
    param([string]$Uri,$Headers,[int]$TimeoutSec)
    if($Uri -ne "https://api.github.com/repos/$($testConfig.repo)/releases/latest"){throw 'URL de API inesperada'}
    $assets=@(foreach($name in @($testConfig.instalador,'SHA256.txt')){
        [pscustomobject]@{name=$name;browser_download_url="$baseUrl/$name";size=(Get-Item -LiteralPath (Join-Path $Fixture $name)).Length}
    })
    [pscustomobject]@{tag_name=$tag;draft=$false;prerelease=$false;assets=$assets}
}
function Invoke-WebRequest {
    param([string]$Uri,[string]$OutFile,[switch]$UseBasicParsing,[int]$TimeoutSec)
    $nome=@($testConfig.instalador,'SHA256.txt') | Where-Object {$Uri -ceq "$baseUrl/$_"} | Select-Object -First 1
    if(!$nome){throw "Download inesperado: $Uri"}
    Add-Content -LiteralPath $Trace -Value "$Mode $nome" -Encoding ascii
    Copy-Item -LiteralPath (Join-Path $Fixture $nome) -Destination $OutFile -Force
}
if($Mode -eq 'consulta'){& $Updater -SomenteVerificar;exit $LASTEXITCODE}
& $Updater -Silencioso
exit $LASTEXITCODE
'@
[IO.File]::WriteAllText($wrapper,$codigoWrapper,[Text.UTF8Encoding]::new($true))
$proc=$null
try{
    Setup $Anterior '01-anterior.log'
    if((Versao) -ne '0.0.0'){throw 'Versão inicial divergente.'}
    $updater=Join-Path $dest '_atualizador\atualizador.ps1'
    $exe=Join-Path $dest $cfg.executavel
    $dado=Join-Path $dest 'dados\config.txt'
    Set-Content -LiteralPath $dado -Value 'usuario-modificou-configuracao' -Encoding ascii
    $hashDado=(Get-FileHash -LiteralPath $dado -Algorithm SHA256).Hash
    Set-Content -LiteralPath $hashFile -Value "$hash  $($cfg.instalador)" -Encoding ascii
    $out=& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $wrapper -Updater $updater -Fixture $fixture -Trace $trace -Mode consulta
    $exit=$LASTEXITCODE
    $out|Set-Content (Join-Path $Evidencias '02-consulta.json')
    $j=($out|Select-Object -Last 1)|ConvertFrom-Json
    if($exit -ne 0 -or $j.estado -ne 'ok' -or $j.instalada -ne '0.0.0' -or $j.disponivel -ne '1.0.0' -or $j.atualizar -ne $true){throw 'Consulta não encontrou a atualização simulada.'}
    Passo 'consulta pelo atualizador instalado detectou versão 1.0.0'
    $proc=Start-Process -FilePath $exe -ArgumentList '--aguardar' -WorkingDirectory $dest -PassThru
    Start-Sleep -Seconds 1
    if($proc.HasExited){throw 'Fixture de programa aberto encerrou cedo.'}
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $wrapper -Updater $updater -Fixture $fixture -Trace $trace -Mode aberto
    if($LASTEXITCODE -ne 0 -or (Versao) -ne '0.0.0' -or (Test-Path $trace) -or $proc.HasExited){throw 'Atualizador não adiou a instalação com programa aberto.'}
    Passo 'programa aberto: nenhum download, nenhuma alteração, processo não encerrado'
    Stop-Process -Id $proc.Id -Force
    $proc.WaitForExit()
    $proc=$null
    Set-Content -LiteralPath $hashFile -Value "$('0'*64)  $($cfg.instalador)" -Encoding ascii
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $wrapper -Updater $updater -Fixture $fixture -Trace $trace -Mode adulterado
    if($LASTEXITCODE -ne 1 -or (Versao) -ne '0.0.0'){throw 'Hash adulterado não foi recusado.'}
    $log=Join-Path $env:LOCALAPPDATA (Join-Path $cfg.pasta 'atualizador\atualizador.log')
    if((Get-Content -LiteralPath $log -Raw) -notmatch 'SHA-256 divergente'){throw 'Falha não foi comprovadamente de integridade.'}
    Passo 'checksum adulterado: download recusado antes de executar setup'
    Set-Content -LiteralPath $hashFile -Value "$hash  $($cfg.instalador)" -Encoding ascii
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $wrapper -Updater $updater -Fixture $fixture -Trace $trace -Mode valido
    if($LASTEXITCODE -ne 0 -or (Versao) -ne '1.0.0'){throw 'Atualização por setup filho falhou.'}
    if(!(Tarefa)){throw 'Tarefa não preservada após atualização.'}
    if((Get-FileHash -LiteralPath $dado -Algorithm SHA256).Hash -ne $hashDado){throw 'Configuração do usuário foi alterada.'}
    if((Get-Content -LiteralPath (Join-Path $dest 'versao.txt') -Raw).Trim() -ne '1.0.0'){throw 'Marcador divergente.'}
    $p=Start-Process -FilePath $exe -ArgumentList '--teste' -WorkingDirectory $dest -PassThru -Wait
    if($p.ExitCode -ne 0){throw 'Programa atualizado não passou no smoke.'}
    Passo 'atualizador instalado executou setup real; versão, tarefa, dados e fumaça confirmados'
    $out=& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $wrapper -Updater $updater -Fixture $fixture -Trace $trace -Mode consulta
    $exit=$LASTEXITCODE
    $out|Set-Content (Join-Path $Evidencias '03-consulta-final.json')
    $j=($out|Select-Object -Last 1)|ConvertFrom-Json
    if($exit -ne 0 -or $j.instalada -ne '1.0.0' -or $j.atualizar -ne $false){throw 'Versão em dia não reconhecida.'}
    Passo 'consulta posterior: atualizar=false'
    Copy-Item -LiteralPath $log -Destination (Join-Path $Evidencias 'atualizador.log')
}finally{
    if($null -ne $proc -and !$proc.HasExited){Stop-Process -Id $proc.Id -Force}
    if(Test-Path -LiteralPath $chave){
        $unins=Get-ChildItem -LiteralPath $dest -Filter 'unins*.exe'|Select-Object -First 1
        if(!$unins){throw 'Desinstalador ausente.'}
        Setup $unins.FullName '04-desinstalar.log' -Uninstall
        if((Test-Path -LiteralPath $chave) -or (Tarefa)){throw 'Limpeza de registro/tarefa falhou.'}
    }
}
if(!(Test-Path -LiteralPath $dado) -or (Get-FileHash -LiteralPath $dado -Algorithm SHA256).Hash -ne $hashDado){throw 'Dados não preservados na desinstalação.'}
Passo 'desinstalação preservou configuração do usuário'
$relatorio.Insert(0,'PASS: atualização com setup real e HTTP SIMULADO (não é prova de Releases oficiais).')
$relatorio|Set-Content -LiteralPath (Join-Path $Evidencias 'resultado-local.txt') -Encoding UTF8
Get-Content -LiteralPath (Join-Path $Evidencias 'resultado-local.txt')
Remove-Item -LiteralPath $root -Recurse -Force
exit 0
