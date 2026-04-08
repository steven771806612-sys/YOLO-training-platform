"""项目模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json


@dataclass
class Project:
    """项目数据模型"""
    
    project_id: str
    name: str
    created_by: str
    workspace_path: str
    description: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    status: str = 'active'
    metadata: Optional[dict] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'project_id': self.project_id,
            'name': self.name,
            'description': self.description,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'status': self.status,
            'workspace_path': self.workspace_path,
            'metadata': self.metadata
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'Project':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            project_id=row['project_id'],
            name=row['name'],
            description=row['description'],
            created_by=row['created_by'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None,
            updated_at=datetime.fromisoformat(row['updated_at']) if row['updated_at'] else None,
            status=row['status'],
            workspace_path=row['workspace_path'],
            metadata=json.loads(row['metadata']) if row['metadata'] else None
        )
