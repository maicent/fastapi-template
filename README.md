# Flow API

FastAPI 项目模板

## 项目结构

本项目采用**功能模块化**架构，所有功能模块集中在 `packages` 目录中，每个模块包含自己的路由、模型、schemas和业务逻辑。

```
flow/
├── app/                      # 主应用目录
│   ├── __init__.py
│   ├── main.py              # 应用入口
│   ├── core/                # 核心配置和共享功能
│   │   ├── __init__.py
│   │   ├── config.py        # 应用配置
│   │   ├── security.py      # 安全相关（JWT、密码哈希）
│   │   └── database.py      # 数据库配置
│   ├── middleware/          # 全局中间件
│   │   ├── __init__.py
│   │   └── request_size.py  # 请求大小限制
│   └── packages/            # 功能模块包目录
│       ├── __init__.py
│       ├── items/           # 物品功能模块
│       │   ├── __init__.py
│       │   ├── router.py    # 路由和端点
│       │   ├── schemas.py   # Pydantic schemas
│       │   ├── models.py    # 数据库模型
│       │   └── service.py   # 业务逻辑
│       └── users/           # 用户功能模块
│           ├── __init__.py
│           ├── router.py    # 路由和端点
│           ├── schemas.py   # Pydantic schemas
│           ├── models.py    # 数据库模型
│           └── service.py   # 业务逻辑
├── tests/                   # 测试
│   ├── __init__.py
│   ├── conftest.py
│   └── test_main.py
├── static/                  # 静态文件
├── .env.example            # 环境变量示例
├── .gitignore              # Git忽略文件
├── pyproject.toml          # 项目配置和依赖
├── INSTALL.md              # 安装指南
├── run.bat                 # Windows启动脚本
├── run.sh                  # Linux/Mac启动脚本
└── README.md               # 项目说明

```

### 功能模块化架构说明

所有功能模块统一放在 `app/packages/` 目录下，每个模块（如 `items`、`users`）都是独立的，包含：

- **router.py**: API路由和端点定义
- **schemas.py**: Pydantic数据验证模型
- **models.py**: 数据库ORM模型（如SQLAlchemy）
- **service.py**: 业务逻辑层

这种结构的优势：
- ✅ 高内聚低耦合
- ✅ 功能模块集中管理
- ✅ 易于维护和扩展
- ✅ 团队协作更清晰
- ✅ 可以独立测试每个模块

## 快速开始

### 1. 安装依赖

```bash
# 使用 pip
pip install -e .

# 或者安装开发依赖
pip install -e ".[dev]"
```

### 2. 配置环境变量

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑 .env 文件，修改必要的配置
```

### 3. 运行应用

```bash
# 方式1: 使用 uvicorn 直接运行
uvicorn app.main:app --reload

# 方式2: 使用 python 运行
python -m app.main

# 方式3: 使用内置的启动脚本
python app/main.py
```

### 4. 访问文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/api/v1/openapi.json

## 主要功能

- ✅ FastAPI 框架
- ✅ Pydantic v2 数据验证
- ✅ 配置管理（环境变量）
- ✅ CORS 中间件
- ✅ 请求大小限制中间件
- ✅ JWT 认证（示例）
- ✅ 密码加密
- ✅ RESTful API 结构
- ✅ 应用生命周期管理
- ✅ 自定义 Swagger UI
- ✅ 健康检查端点
- ✅ 测试框架配置

## API 端点

### 健康检查
- `GET /` - 根路径
- `GET /health` - 健康检查

### 物品管理 (Items)
- `GET /api/v1/items/` - 获取物品列表
- `GET /api/v1/items/{item_id}` - 获取单个物品
- `POST /api/v1/items/` - 创建物品
- `PUT /api/v1/items/{item_id}` - 更新物品
- `DELETE /api/v1/items/{item_id}` - 删除物品

### 用户管理 (Users)
- `GET /api/v1/users/` - 获取用户列表
- `GET /api/v1/users/{user_id}` - 获取单个用户
- `POST /api/v1/users/` - 创建用户
- `PUT /api/v1/users/{user_id}` - 更新用户
- `DELETE /api/v1/users/{user_id}` - 删除用户

## 运行测试

```bash
# 运行所有测试
pytest

# 运行测试并显示覆盖率
pytest --cov=app

# 运行特定测试文件
pytest tests/test_main.py
```

## 开发说明

### 添加新的功能模块

1. 在 `app/packages/` 下创建新的功能模块目录，例如 `app/packages/products/`
2. 在模块中创建以下文件：
   - `__init__.py`: 导出router
   - `router.py`: 定义API路由
   - `schemas.py`: 定义Pydantic模型
   - `models.py`: 定义数据库模型（如果需要）
   - `service.py`: 定义业务逻辑
3. 在 `app/main.py` 中导入并注册路由：
   ```python
   from app.packages.products import router as products_router
   app.include_router(products_router, prefix=settings.API_V1_PREFIX)
   ```

### 数据库集成

每个功能模块都有自己的 `models.py` 文件用于定义ORM模型。

**集成SQLAlchemy示例：**

1. 在 `app/core/database.py` 中配置数据库连接
2. 在各模块的 `models.py` 中定义模型
3. 使用依赖注入在路由中获取数据库会话

支持的ORM：
- SQLAlchemy（推荐）
- Tortoise ORM
- SQLModel

### 中间件

在 `app/middleware/` 中添加自定义中间件，然后在 `app/main.py` 中注册。

## 部署

### 使用 Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install -e .

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 环境变量

生产环境请确保修改以下配置：
- `SECRET_KEY`: 使用强随机密钥
- `CORS_ORIGINS`: 限制允许的源
- `DATABASE_URL`: 配置生产数据库

## 许可证

MIT License

