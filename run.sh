#!/bin/bash
# FastAPI 快速启动脚本 (Linux/Mac)

echo "启动 FastAPI 应用..."
echo ""

# 检查是否安装了依赖
if ! python -c "import fastapi" 2>/dev/null; then
    echo "[警告] 未检测到 FastAPI，正在安装依赖..."
    pip install -e .
    echo ""
fi

echo "应用启动中..."
echo "API文档: http://localhost:8000/docs"
echo "健康检查: http://localhost:8000/health"
echo ""
echo "按 Ctrl+C 停止应用"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

