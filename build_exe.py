"""
构建 Windows 可执行文件脚本
使用 PyInstaller 将 Python 应用打包为 .exe
"""
import os
import sys
import shutil
import subprocess
from pathlib import Path


def clean_build_dirs():
    """清理旧的构建目录"""
    print("清理旧的构建文件...")
    
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  ✓ 删除 {dir_name}/")
    
    # 删除 .spec 文件
    spec_files = list(Path('.').glob('*.spec'))
    for spec_file in spec_files:
        spec_file.unlink()
        print(f"  ✓ 删除 {spec_file}")
    
    print("清理完成!\n")


def check_pyinstaller():
    """检查 PyInstaller 是否安装"""
    try:
        import PyInstaller
        print(f"✓ PyInstaller 已安装: {PyInstaller.__version__}\n")
        return True
    except ImportError:
        print("✗ PyInstaller 未安装")
        print("正在安装 PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
        print("✓ PyInstaller 安装完成\n")
        return True


def build_exe():
    """构建可执行文件"""
    print("开始构建可执行文件...\n")
    
    # PyInstaller 命令参数
    pyinstaller_args = [
        'src/main.py',                          # 入口文件
        '--name=YOLOPlatform',                  # 程序名称
        '--windowed',                           # 不显示控制台窗口
        '--onedir',                             # 打包为目录（推荐，启动快）
        '--noconfirm',                          # 覆盖输出目录
        '--clean',                              # 清理临时文件
        
        # 添加数据文件
        '--add-data=config.yaml:.',             # 配置文件
        '--add-data=resources:resources',       # 资源目录
        
        # 隐藏导入（确保所有依赖都被打包）
        '--hidden-import=PySide6.QtCore',
        '--hidden-import=PySide6.QtGui',
        '--hidden-import=PySide6.QtWidgets',
        '--hidden-import=paramiko',
        '--hidden-import=cv2',
        '--hidden-import=PIL',
        '--hidden-import=numpy',
        '--hidden-import=yaml',
        '--hidden-import=sqlite3',
        
        # 排除不需要的模块（减小文件大小）
        '--exclude-module=matplotlib',          # 暂时排除（Phase 2 需要时再加入）
        '--exclude-module=tkinter',
        '--exclude-module=test',
        '--exclude-module=unittest',
        
        # 图标（如果有的话）
        # '--icon=resources/icons/app.ico',
        
        # 其他选项
        '--noupx',                              # 不使用 UPX 压缩（避免杀毒软件误报）
    ]
    
    # 执行 PyInstaller
    print("执行 PyInstaller 命令:")
    print(f"  pyinstaller {' '.join(pyinstaller_args)}\n")
    
    result = subprocess.run(['pyinstaller'] + pyinstaller_args)
    
    if result.returncode == 0:
        print("\n✓ 可执行文件构建成功!")
        print(f"  输出目录: dist/YOLOPlatform/")
        print(f"  主程序: dist/YOLOPlatform/YOLOPlatform.exe")
        return True
    else:
        print("\n✗ 构建失败!")
        return False


def copy_additional_files():
    """复制额外的文件到 dist 目录"""
    print("\n复制额外文件...")
    
    dist_dir = Path('dist/YOLOPlatform')
    if not dist_dir.exists():
        print("✗ dist 目录不存在，跳过复制")
        return
    
    # 要复制的文件和目录
    items_to_copy = [
        ('README.md', 'README.md'),
        ('QUICKSTART.md', 'QUICKSTART.md'),
        ('requirements.txt', 'requirements.txt'),
    ]
    
    for src, dst in items_to_copy:
        src_path = Path(src)
        if src_path.exists():
            dst_path = dist_dir / dst
            if src_path.is_file():
                shutil.copy2(src_path, dst_path)
                print(f"  ✓ 复制 {src} → {dst}")
            elif src_path.is_dir():
                if dst_path.exists():
                    shutil.rmtree(dst_path)
                shutil.copytree(src_path, dst_path)
                print(f"  ✓ 复制目录 {src}/ → {dst}/")
    
    print("文件复制完成!\n")


def create_workspace_template():
    """在 dist 目录创建 workspace 模板"""
    print("创建 workspace 模板...")
    
    dist_dir = Path('dist/YOLOPlatform')
    workspace_dir = dist_dir / 'workspace'
    
    # 创建 workspace 目录结构
    subdirs = [
        'projects',
        'models/pretrained',
        'models/trained',
        'logs/training',
        'temp/uploads',
        'temp/downloads',
        'temp/frames',
        'db',
    ]
    
    for subdir in subdirs:
        (workspace_dir / subdir).mkdir(parents=True, exist_ok=True)
    
    # 创建 .gitkeep 文件
    for subdir in subdirs:
        gitkeep = workspace_dir / subdir / '.gitkeep'
        gitkeep.touch()
    
    print(f"  ✓ 创建 workspace 模板: {workspace_dir}")
    print("workspace 模板创建完成!\n")


def create_launcher_script():
    """创建启动脚本（处理工作目录）"""
    print("创建启动脚本...")
    
    dist_dir = Path('dist/YOLOPlatform')
    
    # Windows 批处理脚本
    launcher_bat = dist_dir / 'YOLOPlatform_Launcher.bat'
    launcher_bat.write_text('''@echo off
REM YOLO Training Platform Launcher
REM 设置工作目录为脚本所在目录

cd /d "%~dp0"
start "" "YOLOPlatform.exe"
''', encoding='utf-8')
    
    print(f"  ✓ 创建启动脚本: {launcher_bat}")
    print("启动脚本创建完成!\n")


def test_exe():
    """测试可执行文件"""
    print("测试可执行文件...")
    
    exe_path = Path('dist/YOLOPlatform/YOLOPlatform.exe')
    if not exe_path.exists():
        print(f"✗ 可执行文件不存在: {exe_path}")
        return False
    
    print(f"  可执行文件位置: {exe_path}")
    print(f"  文件大小: {exe_path.stat().st_size / 1024 / 1024:.2f} MB")
    
    print("\n提示: 请手动运行以下文件进行测试:")
    print(f"  {exe_path.absolute()}")
    print("\n或双击: dist/YOLOPlatform/YOLOPlatform.exe\n")
    
    return True


def main():
    """主函数"""
    print("=" * 60)
    print("YOLO Training Platform - Windows 可执行文件构建工具")
    print("=" * 60)
    print()
    
    # 检查 PyInstaller
    if not check_pyinstaller():
        return
    
    # 清理旧文件
    clean_build_dirs()
    
    # 构建可执行文件
    if not build_exe():
        return
    
    # 复制额外文件
    copy_additional_files()
    
    # 创建 workspace 模板
    create_workspace_template()
    
    # 创建启动脚本
    create_launcher_script()
    
    # 测试
    test_exe()
    
    print("=" * 60)
    print("构建完成!")
    print("=" * 60)
    print()
    print("输出目录: dist/YOLOPlatform/")
    print()
    print("下一步:")
    print("  1. 测试可执行文件: dist/YOLOPlatform/YOLOPlatform.exe")
    print("  2. 创建安装程序: python build_installer.py")
    print()


if __name__ == "__main__":
    main()
