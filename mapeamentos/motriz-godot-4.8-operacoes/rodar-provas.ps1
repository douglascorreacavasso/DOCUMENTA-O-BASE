param([Parameter(Mandatory=$true)][string]$Godot)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
if((Get-FileHash -LiteralPath $Godot -Algorithm SHA256).Hash.ToLower() -ne '8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c'){throw 'Use exclusivamente o binario oficial fixado.'}
foreach($lote in @('a','b')){
 $nome=if($lote -eq 'a'){'lote-a.log'}else{'lote-b-final.log'}
 $pLog=Join-Path $PSScriptRoot $nome
 $r=Start-Process -FilePath $Godot -ArgumentList @('--headless','--path',('"'+$PSScriptRoot+'"'),'--script',("prova_"+$lote+'.gd'),'--log-file',('"'+$pLog+'"'),'--quit-after','900') -WindowStyle Hidden -Wait -PassThru
 if($r.ExitCode -ne 0){throw "Lote $lote falhou: $($r.ExitCode)"}
 Select-String -LiteralPath $pLog -Pattern 'TOTAL=' | ForEach-Object Line
}
