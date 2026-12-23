; Instalador do PONTE Arquivos (receptor Windows). Sem atualizador, serviço, tarefa agendada ou PowerShell.
; Gerado por GERAR_INSTALADOR.bat, que passa Payload e Saida.
#define Versao "0.1.0"
[Setup]
AppId=DouglasCavasso.PonteArquivos
AppName=PONTE Arquivos
AppVersion={#Versao}
VersionInfoVersion={#Versao}
AppPublisher=Douglas Correa Cavasso
DefaultDirName={localappdata}\Programs\PonteArquivos
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=yes
RestartApplications=no
ChangesAssociations=yes
WizardStyle=modern
Compression=lzma2/max
SolidCompression=yes
SetupIconFile=ponte.ico
UninstallDisplayIcon={app}\PONTE-Arquivos.exe
UninstallDisplayName=PONTE Arquivos
OutputDir={#Saida}
OutputBaseFilename=PONTE-Arquivos-Setup-{#Versao}
[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal"
[Files]
Source: "{#Payload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{autoprograms}\PONTE Arquivos"; Filename: "{app}\PONTE-Arquivos.exe"; WorkingDir: "{app}"
Name: "{autodesktop}\PONTE Arquivos"; Filename: "{app}\PONTE-Arquivos.exe"; WorkingDir: "{app}"; Tasks: desktopicon
[Run]
Filename: "{app}\PONTE-Arquivos.exe"; Description: "{cm:LaunchProgram,PONTE Arquivos}"; WorkingDir: "{app}"; Flags: nowait postinstall skipifsilent
