# Madagascar Tools REST API

一个简洁高效的REST API服务器，用于调用马达加斯加地震数据处理工具。

## 特性

- 🚀 基于FastAPI的高性能REST API
- 🔒 安全限制：只允许执行sf*开头的马达加斯加工具
- 📝 完整的API文档（自动生成）
- ⚡ 单工具执行，参数灵活配置
- 📁 文件管理功能
- ⏱️ 执行时间统计
- 🏗️ 简洁的模块化架构

## 项目结构

```
m8r_workspace/
├── main.py              # 🚀 项目启动入口
├── server/              # 🏗️ 服务器模块
│   ├── app.py           # FastAPI应用初始化
│   ├── config.py        # 配置管理
│   ├── schemas.py       # 数据模型定义
│   ├── routers/         # API路由层
│   │   ├── __init__.py
│   │   ├── tools.py     # 工具执行路由
│   │   └── files.py     # 文件管理路由
│   ├── services/        # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── madagascar.py # 马达加斯加工具服务
│   │   └── file.py       # 文件管理服务
│   └── requirements.txt  # 依赖管理
├── data/                # 数据目录
├── results/             # 结果输出目录
└── README.md           # 项目文档
```

## 安装

1. 进入项目目录：
```bash
cd m8r_workspace
```

2. 安装依赖：
```bash
pip install -r server/requirements.txt
```

3. 确保系统中已安装马达加斯加软件包（sf*工具可用）

## 启动服务器

```bash
python main.py
```

服务器将在 `http://127.0.0.1:8000` 启动。

访问 `http://127.0.0.1:8000/docs` 查看自动生成的API文档。

## 环境变量配置

可以通过环境变量自定义配置：

```bash
export HOST=0.0.0.0
export PORT=8080
export COMMAND_TIMEOUT=300
export RELOAD=false
python main.py
```

支持的环境变量：
- `HOST`: 服务器地址，默认 `127.0.0.1`
- `PORT`: 服务器端口，默认 `8000`
- `RELOAD`: 开发模式自动重载，默认 `true`
- `COMMAND_TIMEOUT`: 命令执行超时时间（秒），默认 `120`

## API 接口

### 1. 执行工具

**POST** `/tools/execute`

```json
{
  "tool_name": "sfspike",
  "parameters": {
    "n1": 100,
    "d1": 0.004,
    "o1": 0,
    "k1": 50
  },
  "input_file": "input.rsf",
  "output_file": "output.rsf"
}
```

### 2. 列出可用工具

**GET** `/tools/available`

### 3. 列出文件

**GET** `/files?directory=.&pattern=*.rsf`

### 4. 获取状态

**GET** `/status`

## 使用示例

### curl命令

```bash
# 执行工具
curl -X POST "http://127.0.0.1:8000/tools/execute" \
     -H "Content-Type: application/json" \
     -d '{
       "tool_name": "sfspike",
       "parameters": {"n1": 100, "d1": 0.004, "k1": 50},
       "output_file": "spike.rsf"
     }'

# 列出文件
curl "http://127.0.0.1:8000/files?pattern=*.rsf"
```

### Python客户端

```python
import requests

# 执行工具
response = requests.post("http://127.0.0.1:8000/tools/execute", json={
    "tool_name": "sfspike",
    "parameters": {
        "n1": 100,
        "d1": 0.004,
        "k1": 50
    },
    "output_file": "spike.rsf"
})

result = response.json()
print(f"状态: {result['status']}")
print(f"执行时间: {result['execution_time']} 秒")
```

## 架构说明

### 设计理念
- **简洁优先**: 去除复杂的pipeline功能，专注单工具执行
- **模块分离**: 配置、路由、服务、数据模型各司其职
- **依赖注入**: 使用FastAPI的依赖注入系统便于测试
- **类型安全**: 使用Pydantic进行数据验证和类型检查

### 核心模块
- **main.py**: 项目启动入口，位于根目录
- **schemas.py**: 数据模型定义，直接放在server目录下
- **routers/**: API路由处理，按功能分离
- **services/**: 业务逻辑层，处理具体操作

## 安全说明

- 只允许执行以 `sf` 开头的马达加斯加工具
- 命令执行有超时限制（默认2分钟）
- 在配置的工作目录中执行命令
- 严格的输入验证和参数检查

## 响应格式

工具执行响应格式：

```json
{
  "status": "success|error",
  "stdout": "标准输出",
  "stderr": "标准错误输出",
  "returncode": 0,
  "command_executed": "实际执行的命令",
  "execution_time": 1.234,
  "error": "错误信息（如果有）"
}
```

## 错误处理

- 400: 参数错误或非sf*工具
- 404: 目录不存在
- 408: 命令执行超时
- 500: 服务器内部错误

## 开发和扩展

### 添加新功能
1. 在 `schemas.py` 中定义数据模型
2. 在 `services/` 中实现业务逻辑
3. 在 `routers/` 中添加路由处理
4. 在 `app.py` 中注册路由

### 快速测试
```bash
# 启动服务器
python main.py

# 测试API
curl http://127.0.0.1:8000/status
``` 

## 马达加斯加工具示例

常用的马达加斯加工具：
- `sfspike`: 生成脉冲数据
- `sfnoise`: 添加噪声
- `sfbandpass`: 带通滤波
- `sfwindow`: 数据窗口化
- `sfgrey`: 灰度显示
- `sftransp`: 数据转置

更多工具请查看马达加斯加官方文档。 