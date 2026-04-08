"""数据集模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json


@dataclass
class Dataset:
    """数据集数据模型"""
    
    dataset_id: str
    project_id: str
    version: str
    split_strategy: Optional[str] = None
    split_ratio: Optional[str] = None
    total_images: Optional[int] = None
    train_images: Optional[int] = None
    val_images: Optional[int] = None
    test_images: Optional[int] = None
    export_path: Optional[str] = None
    created_at: Optional[datetime] = None
    metadata: Optional[dict] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'dataset_id': self.dataset_id,
            'project_id': self.project_id,
            'version': self.version,
            'split_strategy': self.split_strategy,
            'split_ratio': self.split_ratio,
            'total_images': self.total_images,
            'train_images': self.train_images,
            'val_images': self.val_images,
            'test_images': self.test_images,
            'export_path': self.export_path,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'metadata': self.metadata
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'Dataset':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            dataset_id=row['dataset_id'],
            project_id=row['project_id'],
            version=row['version'],
            split_strategy=row['split_strategy'],
            split_ratio=row['split_ratio'],
            total_images=row['total_images'],
            train_images=row['train_images'],
            val_images=row['val_images'],
            test_images=row['test_images'],
            export_path=row['export_path'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None,
            metadata=json.loads(row['metadata']) if row['metadata'] else None
        )
