"""标注仓储 - 简化版"""
from typing import List
from .base_repository import BaseRepository
from src.models.annotation import Annotation


class AnnotationRepository(BaseRepository):
    """标注数据访问"""
    
    def create(self, annotation: Annotation) -> int:
        """创建标注"""
        query = """
            INSERT INTO annotations (annotation_id, image_id, category_id, 
                                   bbox_x, bbox_y, bbox_w, bbox_h, confidence, annotated_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            annotation.annotation_id, annotation.image_id, annotation.category_id,
            annotation.bbox_x, annotation.bbox_y, annotation.bbox_w, annotation.bbox_h,
            annotation.confidence, annotation.annotated_by
        )
        return self.execute_insert(query, params)
    
    def find_by_image(self, image_id: str) -> List[Annotation]:
        """根据图像查找所有标注"""
        query = "SELECT * FROM annotations WHERE image_id = ?"
        rows = self.execute_query(query, (image_id,))
        return [Annotation.from_db_row(row) for row in rows]
    
    def delete_by_image(self, image_id: str) -> int:
        """删除图像的所有标注"""
        query = "DELETE FROM annotations WHERE image_id = ?"
        return self.execute_delete(query, (image_id,))
