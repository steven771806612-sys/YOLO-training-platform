"""类目模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Category:
    """类目数据模型"""
    
    category_id: str
    project_id: str
    name: str
    class_index: int
    color: Optional[str] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'category_id': self.category_id,
            'project_id': self.project_id,
            'name': self.name,
            'class_index': self.class_index,
            'color': self.color,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'Category':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            category_id=row['category_id'],
            project_id=row['project_id'],
            name=row['name'],
            class_index=row['class_index'],
            color=row['color'],
            description=row['description'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None
        )
