; Talos for Windows - per-user installer (no admin rights). build.py compiles it with:
;   iscc /DAppVersion=1.0.0 /DSourceDir=<dist\Talos> /DOutputDir=<dist> /DIconFile=<build\talos.ico> talos.iss
; Installs to %LOCALAPPDATA%\Programs\Talos, adds Talos to the Start menu (and optionally the desktop) and lists it
; in Settings > Apps. Its shortcuts are called "Talos Desktop" where another program already has a Talos shortcut.
; The window keeps its data (what you saved in it) in %LOCALAPPDATA%\Talos, which
; uninstalling leaves in place so a reinstall finds it again.

#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif
#ifndef SourceDir
  #define SourceDir "dist\Talos"
#endif
#ifndef OutputDir
  #define OutputDir "dist"
#endif
#ifndef IconFile
  #define IconFile "build\talos.ico"
#endif

[Setup]
AppId={{8AB554A8-ED93-595C-85CB-4801F31CE6F6}
AppName=Talos
AppVersion={#AppVersion}
AppVerName=Talos {#AppVersion}
AppPublisher=Juwen Lie
AppPublisherURL=https://juw12.github.io/talos/
AppSupportURL=https://github.com/juw12/talos
DefaultDirName={autopf}\Talos
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=Talos-Windows-Setup
SetupIconFile={#IconFile}
UninstallDisplayIcon={app}\Talos.exe
UninstallDisplayName=Talos
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=no
SetupLogging=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\{code:LinkName}"; Filename: "{app}\Talos.exe"; Comment: "Talos is a free, open-source AI agent for your computer"
Name: "{userdesktop}\{code:LinkName}"; Filename: "{app}\Talos.exe"; Comment: "Talos is a free, open-source AI agent for your computer"; Tasks: desktopicon

[Run]
Filename: "{app}\Talos.exe"; Description: "{cm:LaunchProgram,Talos}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{app}\Talos.exe"; Parameters: "--stop"; Flags: runhidden waituntilterminated; RunOnceId: "StopTalos"

[Code]
var
  ChosenLinkName: String;

function LinkTarget(const Path: String): String;
var
  Shell, Link: Variant;
begin
  Result := '';
  try
    Shell := CreateOleObject('WScript.Shell');
    Link := Shell.CreateShortcut(Path);
    Result := Link.TargetPath;
  except
  end;
end;

function TakenByAnotherProgram(const Path: String): Boolean;
begin
  { A Talos shortcut that does not start this app belongs to something else on this PC. }
  Result := FileExists(Path) and (CompareText(LinkTarget(Path), ExpandConstant('{app}\Talos.exe')) <> 0);
end;

function LinkName(Param: String): String;
begin
  { The shortcuts are called Talos. Where another program already has a Talos shortcut in the Start menu or on
    the desktop (juw12/projects#176), this app's shortcuts are called Talos Desktop and that one is left alone. }
  if ChosenLinkName = '' then
  begin
    if TakenByAnotherProgram(ExpandConstant('{userprograms}\Talos.lnk')) or
       TakenByAnotherProgram(ExpandConstant('{userdesktop}\Talos.lnk')) then
      ChosenLinkName := 'Talos Desktop'
    else
      ChosenLinkName := 'Talos';
  end;
  Result := ChosenLinkName;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  ResultCode: Integer;
begin
  Result := '';
  { Updating: close an open Talos window first so its files can be replaced. }
  if FileExists(ExpandConstant('{app}\Talos.exe')) then
    Exec(ExpandConstant('{app}\Talos.exe'), '--stop', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Attempt: Integer;
  Folder: String;
begin
  { Talos.exe ran from this folder a moment ago (--stop above, or a window that was just closed). Windows can
    hold its runtime files for a second or two after it ends, and they would stay behind. Try again for up to
    ten seconds. Only the app's own _internal folder is removed this way, never anything else in the folder;
    what a person saved is kept outside this folder and stays. }
  if CurUninstallStep <> usPostUninstall then
    Exit;
  Folder := ExpandConstant('{app}');
  for Attempt := 1 to 20 do
  begin
    if not DirExists(Folder) then
      Break;
    Sleep(500);
    DelTree(Folder + '\_internal', True, True, True);
    RemoveDir(Folder);
  end;
end;
