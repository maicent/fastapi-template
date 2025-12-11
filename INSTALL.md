# 快速安装指南

## 1. 安装依赖

### 使用 pip 安装

```bash
# 安装基本依赖
pip install -e .

# 或者安装包含开发工具的依赖
pip install -e ".[dev]"
```

### 使用 uv (推荐，更快)

```bash
# 如果还没有安装 uv
pip install uv

# 使用 uv 安装依赖
uv pip install -e .
```

## 2. 配置环境变量

```bash
# 复制环境变量示例文件
copy .env.example .env

# 使用编辑器修改 .env 文件中的配置
notepad .env
```

**重要配置项：**
- `SECRET_KEY`: 生产环境请务必更改为安全的随机密钥
- `DATABASE_URL`: 数据库连接字符串
- `CORS_ORIGINS`: 生产环境应该限制允许的源

## 3. 运行应用

```bash
# 方式1: 使用 uvicorn 直接运行（推荐）
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 方式2: 使用 Python 模块运行
python -m app.main

# 方式3: 直接运行主文件
python app/main.py
```

## 4. 访问应用

应用启动后，访问以下地址：

- **API文档 (Swagger UI)**: http://localhost:8000/docs
- **API文档 (ReDoc)**: http://localhost:8000/redoc
- **健康检查**: http://localhost:8000/health
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 5. 运行测试

```bash
# 安装开发依赖（如果还没有）
pip install -e ".[dev]"

# 运行所有测试
pytest

# 运行测试并显示覆盖率
pytest --cov=app tests/

# 运行特定测试文件
pytest tests/test_main.py -v
```

## 6. 代码格式化和检查

```bash
# 使用 Black 格式化代码
black app/ tests/

# 使用 Ruff 进行代码检查
ruff check app/ tests/

# 自动修复可修复的问题
ruff check --fix app/ tests/
```

## 常见问题

### Q: 导入错误 "No module named 'app'"

A: 确保在项目根目录下运行命令，并且已经安装了项目：
```bash
pip install -e .
```

### Q: 如何添加新的功能模块？

A: 
1. 在 `app/packages/` 下创建新目录，如 `app/packages/products/`
2. 复制 `app/packages/items/` 的文件结构
3. 在 `app/main.py` 中注册新模块的路由

### Q: 静态文件404错误

A: 如果需要自定义Swagger UI样式，需要下载对应的静态文件到 `static/` 目录。

### Q: 数据库连接错误

A: 检查 `.env` 文件中的 `DATABASE_URL` 配置是否正确。

## 下一步

- 查看 `README.md` 了解项目结构
- 在 `app/api/v1/endpoints/` 中添加新的API端点
- 在 `app/schemas/` 中定义数据模型
- 在 `app/models/` 中集成数据库ORM

