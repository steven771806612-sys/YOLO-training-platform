#!/bin/bash
# YOLO 训练平台启动脚本

cd "$(dirname "$0")"

echo "正在启动 YOLO 训练平台..."

# 检查 Python 版本
python3 --version

# 检查依赖
if [ ! -d "venv" ]; then
    echo "虚拟环境不存在,请先运行: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# 激活虚拟环境
source venv/bin/activate

# 运行应用
python3 src/main.py
