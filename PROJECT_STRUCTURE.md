# FastAPI 项目结构说明

## 架构设计

本项目采用**功能模块化**架构，所有业务功能模块统一放在 `app/packages/` 目录下。

## 目录结构详解

### 核心目录

```
app/
├── main.py              # 应用入口，FastAPI实例创建和配置
├── core/                # 核心功能和配置
│   ├── config.py        # 应用配置（环境变量、设置）
│   ├── security.py      # 安全功能（JWT、密码哈希）
│   └── database.py      # 数据库配置和连接
└── middleware/          # 全局中间件
    └── request_size.py  # 请求大小限制中间件
```

### 功能模块目录

```
app/packages/            # 所有功能模块的容器
├── items/              # 物品管理模块（示例）
│   ├── __init__.py     # 导出router
│   ├── router.py       # API路由定义
│   ├── schemas.py      # Pydantic数据模型
│   ├── models.py       # 数据库ORM模型
│   └── service.py      # 业务逻辑层
└── users/              # 用户管理模块（示例）
    ├── __init__.py
    ├── router.py
    ├── schemas.py
    ├── models.py
    └── service.py
```

## 模块结构说明

每个功能模块遵循相同的结构：

### 1. `__init__.py`
导出模块的router，方便在main.py中导入：
```python
from app.packages.items.router import router
__all__ = ["router"]
```

### 2. `router.py`
定义API端点和路由：
- 使用 `APIRouter` 创建路由
- 定义prefix和tags
- 实现CRUD操作的端点
- 调用service层处理业务逻辑

### 3. `schemas.py`
定义Pydantic数据模型：
- `Base`: 基础模型，包含共享字段
- `Create`: 创建时的输入模型
- `Update`: 更新时的输入模型（字段可选）
- `Response`: 响应模型（包含ID等）
- `InDB`: 数据库模型（包含敏感字段）

### 4. `models.py`
定义数据库ORM模型：
- 使用SQLAlchemy、Tortoise ORM或SQLModel
- 定义表结构和字段
- 定义关系和约束

### 5. `service.py`
业务逻辑层：
- 封装数据库操作
- 实现业务规则
- 处理复杂逻辑
- 可以被多个router复用

## 数据流向

```
请求 → Router → Service → Database
                    ↓
响应 ← Router ← Service ← Database
```

1. **Router层**: 接收HTTP请求，验证输入，调用Service
2. **Service层**: 处理业务逻辑，操作数据库
3. **Models层**: 定义数据结构和数据库映射
4. **Schemas层**: 定义API输入输出格式

## 添加新模块

### 步骤1: 创建模块目录
```bash
mkdir app/packages/products
```

### 步骤2: 创建模块文件
```bash
# 在 app/packages/products/ 下创建：
- __init__.py
- router.py
- schemas.py
- models.py
- service.py
```

### 步骤3: 实现模块功能
参考 `app/packages/items/` 的实现

### 步骤4: 注册路由
在 `app/main.py` 中：
```python
from app.packages.products import router as products_router
app.include_router(products_router, prefix=settings.API_V1_PREFIX)
```

## 最佳实践

### 1. 保持模块独立
- 每个模块应该是自包含的
- 避免模块间直接依赖
- 共享功能放在 `core/` 目录

### 2. 使用依赖注入
```python
from fastapi import Depends

def get_service():
    return ItemService()

@router.get("/")
async def read_items(service: ItemService = Depends(get_service)):
    return service.get_items()
```

### 3. 分层清晰
- Router: 只处理HTTP相关逻辑
- Service: 只处理业务逻辑
- Models: 只定义数据结构

### 4. 错误处理
- 在Service层抛出自定义异常
- 在Router层捕获并转换为HTTP异常

### 5. 测试
为每个模块创建对应的测试文件：
```
tests/
├── test_items.py
├── test_users.py
└── test_products.py
```

## 配置管理

所有配置集中在 `app/core/config.py`：
- 使用 `pydantic-settings` 管理环境变量
- 支持 `.env` 文件
- 类型安全的配置访问

## 中间件

全局中间件放在 `app/middleware/`：
- 请求日志
- 认证检查
- 请求大小限制
- CORS配置（在main.py中）

## 静态文件

静态文件放在项目根目录的 `static/` 文件夹：
- Swagger UI资源
- 前端资源（如果需要）
- 上传的文件

## 测试

测试文件放在 `tests/` 目录：
- 使用 pytest
- 使用 TestClient 测试API
- 使用 conftest.py 定义fixtures

## 总结

这种架构的优势：
- ✅ **模块化**: 功能独立，易于维护
- ✅ **可扩展**: 添加新功能只需添加新模块
- ✅ **清晰**: 职责分明，代码组织清晰
- ✅ **可测试**: 每个层次都可以独立测试
- ✅ **团队协作**: 不同成员可以独立开发不同模块

