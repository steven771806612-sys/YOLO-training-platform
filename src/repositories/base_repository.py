"""基础仓储类"""
import sqlite3
from pathlib import Path
from typing import Optional
from src.config.db_config import get_connection


class BaseRepository:
    """基础仓储类"""
    
    def __init__(self, db_path: Path):
        self.db_path = db_path
    
    def get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        return get_connection(self.db_path)
    
    def execute_query(self, query: str, params: tuple = ()) -> list:
        """执行查询"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
        return results
    
    def execute_one(self, query: str, params: tuple = ()) -> Optional[sqlite3.Row]:
        """执行查询并返回单条结果"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        result = cursor.fetchone()
        conn.close()
        return result
    
    def execute_insert(self, query: str, params: tuple = ()) -> int:
        """执行插入并返回 ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        last_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return last_id
    
    def execute_update(self, query: str, params: tuple = ()) -> int:
        """执行更新并返回影响行数"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()
        return rows_affected
    
    def execute_delete(self, query: str, params: tuple = ()) -> int:
        """执行删除并返回影响行数"""
        return self.execute_update(query, params)
