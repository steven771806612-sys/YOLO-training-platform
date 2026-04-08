"""常量定义"""

# 训练任务状态
class TrainingStatus:
    CREATED = "created"
    UPLOADING = "uploading"
    UPLOAD_FAILED = "upload_failed"
    READY = "ready"
    TRAINING = "training"
    COMPLETED = "completed"
    TRAINING_FAILED = "training_failed"
    DOWNLOADED = "downloaded"
    VALIDATED = "validated"
    CANCELLED = "cancelled"


# 节点连接状态
class NodeStatus:
    READY = "READY"
    WARN = "WARN"
    BLOCKED = "BLOCKED"
    UNKNOWN = "unknown"


# 验证状态
class ValidationStatus:
    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"
    SKIP = "skip"
    ERROR = "error"


# 数据集划分类型
class SplitType:
    TRAIN = "train"
    VAL = "val"
    TEST = "test"


# 数据划分策略
class SplitStrategy:
    RANDOM = "random"
    VIDEO_AWARE = "video_aware"
    STRATIFIED = "stratified"
    TIME_SERIES = "time_series"


# 错误类型
class ErrorType:
    FALSE_NEGATIVE = "false_negative"  # 漏检
    FALSE_POSITIVE = "false_positive"  # 误检
    MISCLASSIFICATION = "misclassification"  # 错分类


# 图像来源类型
class ImageSourceType:
    RAW = "raw"  # 原始导入
    EXTRACTED = "extracted"  # 视频拆帧


# YOLO 模型列表
YOLO_MODELS = [
    "yolov8n",
    "yolov8s",
    "yolov8m",
    "yolov8l"
]

# 最大类别数
MAX_CATEGORIES = 10

# 默认类别颜色
DEFAULT_COLORS = [
    "#FF0000",  # 红色
    "#00FF00",  # 绿色
    "#0000FF",  # 蓝色
    "#FFFF00",  # 黄色
    "#FF00FF",  # 品红
    "#00FFFF",  # 青色
    "#FFA500",  # 橙色
    "#800080",  # 紫色
    "#FFC0CB",  # 粉色
    "#A52A2A",  # 棕色
]

# SSH 连接校验层级
VALIDATION_LAYERS = [
    "network",
    "auth",
    "environment",
    "resource",
    "task"
]

# 日志级别
LOG_LEVEL = "INFO"
