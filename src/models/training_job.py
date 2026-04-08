"""训练任务模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json


@dataclass
class TrainingJob:
    """训练任务数据模型"""
    
    job_id: str
    project_id: str
    dataset_id: str
    node_id: str
    model_name: str
    config: dict
    status: str = 'created'
    remote_job_path: Optional[str] = None
    local_job_path: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    current_epoch: int = 0
    total_epochs: Optional[int] = None
    best_map50: Optional[float] = None
    created_by: Optional[str] = None
    created_at: Optional[datetime] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'job_id': self.job_id,
            'project_id': self.project_id,
            'dataset_id': self.dataset_id,
            'node_id': self.node_id,
            'model_name': self.model_name,
            'status': self.status,
            'config': self.config,
            'remote_job_path': self.remote_job_path,
            'local_job_path': self.local_job_path,
            'start_time': self.start_time.isoformat() if self.start_time else None,
            'end_time': self.end_time.isoformat() if self.end_time else None,
            'current_epoch': self.current_epoch,
            'total_epochs': self.total_epochs,
            'best_map50': self.best_map50,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'TrainingJob':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            job_id=row['job_id'],
            project_id=row['project_id'],
            dataset_id=row['dataset_id'],
            node_id=row['node_id'],
            model_name=row['model_name'],
            status=row['status'],
            config=json.loads(row['config']) if isinstance(row['config'], str) else row['config'],
            remote_job_path=row['remote_job_path'],
            local_job_path=row['local_job_path'],
            start_time=datetime.fromisoformat(row['start_time']) if row['start_time'] else None,
            end_time=datetime.fromisoformat(row['end_time']) if row['end_time'] else None,
            current_epoch=row['current_epoch'],
            total_epochs=row['total_epochs'],
            best_map50=row['best_map50'],
            created_by=row['created_by'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None
        )
