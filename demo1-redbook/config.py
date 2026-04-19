import os
from dataclasses import dataclass

from bootstrap import prepare_runtime_environment

prepare_runtime_environment()

from crewai import LLM


DEFAULT_MODEL = "MiniMax-M2.7"
DEFAULT_BASE_URL = "https://api.minimax.io/anthropic"


@dataclass(frozen=True)
class ModelConfig:
    api_key: str
    base_url: str
    model: str


def load_model_config() -> ModelConfig:
    api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("ANTHROPIC_BASE_URL") or DEFAULT_BASE_URL
    model = (
        os.getenv("ANTHROPIC_MODEL")
        or os.getenv("OPENAI_MODEL")
        or DEFAULT_MODEL
    )

    if not api_key:
        raise ValueError(
            "缺少 API Key。请在全局环境或 .env 中配置 ANTHROPIC_API_KEY。"
        )

    return ModelConfig(api_key=api_key, base_url=base_url, model=model)


def build_llm() -> LLM:
    config = load_model_config()
    return LLM(
        model=config.model,
        provider="anthropic",
        api_key=config.api_key,
        base_url=config.base_url,
    )
