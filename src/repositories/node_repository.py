"""训练节点仓储"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.training_node import TrainingNode
import json


class NodeRepository(BaseRepository):
    """训练节点数据访问"""
    
    def create(self, node: TrainingNode) -> int:
        """创建训练节点"""
        query = """
            INSERT INTO training_nodes (node_id, name, host, port, username, auth_type, 
                                       key_path, workspace_path, status, health_score, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            node.node_id, node.name, node.host, node.port, node.username,
            node.auth_type, node.key_path, node.workspace_path,
            node.status, node.health_score,
            json.dumps(node.metadata) if node.metadata else None
        )
        return self.execute_insert(query, params)
    
    def find_all(self) -> List[TrainingNode]:
        """查找所有节点"""
        query = "SELECT * FROM training_nodes ORDER BY created_at DESC"
        rows = self.execute_query(query)
        return [TrainingNode.from_db_row(row) for row in rows]
    
    def find_by_id(self, node_id: str) -> Optional[TrainingNode]:
        """根据 ID 查找节点"""
        query = "SELECT * FROM training_nodes WHERE node_id = ?"
        row = self.execute_one(query, (node_id,))
        return TrainingNode.from_db_row(row) if row else None
    
    def update_status(self, node_id: str, status: str, health_score: int, metadata: dict = None) -> bool:
        """更新节点状态"""
        query = """
            UPDATE training_nodes
            SET status = ?, health_score = ?, metadata = ?, last_check_at = CURRENT_TIMESTAMP
            WHERE node_id = ?
        """
        params = (status, health_score, json.dumps(metadata) if metadata else None, node_id)
        return self.execute_update(query, params) > 0
