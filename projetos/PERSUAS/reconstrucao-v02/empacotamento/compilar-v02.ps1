param([string]$ISCC = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe")
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$projeto=(Get-Location).Path
$work=Join-Path $projeto 'work-empacote'
if(Test-Path -LiteralPath $work){throw "Use clone limpo e uma pasta work-empacote nova."}
New-Item -ItemType Directory -Path $work | Out-Null
$env:PYTHONUTF8='1'
py -3.14 -B -m PyInstaller --noupx --onedir --windowed --name PERSUAS-V02 --icon "$projeto\web\persuas.ico" --add-data "$projeto\web;web" --add-data "$projeto\fixtures;fixtures" --add-data "$projeto\fixtures-v02;fixtures-v02" --specpath "$work" --workpath "$work\pyi" --distpath "$work\dist" "$projeto\persuas_v02.py"
if($LASTEXITCODE -ne 0){throw 'PyInstaller falhou.'}
& $ISCC "/O$work\setup" 'empacotamento/candidato.iss'
if($LASTEXITCODE -ne 0){throw 'Inno Setup falhou.'}
Write-Output "Compilado em $work\setup. Não instalado pelo script."
