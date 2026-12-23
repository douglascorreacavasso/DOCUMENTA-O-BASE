; Instalador do PONTE Arquivos Publico (receptor Windows). Sem atualizador, serviço, tarefa agendada ou PowerShell.
; Gerado por GERAR_INSTALADOR.bat, que passa Payload e Saida.
#define Versao "0.2.2"
[Setup]
AppId=DouglasCavasso.PonteArquivosPublico
AppName=PONTE Arquivos Publico
AppVersion={#Versao}
VersionInfoVersion={#Versao}
AppPublisher=Douglas Correa Cavasso
DefaultDirName={localappdata}\Programs\PonteArquivosPublico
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
UninstallDisplayIcon={app}\PONTE-Arquivos-Publico.exe
UninstallDisplayName=PONTE Arquivos Publico
OutputDir={#Saida}
OutputBaseFilename=PONTE-Arquivos-Publico-Setup
[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal"
[Files]
Source: "{#Payload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{autoprograms}\PONTE Arquivos Publico"; Filename: "{app}\PONTE-Arquivos-Publico.exe"; WorkingDir: "{app}"
Name: "{autodesktop}\PONTE Arquivos Publico"; Filename: "{app}\PONTE-Arquivos-Publico.exe"; WorkingDir: "{app}"; Tasks: desktopicon
[Run]
Filename: "{app}\PONTE-Arquivos-Publico.exe"; Description: "{cm:LaunchProgram,PONTE Arquivos Publico}"; WorkingDir: "{app}"; Flags: nowait postinstall skipifsilent
