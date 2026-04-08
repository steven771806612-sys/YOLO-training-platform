; Inno Setup 安装脚本
; YOLO Training Platform 安装程序
; 
; 使用方法:
; 1. 安装 Inno Setup: https://jrsoftware.org/isdl.php
; 2. 使用 PyInstaller 构建 exe: python build_exe.py
; 3. 编译此脚本: "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss

#define MyAppName "YOLO Training Platform"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "DJI"
#define MyAppURL "https://www.dji.com"
#define MyAppExeName "YOLOPlatform.exe"
#define MyAppAssocName MyAppName + " Project File"
#define MyAppAssocExt ".yoloproject"
#define MyAppAssocKey StringChange(MyAppAssocName, " ", "") + MyAppAssocExt

[Setup]
; 基本信息
AppId={{3F8E9A2B-1C4D-4E6F-9B7A-2D5C8E1F4A9B}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}

; 默认安装路径
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}

; 输出配置
OutputDir=installer_output
OutputBaseFilename=YOLOPlatform_Setup_{#MyAppVersion}
SetupIconFile=resources\icons\app.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern

; 权限
PrivilegesRequired=admin
PrivilegesRequiredOverridesAllowed=dialog

; 架构
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

; 许可协议（可选）
; LicenseFile=LICENSE.txt

; 安装前检查
MinVersion=10.0.17763

; 卸载
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}

[Languages]
Name: "chinesesimplified"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
; 主程序文件（从 PyInstaller 输出目录）
Source: "dist\YOLOPlatform\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

; 文档文件
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "QUICKSTART.md"; DestDir: "{app}"; Flags: ignoreversion

; 工作空间模板已经在 dist 中创建，不需要额外复制

[Icons]
; 开始菜单图标
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\快速启动指南"; Filename: "{app}\QUICKSTART.md"
Name: "{group}\用户手册"; Filename: "{app}\README.md"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"

; 桌面图标
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

; 快速启动图标
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: quicklaunchicon

[Run]
; 安装完成后运行
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
; 卸载时删除用户数据（可选）
Type: filesandordirs; Name: "{app}\workspace\logs"
Type: filesandordirs; Name: "{app}\workspace\temp"

[Code]
// 安装前检查
function InitializeSetup(): Boolean;
var
  ResultCode: Integer;
begin
  Result := True;
  
  // 检查 Windows 版本
  if not IsWin64 then
  begin
    MsgBox('此程序需要 64 位 Windows 系统。', mbError, MB_OK);
    Result := False;
    Exit;
  end;
  
  // 检查 .NET Framework（如果需要）
  // 这里可以添加其他依赖检查
end;

// 首次运行初始化
procedure CurStepChanged(CurStep: TSetupStep);
var
  WorkspaceDir: String;
  DbDir: String;
begin
  if CurStep = ssPostInstall then
  begin
    // 创建用户数据目录
    WorkspaceDir := ExpandConstant('{app}\workspace');
    DbDir := WorkspaceDir + '\db';
    
    // 确保目录存在
    if not DirExists(DbDir) then
      ForceDirectories(DbDir);
  end;
end;

// 卸载前确认
function UninstallNeedRestart(): Boolean;
begin
  Result := False;
end;

// 自定义卸载消息
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  WorkspaceDir: String;
  ResultCode: Integer;
begin
  if CurUninstallStep = usUninstall then
  begin
    WorkspaceDir := ExpandConstant('{app}\workspace');
    
    // 询问是否保留用户数据
    if DirExists(WorkspaceDir) then
    begin
      if MsgBox('是否保留您的项目数据和配置?' + #13#10 + 
                '数据位置: ' + WorkspaceDir + #13#10 + #13#10 + 
                '选择"是"将保留所有项目、模型和配置。' + #13#10 + 
                '选择"否"将删除所有数据。', 
                mbConfirmation, MB_YESNO) = IDNO then
      begin
        // 用户选择删除数据
        DelTree(WorkspaceDir, True, True, True);
      end;
    end;
  end;
end;

[Messages]
; 自定义中文消息
chinesesimplified.WelcomeLabel1=欢迎安装 [name/ver]
chinesesimplified.WelcomeLabel2=这将在您的计算机上安装 YOLO 训练与验证平台。%n%n建议在继续之前关闭所有其他应用程序。
chinesesimplified.FinishedHeadingLabel=完成 [name] 安装向导
chinesesimplified.FinishedLabelNoIcons=安装程序已在您的计算机上安装了 [name]。
chinesesimplified.FinishedLabel=安装程序已在您的计算机上安装了 [name]。可以通过选择已安装的图标来运行此应用程序。
