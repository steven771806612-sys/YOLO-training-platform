"""数据集仓储 - 简化版"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.dataset import Dataset
import json


class DatasetRepository(BaseRepository):
    """数据集数据访问"""
    
    def create(self, dataset: Dataset) -> int:
        """创建数据集"""
        query = """
            INSERT INTO datasets (dataset_id, project_id, version, split_strategy, split_ratio,
                                total_images, train_images, val_images, test_images, export_path, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            dataset.dataset_id, dataset.project_id, dataset.version, dataset.split_strategy,
            dataset.split_ratio, dataset.total_images, dataset.train_images,
            dataset.val_images, dataset.test_images, dataset.export_path,
            json.dumps(dataset.metadata) if dataset.metadata else None
        )
        return self.execute_insert(query, params)
    
    def find_by_project(self, project_id: str) -> List[Dataset]:
        """根据项目查找所有数据集"""
        query = "SELECT * FROM datasets WHERE project_id = ? ORDER BY created_at DESC"
        rows = self.execute_query(query, (project_id,))
        return [Dataset.from_db_row(row) for row in rows]
    
    def find_by_id(self, dataset_id: str) -> Optional[Dataset]:
        """根据 ID 查找数据集"""
        query = "SELECT * FROM datasets WHERE dataset_id = ?"
        row = self.execute_one(query, (dataset_id,))
        return Dataset.from_db_row(row) if row else None
