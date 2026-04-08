"""标注模型"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Annotation:
    """标注数据模型"""
    
    annotation_id: str
    image_id: str
    category_id: str
    bbox_x: float  # YOLO 格式 center_x (归一化)
    bbox_y: float  # YOLO 格式 center_y (归一化)
    bbox_w: float  # YOLO 格式 width (归一化)
    bbox_h: float  # YOLO 格式 height (归一化)
    confidence: float = 1.0
    is_difficult: int = 0
    annotated_by: Optional[str] = None
    annotated_at: Optional[datetime] = None
    id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'id': self.id,
            'annotation_id': self.annotation_id,
            'image_id': self.image_id,
            'category_id': self.category_id,
            'bbox_x': self.bbox_x,
            'bbox_y': self.bbox_y,
            'bbox_w': self.bbox_w,
            'bbox_h': self.bbox_h,
            'confidence': self.confidence,
            'is_difficult': self.is_difficult,
            'annotated_by': self.annotated_by,
            'annotated_at': self.annotated_at.isoformat() if self.annotated_at else None
        }
    
    @classmethod
    def from_db_row(cls, row) -> 'Annotation':
        """从数据库行创建实例"""
        return cls(
            id=row['id'],
            annotation_id=row['annotation_id'],
            image_id=row['image_id'],
            category_id=row['category_id'],
            bbox_x=row['bbox_x'],
            bbox_y=row['bbox_y'],
            bbox_w=row['bbox_w'],
            bbox_h=row['bbox_h'],
            confidence=row['confidence'],
            is_difficult=row['is_difficult'],
            annotated_by=row['annotated_by'],
            annotated_at=datetime.fromisoformat(row['annotated_at']) if row['annotated_at'] else None
        )
    
    def to_yolo_format(self, class_index: int) -> str:
        """转换为 YOLO 格式字符串"""
        return f"{class_index} {self.bbox_x} {self.bbox_y} {self.bbox_w} {self.bbox_h}"
