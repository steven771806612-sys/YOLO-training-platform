"""图像模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Image:
    """图像数据模型"""
    
    image_id: str
    project_id: str
    file_name: str
    file_path: str
    md5_hash: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    source_type: Optional[str] = None
    source_video_id: Optional[str] = None
    frame_index: Optional[int] = None
    import_batch: Optional[str] = None
    created_at: Optional[datetime] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'image_id': self.image_id,
            'project_id': self.project_id,
            'file_name': self.file_name,
            'file_path': self.file_path,
            'md5_hash': self.md5_hash,
            'width': self.width,
            'height': self.height,
            'source_type': self.source_type,
            'source_video_id': self.source_video_id,
            'frame_index': self.frame_index,
            'import_batch': self.import_batch,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'Image':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            image_id=row['image_id'],
            project_id=row['project_id'],
            file_name=row['file_name'],
            file_path=row['file_path'],
            md5_hash=row['md5_hash'],
            width=row['width'],
            height=row['height'],
            source_type=row['source_type'],
            source_video_id=row['source_video_id'],
            frame_index=row['frame_index'],
            import_batch=row['import_batch'],
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None
        )
