"""基础功能测试"""
import sys
from pathlib import Path

# 添加项目根目录到路径
root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))

from src.config import Settings, init_database
from src.repositories import ProjectRepository, CategoryRepository
from src.models import Project, Category
from src.utils import get_logger

from datetime import datetime
import uuid


def test_database_init():
    """测试数据库初始化"""
    print("\n=== 测试数据库初始化 ===")
    settings = Settings()
    
    # 初始化数据库
    init_database(settings.db_path)
    print(f"✓ 数据库初始化成功: {settings.db_path}")
    
    return settings


def test_project_crud(settings):
    """测试项目 CRUD 操作"""
    print("\n=== 测试项目 CRUD ===")
    
    repo = ProjectRepository(settings.db_path)
    
    # 创建项目
    project_id = f"test_proj_{uuid.uuid4().hex[:8]}"
    project = Project(
        project_id=project_id,
        name="测试项目",
        description="这是一个测试项目",
        created_by="hanson",
        workspace_path=str(settings.get_path('projects') / project_id)
    )
    
    repo.create(project)
    print(f"✓ 创建项目: {project.name} ({project_id})")
    
    # 查询项目
    found = repo.find_by_id(project_id)
    assert found is not None
    assert found.name == "测试项目"
    print(f"✓ 查询项目: {found.name}")
    
    # 查询所有项目
    all_projects = repo.find_all(status='active')
    print(f"✓ 查询所有项目: 共 {len(all_projects)} 个")
    
    # 更新项目
    found.description = "更新后的描述"
    repo.update(found)
    print("✓ 更新项目描述")
    
    # 归档项目
    repo.archive(project_id)
    print("✓ 归档项目")
    
    return project_id


def test_category_crud(settings, project_id):
    """测试类目 CRUD 操作"""
    print("\n=== 测试类目 CRUD ===")
    
    repo = CategoryRepository(settings.db_path)
    
    # 创建类目
    categories = [
        Category(
            category_id=f"cat_{i}_{uuid.uuid4().hex[:6]}",
            project_id=project_id,
            name=name,
            class_index=i,
            color=f"#{'%06x' % (i * 111111)}"
        )
        for i, name in enumerate(['person', 'vehicle', 'animal', 'building', 'obstacle'])
    ]
    
    for cat in categories:
        repo.create(cat)
    print(f"✓ 创建 {len(categories)} 个类目")
    
    # 查询项目类目
    found_cats = repo.find_by_project(project_id)
    print(f"✓ 查询项目类目: 共 {len(found_cats)} 个")
    
    # 统计类目数量
    count = repo.count_by_project(project_id)
    assert count == len(categories)
    print(f"✓ 统计类目数量: {count}")


def test_logger():
    """测试日志功能"""
    print("\n=== 测试日志功能 ===")
    
    settings = Settings()
    log_file = settings.get_path('logs') / 'test.log'
    logger = get_logger('TestLogger', log_file)
    
    logger.info("这是一条测试日志")
    logger.warning("这是一条警告日志")
    logger.error("这是一条错误日志")
    
    print(f"✓ 日志写入成功: {log_file}")


def main():
    """主测试函数"""
    print("=" * 60)
    print("YOLO 训练平台基础功能测试")
    print("=" * 60)
    
    try:
        # 测试数据库初始化
        settings = test_database_init()
        
        # 测试项目 CRUD
        project_id = test_project_crud(settings)
        
        # 测试类目 CRUD
        test_category_crud(settings, project_id)
        
        # 测试日志功能
        test_logger()
        
        print("\n" + "=" * 60)
        print("✓ 所有测试通过!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
