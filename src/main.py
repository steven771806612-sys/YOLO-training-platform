"""YOLO 训练平台主程序"""
import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

# 添加项目根目录到 Python 路径
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from src.config import Settings, init_database
from src.app import MainWindow
from src.utils.logger import get_logger


def main():
    """主函数"""
    # 初始化配置
    settings = Settings()
    
    # 初始化日志
    log_file = settings.get_path('logs') / 'app.log'
    logger = get_logger('YOLOPlatform', log_file)
    logger.info("=" * 60)
    logger.info("YOLO 训练平台启动")
    logger.info(f"版本: {settings.get('app.version')}")
    logger.info(f"工作空间: {settings.get_path('workspace')}")
    logger.info("=" * 60)
    
    # 初始化数据库
    try:
        init_database(settings.db_path)
        logger.info(f"数据库初始化成功: {settings.db_path}")
    except Exception as e:
        logger.error(f"数据库初始化失败: {e}")
        sys.exit(1)
    
    # 创建应用
    app = QApplication(sys.argv)
    app.setApplicationName(settings.get('app.name'))
    app.setApplicationVersion(settings.get('app.version'))
    app.setOrganizationName(settings.get('app.organization'))
    
    # 设置高 DPI 支持
    app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    logger.info("主窗口已显示")
    
    # 运行应用
    exit_code = app.exec()
    
    logger.info("应用程序退出")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
