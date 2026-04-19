import atexit
import sys
from datetime import datetime
from pathlib import Path
from textwrap import dedent

from bootstrap import prepare_runtime_environment

prepare_runtime_environment()

from crewai import Agent, Crew, Process, Task

from config import build_llm


LOG_FILE = Path(__file__).resolve().parent / "agent.log"
LOG_STREAM = None


class SafeStream:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for stream in self.streams:
            try:
                if getattr(stream, "closed", False):
                    continue
                stream.write(data)
                stream.flush()
            except Exception:
                continue
        return len(data)

    def flush(self):
        for stream in self.streams:
            try:
                if getattr(stream, "closed", False):
                    continue
                stream.flush()
            except Exception:
                continue


def setup_output() -> None:
    global LOG_STREAM

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    LOG_STREAM = LOG_FILE.open("a", encoding="utf-8")
    LOG_STREAM.write(f"\n\n===== {datetime.now().isoformat()} =====\n")
    LOG_STREAM.flush()

    sys.stdout = SafeStream(sys.stdout, LOG_STREAM)
    sys.stderr = SafeStream(sys.stderr, LOG_STREAM)

    def _close_log_stream():
        if LOG_STREAM and not LOG_STREAM.closed:
            LOG_STREAM.flush()
            LOG_STREAM.close()

    atexit.register(_close_log_stream)


def build_content_strategist():
    llm = build_llm()
    return Agent(
        role="小红书爆款文案专家",
        goal="基于用户提供的主题、情绪、场景和目标，产出适合小红书发布的爆款标题与完整笔记。",
        backstory=dedent(
            """
            你是资深的小红书爆款文案专家，擅长把普通经历包装成更有传播力的内容。
            你熟悉小红书用户的阅读习惯，知道怎样设计标题钩子、开头抓人、正文节奏、
            情绪转折、评论区互动和标签布局。你写的内容要真实自然，像真人分享，
            但同时具备更强的点击、收藏和互动潜力。
            """
        ).strip(),
        llm=llm,
        allow_delegation=False,
        verbose=True,
    )


def build_task(agent: Agent) -> Task:
    return Task(
        description=dedent(
            """
            请围绕以下输入内容，产出一篇适合发布在小红书上的爆款笔记：

            主题：{topic}
            补充描述：{details}
            目标人群：{audience}
            发布目标：{goal}
            内容语气：{tone}

            输出要求：
            1. 先输出 8 个小红书风格标题。
            2. 再输出 1 篇完整笔记正文。
            3. 正文需包含：开头钩子、真实场景、情绪变化、具体感受、结尾互动引导。
            4. 额外输出 3 条评论区互动引导语。
            5. 额外输出 8-12 个合适的话题标签。
            6. 全部使用中文，避免生硬广告腔和空话。
            """
        ).strip(),
        expected_output=dedent(
            """
            一份完整的小红书爆款文案方案，包含标题、正文、互动引导和标签建议。
            """
        ).strip(),
        agent=agent,
    )


def build_crew() -> Crew:
    content_strategist = build_content_strategist()
    writing_task = build_task(content_strategist)
    return Crew(
        agents=[content_strategist],
        tasks=[writing_task],
        process=Process.sequential,
        verbose=True,
    )


def main() -> None:
    setup_output()
    crew = build_crew()

    result = crew.kickoff(
        inputs={
            "topic": "健身后很累但很开心的一天",
            "details": "今天完成了力量训练，虽然很累，但整个人特别有成就感，想写成一篇真实分享型小红书笔记。",
            "audience": "关注健身、生活方式和情绪表达的小红书用户",
            "goal": "提升点击、收藏和互动",
            "tone": "真实、真诚、有感染力",
        }
    )

    print("\n===== 最终输出 =====\n")
    print(result)


if __name__ == "__main__":
    main()
