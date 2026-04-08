# Windows 构建快速指南

## 🎯 目标
将 Python 应用打包为 Windows 可执行文件和安装程序，便于分发给最终用户。

---

## 📦 构建产物

### 1. 可执行文件目录（免安装）
```
dist/YOLOPlatform/
├── YOLOPlatform.exe          # 主程序（约 50-100 MB）
├── _internal/                # 依赖库
├── workspace/                # 工作空间模板
├── config.yaml               # 配置文件
└── *.md                      # 文档
```
**用途**: 绿色版，解压即用

### 2. 安装程序（推荐分发）
```
installer_output/YOLOPlatform_Setup_1.0.0.exe    # 安装程序（约 80-150 MB）
```
**用途**: 专业安装，开始菜单快捷方式，卸载支持

---

## 🚀 构建步骤（Windows 系统）

### 前置要求
- ✅ Windows 10/11 64位
- ✅ Python 3.8+ 已安装
- ✅ Git（可选，用于克隆项目）

### 步骤 1: 准备环境

```powershell
# 1. 打开 PowerShell 或 CMD
# 2. 进入项目目录
cd C:\path\to\YOLOTrainingPlatform

# 3. 创建虚拟环境（推荐）
python -m venv venv
venv\Scripts\activate

# 4. 安装运行时依赖
pip install -r requirements.txt

# 5. 安装构建工具
pip install -r requirements-build.txt
```

### 步骤 2: 构建可执行文件

```powershell
# 方式 1: 使用构建脚本（推荐）
python build_exe.py

# 方式 2: 使用 spec 文件
pyinstaller YOLOPlatform.spec

# 方式 3: 一键构建（包含安装程序）
python build_all.py
```

**等待时间**: 3-5 分钟

**输出位置**: `dist/YOLOPlatform/YOLOPlatform.exe`

### 步骤 3: 测试可执行文件

```powershell
# 进入 dist 目录
cd dist\YOLOPlatform

# 运行程序
YOLOPlatform.exe

# 或双击 YOLOPlatform.exe
```

### 步骤 4: 构建安装程序（可选）

#### 4.1 安装 Inno Setup

1. 访问 https://jrsoftware.org/isdl.php
2. 下载 Inno Setup 6 或更高版本
3. 安装到默认路径: `C:\Program Files (x86)\Inno Setup 6\`

#### 4.2 构建安装程序

```powershell
# 确保已完成步骤 2
python build_installer.py
```

**等待时间**: 1-2 分钟

**输出位置**: `installer_output/YOLOPlatform_Setup_1.0.0.exe`

### 步骤 5: 测试安装程序

1. 双击 `installer_output/YOLOPlatform_Setup_1.0.0.exe`
2. 按照向导完成安装
3. 从开始菜单启动 "YOLO Training Platform"

---

## 🔧 构建选项

### 减小文件大小

**编辑 `YOLOPlatform.spec`**:
```python
excludes=[
    'matplotlib',     # 如果不需要可视化
    'tkinter',
    'test',
    'unittest',
]
```

### 添加应用图标

1. 准备 `.ico` 文件（256x256 或更高）
2. 放置到 `resources/icons/app.ico`
3. 更新 `YOLOPlatform.spec`:
   ```python
   icon='resources/icons/app.ico'
   ```

### 修改安装路径

**编辑 `installer.iss`**:
```ini
[Setup]
DefaultDirName={autopf}\YourCustomPath
```

---

## 📋 常见问题

### Q1: PyInstaller 提示找不到模块

**解决**: 在 `YOLOPlatform.spec` 中添加隐藏导入
```python
hiddenimports=[
    'missing_module_name',
]
```

### Q2: 构建的 exe 无法运行

**排查步骤**:
1. 检查是否在虚拟环境中构建
2. 运行 `python test_basic.py` 确认代码正常
3. 查看 `build/` 目录下的日志文件

### Q3: 安装程序构建失败

**原因**: 未安装 Inno Setup 或路径不对

**解决**:
```powershell
# 检查 Inno Setup 是否存在
dir "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"

# 如果不存在，重新安装 Inno Setup
```

### Q4: 文件太大（>200 MB）

**优化方案**:
1. 排除不需要的模块（见上文）
2. 确保在虚拟环境中构建（避免打包开发依赖）
3. 检查 `dist/` 目录是否包含多余文件

---

## 📤 分发建议

### 分发文件

**选项 1: 安装程序（推荐）**
```
YOLOPlatform_Setup_1.0.0.exe
```
- ✅ 用户体验最佳
- ✅ 自动创建开始菜单和桌面快捷方式
- ✅ 支持卸载

**选项 2: 绿色版（免安装）**
```
YOLOPlatform_v1.0.0_Portable.zip
  └── YOLOPlatform/ (来自 dist/)
```
- ✅ 无需安装
- ✅ 可放 U 盘运行
- ❌ 需要手动创建快捷方式

### 系统要求说明

**最低配置**:
- Windows 10 64位（版本 1809+）
- 4 GB 内存
- 2 GB 可用磁盘空间

**推荐配置**:
- Windows 10/11 64位
- 8 GB 内存
- 10 GB 可用磁盘空间

---

## 🎓 学习资源

### 官方文档
- PyInstaller: https://pyinstaller.org/en/stable/
- Inno Setup: https://jrsoftware.org/ishelp/

### 进阶主题
- 代码签名（避免安全警告）
- 自动更新机制
- 崩溃报告收集
- 多语言支持

---

## 💡 提示

### 构建前检查
```powershell
# 1. 确认代码可以正常运行
python src\main.py

# 2. 运行测试
python test_basic.py

# 3. 确认所有文件都已提交到 Git
git status
```

### 构建后验证
```powershell
# 1. 测试可执行文件
cd dist\YOLOPlatform
YOLOPlatform.exe

# 2. 检查文件大小
dir YOLOPlatform.exe

# 3. 在干净的 Windows 系统上测试安装程序
```

---

## 🔄 持续集成（可选）

对于团队协作，可以使用 GitHub Actions 自动构建：

1. 每次推送代码自动构建
2. 生成可下载的安装程序
3. 自动发布到 GitHub Releases

详见 `BUILD_GUIDE.md` 的 CI/CD 章节。

---

## 📞 获取帮助

遇到问题？

1. 查看详细文档: `BUILD_GUIDE.md`
2. 查看 PyInstaller 日志: `build/YOLOPlatform/warn-YOLOPlatform.txt`
3. 搜索报错信息: https://stackoverflow.com

---

**祝构建顺利！** 🎉

如有问题，请联系: hanson@dji.com
