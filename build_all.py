"""
一键构建脚本
自动执行完整的构建流程
"""
import os
import sys
import subprocess
from pathlib import Path


def print_header(text):
    """打印标题"""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60 + "\n")


def print_step(step, text):
    """打印步骤"""
    print(f"\n[步骤 {step}] {text}")
    print("-" * 60)


def run_command(cmd, description=""):
    """运行命令并检查结果"""
    if description:
        print(f"\n执行: {description}")
    
    print(f"命令: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    
    result = subprocess.run(cmd, shell=True if isinstance(cmd, str) else False)
    
    if result.returncode == 0:
        print("✓ 成功")
        return True
    else:
        print("✗ 失败")
        return False


def main():
    """主函数"""
    print_header("YOLO Training Platform - 一键构建工具")
    
    # 检查操作系统
    is_windows = sys.platform == 'win32'
    if not is_windows:
        print("警告: 检测到非 Windows 系统")
        print("某些步骤（如 Inno Setup）仅在 Windows 上可用\n")
    
    # 步骤 1: 检查环境
    print_step(1, "检查构建环境")
    
    print("Python 版本:")
    run_command([sys.executable, "--version"], "检查 Python")
    
    print("\n检查必要的包:")
    packages_to_check = ['PySide6', 'paramiko', 'cv2', 'yaml']
    for package in packages_to_check:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} 未安装")
    
    # 步骤 2: 安装构建依赖
    print_step(2, "安装构建工具")
    
    if not run_command(
        [sys.executable, "-m", "pip", "install", "-r", "requirements-build.txt"],
        "安装 PyInstaller"
    ):
        print("\n错误: 无法安装构建工具")
        return False
    
    # 步骤 3: 构建可执行文件
    print_step(3, "构建可执行文件")
    
    if not run_command([sys.executable, "build_exe.py"], "运行 PyInstaller"):
        print("\n错误: 构建可执行文件失败")
        return False
    
    # 检查输出
    exe_path = Path('dist/YOLOPlatform/YOLOPlatform.exe')
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / 1024 / 1024
        print(f"\n✓ 可执行文件已生成: {exe_path}")
        print(f"  文件大小: {size_mb:.2f} MB")
    else:
        print(f"\n✗ 未找到可执行文件: {exe_path}")
        return False
    
    # 步骤 4: 构建安装程序（仅 Windows）
    if is_windows:
        print_step(4, "构建安装程序")
        
        response = input("\n是否构建安装程序? (需要 Inno Setup) [y/N]: ")
        if response.lower() == 'y':
            if not run_command([sys.executable, "build_installer.py"], "运行 Inno Setup"):
                print("\n警告: 构建安装程序失败（可能未安装 Inno Setup）")
                print("可以跳过此步骤，直接使用 dist/YOLOPlatform/ 目录")
            else:
                # 检查输出
                setup_files = list(Path('installer_output').glob('*.exe'))
                if setup_files:
                    setup_file = setup_files[0]
                    size_mb = setup_file.stat().st_size / 1024 / 1024
                    print(f"\n✓ 安装程序已生成: {setup_file}")
                    print(f"  文件大小: {size_mb:.2f} MB")
    else:
        print_step(4, "跳过安装程序构建（仅 Windows 支持）")
    
    # 完成
    print_header("构建完成!")
    
    print("构建产物:")
    print(f"  1. 可执行文件目录: dist/YOLOPlatform/")
    print(f"  2. 主程序: dist/YOLOPlatform/YOLOPlatform.exe")
    
    if is_windows:
        setup_files = list(Path('installer_output').glob('*.exe'))
        if setup_files:
            print(f"  3. 安装程序: {setup_files[0]}")
    
    print("\n下一步:")
    print("  1. 测试可执行文件: cd dist/YOLOPlatform && YOLOPlatform.exe")
    if is_windows:
        print("  2. 测试安装程序: installer_output/YOLOPlatform_Setup_*.exe")
    print("  3. 分发给用户")
    
    print("\n详细文档: BUILD_GUIDE.md\n")
    
    return True


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n用户中断构建")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n构建过程出错: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
