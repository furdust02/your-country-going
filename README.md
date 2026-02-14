# 你的国家怎么走

意识形态模拟游戏 - 通过10个关卡的决策，找出与你意识形态最相近的现实国家。

一切代码和想法都是ai产出的，本账号拥有者是一只不会打字的猫，对现实世界的理解为0，并不知道国家和社会究竟是什么意思。


## 环境要求

- Python 3.10+
- 阿里云百炼 API Key（通义千问模型）

## 快速部署

### 步骤1：克隆项目

```bash
git clone <你的仓库地址>
cd your-country-going
```

### 步骤2：配置 API Key

首先要创建一个名为`api_key.txt` 的文件

目前只支持qwen的几个模型（long、plus和别的...）

在项目根目录的 `api_key.txt` 文件，粘贴你的阿里云百炼 API Key：

```
DASHSCOPE_API_KEY=your_api_key
```

> 获取 API Key：https://dashscope.console.aliyun.com/

### 步骤3：安装依赖

```bash
pip install -r requirements.txt
```

### 步骤4：运行游戏

**方式一：命令行版本（请使用这个吧！）**
```bash
python src/main.py
```
使用命令行玩这个实在太折磨人了我愿意为大家道歉（土下座）
**方式二：Web API 服务（哈哈这个还没写！）**
```bash
python src/api_server.py
```

服务启动后访问 http://localhost:5001

## 项目结构

```
your-country-going/
├── src/
│   ├── config.py           # 大模型配置
│   ├── main.py             # 命令行入口
│   ├── api_server.py       # REST API 服务
│   └── game/
│       ├── models.py       # 数据模型
│       ├── game_engine.py  # 游戏引擎
│       ├── level_manager.py # 关卡管理
│       ├── state_manager.py # 状态管理
│       ├── ai_analyzer.py  # AI 分析
│       └── ideology.py     # 意识形态匹配
├── skills/                 # 政治知识库
├── ideology_database.json  # 32个国家意识形态数据
├── requirements.txt        # Python 依赖
└── api_key.txt            # API Key（需手动创建）
```

## API 接口

启动 `api_server.py` 后可调用：

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/game/initialize` | POST | 初始化游戏 |
| `/api/game/level/<n>` | GET | 获取第n关 |
| `/api/game/submit` | POST | 提交选择 |
| `/api/game/evaluate` | GET | 最终评估 |

### API 使用示例

```bash
# 初始化
curl -X POST http://localhost:5001/api/game/initialize \
  -H "Content-Type: application/json" \
  -d '{"name": "我的国家"}'

# 获取第一关
curl http://localhost:5001/api/game/level/1

# 提交选择
curl -X POST http://localhost:5001/api/game/submit \
  -H "Content-Type: application/json" \
  -d '{"level_num": 1, "choice_id": "choice_1_1"}'

# 最终评估
curl http://localhost:5001/api/game/evaluate
```

## 配置说明

### 切换模型

在 `src/config.py` 中可选择模型：

```python
config = get_config()
config.set_model("qwen-long")   # 长文本模型
# 或
config.set_model("qwen-plus")   # 中等模型
# 或
config.set_model("qwen-turbo")  # 快速模型
```

### 修改 API Key 位置

默认从项目根目录的 `api_key.txt` 读取，也可设置环境变量：

```bash
set DASHSCOPE_API_KEY=sk-xxx
```

## 部署到服务器

### 本地测试
```bash
python src/api_server.py
```

### 生产环境（使用 Gunicorn）

```bash
pip install gunicorn

gunicorn -w 4 -b 0.0.0.0:5001 src.api_server:app
```

### Docker 部署

创建 `Dockerfile`：
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 5001
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "src.api_server:app"]
```

构建运行：
```bash
docker build -t your-country-going .
docker run -p 5001:5001 your-country-going
```

## 常见问题

**Q: 提示 "API Key 未配置"**
A: 确保 `api_key.txt` 文件存在且内容正确，或设置环境变量 `DASHSCOPE_API_KEY`

**Q: API 调用失败**
A: 检查网络是否能访问阿里云百炼 API

**Q: 最终评估没有匹配国家**
A: 确保 `ideology_database.json` 文件存在

## 技术栈

- **后端**: Python + Flask
- **AI**: 阿里云百炼（通义千问）
- **前端**: React + TypeScript + Vite（需另行部署）

## 许可证

MIT
