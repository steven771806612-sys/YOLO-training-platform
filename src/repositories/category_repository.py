"""类目仓储"""
from typing import List, Optional
from .base_repository import BaseRepository
from src.models.category import Category


class CategoryRepository(BaseRepository):
    """类目数据访问"""
    
    def create(self, category: Category) -> int:
        """创建类目"""
        query = """
            INSERT INTO categories (category_id, project_id, name, class_index, color, description)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        params = (
            category.category_id,
            category.project_id,
            category.name,
            category.class_index,
            category.color,
            category.description
        )
        return self.execute_insert(query, params)
    
    def find_by_id(self, category_id: str) -> Optional[Category]:
        """根据 ID 查找类目"""
        query = "SELECT * FROM categories WHERE category_id = ?"
        row = self.execute_one(query, (category_id,))
        return Category.from_db_row(row) if row else None
    
    def find_by_project(self, project_id: str) -> List[Category]:
        """根据项目查找所有类目"""
        query = "SELECT * FROM categories WHERE project_id = ? ORDER BY class_index"
        rows = self.execute_query(query, (project_id,))
        return [Category.from_db_row(row) for row in rows]
    
    def update(self, category: Category) -> bool:
        """更新类目"""
        query = """
            UPDATE categories
            SET name = ?, class_index = ?, color = ?, description = ?
            WHERE category_id = ?
        """
        params = (
            category.name,
            category.class_index,
            category.color,
            category.description,
            category.category_id
        )
        return self.execute_update(query, params) > 0
    
    def delete(self, category_id: str) -> bool:
        """删除类目"""
        query = "DELETE FROM categories WHERE category_id = ?"
        return self.execute_delete(query, (category_id,)) > 0
    
    def count_by_project(self, project_id: str) -> int:
        """统计项目类目数量"""
        query = "SELECT COUNT(*) as count FROM categories WHERE project_id = ?"
        row = self.execute_one(query, (project_id,))
        return row['count'] if row else 0
