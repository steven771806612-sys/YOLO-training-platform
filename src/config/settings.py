"""全局设置管理"""
import os
import yaml
from pathlib import Path
from typing import Any, Dict


class Settings:
    """全局设置单例"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        # 加载配置文件
        self.root_dir = Path(__file__).parent.parent.parent
        config_path = self.root_dir / "config.yaml"
        
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        
        # 初始化路径
        self._init_paths()
        self._initialized = True
    
    def _init_paths(self):
        """初始化并创建必要的目录"""
        workspace_root = self.root_dir / self.config['workspace']['root'].lstrip('./')
        
        self.paths = {
            'root': self.root_dir,
            'workspace': workspace_root,
            'projects': workspace_root / 'projects',
            'models': workspace_root / 'models',
            'models_pretrained': workspace_root / 'models' / 'pretrained',
            'models_trained': workspace_root / 'models' / 'trained',
            'logs': workspace_root / 'logs',
            'logs_training': workspace_root / 'logs' / 'training',
            'temp': workspace_root / 'temp',
            'temp_uploads': workspace_root / 'temp' / 'uploads',
            'temp_downloads': workspace_root / 'temp' / 'downloads',
            'temp_frames': workspace_root / 'temp' / 'frames',
            'reports': self.root_dir / 'reports',
            'db_dir': workspace_root / 'db',
            'config_dir': self.root_dir / 'config',
            'resources': self.root_dir / 'resources',
        }
        
        # 创建目录
        for path in self.paths.values():
            path.mkdir(parents=True, exist_ok=True)
        
        # 数据库路径
        self.db_path = self.paths['db_dir'] / 'platform.db'
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
            
            if value is None:
                return default
        
        return value
    
    def get_path(self, name: str) -> Path:
        """获取路径"""
        return self.paths.get(name, self.root_dir)


# 全局实例
settings = Settings()
