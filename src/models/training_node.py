"""训练节点模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json


@dataclass
class TrainingNode:
    """训练节点数据模型"""
    
    node_id: str
    name: str
    host: str
    username: str
    port: int = 22
    auth_type: str = 'key'
    key_path: Optional[str] = None
    workspace_path: Optional[str] = None
    status: str = 'unknown'
    health_score: int = 0
    last_check_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    metadata: Optional[dict] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'node_id': self.node_id,
            'name': self.name,
            'host': self.host,
            'port': self.port,
            'username': self.username,
            'auth_type': self.auth_type,
            'key_path': self.key_path,
            'workspace_path': self.workspace_path,
            'status': self.status,
            'health_score': self.health_score,
            'last_check_at': self.last_check_at.isoformat() if self.last_check_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'metadata': self.metadata
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'TrainingNode':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            node_id=row['node_id'],
            name=row['name'],
            host=row['host'],
            port=row['port'],
            username=row['username'],
            auth_type=row['auth_type'],
            key_path=row['key_path'],
            workspace_path=row['workspace_path'],
            status=row['status'],
            health_score=row['health_score'],
            last_check_at=datetime.fromisoformat(row['last_check_at']) if row['last_check_at'] else None,
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None,
            metadata=json.loads(row['metadata']) if row['metadata'] else None
        )
