#ifndef AppVersion
  #define AppVersion "2.2.0"
#endif
#define AppRoot ".."
[Setup]
AppId={{993E4741-9230-4BFE-AB3B-4A559A5BC8BA}
AppName=Convertitore Universale
AppVersion={#AppVersion}
AppPublisher=Giordano Maffione
DefaultDirName={localappdata}\Programs\ConvertitoreUniversale
DefaultGroupName=Convertitore Universale
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0.17763
UsePreviousAppDir=yes
UsePreviousTasks=yes
UsePreviousSetupType=yes
CloseApplications=yes
RestartApplications=no
AppMutex=ConvertitoreUniversaleDesktop
OutputDir=..\output
OutputBaseFilename=ConvertitoreUniversale-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\Convertitore.exe
SetupLogging=yes
ShowLanguageDialog=auto
[Languages]
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"
[CustomMessages]
italian.TypeFull=Completa: tutte le conversioni
english.TypeFull=Full: all conversions
italian.TypeBasic=Base: immagini, PDF, testo e archivi
english.TypeBasic=Basic: images, PDF, text and archives
italian.TypeCustom=Personalizzata
english.TypeCustom=Custom
italian.CompCore=Convertitore Universale (obbligatorio)
english.CompCore=Universal Converter (required)
italian.CompFfmpeg=Audio e video - installa FFmpeg con WinGet (Internet)
english.CompFfmpeg=Audio and video - installs FFmpeg with WinGet (Internet)
italian.CompOffice=Word, Excel e presentazioni - installa LibreOffice (Internet)
english.CompOffice=Word, Excel and presentations - installs LibreOffice (Internet)
italian.CompOcr=OCR da immagini/scansioni - installa Tesseract (Internet)
english.CompOcr=OCR from images/scans - installs Tesseract (Internet)
italian.CompOcrItalian=Lingua OCR italiana (modello incluso)
english.CompOcrItalian=Italian OCR language (model included)
italian.TaskDesktop=Crea un collegamento sul desktop
english.TaskDesktop=Create a desktop shortcut
italian.TaskContext=Aggiungi "Converti con Convertitore Universale" al tasto destro e a "Invia a"
english.TaskContext=Add "Convert with Universal Converter" to the right-click menu and "Send to"
italian.TaskAgreements=Accetto i termini dei componenti selezionati e della sorgente WinGet
english.TaskAgreements=I accept the terms of the selected components and of the WinGet source
italian.ContextVerb=Converti con Convertitore Universale
english.ContextVerb=Convert with Universal Converter
italian.AppTitle=Convertitore Universale
english.AppTitle=Universal Converter
italian.UninstallTitle=Disinstalla Convertitore
english.UninstallTitle=Uninstall Universal Converter
italian.RunApp=Avvia Convertitore Universale
english.RunApp=Start Universal Converter
italian.NeedAgreements=Per installare i componenti esterni selezionati, accetta i relativi termini. In alternativa torna indietro e scegli la versione Base.
english.NeedAgreements=To install the selected external components, accept their terms. Otherwise go back and choose the Basic version.
italian.SkippedComponents=Componenti esterni saltati: termini non accettati. Puoi aggiungerli da Gestisci componenti.
english.SkippedComponents=External components skipped: terms not accepted. You can add them from Manage components.
italian.InstallingComponents=Installazione componenti selezionati...
english.InstallingComponents=Installing the selected components...
italian.CannotStartComponents=Impossibile avviare i componenti. Puoi riprovare dal pulsante Componenti dell'app.
english.CannotStartComponents=Could not start the components. You can retry from the app's Components button.
italian.ComponentsFailed=App installata, ma alcuni componenti non sono disponibili. Apri Componenti per verificare o riprovare. Il log si trova nei dati locali dell'app.
english.ComponentsFailed=App installed, but some components are not available. Open Components to check or retry. The log is in the app's local data.
[Types]
Name: "full"; Description: "{cm:TypeFull}"
Name: "basic"; Description: "{cm:TypeBasic}"
Name: "custom"; Description: "{cm:TypeCustom}"; Flags: iscustom
[Components]
Name: "core"; Description: "{cm:CompCore}"; Types: full basic custom; Flags: fixed
Name: "ffmpeg"; Description: "{cm:CompFfmpeg}"; Types: full
Name: "office"; Description: "{cm:CompOffice}"; Types: full
Name: "ocr"; Description: "{cm:CompOcr}"; Types: full
Name: "ocr\italian"; Description: "{cm:CompOcrItalian}"; Types: full
[Tasks]
Name: "desktopicon"; Description: "{cm:TaskDesktop}"; Flags: unchecked
Name: "contextmenu"; Description: "{cm:TaskContext}"
Name: "componentagreements"; Description: "{cm:TaskAgreements}"; Components: ffmpeg or office or ocr; Flags: unchecked
[Files]
Source: "..\LICENSE"; DestDir: "{app}\licenses"; Flags: ignoreversion; Components: core
Source: "..\dist\Convertitore\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs; Components: core
Source: "install_components.ps1"; DestDir: "{app}\maintenance"; Flags: ignoreversion; Components: core
Source: "payload\tessdata\*"; DestDir: "{app}\maintenance\models"; Flags: ignoreversion; Components: core
Source: "..\release\config.json"; DestDir: "{app}\release"; Flags: ignoreversion; Components: core
Source: "..\release\support.json"; DestDir: "{app}\release"; Flags: ignoreversion; Components: core
Source: "..\docs\*"; DestDir: "{app}\docs"; Flags: ignoreversion recursesubdirs createallsubdirs; Components: core
Source: "..\build\third-party\*"; DestDir: "{app}\licenses"; Flags: ignoreversion recursesubdirs createallsubdirs; Components: core
[Icons]
Name: "{group}\{cm:AppTitle}"; Filename: "{app}\Convertitore.exe"
Name: "{group}\{cm:UninstallTitle}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{cm:AppTitle}"; Filename: "{app}\Convertitore.exe"; Tasks: desktopicon
Name: "{usersendto}\{cm:AppTitle}"; Filename: "{app}\Convertitore.exe"; Tasks: contextmenu
[Registry]
; Tasto destro su file e cartelle (Windows 11: in "Mostra altre opzioni"). Piu file aprono una sola finestra.
Root: HKA; Subkey: "Software\Classes\*\shell\ConvertitoreUniversale"; ValueType: string; ValueName: ""; ValueData: "{cm:ContextVerb}"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\*\shell\ConvertitoreUniversale"; ValueType: string; ValueName: "Icon"; ValueData: """{app}\Convertitore.exe"",0"; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\*\shell\ConvertitoreUniversale"; ValueType: string; ValueName: "MultiSelectModel"; ValueData: "Player"; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\*\shell\ConvertitoreUniversale\command"; ValueType: string; ValueName: ""; ValueData: """{app}\Convertitore.exe"" ""%1"""; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\Directory\shell\ConvertitoreUniversale"; ValueType: string; ValueName: ""; ValueData: "{cm:ContextVerb}"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\Directory\shell\ConvertitoreUniversale"; ValueType: string; ValueName: "Icon"; ValueData: """{app}\Convertitore.exe"",0"; Tasks: contextmenu
Root: HKA; Subkey: "Software\Classes\Directory\shell\ConvertitoreUniversale\command"; ValueType: string; ValueName: ""; ValueData: """{app}\Convertitore.exe"" ""%1"""; Tasks: contextmenu
[UninstallDelete]
Type: files; Name: "{app}\tessdata\eng.traineddata"
Type: files; Name: "{app}\tessdata\ita.traineddata"
Type: files; Name: "{app}\tessdata\LICENSE"
Type: files; Name: "{app}\tessdata\provenance.json"
[Run]
Filename: "{app}\Convertitore.exe"; Description: "{cm:RunApp}"; Flags: nowait postinstall skipifsilent
[Code]
function HasOptionalComponents: Boolean;
begin
  Result := WizardIsComponentSelected('ffmpeg') or WizardIsComponentSelected('office') or WizardIsComponentSelected('ocr');
end;
function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (CurPageID = wpSelectTasks) and HasOptionalComponents and not WizardIsTaskSelected('componentagreements') then begin
    MsgBox(CustomMessage('NeedAgreements'), mbInformation, MB_OK);
    Result := False;
  end;
end;
procedure CurStepChanged(CurStep: TSetupStep);
var
  Components, Params: String;
  ResultCode: Integer;
begin
  if (CurStep = ssPostInstall) and HasOptionalComponents then begin
    if not WizardIsTaskSelected('componentagreements') then begin
      MsgBox(CustomMessage('SkippedComponents'), mbInformation, MB_OK);
      Exit;
    end;
    Components := '';
    if WizardIsComponentSelected('ffmpeg') then Components := Components + 'ffmpeg,';
    if WizardIsComponentSelected('office') then Components := Components + 'office,';
    if WizardIsComponentSelected('ocr') then Components := Components + 'ocr,';
    if WizardIsComponentSelected('ocr\italian') then Components := Components + 'italian,';
    Params := '-NoProfile -ExecutionPolicy Bypass -File "' + ExpandConstant('{app}\maintenance\install_components.ps1') + '" -Components "' + Components + '" -ModelsRoot "' + ExpandConstant('{app}\maintenance\models') + '" -DataRoot "' + ExpandConstant('{app}\tessdata') + '"';
    WizardForm.StatusLabel.Caption := CustomMessage('InstallingComponents');
    if not Exec(ExpandConstant('{sys}\WindowsPowerShell\v1.0\powershell.exe'), Params, ExpandConstant('{app}'), SW_HIDE, ewWaitUntilTerminated, ResultCode) then
      MsgBox(CustomMessage('CannotStartComponents'), mbInformation, MB_OK)
    else if ResultCode <> 0 then
      MsgBox(CustomMessage('ComponentsFailed'), mbInformation, MB_OK);
  end;
end;
