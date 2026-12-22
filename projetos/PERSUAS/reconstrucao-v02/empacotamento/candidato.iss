#define Produto "PERSUAS V0.2 Candidato"
[Setup]
AppId={{488C1073-7315-4DB3-BAC0-09FEC67217D2}
AppName={#Produto}
AppVersion=0.2.0
DefaultDirName={localappdata}\Programs\PERSUAS-V02-Candidato
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
CreateUninstallRegKey=no
Uninstallable=yes
UsePreviousAppDir=no
UsePreviousGroup=no
WizardStyle=modern
Compression=lzma2
SolidCompression=yes
OutputBaseFilename=PERSUAS-V02-Candidato-Windows-x64
[Files]
Source: "..\work-empacote\dist\PERSUAS-V02\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
