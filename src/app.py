"""主窗口"""
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QStatusBar, QMenuBar, QMenu, QMessageBox
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QAction

from src.config import Settings
from src.ui.pages.project_list_page import ProjectListPage
from src.utils.logger import get_logger


class MainWindow(QMainWindow):
    """主窗口"""
    
    def __init__(self):
        super().__init__()
        
        self.settings = Settings()
        self.logger = get_logger('MainWindow')
        
        self._init_ui()
    
    def _init_ui(self):
        """初始化 UI"""
        # 设置窗口属性
        self.setWindowTitle(self.settings.get('app.name'))
        
        window_size = self.settings.get('ui.window_size', [1400, 900])
        self.resize(window_size[0], window_size[1])
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # 创建标签页
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)
        
        # 添加页面
        self.project_list_page = ProjectListPage()
        self.tab_widget.addTab(self.project_list_page, "项目管理")
        
        # TODO: 添加更多页面
        # self.tab_widget.addTab(NodeManagementPage(), "训练节点")
        # self.tab_widget.addTab(ModelLibraryPage(), "模型库")
        
        # 创建菜单栏
        self._create_menu_bar()
        
        # 创建状态栏
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("就绪")
        
        self.logger.info("主窗口 UI 初始化完成")
    
    def _create_menu_bar(self):
        """创建菜单栏"""
        menu_bar = self.menuBar()
        
        # 文件菜单
        file_menu = menu_bar.addMenu("文件(&F)")
        
        # 新建项目
        new_project_action = QAction("新建项目", self)
        new_project_action.setShortcut("Ctrl+N")
        new_project_action.triggered.connect(self.project_list_page.create_project)
        file_menu.addAction(new_project_action)
        
        file_menu.addSeparator()
        
        # 退出
        exit_action = QAction("退出", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 帮助菜单
        help_menu = menu_bar.addMenu("帮助(&H)")
        
        # 关于
        about_action = QAction("关于", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)
    
    def _show_about(self):
        """显示关于对话框"""
        about_text = f"""
        <h2>{self.settings.get('app.name')}</h2>
        <p>版本: {self.settings.get('app.version')}</p>
        <p>作者: {self.settings.get('app.author')}</p>
        <p>组织: {self.settings.get('app.organization')}</p>
        <br>
        <p>YOLO 目标检测算法训练与验证平台</p>
        <p>支持 YOLOv8n/s/m/l 模型训练</p>
        """
        QMessageBox.about(self, "关于", about_text)
