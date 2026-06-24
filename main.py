"""
思政智能体 —— 主程序入口

使用方法：
    python main.py          # 交互式对话模式
    python main.py --help   # 查看帮助
"""

import sys
from agent import SizhengAgent


def print_banner():
    """打印欢迎横幅"""
    print("""
╔══════════════════════════════════════════════╗
║         🧠 思政智能体（Sizheng Agent）        ║
║   马克思主义思政知识问答 ── 学科教学(思政)    ║
║               by find-C51                     ║
╚══════════════════════════════════════════════╝

📖 输入你的问题，按回车即可获得回答
🔧 输入 /reset 清空对话 | /reload 重载知识库 | /help 帮助 | /quit 退出
""", flush=True)


def interactive_mode():
    """交互式对话模式"""
    print_banner()
    print("⏳ 正在初始化智能体...", flush=True)

    try:
        agent = SizhengAgent()
    except Exception as e:
        print(f"❌ 初始化失败: {e}")
        print("\n💡 请检查 config.py 中的 LLM_API_KEY 是否配置正确")
        return

    print("✅ 智能体就绪，开始对话吧！\n", flush=True)

    while True:
        try:
            question = input("🙋 你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 再见！")
            break

        if not question:
            continue

        # 处理命令
        if question == "/quit" or question == "/q":
            print("👋 再见！")
            break
        elif question == "/help":
            print("""
📖 可用命令：
  /reset   ─ 清空对话历史
  /reload  ─ 重新加载知识库
  /help    ─ 显示此帮助
  /quit    ─ 退出程序
            """)
            continue
        elif question == "/reset":
            agent.reset()
            continue
        elif question == "/reload":
            agent.reload_knowledge()
            continue

        # 正常问答
        print("🤖 智能体: ", end="", flush=True)
        answer = agent.chat(question)
        print(answer)
        print()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("""
思政智能体 —— 马克思主义思政知识问答助手

用法：
  python main.py           交互式对话
  python main.py --help    显示此帮助

配置：
  编辑 config.py，填入大模型 API Key
  推荐使用 DeepSeek（platform.deepseek.com），注册即送免费额度

知识库：
  将 .md 文件放入 knowledge/ 目录即可自动加载
        """)
    else:
        interactive_mode()
