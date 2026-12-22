param([string]$ReferenciaLocalMLP="",[switch]$SemGui)
$ErrorActionPreference='Stop'
if(!$PSVersionTable.PSVersion -or $PSVersionTable.PSVersion.Major -lt 5){throw 'Use PowerShell no Windows.'}
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$proj=(Get-Location).Path
$setup=Join-Path $proj 'work-empacote\setup\PERSUAS-V02-Candidato-Windows-x64.exe'
if(!(Test-Path -LiteralPath $setup)){throw 'Compile primeiro em work-empacote.'}
$qa=Join-Path $proj ('qa-installer-v02-'+(Get-Date -Format 'yyyyMMddHHmmss'))
if(Test-Path -LiteralPath $qa){throw 'QA deve usar destino novo.'}
New-Item -ItemType Directory -Path $qa | Out-Null
$qa=(Resolve-Path -LiteralPath $qa).Path
$app=Join-Path $qa 'app'
$prof=Join-Path $qa 'perfil-isolado'
New-Item -ItemType Directory -Path $prof | Out-Null
$env:LOCALAPPDATA=$prof; $env:APPDATA=$prof
$setupLog=Join-Path $qa 'setup-interno.log'
$r=Start-Process -FilePath $setup -ArgumentList @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/NOICONS', ('/DIR="'+$app+'"'),('/LOG="'+$setupLog+'"')) -WindowStyle Hidden -Wait -PassThru
if($r.ExitCode -ne 0){throw "Falha setup QA: $($r.ExitCode)"}
$exe=Join-Path $app 'PERSUAS-V02.exe'
$json=Join-Path $qa 'fallback.json'
$env:PERSUAS_MNEMOS_MLP=''
$flags=@('--diagnostico')
if(!$SemGui){$flags+=@('--prova-instalacao')}
$first=Start-Process -FilePath $exe -ArgumentList ($flags+@('--diag-output',('"'+$json+'"'))) -WindowStyle Hidden -Wait -PassThru
if($first.ExitCode -ne 0 -or !(Test-Path -LiteralPath $json)){throw "Falha aplicativo empacotado: $($first.ExitCode)"}
$diag=Get-Content -LiteralPath $json -Raw | ConvertFrom-Json
if($diag.schema -ne 2 -or $diag.perfil_real_usado){throw 'Diag fallback inesperado.'}
if(!$SemGui -and ($diag.abas_editoriais -ne 7 -or $diag.abas_pesquisa -ne 8 -or $diag.neural_backend_local)){throw 'Diag GUI inesperado.'}
$comReferencia=$null
if($ReferenciaLocalMLP -and !$SemGui){
 $env:PERSUAS_MNEMOS_MLP=$ReferenciaLocalMLP
 $json2=Join-Path $qa 'referencia-local.json'
 $rep=Start-Process -FilePath $exe -ArgumentList @('--diagnostico','--prova-instalacao','--diag-output',('"'+$json2+'"')) -WindowStyle Hidden -Wait -PassThru
 if($rep.ExitCode -ne 0 -or !(Test-Path -LiteralPath $json2)){throw "Falha com referência externa QA: $($rep.ExitCode)"}
 $comReferencia=Get-Content -LiteralPath $json2 -Raw|ConvertFrom-Json
 if(!$comReferencia.neural_backend_local -or $comReferencia.perfil_real_usado){throw 'Referência externa não conferiu em QA.'}
}
$ant=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
$e=Get-ChildItem -Path $app -Recurse -File | Where-Object Name -Match 'mnemos_reference_local|\.sqlite$'
if($e){throw 'Arquivo de backend ou banco não permitido no candidato de distribuição.'}
$exeSetupHash=(Get-FileHash -LiteralPath $setup -Algorithm SHA256).Hash
$un=Join-Path $app 'unins000.exe'
if(!(Test-Path -LiteralPath $un) -or (Split-Path -Parent (Resolve-Path -LiteralPath $un).Path) -ne $app){throw 'Desinstalador fora da pasta QA esperada.'}
$undo=Start-Process -FilePath $un -ArgumentList @('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART') -WindowStyle Hidden -Wait -PassThru
if($undo.ExitCode -ne 0 -or (Test-Path -LiteralPath $exe)){throw 'Rollback do instalador de QA falhou.'}
$out=@{scope='QA isolado Windows, sem perfil/instalação de produção';gui_do_empacotado_verificada=(-not $SemGui);setup_exitosa=$true;rollback_qa=$true;
 setup_sha256=$exeSetupHash;exe_sha256=$ant;setup_bytes=(Get-Item -LiteralPath $setup).Length;
 fallback=$diag;referencia_local=$comReferencia;backend_redistribuido=$false}
$out|ConvertTo-Json -Depth 7
