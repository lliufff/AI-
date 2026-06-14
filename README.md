# AI 作品集面试助手 — 后端应用

> 基于 FastAPI + SQLite 的 Python 后端服务

## 技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | 3.10+ | 运行环境 |
| FastAPI | 0.100+ | Web 框架 |
| SQLAlchemy | 2.0+ | ORM |
| SQLite | - | 开发数据库 |
| MiniMax API | - | AI 能力 |

## 项目结构

```
app/
├── main.py              # 应用入口
├── config.py            # 配置文件
├── database.py          # 数据库连接
├── requirements.txt     # 依赖清单
├── models/              # 数据模型
│   ├── __init__.py
│   ├── user.py
│   ├── product.py
│   ├── answer.py
│   └── interview.py
├── routes/              # API 路由
│   ├── __init__.py
│   ├── auth.py
│   ├── products.py
│   ├── answers.py
│   └── interviews.py
├── services/            # 业务逻辑
│   ├── __init__.py
│   ├── ai_service.py    # MiniMax AI 服务
│   ├── upload_service.py # 文件上传处理
│   └── answer_service.py # 答案生成服务
├── schemas/             # Pydantic 模型
│   ├── __init__.py
│   ├── user.py
│   ├── product.py
│   ├── answer.py
│   └── interview.py
└── utils/               # 工具函数
    ├── __init__.py
    └── security.py
```

## 快速开始

### 1. 安装依赖

```bash
cd app
pip install -r requirements.txt
```

### 2. 配置环境

```bash
cp .env.example .env
# 编辑 .env，填入 MiniMax API 地址和密钥
```

### 3. 启动服务

```bash
python main.py
# 或使用 uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

服务启动后访问：
- API 文档：http://localhost:8000/docs
- 健康检查：http://localhost:8000/health

## API 概览

| 模块 | 端点 | 说明 |
|------|------|------|
| 认证 | `/api/v1/auth/*` | 注册、登录、Token 管理 |
| 产品 | `/api/v1/products/*` | 产品上传、识别、查询 |
| 答案 | `/api/v1/answers/*` | 答案提纲生成、编辑 |
| 面试 | `/api/v1/interviews/*` | 模拟面试、报告查询 |

## 开发说明

### 添加新的 API 路由

1. 在 `schemas/` 中定义请求/响应模型
2. 在 `services/` 中编写业务逻辑
3. 在 `routes/` 中创建路由文件
4. 在 `main.py` 中注册路由

### 数据库迁移

```bash
# 创建迁移
alembic init alembic
alembic revision --autogenerate -m "add xxx table"

# 执行迁移
alembic upgrade head
```

## 环境变量

| 变量 | 必填 | 说明 |
|------|------|------|
| MINIMAX_API_URL | 是 | MiniMax 本地接口地址 |
| MINIMAX_API_KEY | 是 | MiniMax API 密钥 |
| DATABASE_URL | 否 | 数据库连接 URL，默认 SQLite |
| SECRET_KEY | 是 | JWT 密钥 |
| UPLOAD_DIR | 否 | 文件上传目录 |