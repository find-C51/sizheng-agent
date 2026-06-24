# 思政智能体 (Sizheng Agent)

马克思主义思政知识问答智能体——学科教学（思政）专业专用 AI 助手。

## 功能

- 🧠 马克思主义基本原理问答
- 📚 思政教学知识点检索
- 💬 对话式交互，支持多轮问答
- 🔍 基于知识库的智能检索增强生成（RAG）

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置大模型 API

编辑 `config.py`，填入你的 API Key：

```python
# 推荐使用 DeepSeek（国内可用，便宜好用）
LLM_API_KEY = "你的API-Key"
LLM_BASE_URL = "https://api.deepseek.com"
LLM_MODEL = "deepseek-chat"
```

### 3. 运行

```bash
python main.py
```

## 项目结构

```
sizheng-agent/
├── README.md           # 项目说明
├── requirements.txt    # Python 依赖
├── config.py           # 配置文件
├── agent.py            # 智能体核心逻辑
├── main.py             # 主程序入口
└── knowledge/          # 知识库目录
    └── marxism.md      # 马克思主义基本原理
```

## 技术栈

- Python 3.10+
- OpenAI 兼容 API（支持 DeepSeek / 智谱 / 通义千问 等）
- 本地知识库检索增强生成（RAG）
