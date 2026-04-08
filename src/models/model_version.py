"""模型版本模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json


@dataclass
class ModelVersion:
    """模型版本数据模型"""
    
    model_id: str
    job_id: str
    version: str
    file_path: str
    model_type: str = 'best'
    file_size: Optional[int] = None
    map50: Optional[float] = None
    map50_95: Optional[float] = None
    precision_val: Optional[float] = None
    recall_val: Optional[float] = None
    f1: Optional[float] = None
    deployed: int = 0
    created_at: Optional[datetime] = None
    metadata: Optional[dict] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'model_id': self.model_id,
            'job_id': self.job_id,
            'version': self.version,
            'model_type': self.model_type,
            'file_path': self.file_path,
            'file_size': self.file_size,
            'map50': self.map50,
            'map50_95': self.map50_95,
            'precision': self.precision_val,
            'recall': self.recall_val,
            'f1': self.f1,
            'deployed': self.deployed,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'metadata': self.metadata
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'ModelVersion':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            model_id=row['model_id'],
            job_id=row['job_id'],
            version=row['version'],
            model_type=row['model_type'],
            file_path=row['file_path'],
            file_size=row['file_size'],
            map50=row['map50'],
            map50_95=row['map50_95'],
            precision_val=row['precision_val'],
            recall_val=row['recall_val'],
            f1=row['f1'],
            deployed=row['deployed'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None,
            metadata=json.loads(row['metadata']) if row['metadata'] else None
        )
