"""图像处理工具"""
import cv2
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
from PIL import Image


def get_image_size(image_path: Path) -> Optional[Tuple[int, int]]:
    """获取图像尺寸 (width, height)"""
    try:
        img = Image.open(image_path)
        return img.size
    except Exception:
        return None


def load_image(image_path: Path) -> Optional[np.ndarray]:
    """加载图像（OpenCV 格式）"""
    try:
        img = cv2.imread(str(image_path))
        if img is not None:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        return img
    except Exception:
        return None


def save_image(image: np.ndarray, save_path: Path) -> bool:
    """保存图像"""
    try:
        save_path.parent.mkdir(parents=True, exist_ok=True)
        img_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        cv2.imwrite(str(save_path), img_bgr)
        return True
    except Exception:
        return False


def resize_image(image: np.ndarray, target_size: Tuple[int, int]) -> np.ndarray:
    """调整图像大小"""
    return cv2.resize(image, target_size)


def draw_bbox(
    image: np.ndarray,
    bbox: Tuple[float, float, float, float],
    label: str = "",
    color: Tuple[int, int, int] = (0, 255, 0),
    thickness: int = 2,
    normalized: bool = True
) -> np.ndarray:
    """
    绘制边界框
    
    Args:
        image: 输入图像
        bbox: 边界框 (center_x, center_y, width, height) 或 (x1, y1, x2, y2)
        label: 标签文本
        color: 颜色 (R, G, B)
        thickness: 线条粗细
        normalized: bbox 是否归一化
    """
    img = image.copy()
    h, w = img.shape[:2]
    
    if normalized:
        # YOLO 格式: center_x, center_y, width, height (归一化)
        cx, cy, bw, bh = bbox
        x1 = int((cx - bw / 2) * w)
        y1 = int((cy - bh / 2) * h)
        x2 = int((cx + bw / 2) * w)
        y2 = int((cy + bh / 2) * h)
    else:
        # 绝对坐标格式
        x1, y1, x2, y2 = map(int, bbox)
    
    # 绘制矩形
    cv2.rectangle(img, (x1, y1), (x2, y2), color, thickness)
    
    # 绘制标签
    if label:
        font_scale = 0.5
        font_thickness = 1
        (text_width, text_height), baseline = cv2.getTextSize(
            label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, font_thickness
        )
        
        # 标签背景
        cv2.rectangle(
            img,
            (x1, y1 - text_height - baseline - 5),
            (x1 + text_width, y1),
            color,
            -1
        )
        
        # 标签文本
        cv2.putText(
            img,
            label,
            (x1, y1 - baseline - 2),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            (255, 255, 255),
            font_thickness
        )
    
    return img


def yolo_to_xyxy(bbox: Tuple[float, float, float, float], img_width: int, img_height: int) -> Tuple[int, int, int, int]:
    """
    YOLO 格式转 xyxy 格式
    
    Args:
        bbox: (center_x, center_y, width, height) 归一化坐标
        img_width: 图像宽度
        img_height: 图像高度
    
    Returns:
        (x1, y1, x2, y2) 绝对坐标
    """
    cx, cy, w, h = bbox
    x1 = int((cx - w / 2) * img_width)
    y1 = int((cy - h / 2) * img_height)
    x2 = int((cx + w / 2) * img_width)
    y2 = int((cy + h / 2) * img_height)
    return (x1, y1, x2, y2)


def xyxy_to_yolo(bbox: Tuple[int, int, int, int], img_width: int, img_height: int) -> Tuple[float, float, float, float]:
    """
    xyxy 格式转 YOLO 格式
    
    Args:
        bbox: (x1, y1, x2, y2) 绝对坐标
        img_width: 图像宽度
        img_height: 图像高度
    
    Returns:
        (center_x, center_y, width, height) 归一化坐标
    """
    x1, y1, x2, y2 = bbox
    cx = ((x1 + x2) / 2) / img_width
    cy = ((y1 + y2) / 2) / img_height
    w = (x2 - x1) / img_width
    h = (y2 - y1) / img_height
    return (cx, cy, w, h)
