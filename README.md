# YOLO 训练与验证平台

**中文** | [English](README_EN.md)

## 项目概述

基于 DJI AI on-boarding 标准化工程思路开发的 YOLO 目标检测算法训练与验证平台。

- **名称**: YOLO Training Platform
- **版本**: v1.0.0 MVP
- **作者**: hanson
- **组织**: DJI
- **目标**: 支持 Windows 客户端控制 + Linux 物理机远程训练的完整闭环

## 核心架构

### 设计理念
- **Windows 客户端**: 完整的控制面、数据管理面、验证面
- **Linux 物理机**: 纯粹的算力执行节点（环境已完成部署，不可变更）

### 技术栈
- **UI 框架**: PySide6
- **数据库**: SQLite
- **SSH/SFTP**: Paramiko
- **YOLO**: Ultralytics (8.1.0)
- **图像处理**: OpenCV, Pillow
- **可视化**: Matplotlib

## 当前功能（MVP 阶段）

### ✅ 已完成
1. **项目管理**
   - 创建项目
   - 项目列表展示
   - 项目归档
   - 项目目录结构自动创建

2. **数据库架构**
   - SQLite 数据库初始化
   - 完整的表结构设计
   - 数据访问层（Repository）

3. **基础 UI**
   - 主窗口框架
   - 项目列表页面
   - 菜单栏和状态栏

### 🚧 开发中
1. **类目管理** - 下一步实现
2. **数据导入与标注** - 规划中
3. **训练节点管理** - 规划中
4. **训练任务编排** - 规划中

### 📋 待实现
- [ ] 数据导入（图像批量导入、去重）
- [ ] Bbox 标注工具
- [ ] 数据集划分（train/val/test）
- [ ] YOLO 格式导出
- [ ] 训练节点管理
- [ ] 5 层连接校验
- [ ] 远程训练任务下发
- [ ] 实时日志监控
- [ ] 训练产物同步
- [ ] 视频验证
- [ ] 精度计算
- [ ] Badcase 管理

## 目录结构

```
YOLOTrainingPlatform/
├── src/                      # 源码目录
│   ├── ui/                   # UI 层
│   │   ├── pages/            # 页面组件
│   │   ├── widgets/          # 通用组件
│   │   └── dialogs/          # 对话框
│   ├── services/             # 业务逻辑层
│   ├── core/                 # 核心功能层
│   ├── models/               # 数据模型层
│   ├── repositories/         # 数据访问层
│   ├── workers/              # 后台线程工作器
│   ├── utils/                # 工具函数层
│   ├── config/               # 配置文件
│   ├── main.py               # 应用入口
│   └── app.py                # 主窗口
├── workspace/                # 工作空间
│   ├── projects/             # 项目目录
│   ├── models/               # 模型仓库
│   ├── logs/                 # 日志目录
│   ├── temp/                 # 临时文件
│   └── db/                   # 数据库文件
├── reports/                  # 报告输出
├── resources/                # 资源文件
├── config.yaml               # 全局配置
├── requirements.txt          # Python 依赖
├── run.sh                    # 启动脚本
└── README.md                 # 本文档
```

## 快速开始

### 方式 1: 使用 Windows 安装程序（推荐）

**适用于**: Windows 10/11 用户，无需安装 Python

1. **下载安装程序**
   - `YOLOPlatform_Setup_1.0.0.exe`

2. **运行安装**
   - 双击安装程序
   - 按照向导完成安装
   - 默认安装到 `C:\Program Files\YOLO Training Platform\`

3. **启动应用**
   - 从开始菜单启动
   - 或双击桌面快捷方式

4. **首次使用**
   - 点击"新建项目"创建第一个项目
   - 输入项目名称和描述
   - 系统会自动创建项目目录结构

### 方式 2: 从源码运行（开发者）

**适用于**: 需要修改代码或在 Linux/Mac 上运行

#### 环境要求
- Python 3.8+
- Linux 系统（或 WSL）/ macOS
- 显示服务器（用于 GUI）

#### 安装依赖

```bash
cd /home/user/YOLOTrainingPlatform

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

#### 运行应用

```bash
# 方式 1: 使用启动脚本（Linux/Mac）
./run.sh

# 方式 2: 直接运行
source venv/bin/activate
python3 src/main.py
```

### 方式 3: 构建 Windows 可执行文件

**适用于**: 需要分发给其他用户

详细说明请查看 [BUILD_GUIDE.md](BUILD_GUIDE.md)

#### 快速构建

