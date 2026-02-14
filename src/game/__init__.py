"""
游戏核心模块

提供游戏引擎、状态管理、关卡管理、AI分析等功能。

使用示例：
    from src.game import GameEngine

    engine = GameEngine()
    engine.initialize("我的国家", {"economy": 50, ...})
    result = engine.submit_choice(1, "l1_c1")
"""

from .models import (
    CountryState,
    Choice,
    Level,
    Indicator,
    IdeologyDimension,
)

from .state_manager import StateManager, DecisionRecord
from .level_manager import LevelManager
from .ai_analyzer import AIAnalyzer
from .ideology import IdeologyMatcher, Country, find_most_similar_countries
from .game_engine import GameEngine, GameResult

__all__ = [
    # 数据模型
    "CountryState",
    "Choice",
    "Level",
    "Indicator",
    "IdeologyDimension",
    # 状态管理
    "StateManager",
    "DecisionRecord",
    # 关卡管理
    "LevelManager",
    # AI分析
    "AIAnalyzer",
    # 意识形态
    "IdeologyMatcher",
    "Country",
    "find_most_similar_countries",
    # 游戏引擎
    "GameEngine",
    "GameResult",
]
