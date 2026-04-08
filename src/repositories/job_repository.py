"""训练任务仓储"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.training_job import TrainingJob
import json


class JobRepository(BaseRepository):
    """训练任务数据访问"""
    
    def create(self, job: TrainingJob) -> int:
        """创建训练任务"""
        query = """
            INSERT INTO training_jobs (job_id, project_id, dataset_id, node_id, model_name,
                                      status, config, remote_job_path, local_job_path,
                                      total_epochs, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            job.job_id, job.project_id, job.dataset_id, job.node_id, job.model_name,
            job.status, json.dumps(job.config), job.remote_job_path, job.local_job_path,
            job.total_epochs, job.created_by
        )
        return self.execute_insert(query, params)
    
    def find_by_project(self, project_id: str) -> List[TrainingJob]:
        """根据项目查找所有任务"""
        query = "SELECT * FROM training_jobs WHERE project_id = ? ORDER BY created_at DESC"
        rows = self.execute_query(query, (project_id,))
        return [TrainingJob.from_db_row(row) for row in rows]
    
    def find_by_id(self, job_id: str) -> Optional[TrainingJob]:
        """根据 ID 查找任务"""
        query = "SELECT * FROM training_jobs WHERE job_id = ?"
        row = self.execute_one(query, (job_id,))
        return TrainingJob.from_db_row(row) if row else None
    
    def update_status(self, job_id: str, status: str) -> bool:
        """更新任务状态"""
        query = "UPDATE training_jobs SET status = ? WHERE job_id = ?"
        return self.execute_update(query, (status, job_id)) > 0
    
    def update_progress(self, job_id: str, current_epoch: int, best_map50: float = None) -> bool:
        """更新训练进度"""
        if best_map50 is not None:
            query = "UPDATE training_jobs SET current_epoch = ?, best_map50 = ? WHERE job_id = ?"
            params = (current_epoch, best_map50, job_id)
        else:
            query = "UPDATE training_jobs SET current_epoch = ? WHERE job_id = ?"
            params = (current_epoch, job_id)
        return self.execute_update(query, params) > 0
