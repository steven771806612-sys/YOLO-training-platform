"""数据库配置和初始化"""
import sqlite3
from pathlib import Path
from typing import Optional


def init_database(db_path: Path) -> None:
    """初始化数据库表结构"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 启用外键约束
    cursor.execute("PRAGMA foreign_keys = ON")
    
    # 创建项目表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            description TEXT,
            created_by TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'active',
            workspace_path TEXT NOT NULL,
            metadata TEXT
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_projects_created_at ON projects(created_at)")
    
    # 创建类目表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            name TEXT NOT NULL,
            class_index INTEGER NOT NULL,
            color TEXT,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(project_id),
            UNIQUE(project_id, class_index)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_categories_project ON categories(project_id)")
    
    # 创建场景标签表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scene_tags (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            name TEXT NOT NULL,
            type TEXT DEFAULT 'scene',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(project_id)
        )
    """)
    
    # 创建图像表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            file_name TEXT NOT NULL,
            file_path TEXT NOT NULL,
            md5_hash TEXT,
            width INTEGER,
            height INTEGER,
            source_type TEXT,
            source_video_id TEXT,
            frame_index INTEGER,
            import_batch TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(project_id)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_images_project ON images(project_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_images_md5 ON images(md5_hash)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_images_video ON images(source_video_id)")
    
    # 创建标注表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS annotations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            annotation_id TEXT UNIQUE NOT NULL,
            image_id TEXT NOT NULL,
            category_id TEXT NOT NULL,
            bbox_x REAL NOT NULL,
            bbox_y REAL NOT NULL,
            bbox_w REAL NOT NULL,
            bbox_h REAL NOT NULL,
            confidence REAL DEFAULT 1.0,
            is_difficult INTEGER DEFAULT 0,
            annotated_by TEXT,
            annotated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (image_id) REFERENCES images(image_id),
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_annotations_image ON annotations(image_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_annotations_category ON annotations(category_id)")
    
    # 创建数据集版本表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS datasets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dataset_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            version TEXT NOT NULL,
            split_strategy TEXT,
            split_ratio TEXT,
            total_images INTEGER,
            train_images INTEGER,
            val_images INTEGER,
            test_images INTEGER,
            export_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            metadata TEXT,
            FOREIGN KEY (project_id) REFERENCES projects(project_id)
        )
    """)
    
    # 创建数据集划分明细表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dataset_splits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dataset_id TEXT NOT NULL,
            image_id TEXT NOT NULL,
            split_type TEXT NOT NULL,
            FOREIGN KEY (dataset_id) REFERENCES datasets(dataset_id),
            FOREIGN KEY (image_id) REFERENCES images(image_id),
            UNIQUE(dataset_id, image_id)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_splits_dataset ON dataset_splits(dataset_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_splits_type ON dataset_splits(split_type)")
    
    # 创建训练节点表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS training_nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            host TEXT NOT NULL,
            port INTEGER DEFAULT 22,
            username TEXT NOT NULL,
            auth_type TEXT DEFAULT 'key',
            key_path TEXT,
            workspace_path TEXT,
            status TEXT DEFAULT 'unknown',
            health_score INTEGER DEFAULT 0,
            last_check_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            metadata TEXT
        )
    """)
    
    # 创建训练任务表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS training_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            dataset_id TEXT NOT NULL,
            node_id TEXT NOT NULL,
            model_name TEXT NOT NULL,
            status TEXT DEFAULT 'created',
            config TEXT NOT NULL,
            remote_job_path TEXT,
            local_job_path TEXT,
            start_time TIMESTAMP,
            end_time TIMESTAMP,
            current_epoch INTEGER DEFAULT 0,
            total_epochs INTEGER,
            best_map50 REAL,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(project_id),
            FOREIGN KEY (dataset_id) REFERENCES datasets(dataset_id),
            FOREIGN KEY (node_id) REFERENCES training_nodes(node_id)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_project ON training_jobs(project_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_status ON training_jobs(status)")
    
    # 创建模型版本表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS model_versions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_id TEXT UNIQUE NOT NULL,
            job_id TEXT NOT NULL,
            version TEXT NOT NULL,
            model_type TEXT DEFAULT 'best',
            file_path TEXT NOT NULL,
            file_size INTEGER,
            map50 REAL,
            map50_95 REAL,
            precision_val REAL,
            recall_val REAL,
            f1 REAL,
            deployed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            metadata TEXT,
            FOREIGN KEY (job_id) REFERENCES training_jobs(job_id)
        )
    """)
    
    # 创建验证记录表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS validations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            validation_id TEXT UNIQUE NOT NULL,
            project_id TEXT NOT NULL,
            model_id TEXT NOT NULL,
            validation_type TEXT,
            source_path TEXT,
            result_path TEXT,
            metrics TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(project_id),
            FOREIGN KEY (model_id) REFERENCES model_versions(model_id)
        )
    """)
    
    # 创建 Badcase 表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS badcases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            badcase_id TEXT UNIQUE NOT NULL,
            validation_id TEXT NOT NULL,
            image_id TEXT,
            frame_index INTEGER,
            error_type TEXT NOT NULL,
            category_id TEXT,
            confidence REAL,
            is_reviewed INTEGER DEFAULT 0,
            is_added_to_dataset INTEGER DEFAULT 0,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (validation_id) REFERENCES validations(validation_id)
        )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_badcases_validation ON badcases(validation_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_badcases_type ON badcases(error_type)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_badcases_reviewed ON badcases(is_reviewed)")
    
    conn.commit()
    conn.close()
    
    print(f"数据库初始化完成: {db_path}")


def get_connection(db_path: Path) -> sqlite3.Connection:
    """获取数据库连接"""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # 使结果可以通过列名访问
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