```bash
# 一键构建（包含可执行文件和安装程序）
python build_all.py

# 或分步构建
python build_exe.py          # 构建可执行文件
python build_installer.py    # 构建安装程序（需要 Inno Setup）
```

#### 构建产物

- **可执行文件**: `dist/YOLOPlatform/YOLOPlatform.exe`
- **安装程序**: `installer_output/YOLOPlatform_Setup_1.0.0.exe`

## 数据模型

### 核心表
- **projects**: 项目管理
- **categories**: 类目管理（最多 10 类）
- **images**: 图像管理
- **annotations**: 标注数据
- **datasets**: 数据集版本
- **dataset_splits**: 数据集划分明细
- **training_nodes**: 训练节点
- **training_jobs**: 训练任务
- **model_versions**: 模型版本
- **validations**: 验证记录
- **badcases**: Badcase 管理

## 配置说明

### config.yaml

主要配置项：
- **app**: 应用基本信息
- **workspace**: 工作空间路径
- **database**: 数据库配置
- **yolo**: YOLO 相关配置（支持模型、最大类别数等）
- **training**: 训练默认参数
- **validation**: 验证默认参数
- **ssh**: SSH 连接配置
- **ui**: UI 界面配置

## 开发进度

### Phase 1: MVP (当前阶段)
- [x] 项目基础框架
- [x] 数据库设计与初始化
- [x] 项目管理基本功能
- [ ] 类目管理
- [ ] 数据导入与去重
- [ ] Bbox 标注工具
- [ ] 数据集划分与导出
- [ ] 训练节点管理
- [ ] 简化连接校验
- [ ] 基础训练任务

### Phase 2: 完整验证能力（规划中）
- [ ] 5 层连接校验
- [ ] 视频验证
- [ ] 精度计算
- [ ] Badcase 管理
- [ ] 报告生成

### Phase 3: 高级特性（规划中）
- [ ] 高级标注功能
- [ ] 数据增强预览
- [ ] 多节点支持
- [ ] 版本追溯
- [ ] 数据统计看板

## 技术特性

### 1. 5 层连接校验（设计完成）
- **Layer 1**: 网络层（TCP 连接、延迟）
- **Layer 2**: 认证层（SSH 登录、权限）
- **Layer 3**: 环境层（Python、PyTorch、YOLO）
- **Layer 4**: 资源层（GPU、磁盘、内存）
- **Layer 5**: 任务层（目录创建、脚本执行）

### 2. 数据集防泄漏
- 视频维度划分（避免同一视频帧分散）
- MD5 去重
- 划分元数据记录

### 3. 完整训练闭环
- 数据 → 标注 → 训练 → 验证 → Badcase 回流

## 日志

日志文件位置：
- **应用日志**: `workspace/logs/app.log`
- **训练日志**: `workspace/logs/training/{job_id}/train.log`
- **SSH 日志**: `workspace/logs/ssh.log`

## 故障排除

### 1. 数据库初始化失败
- 检查 `workspace/db/` 目录权限
- 删除 `platform.db` 重新启动

### 2. UI 无法显示
- 确保已安装显示服务器
- 检查 PySide6 是否正确安装：`pip list | grep PySide6`

### 3. 虚拟环境问题
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 贡献指南

本项目为 DJI 内部工具，当前由 hanson 独立开发维护。

## 许可证

内部项目，未开源。

---

**最后更新**: 2026-04-09  
**版本**: v1.0.0 MVP

## GitHub 仓库

**仓库地址**: https://github.com/steven771806612-sys/YOLO-training-platform  
**版本标签**: v1.0.0  
**克隆命令**:
```bash
git clone https://github.com/steven771806612-sys/YOLO-training-platform.git
```

## 联系方式

**开发者**: hanson  
**组织**: DJI  
**邮箱**: hanson@dji.com  
**项目状态**: 🟢 Active Development

## 统计数据

```
分支:          main
提交数:        11
标签:          v1.0.0
Python 文件:   35 个
代码行数:      2,206 行
文档文件:      12 份
测试覆盖率:    74%
```

## 相关文档

- [快速启动指南](QUICKSTART.md)
- [构建指南](BUILD_GUIDE.md)
- [开发状态](DEVELOPMENT_STATUS.md)
- [项目总结](PROJECT_SUMMARY.md)
- [进度看板](PROGRESS_DASHBOARD.md)
- [环境兼容性说明](环境兼容性说明.md)
- [部署指南](DEPLOYMENT_PACKAGE_README.md)

---

**感谢使用 YOLO 训练与验证平台！**
