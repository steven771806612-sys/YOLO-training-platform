"""哈希计算工具"""
import hashlib
from pathlib import Path
from typing import Optional
try:
    import imagehash
    from PIL import Image
    IMAGEHASH_AVAILABLE = True
except ImportError:
    IMAGEHASH_AVAILABLE = False


def calculate_md5(file_path: Path, chunk_size: int = 8192) -> str:
    """计算文件 MD5"""
    md5_hash = hashlib.md5()
    
    with open(file_path, 'rb') as f:
        while chunk := f.read(chunk_size):
            md5_hash.update(chunk)
    
    return md5_hash.hexdigest()


def calculate_sha256(file_path: Path, chunk_size: int = 8192) -> str:
    """计算文件 SHA256"""
    sha256_hash = hashlib.sha256()
    
    with open(file_path, 'rb') as f:
        while chunk := f.read(chunk_size):
            sha256_hash.update(chunk)
    
    return sha256_hash.hexdigest()


def calculate_perceptual_hash(image_path: Path, hash_size: int = 8) -> Optional[str]:
    """计算图像感知哈希（用于相似图像检测）"""
    if not IMAGEHASH_AVAILABLE:
        return None
    
    try:
        img = Image.open(image_path)
        phash = imagehash.phash(img, hash_size=hash_size)
        return str(phash)
    except Exception:
        return None


def calculate_average_hash(image_path: Path, hash_size: int = 8) -> Optional[str]:
    """计算图像平均哈希"""
    if not IMAGEHASH_AVAILABLE:
        return None
    
    try:
        img = Image.open(image_path)
        ahash = imagehash.average_hash(img, hash_size=hash_size)
        return str(ahash)
    except Exception:
        return None


def hamming_distance(hash1: str, hash2: str) -> int:
    """计算两个哈希的汉明距离"""
    if not IMAGEHASH_AVAILABLE:
        return 0
    
    try:
        h1 = imagehash.hex_to_hash(hash1)
        h2 = imagehash.hex_to_hash(hash2)
        return h1 - h2
    except Exception:
        return 0
