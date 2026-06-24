"""
思政智能体核心 —— 基于大模型的马克思主文思政知识问答系统
"""

import os
import re
from openai import OpenAI
from config import (
    LLM_API_KEY, LLM_BASE_URL, LLM_MODEL,
    SYSTEM_PROMPT, KNOWLEDGE_DIR, MAX_KNOWLEDGE_CHUNKS
)


class SizhengAgent:
    """思政教学智能体"""

    def __init__(self):
        """初始化智能体：连接大模型 + 加载知识库"""
        # 连接大模型（OpenAI 兼容接口）
        self.client = OpenAI(
            api_key=LLM_API_KEY,
            base_url=LLM_BASE_URL
        )
        self.model = LLM_MODEL
        self.system_prompt = SYSTEM_PROMPT

        # 加载知识库
        self.knowledge_base = self._load_knowledge()

        # 对话历史
        self.history = []

    # ============================================================
    # 知识库模块
    # ============================================================

    def _load_knowledge(self) -> list[dict]:
        """加载 knowledge/ 目录下所有 .md 文件，按段落切分"""
        chunks = []
        knowledge_dir = os.path.join(os.path.dirname(__file__), KNOWLEDGE_DIR)

        if not os.path.exists(knowledge_dir):
            return chunks

        for filename in os.listdir(knowledge_dir):
            if filename.endswith('.md'):
                filepath = os.path.join(knowledge_dir, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # 按 ## 标题切分成知识块
                sections = re.split(r'\n(?=## )', content)
                for section in sections:
                    section = section.strip()
                    if section:
                        # 取第一行作标题
                        title_match = re.match(r'^#{1,3}\s*(.+)', section)
                        title = title_match.group(1) if title_match else section[:30]
                        chunks.append({
                            'title': title,
                            'content': section,
                            'source': filename
                        })

        print(f"[知识库] 已加载 {len(chunks)} 个知识块")
        return chunks

    def search_knowledge(self, query: str) -> str:
        """在知识库中搜索相关内容（关键词匹配）"""
        if not self.knowledge_base:
            return ""

        # 提取查询关键词
        keywords = query.replace('？', '').replace('?', '').replace('，', ' ').replace('、', ' ').split()

        scored = []
        for chunk in self.knowledge_base:
            score = sum(1 for kw in keywords if kw in chunk['content'])
            if score > 0:
                scored.append((score, chunk))

        # 按得分排序，取 Top-N
        scored.sort(key=lambda x: x[0], reverse=True)
        top_chunks = scored[:MAX_KNOWLEDGE_CHUNKS]

        if not top_chunks:
            return ""

        result = "[知识库检索结果]\n\n"
        for i, (score, chunk) in enumerate(top_chunks, 1):
            result += f"---\n**{chunk['title']}** (来源: {chunk['source']})\n\n{chunk['content']}\n"
        return result

    # ============================================================
    # 对话模块
    # ============================================================

    def chat(self, question: str) -> str:
        """向智能体提问"""
        def clean(s):
            """清理字符串中的非法 surrogate 字符"""
            return s.encode('utf-8', errors='surrogateescape').decode('utf-8', errors='replace')

        # 1. 检索知识库
        knowledge = self.search_knowledge(question)

        # 清理所有内容
        question = clean(question)
        knowledge = clean(knowledge)

        # 2. 构建消息
        messages = [{"role": "system", "content": clean(self.system_prompt)}]

        # 添加历史对话（最近 10 轮）
        for h in self.history[-20:]:
            messages.append({"role": h["role"], "content": clean(h["content"])})

        # 3. 构建用户消息
        user_content = question
        if knowledge:
            user_content = f"用户问题：{question}\n\n{knowledge}\n\n请基于以上知识库内容回答用户问题。"

        messages.append({"role": "user", "content": user_content})

        # 4. 调用大模型
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=2000
            )
            answer = response.choices[0].message.content
            # 清理 surrogate 字符（某些 API 返回内容包含非法 Unicode）
            answer = answer.encode('utf-8', errors='surrogateescape').decode('utf-8', errors='replace')
        except Exception as e:
            answer = f"[ERROR] 调用大模型失败: {e}\n\n请检查 config.py 中的 API Key 是否正确。"

        # 5. 保存对话历史
        self.history.append({"role": "user", "content": question})
        self.history.append({"role": "assistant", "content": answer})

        return answer

    def reset(self):
        """重置对话历史"""
        self.history = []
        print("[OK] 对话历史已清空")

    def reload_knowledge(self):
        """重新加载知识库"""
        self.knowledge_base = self._load_knowledge()
