"""项目列表页面"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QInputDialog
)
from PySide6.QtCore import Qt

from src.config import Settings
from src.repositories.project_repository import ProjectRepository
from src.repositories.category_repository import CategoryRepository
from src.models.project import Project
from src.utils.logger import get_logger

from datetime import datetime
from pathlib import Path
import uuid


class ProjectListPage(QWidget):
    """项目列表页面"""
    
    def __init__(self):
        super().__init__()
        
        self.settings = Settings()
        self.logger = get_logger('ProjectListPage')
        self.project_repo = ProjectRepository(self.settings.db_path)
        self.category_repo = CategoryRepository(self.settings.db_path)
        
        self._init_ui()
        self._load_projects()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        
        # 工具栏
        toolbar = QHBoxLayout()
        
        self.btn_create = QPushButton("新建项目")
        self.btn_create.clicked.connect(self.create_project)
        toolbar.addWidget(self.btn_create)
        
        self.btn_open = QPushButton("打开项目")
        self.btn_open.clicked.connect(self.open_project)
        toolbar.addWidget(self.btn_open)
        
        self.btn_delete = QPushButton("删除项目")
        self.btn_delete.clicked.connect(self.delete_project)
        toolbar.addWidget(self.btn_delete)
        
        self.btn_refresh = QPushButton("刷新")
        self.btn_refresh.clicked.connect(self._load_projects)
        toolbar.addWidget(self.btn_refresh)
        
        toolbar.addStretch()
        
        layout.addLayout(toolbar)
        
        # 项目列表表格
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "项目名称", "描述", "类目数", "创建人", "创建时间", "状态"
        ])
        
        # 设置表格属性
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        
        # 调整列宽
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        
        # 双击打开项目
        self.table.doubleClicked.connect(self.open_project)
        
        layout.addWidget(self.table)
    
    def _load_projects(self):
        """加载项目列表"""
        try:
            projects = self.project_repo.find_all(status='active')
            
            self.table.setRowCount(len(projects))
            
            for row, project in enumerate(projects):
                # 项目名称
                self.table.setItem(row, 0, QTableWidgetItem(project.name))
                
                # 描述
                self.table.setItem(row, 1, QTableWidgetItem(project.description or ""))
                
                # 类目数
                category_count = self.category_repo.count_by_project(project.project_id)
                self.table.setItem(row, 2, QTableWidgetItem(str(category_count)))
                
                # 创建人
                self.table.setItem(row, 3, QTableWidgetItem(project.created_by))
                
                # 创建时间
                created_at = project.created_at.strftime('%Y-%m-%d %H:%M') if project.created_at else ""
                self.table.setItem(row, 4, QTableWidgetItem(created_at))
                
                # 状态
                status_map = {'active': '活跃', 'archived': '已归档'}
                self.table.setItem(row, 5, QTableWidgetItem(status_map.get(project.status, project.status)))
                
                # 存储项目 ID
                self.table.item(row, 0).setData(Qt.UserRole, project.project_id)
            
            self.logger.info(f"加载了 {len(projects)} 个项目")
            
        except Exception as e:
            self.logger.error(f"加载项目失败: {e}")
            QMessageBox.critical(self, "错误", f"加载项目失败: {e}")
    
    def create_project(self):
        """创建新项目"""
        # 获取项目名称
        name, ok = QInputDialog.getText(self, "新建项目", "项目名称:")
        if not ok or not name:
            return
        
        # 获取项目描述
        description, ok = QInputDialog.getText(self, "新建项目", "项目描述（可选）:")
        if not ok:
            return
        
        try:
            # 创建项目
            project_id = f"proj_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"
            
            # 创建项目目录
            project_path = self.settings.get_path('projects') / project_id
            project_path.mkdir(parents=True, exist_ok=True)
            
            # 创建子目录
            for subdir in ['images/raw', 'images/extracted', 'videos', 'annotations/raw', 
                          'annotations/yolo', 'datasets', 'training_jobs', 'validation', 'badcases']:
                (project_path / subdir).mkdir(parents=True, exist_ok=True)
            
            # 保存到数据库
            project = Project(
                project_id=project_id,
                name=name,
                description=description,
                created_by=self.settings.get('app.author', 'admin'),
                workspace_path=str(project_path)
            )
            
            self.project_repo.create(project)
            
            self.logger.info(f"创建项目成功: {name} ({project_id})")
            QMessageBox.information(self, "成功", f"项目 '{name}' 创建成功!")
            
            # 刷新列表
            self._load_projects()
            
        except Exception as e:
            self.logger.error(f"创建项目失败: {e}")
            QMessageBox.critical(self, "错误", f"创建项目失败: {e}")
    
    def open_project(self):
        """打开选中的项目"""
        selected_rows = self.table.selectedIndexes()
        if not selected_rows:
            QMessageBox.warning(self, "提示", "请先选择一个项目")
            return
        
        row = selected_rows[0].row()
        project_id = self.table.item(row, 0).data(Qt.UserRole)
        project_name = self.table.item(row, 0).text()
        
        # TODO: 打开项目详情页面
        QMessageBox.information(self, "提示", f"打开项目: {project_name}\n项目 ID: {project_id}\n\n详情页面开发中...")
        self.logger.info(f"打开项目: {project_name} ({project_id})")
    
    def delete_project(self):
        """删除选中的项目"""
        selected_rows = self.table.selectedIndexes()
        if not selected_rows:
            QMessageBox.warning(self, "提示", "请先选择一个项目")
            return
        
        row = selected_rows[0].row()
        project_id = self.table.item(row, 0).data(Qt.UserRole)
        project_name = self.table.item(row, 0).text()
        
        # 确认删除
        reply = QMessageBox.question(
            self,
            "确认删除",
            f"确定要删除项目 '{project_name}' 吗?\n\n注意: 此操作将归档项目,不会删除本地文件。",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                # 归档项目（不直接删除）
                self.project_repo.archive(project_id)
                
                self.logger.info(f"归档项目: {project_name} ({project_id})")
                QMessageBox.information(self, "成功", f"项目 '{project_name}' 已归档")
                
                # 刷新列表
                self._load_projects()
                
            except Exception as e:
                self.logger.error(f"归档项目失败: {e}")
                QMessageBox.critical(self, "错误", f"归档项目失败: {e}")
