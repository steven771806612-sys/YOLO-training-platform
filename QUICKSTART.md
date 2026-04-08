# YOLO 训练平台快速启动指南

## 🚀 5 分钟快速开始

### 前提条件
- Python 3.8 或更高版本
- Linux 系统（或 WSL2）
- 至少 2GB 可用磁盘空间

### 步骤 1: 克隆或下载项目
```bash
# 如果已经在 /home/user/YOLOTrainingPlatform 目录，跳过此步
cd /home/user/YOLOTrainingPlatform
```

### 步骤 2: 创建虚拟环境
```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 确认 Python 版本
python --version  # 应该显示 Python 3.8+
```

### 步骤 3: 安装依赖
```bash
# 安装所有依赖（可能需要几分钟）
pip install -r requirements.txt

# 验证关键依赖
pip list | grep -E "PySide6|paramiko|ultralytics|opencv"
```

### 步骤 4: 运行测试（可选但推荐）
```bash
# 运行基础功能测试
python test_basic.py

# 如果看到 "✓ 所有测试通过!" 说明安装成功
```

### 步骤 5: 启动应用
```bash
# 方式 1: 使用启动脚本
./run.sh

# 方式 2: 直接运行（需先激活虚拟环境）
source venv/bin/activate
python src/main.py
```

## 📱 首次使用

### 创建第一个项目
1. 应用启动后，主窗口显示 "项目管理" 标签页
2. 点击 **"新建项目"** 按钮
3. 输入项目名称，例如：`DJI_无人机检测`
4. 输入项目描述（可选），例如：`用于检测无人机、人员、车辆等目标`
5. 点击 **"确定"**

项目创建成功后会自动：
- 生成唯一的项目 ID
- 在 `workspace/projects/` 下创建项目目录
- 创建所有必要的子目录结构
- 在数据库中保存项目信息

### 查看项目
- 项目列表表格会显示所有活跃项目
- 双击项目行可打开项目详情（功能开发中）

### 归档项目
- 选中项目行
- 点击 **"删除项目"** 按钮
- 确认后项目会被归档（不删除本地文件）

## 📂 工作空间结构

创建项目后，工作空间结构如下：
```
workspace/
├── projects/
│   └── proj_20260408_001/    # 项目目录
│       ├── images/
│       │   ├── raw/          # 原始图像
│       │   └── extracted/    # 视频拆帧图像
│       ├── videos/           # 原始视频（可选）
│       ├── annotations/
│       │   ├── raw/          # JSON 标注
│       │   └── yolo/         # YOLO 格式标注
│       ├── datasets/         # 导出的数据集
│       ├── training_jobs/    # 训练任务
│       ├── validation/       # 验证结果
│       └── badcases/         # Badcase 管理
├── models/
│   ├── pretrained/           # 预训练模型
│   └── trained/              # 已训练模型
├── logs/
│   ├── app.log               # 应用日志
│   └── training/             # 训练日志
└── db/
    └── platform.db           # SQLite 数据库
```

## 🔍 常见问题

### Q1: 虚拟环境激活后，提示找不到 python 命令？
```bash
# 使用 python3 代替
python3 src/main.py
```

### Q2: 安装依赖时报错？
```bash
# 尝试升级 pip
pip install --upgrade pip

# 然后重新安装
pip install -r requirements.txt
```

### Q3: 无法启动 GUI 应用？
```bash
# 检查是否有 X11 显示服务器
echo $DISPLAY

# 如果为空，需要配置显示服务器
# 对于 WSL2，安装 VcXsrv 或 X410
```

### Q4: 数据库初始化失败？
```bash
# 删除旧数据库重试
rm workspace/db/platform.db

# 重新运行测试
python test_basic.py
```

### Q5: 日志文件在哪里？
```bash
# 应用日志
cat workspace/logs/app.log

# 测试日志
cat workspace/logs/test.log
```

## 🎯 下一步操作

### 当前可用功能
- ✅ 创建和管理项目
- ✅ 查看项目列表
- ✅ 归档项目

### 即将推出的功能
- 🚧 类目管理（添加/编辑/删除类别）
- 🚧 数据导入（图像批量导入）
- 🚧 Bbox 标注工具
- 🚧 数据集划分和导出
- 🚧 训练节点管理
- 🚧 远程训练任务

## 📚 学习资源

- **完整文档**: 查看 `README.md`
- **开发状态**: 查看 `DEVELOPMENT_STATUS.md`
- **代码测试**: 运行 `python test_basic.py`

## 💡 提示

1. **定期备份数据库**
   ```bash
   cp workspace/db/platform.db workspace/db/platform.db.backup
   ```

2. **查看实时日志**
   ```bash
   tail -f workspace/logs/app.log
   ```

3. **检查项目文件**
   ```bash
   ls -lh workspace/projects/
   ```

4. **Git 版本控制**
   ```bash
   cd /home/user/YOLOTrainingPlatform
   git status
   git log --oneline
   ```

## 🆘 获取帮助

- 查看日志文件排查问题
- 运行测试脚本验证环境
- 查看源代码中的文档字符串

---

**祝使用愉快！**

如有问题，请联系：hanson@dji.com
