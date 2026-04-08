"""文件操作工具"""
import shutil
from pathlib import Path
from typing import List, Optional


def ensure_dir(path: Path) -> Path:
    """确保目录存在"""
    path.mkdir(parents=True, exist_ok=True)
    return path


def copy_file(src: Path, dst: Path) -> Path:
    """复制文件"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return dst


def move_file(src: Path, dst: Path) -> Path:
    """移动文件"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    return dst


def delete_file(path: Path) -> bool:
    """删除文件"""
    try:
        if path.exists():
            path.unlink()
            return True
        return False
    except Exception:
        return False


def delete_dir(path: Path) -> bool:
    """删除目录"""
    try:
        if path.exists():
            shutil.rmtree(path)
            return True
        return False
    except Exception:
        return False


def get_file_size(path: Path) -> int:
    """获取文件大小（字节）"""
    if path.exists() and path.is_file():
        return path.stat().st_size
    return 0


def format_file_size(size_bytes: int) -> str:
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def list_files(directory: Path, pattern: str = "*", recursive: bool = False) -> List[Path]:
    """列出文件"""
    if not directory.exists():
        return []
    
    if recursive:
        return list(directory.rglob(pattern))
    else:
        return list(directory.glob(pattern))


def list_image_files(directory: Path, recursive: bool = False) -> List[Path]:
    """列出图像文件"""
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    
    files = list_files(directory, "*", recursive)
    return [f for f in files if f.suffix.lower() in image_extensions]


def list_video_files(directory: Path, recursive: bool = False) -> List[Path]:
    """列出视频文件"""
    video_extensions = {'.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv'}
    
    files = list_files(directory, "*", recursive)
    return [f for f in files if f.suffix.lower() in video_extensions]
