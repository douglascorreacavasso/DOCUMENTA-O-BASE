#requires -Version 5.1
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$root=$PSScriptRoot
$dest=Join-Path $root 'dist\ExemploPronto'
New-Item -ItemType Directory -Path $dest -Force | Out-Null
$csc=Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
if(!(Test-Path -LiteralPath $csc)){throw 'Compilador C# 64 bits ausente.'}
& $csc /nologo /target:exe /platform:x64 /optimize+ "/out:$dest\ExemploPronto.exe" (Join-Path $root 'Programa.cs')
if($LASTEXITCODE -ne 0){throw "Compilação do programa falhou ($LASTEXITCODE)"}
Copy-Item -LiteralPath (Join-Path $root 'dados.txt') -Destination $dest -Force
New-Item -ItemType Directory -Force -Path (Join-Path $dest 'dados') | Out-Null
Copy-Item -LiteralPath (Join-Path $root 'config.txt') -Destination (Join-Path $dest 'dados\config.txt') -Force
if(!(Test-Path (Join-Path $dest 'ExemploPronto.exe'))){throw 'Executável de saída ausente.'}
