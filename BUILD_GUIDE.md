# Windows 可执行文件和安装程序构建指南

## 目录
- [概述](#概述)
- [环境准备](#环境准备)
- [构建步骤](#构建步骤)
- [高级配置](#高级配置)
- [故障排除](#故障排除)

---

## 概述

本项目提供完整的 Windows 打包方案：

1. **PyInstaller** - 将 Python 应用打包为 `.exe` 可执行文件
2. **Inno Setup** - 创建专业的安装程序 `.exe`

**构建产物**：
- `dist/YOLOPlatform/` - 可直接运行的程序目录
- `installer_output/YOLOPlatform_Setup_1.0.0.exe` - 安装程序

---

## 环境准备

### 1. Python 环境

**必需版本**: Python 3.8 或更高

```bash
# 验证 Python 版本
python --version
```

### 2. 安装依赖

```bash
# 激活虚拟环境（推荐）
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 安装运行时依赖
pip install -r requirements.txt

# 安装构建工具依赖
pip install -r requirements-build.txt
```

### 3. 安装 Inno Setup（仅 Windows）

**下载地址**: https://jrsoftware.org/isdl.php

1. 下载 Inno Setup 6 或更高版本
2. 安装到默认路径: `C:\Program Files (x86)\Inno Setup 6\`
3. 确认安装成功: 检查 `ISCC.exe` 是否存在

---

## 构建步骤

### 方式 1: 一键构建（推荐）

```bash
# 步骤 1: 构建可执行文件
python build_exe.py

# 步骤 2: 构建安装程序（仅 Windows）
python build_installer.py
```

### 方式 2: 使用 PyInstaller 规格文件

```bash
# 使用预配置的 .spec 文件
pyinstaller YOLOPlatform.spec

# 清理旧构建
pyinstaller --clean YOLOPlatform.spec
```

### 方式 3: 手动构建

#### 3.1 构建可执行文件

```bash
pyinstaller src/main.py \
  --name=YOLOPlatform \
  --windowed \
  --onedir \
  --add-data="config.yaml:." \
  --add-data="resources:resources" \
  --hidden-import=PySide6.QtCore \
  --hidden-import=PySide6.QtGui \
  --hidden-import=PySide6.QtWidgets \
  --noupx
```

#### 3.2 构建安装程序

```bash
# Windows 命令行
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

---

## 构建输出

### PyInstaller 输出

```
dist/
└── YOLOPlatform/                    # 可执行文件目录
    ├── YOLOPlatform.exe             # 主程序（~50-100 MB）
    ├── _internal/                   # 依赖库和资源
    │   ├── PySide6/
    │   ├── cv2/
    │   ├── numpy/
    │   └── ...
    ├── config.yaml                  # 配置文件
    ├── workspace/                   # 工作空间模板
    │   ├── projects/
    │   ├── models/
    │   ├── logs/
    │   └── db/
    ├── README.md                    # 文档
    ├── QUICKSTART.md
    └── YOLOPlatform_Launcher.bat    # 启动脚本
```

### Inno Setup 输出

```
installer_output/
└── YOLOPlatform_Setup_1.0.0.exe    # 安装程序（~80-150 MB）
```

---

## 测试构建

### 测试可执行文件

```bash
# 直接运行
cd dist/YOLOPlatform
YOLOPlatform.exe

# 或使用启动脚本
YOLOPlatform_Launcher.bat
```

### 测试安装程序

1. 双击 `installer_output/YOLOPlatform_Setup_1.0.0.exe`
2. 按照安装向导操作
3. 默认安装路径: `C:\Program Files\YOLO Training Platform\`
4. 从开始菜单运行程序

---

## 高级配置

### 自定义应用图标

1. **准备图标文件**:
   - Windows: `.ico` 格式（256x256 或更高）
   - 推荐工具: [IcoFX](https://icofx.ro/) 或在线转换

2. **添加到项目**:
   ```
   resources/icons/app.ico
   ```

3. **更新配置**:
   
   **YOLOPlatform.spec**:
   ```python
   exe = EXE(
       ...
       icon='resources/icons/app.ico',
       ...
   )
   ```
   
   **installer.iss**:
   ```ini
   [Setup]
   SetupIconFile=resources\icons\app.ico
   ```

### 减小文件大小

#### 1. 排除不需要的模块

**YOLOPlatform.spec**:
```python
a = Analysis(
    ...
    excludes=[
        'matplotlib',  # Phase 1 不需要
        'tkinter',
        'test',
        'unittest',
        'distutils',
        'setuptools',
    ],
    ...
)
```

#### 2. 使用 UPX 压缩（可选）

```bash
# 下载 UPX: https://upx.github.io/
# 将 upx.exe 放到 PATH 中

# 启用 UPX
pyinstaller YOLOPlatform.spec --upx-dir=path/to/upx
```

**注意**: UPX 可能导致杀毒软件误报

#### 3. 使用 --onefile（不推荐）

```bash
# 打包为单个 .exe 文件
pyinstaller src/main.py --onefile --windowed --name=YOLOPlatform

# 缺点:
# - 启动速度慢（需要解压）
# - 文件大小更大
# - 资源文件管理困难
```

### 添加启动画面

**splash_screen.py**:
```python
from PySide6.QtWidgets import QSplashScreen
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

def show_splash():
    splash_pix = QPixmap('resources/splash.png')
    splash = QSplashScreen(splash_pix, Qt.WindowStaysOnTopHint)
    splash.show()
    return splash
```

**main.py**:
```python
splash = show_splash()
# ... 初始化应用 ...
splash.finish(window)
```

### 添加版本信息（Windows）

创建 `version.rc`:
```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    ...
  ),
  kids=[
    StringFileInfo([
      StringTable('040904B0', [
        StringStruct('CompanyName', 'DJI'),
        StringStruct('FileDescription', 'YOLO Training Platform'),
        StringStruct('FileVersion', '1.0.0'),
        StringStruct('ProductName', 'YOLO Training Platform'),
        StringStruct('ProductVersion', '1.0.0'),
      ])
    ])
  ]
)
```

**YOLOPlatform.spec**:
```python
exe = EXE(
    ...
    version='version.rc',
    ...
)
```

---

## 故障排除

### 问题 1: PyInstaller 找不到模块

**症状**: 运行 .exe 时报错 `ModuleNotFoundError`

**解决方案**:
```python
# 在 YOLOPlatform.spec 中添加隐藏导入
hiddenimports=[
    'missing_module_name',
]
```

### 问题 2: 找不到数据文件

**症状**: 运行时找不到 `config.yaml` 或资源文件

**解决方案**:
```python
# 确保添加到 datas
datas=[
    ('config.yaml', '.'),
    ('resources', 'resources'),
]
```

**代码中使用相对路径**:
```python
import sys
from pathlib import Path

def get_resource_path(relative_path):
    """获取资源文件路径（支持 PyInstaller）"""
    if getattr(sys, 'frozen', False):
        # 运行在 PyInstaller 打包后的环境
        base_path = Path(sys._MEIPASS)
    else:
        # 运行在普通 Python 环境
        base_path = Path(__file__).parent
    
    return base_path / relative_path
```

### 问题 3: PySide6 库缺失

**症状**: 缺少 Qt 平台插件

**解决方案**:
```bash
# 确保 PySide6 完整安装
pip uninstall PySide6
pip install PySide6==6.6.1
```

**或在 spec 中添加**:
```python
hiddenimports=[
    'PySide6.QtCore',
    'PySide6.QtGui',
    'PySide6.QtWidgets',
    'PySide6.QtSql',
]
```

### 问题 4: Inno Setup 找不到

**症状**: `build_installer.py` 报错找不到 ISCC.exe

**解决方案**:
1. 确认 Inno Setup 已安装
2. 检查安装路径: `C:\Program Files (x86)\Inno Setup 6\`
3. 或手动指定路径:
   ```python
   iscc_path = r"C:\Your\Custom\Path\ISCC.exe"
   ```

### 问题 5: 杀毒软件误报

**症状**: 360、Windows Defender 报毒

**解决方案**:
1. **不使用 UPX 压缩**（已在配置中禁用）
2. **代码签名**（需要购买证书）:
   ```bash
   signtool sign /f certificate.pfx /p password YOLOPlatform.exe
   ```
3. **向杀毒软件厂商提交白名单申请**

### 问题 6: 文件太大

**症状**: .exe 文件超过 200 MB

**优化方案**:
1. 排除不需要的模块（见高级配置）
2. 使用虚拟环境（避免打包开发依赖）
3. 检查是否误包含了测试文件
4. 考虑使用在线依赖（如 YOLO 模型按需下载）

### 问题 7: 启动速度慢

**症状**: 双击后等待 5-10 秒才启动

**原因**: 
- `--onefile` 模式需要解压
- 大量依赖库加载

**解决方案**:
1. 使用 `--onedir` 模式（已采用）
2. 延迟导入不常用模块
3. 添加启动画面提升用户体验

---

## 分发清单

### 准备分发包

```bash
# 1. 确保所有功能正常
python test_basic.py

# 2. 构建可执行文件
python build_exe.py

# 3. 测试可执行文件
cd dist/YOLOPlatform
YOLOPlatform.exe

# 4. 构建安装程序
python build_installer.py

# 5. 测试安装程序（在干净的 Windows 系统）
installer_output/YOLOPlatform_Setup_1.0.0.exe
```

### 分发文件

**选项 1: 安装程序（推荐）**
```
YOLOPlatform_Setup_1.0.0.exe
```
- ✅ 专业、规范
- ✅ 自动安装到 Program Files
- ✅ 创建开始菜单快捷方式
- ✅ 支持卸载

**选项 2: 绿色版（免安装）**
```
YOLOPlatform_v1.0.0_Portable.zip
  └── YOLOPlatform/
      ├── YOLOPlatform.exe
      ├── _internal/
      ├── workspace/
      └── ...
```
- ✅ 无需安装
- ✅ 可放 U 盘运行
- ❌ 需要手动创建快捷方式

### 用户系统要求

**最低配置**:
- Windows 10 64位（版本 1809 或更高）
- 4 GB 内存
- 2 GB 可用磁盘空间
- 1280x720 分辨率

**推荐配置**:
- Windows 10/11 64位
- 8 GB 内存
- 10 GB 可用磁盘空间（用于存储项目数据）
- 1920x1080 分辨率

---

## 持续集成（CI/CD）

### GitHub Actions 示例

**.github/workflows/build.yml**:
```yaml
name: Build Windows Installer

on:
  push:
    tags:
      - 'v*'

jobs:
  build:
    runs-on: windows-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements-build.txt
    
    - name: Build executable
      run: python build_exe.py
    
    - name: Download Inno Setup
      run: |
        choco install innosetup
    
    - name: Build installer
      run: python build_installer.py
    
    - name: Upload artifact
      uses: actions/upload-artifact@v3
      with:
        name: YOLOPlatform-Installer
        path: installer_output/*.exe
```

---

## 参考资源

### 官方文档
- **PyInstaller**: https://pyinstaller.org/
- **Inno Setup**: https://jrsoftware.org/ishelp/
- **PySide6**: https://doc.qt.io/qtforpython/

### 工具下载
- **Inno Setup**: https://jrsoftware.org/isdl.php
- **UPX**: https://upx.github.io/
- **Resource Hacker**: http://www.angusj.com/resourcehacker/

### 常见问题
- PyInstaller FAQ: https://pyinstaller.org/en/stable/FAQ.html
- Stack Overflow: 搜索 `pyinstaller` + `pyside6`

---

## 更新日志

### v1.0.0 (2026-04-08)
- ✅ 初始构建配置
- ✅ PyInstaller 打包
- ✅ Inno Setup 安装程序
- ✅ 完整文档

---

**维护者**: hanson  
**最后更新**: 2026-04-08
