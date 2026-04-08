; Script Inno Setup per Calcolatrice Scientifica
; Compile con: ISCC.exe CalcolatriceScientifica.iss

#define AppName      "Calcolatrice Scientifica"
#define AppVersion   "1.0"
#define AppPublisher "Alessandro"
#define AppExeName   "CalcolatriceScientifica.exe"
#define SourceExe    "..\dist\CalcolatriceScientifica.exe"
#define SourceIco    "..\calcolatrice.ico"

[Setup]
AppId={{A3F2E1D0-9B4C-4A7F-8E2D-1C6B5F3A9E0D}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
OutputDir=..\release
OutputBaseFilename=CalcolatriceScientifica_Setup
SetupIconFile={#SourceIco}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequiredOverridesAllowed=dialog
UninstallDisplayIcon={app}\{#AppExeName}
UninstallDisplayName={#AppName}

[Languages]
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"

[Tasks]
Name: "desktopicon"; Description: "Crea icona sul {cm:DesktopName}"; GroupDescription: "Icone aggiuntive:"
Name: "startmenuicon"; Description: "Crea collegamento nel menu Start"; GroupDescription: "Icone aggiuntive:"; Checked: yes

[Files]
Source: "{#SourceExe}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#AppName}";     Filename: "{app}\{#AppExeName}"
Name: "{group}\Disinstalla";    Filename: "{uninstallexe}"
Name: "{commondesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon
Name: "{userstartmenu}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: startmenuicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Avvia {#AppName}"; \
  Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}"
