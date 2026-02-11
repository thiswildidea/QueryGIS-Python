# QueryGIS

## 项目介绍

QueryGIS 是一个基于 Sanic 框架的 PostgreSQL Web 服务，用于处理大模型返回的 SQL 语句并执行查询，实现数据问答功能。项目主要用于 GIS 数据的查询和处理，通过大模型生成 SQL 语句，然后执行查询并返回结果。

## 功能特性

- **大模型 SQL 处理**：处理大模型返回的 SQL 语句并执行查询
- **PostgreSQL 连接**：连接 PostgreSQL 数据库并执行查询
- **RESTful API**：提供 RESTful API 接口，方便其他系统调用
- **健康检查**：提供健康检查接口，方便监控系统使用
- **环境变量配置**：支持通过环境变量配置数据库连接等参数
- **异步处理**：使用 Sanic 框架的异步特性，提高性能

## 技术栈

- **Python 3.10+**：编程语言
- **Sanic**：异步 Web 框架
- **SQLAlchemy**：ORM 框架
- **aiomysql**：异步 MySQL 驱动
- **requests**：HTTP 客户端
- **redis**：Redis 客户端
- **duckdb**：内存数据库
- **python-dotenv**：环境变量管理
- **pandas**：数据处理
- **sanic-json**：JSON 响应处理

## 项目结构

```
Sanic-Web/
├── querygis/            # 主包目录
│   ├── common/          # 通用工具类
│   │   ├── __init__.py
│   │   ├── date_util.py        # 日期工具类
│   │   ├── exception.py        # 异常类
│   │   ├── postgres_util.py    # PostgreSQL 工具类
│   │   ├── res_decorator.py    # 响应装饰器
│   │   └── route_utility.py    # 路由工具类
│   ├── config/          # 配置文件
│   │   ├── __init__.py
│   │   ├── load_env.py         # 环境变量加载
│   │   ├── logging.conf        # 日志配置
│   │   └── serv.py             # 服务配置
│   ├── constants/       # 常量定义
│   │   ├── __init__.py
│   │   └── code_enum.py        # 系统代码枚举
│   ├── controllers/     # 控制器
│   │   ├── __init__.py
│   │   └── db_chat_api.py      # 数据库聊天 API
│   ├── models/          # 数据模型
│   │   └── __init__.py
│   ├── services/        # 业务逻辑服务
│   │   ├── __init__.py
│   │   └── text2_sql_service.py # 文本转 SQL 服务
│   └── __init__.py
├── .env.dev             # 开发环境变量
├── .env.pro             # 生产环境变量
├── .env.test            # 测试环境变量
├── pyproject.toml       # 项目依赖配置
├── serv.py              # 主服务启动文件
└── README.md            # 项目文档
```

## 安装指南

### 前提条件

- Python 3.10+
- PostgreSQL 数据库
- Redis（可选）

### 安装步骤

1. **克隆项目**

```bash
git clone <项目地址>
cd Sanic-Web
```

2. **安装依赖**

```bash
# 使用 Poetry 安装依赖
poetry install

# 或者使用 pip 安装依赖
pip install -r requirements.txt
```

3. **配置环境变量**

复制 `.env.dev` 文件并修改配置：

```bash
cp .env.dev .env
# 编辑 .env 文件，配置数据库连接等参数
```

## 配置说明

### 环境变量配置

项目使用 `.env.*` 文件存储环境变量，根据不同环境使用不同的配置文件：

- `.env.dev`：开发环境
- `.env.pro`：生产环境
- `.env.test`：测试环境

### 主要配置项

```
# 数据库配置
PG_HOST=localhost
PG_PORT=5432
PG_USER=postgres
PG_PASSWORD=123qweasdzxc
PG_DATABASE=shdata

# Redis 配置（可选）
REDIS_HOST=localhost
REDIS_PORT=16379
REDIS_PASSWORD=difyai123456

# 服务配置
HOST=0.0.0.0
PORT=8080
WORKERS=2

# 环境配置
ENV=dev
```

## 使用说明

### 启动服务

```bash
# 使用 Poetry 启动服务
poetry run python serv.py

# 或者直接启动服务
python serv.py
```

服务默认在 `http://0.0.0.0:8080` 运行。

### 测试服务

可以使用 curl 或其他 HTTP 客户端测试服务：

```bash
# 测试健康检查接口
curl http://localhost:8080/health

# 测试 LLM 处理接口
curl -X POST http://localhost:8080/llm/process_llm_out \
  -F "llm_text=```json
{\"sql\": \"SELECT * FROM view_alarm_detail LIMIT 10\"}
```"
```

## API 文档

### 1. 健康检查接口

**URL**: `/health`
**方法**: `GET`
**描述**: 检查服务是否正常运行
**响应**: 
```json
{
  "status": "healthy",
  "service": "PostgreSQL Web Service"
}
```

### 2. LLM 处理接口

**URL**: `/llm/process_llm_out`
**方法**: `POST`
**描述**: 处理大模型返回的 SQL 语句并执行查询
**请求参数**: 
- `llm_text` (form-data): 大模型返回的文本，包含 SQL 语句
**响应**: 
```json
{
  "schema": [
    {
      "tableName": "view_alarm_detail",
      "schemaData": [
        {
          "column": "id",
          "comment": "ID"
        },
        {
          "column": "name",
          "comment": "名称"
        }
      ]
    }
  ],
  "llm": {
    "sql": "SELECT * FROM view_alarm_detail LIMIT 10"
  },
  "data": {
    "column": ["id", "name"],
    "result": [
      {"id": 1, "name": "测试1"},
      {"id": 2, "name": "测试2"}
    ]
  }
}
```

## 开发指南

### 代码风格

项目使用 Black 进行代码格式化，确保代码风格一致。

### 调试模式

在开发环境中，可以设置 `ENV=dev` 来启用调试模式，获取更详细的日志信息。

### 测试

项目使用 pytest 进行测试，可以运行以下命令执行测试：

```bash
pytest
```

## 部署指南

### 生产环境部署

1. **配置环境变量**：复制 `.env.pro` 文件并修改配置
2. **设置环境**：设置 `ENV=pro`
3. **启动服务**：使用 `python serv.py` 启动服务

### Docker 部署（可选）

可以使用 Docker 容器化部署项目：

1. **创建 Dockerfile**

```Dockerfile
FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install poetry
RUN poetry install

EXPOSE 8080

CMD ["poetry", "run", "python", "serv.py"]
```

2. **构建镜像**

```bash
docker build -t querygis .
```

3. **运行容器**

```bash
docker run -d --name querygis -p 8080:8080 --env-file .env.pro querygis
```

## 常见问题

### 1. 数据库连接失败

**解决方案**：检查环境变量中的数据库连接配置是否正确，确保 PostgreSQL 数据库服务正在运行。

### 2. LLM 处理接口返回错误

**解决方案**：检查请求参数是否正确，确保 `llm_text` 包含有效的 SQL 语句，并且数据库中存在对应的表。

### 3. 服务启动失败

**解决方案**：检查端口是否被占用，确保环境变量配置正确，查看日志文件获取详细错误信息。

## 许可证

[MIT License](LICENSE)

## 联系方式

- 作者: lihuan
- 邮箱: 343397495@qq.com
