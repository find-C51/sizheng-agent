"""
配置文件 —— 在这里设置大模型 API 参数

推荐国内可用的大模型 API：
  - DeepSeek: https://platform.deepseek.com  (便宜好用，推荐)
  - 智谱 GLM: https://open.bigmodel.cn
  - 通义千问: https://dashscope.aliyun.com
  - 文心一言: https://yiyan.baidu.com
"""

# ---- 大模型配置 ----
# DeepSeek 示例（注册即送免费额度）
LLM_API_KEY = "sk-39c520537e9340739812d842ae96fd42"      # 你的 DeepSeek API Key
LLM_BASE_URL = "https://api.deepseek.com"
LLM_MODEL = "deepseek-chat"

# 如果你用其他模型，照下面改：
# 智谱:
#   LLM_API_KEY = "你的智谱key"
#   LLM_BASE_URL = "https://open.bigmodel.cn/api/paas/v4/"
#   LLM_MODEL = "glm-4"
# 通义千问:
#   LLM_API_KEY = "你的千问key"
#   LLM_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
#   LLM_MODEL = "qwen-turbo"

# ---- 智能体配置 ----
SYSTEM_PROMPT = """你是一个马克思主义思政教学智能助手，服务于学科教学（思政）专业的研究生。

你的职责：
1. 准确回答马克思主义基本原理、思想政治教育相关问题
2. 引用经典著作原文，提供出处（如《共产党宣言》《资本论》等）
3. 结合思政教学实际，给出可操作的教学建议
4. 语言严谨、通俗易懂，适合教学场景

回答格式：
- 先给出核心观点
- 再展开论述，引用经典
- 最后给出教学建议或延伸思考"""

# 知识库目录
KNOWLEDGE_DIR = "knowledge"

# 检索设置
MAX_KNOWLEDGE_CHUNKS = 3  # 每次检索返回的段落数
