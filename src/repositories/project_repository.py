"""项目仓储"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.project import Project
import json


class ProjectRepository(BaseRepository):
    """项目数据访问"""
    
    def create(self, project: Project) -> int:
        """创建项目"""
        query = """
            INSERT INTO projects (project_id, name, description, created_by, workspace_path, status, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            project.project_id,
            project.name,
            project.description,
            project.created_by,
            project.workspace_path,
            project.status,
            json.dumps(project.metadata) if project.metadata else None
        )
        return self.execute_insert(query, params)
    
    def find_by_id(self, project_id: str) -> Optional[Project]:
        """根据 ID 查找项目"""
        query = "SELECT * FROM projects WHERE project_id = ?"
        row = self.execute_one(query, (project_id,))
        return Project.from_db_row(row) if row else None
    
    def find_all(self, status: str = None) -> List[Project]:
        """查找所有项目"""
        if status:
            query = "SELECT * FROM projects WHERE status = ? ORDER BY created_at DESC"
            rows = self.execute_query(query, (status,))
        else:
            query = "SELECT * FROM projects ORDER BY created_at DESC"
            rows = self.execute_query(query)
        
        return [Project.from_db_row(row) for row in rows]
    
    def update(self, project: Project) -> bool:
        """更新项目"""
        query = """
            UPDATE projects
            SET name = ?, description = ?, status = ?, metadata = ?, updated_at = CURRENT_TIMESTAMP
            WHERE project_id = ?
        """
        params = (
            project.name,
            project.description,
            project.status,
            json.dumps(project.metadata) if project.metadata else None,
            project.project_id
        )
        return self.execute_update(query, params) > 0
    
    def delete(self, project_id: str) -> bool:
        """删除项目"""
        query = "DELETE FROM projects WHERE project_id = ?"
        return self.execute_delete(query, (project_id,)) > 0
    
    def archive(self, project_id: str) -> bool:
        """归档项目"""
        query = "UPDATE projects SET status = 'archived', updated_at = CURRENT_TIMESTAMP WHERE project_id = ?"
        return self.execute_update(query, (project_id,)) > 0
