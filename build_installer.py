"""
构建 Windows 安装程序脚本
使用 Inno Setup 创建安装包
"""
import os
import sys
import subprocess
from pathlib import Path


def check_inno_setup():
    """检查 Inno Setup 是否安装"""
    print("检查 Inno Setup...")
    
    # 常见的 Inno Setup 安装路径
    possible_paths = [
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
        r"C:\Program Files\Inno Setup 6\ISCC.exe",
        r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        r"C:\Program Files\Inno Setup 5\ISCC.exe",
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"  ✓ 找到 Inno Setup: {path}\n")
            return path
    
    print("  ✗ 未找到 Inno Setup")
    print("\n请安装 Inno Setup:")
    print("  1. 下载: https://jrsoftware.org/isdl.php")
    print("  2. 安装到默认路径")
    print("  3. 重新运行此脚本\n")
    return None


def check_dist_exists():
    """检查 dist 目录是否存在"""
    print("检查 PyInstaller 输出...")
    
    dist_dir = Path('dist/YOLOPlatform')
    exe_file = dist_dir / 'YOLOPlatform.exe'
    
    if not dist_dir.exists():
        print("  ✗ dist/YOLOPlatform/ 目录不存在")
        print("\n请先运行 PyInstaller 构建:")
        print("  python build_exe.py\n")
        return False
    
    if not exe_file.exists():
        print("  ✗ YOLOPlatform.exe 不存在")
        print("\n请先运行 PyInstaller 构建:")
        print("  python build_exe.py\n")
        return False
    
    print(f"  ✓ 找到可执行文件: {exe_file}")
    print(f"  ✓ 文件大小: {exe_file.stat().st_size / 1024 / 1024:.2f} MB\n")
    return True


def build_installer(iscc_path):
    """构建安装程序"""
    print("开始构建安装程序...\n")
    
    script_file = 'installer.iss'
    
    if not os.path.exists(script_file):
        print(f"  ✗ 安装脚本不存在: {script_file}")
        return False
    
    # 创建输出目录
    output_dir = Path('installer_output')
    output_dir.mkdir(exist_ok=True)
    
    # 执行 Inno Setup 编译
    print(f"执行 Inno Setup 编译:")
    print(f"  {iscc_path} {script_file}\n")
    
    try:
        result = subprocess.run(
            [iscc_path, script_file],
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        
        # 输出编译日志
        if result.stdout:
            print("编译输出:")
            print(result.stdout)
        
        if result.returncode == 0:
            print("\n✓ 安装程序构建成功!")
            
            # 查找生成的安装程序
            setup_files = list(output_dir.glob('YOLOPlatform_Setup_*.exe'))
            if setup_files:
                setup_file = setup_files[0]
                print(f"\n安装程序位置: {setup_file.absolute()}")
                print(f"文件大小: {setup_file.stat().st_size / 1024 / 1024:.2f} MB")
            
            return True
        else:
            print("\n✗ 构建失败!")
            if result.stderr:
                print("错误信息:")
                print(result.stderr)
            return False
    
    except FileNotFoundError:
        print(f"  ✗ 无法执行 ISCC: {iscc_path}")
        return False
    except Exception as e:
        print(f"  ✗ 构建过程出错: {e}")
        return False


def main():
    """主函数"""
    print("=" * 60)
    print("YOLO Training Platform - Windows 安装程序构建工具")
    print("=" * 60)
    print()
    
    # 检查操作系统
    if sys.platform != 'win32':
        print("警告: 此脚本设计用于 Windows 系统")
        print("在其他系统上运行可能无法找到 Inno Setup\n")
        print("替代方案:")
        print("  1. 在 Windows 系统上运行此脚本")
        print("  2. 手动使用 Inno Setup 编译 installer.iss\n")
        return
    
    # 检查 Inno Setup
    iscc_path = check_inno_setup()
    if not iscc_path:
        return
    
    # 检查 dist 目录
    if not check_dist_exists():
        return
    
    # 构建安装程序
    if not build_installer(iscc_path):
        return
    
    print("\n" + "=" * 60)
    print("构建完成!")
    print("=" * 60)
    print()
    print("安装程序位置: installer_output/")
    print()
    print("下一步:")
    print("  1. 测试安装程序")
    print("  2. 分发给用户")
    print()


if __name__ == "__main__":
    main()
