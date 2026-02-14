"""
配置模块导出

提供统一的大模型配置管理。

使用示例：
    from src.config import LLMConfig, get_config

    # 使用全局单例
    config = get_config()
    config.load_from_env().set_model("qwen-long")
"""

from .config import (
    ModelConfig,
    MODELS,
    LLMConfig,
    LLMConfigError,
    get_config,
    reset_config,
)

__all__ = [
    "ModelConfig",
    "MODELS",
    "LLMConfig",
    "LLMConfigError",
    "get_config",
    "reset_config",
]
