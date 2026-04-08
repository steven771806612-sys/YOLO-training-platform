"""图像仓储 - 简化版"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.image import Image


class ImageRepository(BaseRepository):
    """图像数据访问"""
    
    def create(self, image: Image) -> int:
        """创建图像记录"""
        query = """
            INSERT INTO images (image_id, project_id, file_name, file_path, md5_hash, 
                               width, height, source_type, source_video_id, frame_index, import_batch)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            image.image_id, image.project_id, image.file_name, image.file_path,
            image.md5_hash, image.width, image.height, image.source_type,
            image.source_video_id, image.frame_index, image.import_batch
        )
        return self.execute_insert(query, params)
    
    def find_by_project(self, project_id: str) -> List[Image]:
        """根据项目查找所有图像"""
        query = "SELECT * FROM images WHERE project_id = ? ORDER BY created_at DESC"
        rows = self.execute_query(query, (project_id,))
        return [Image.from_db_row(row) for row in rows]
    
    def find_by_md5(self, md5_hash: str) -> Optional[Image]:
        """根据 MD5 查找图像（用于去重）"""
        query = "SELECT * FROM images WHERE md5_hash = ? LIMIT 1"
        row = self.execute_one(query, (md5_hash,))
        return Image.from_db_row(row) if row else None
