"""
游戏引擎模块

职责：协调游戏流程，封装核心游戏逻辑。
遵循依赖倒置原则，通过接口依赖其他模块。
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass

from .models import CountryState, Level
from .state_manager import StateManager, DecisionRecord
from .level_manager import LevelManager
from .ai_analyzer import AIAnalyzer
from .ideology import IdeologyMatcher
from ..config import LLMConfig, get_config


@dataclass
class GameResult:
    """游戏结果"""
    final_state: CountryState
    similar_countries: List[Dict[str, Any]]
    decision_history: List[Dict[str, Any]]


class GameEngine:
    """
    游戏引擎

    职责：
    - 协调游戏流程
    - 管理游戏状态
    - 提供游戏操作接口

    依赖注入：
    - 通过构造函数注入 LLMConfig, LevelManager 等
    - 便于测试和替换实现
    """

    IDEOLOGY_NAMES = {
        "democracy_authority": "民主-威权",
        "centralization": "集权-分权",
        "pluralism_monism": "多元-一元",
        "market_planned": "市场-计划",
        "capital_labor": "资本-劳动",
        "global_local": "全球化-本土",
        "equality_liberty": "平等-自由",
        "universal_particular": "普遍-特殊",
        "secular_religious": "世俗-宗教",
        "nationalism_cosmopolitan": "民族-世界",
        "identity_reason": "身份-理性",
        "ascriptive_achieved": "先赋-后致",
    }

    def __init__(
        self,
        llm_config: Optional[LLMConfig] = None,
        ideology_db: str = "ideology_database.json",
    ):
        """
        初始化游戏引擎

        Args:
            llm_config: LLM配置，默认使用全局配置
            ideology_db: 意识形态数据库文件
        """
        self._config = llm_config or get_config()
        self._level_manager = LevelManager()  # 关卡已硬编码
        self._analyzer = AIAnalyzer(self._config)
        self._ideology_matcher = IdeologyMatcher(ideology_db)

        self._state_manager: Optional[StateManager] = None
        self._current_level = 1
        self._decision_history: List[DecisionRecord] = []

    @property
    def total_levels(self) -> int:
        """获取关卡总数"""
        return self._level_manager.get_total_levels()

    @property
    def current_level(self) -> int:
        """获取当前关卡号"""
        return self._current_level

    @property
    def state(self) -> Optional[CountryState]:
        """获取当前国家状态"""
        return self._state_manager.current_state if self._state_manager else None

    def initialize(
        self,
        name: str,
        indicators: Dict[str, int],
        ideology_scores: Optional[Dict[str, int]] = None,
    ) -> CountryState:
        """
        初始化游戏

        Args:
            name: 国家名称
            indicators: 初始指标
            ideology_scores: 初始意识形态（可选）

        Returns:
            初始化的国家状态
        """
        state = CountryState(name, indicators)
        if ideology_scores:
            state.ideology_scores = ideology_scores

        self._state_manager = StateManager(state)
        self._current_level = 1
        self._decision_history = []

        return state

    def get_level(self, level_num: int) -> Optional[Level]:
        """获取关卡"""
        return self._level_manager.get_level(level_num)

    def submit_choice(self, level_num: int, choice_id: str) -> Dict[str, Any]:
        """
        提交玩家选择

        Args:
            level_num: 关卡号
            choice_id: 选择ID

        Returns:
            包含分析结果、变化、新状态等的字典
        """
        if not self._state_manager:
            raise RuntimeError("游戏未初始化，请先调用 initialize()")

        level = self._level_manager.get_level(level_num)
        if not level:
            raise ValueError(f"关卡 {level_num} 不存在")

        # 查找选择
        choice = None
        for c in level.choices:
            if c.id == choice_id:
                choice = c
                break

        if not choice:
            raise ValueError(f"选择 {choice_id} 不存在")

        # AI分析
        history_dicts = [h.__dict__ for h in self._decision_history]
        analysis_result = self._analyzer.analyze_choice(
            level, choice, self._state_manager.current_state, history_dicts
        )

        # 应用变化
        actual_changes = self._state_manager.apply_changes(
            choice.indicator_changes,
            choice.ideology_changes,
            choice.description,
        )

        # 记录决策
        record = DecisionRecord(
            level_num=level_num,
            level_title=level.title,
            choice_id=choice.id,
            choice_description=choice.description,
            indicator_changes=actual_changes["indicators"],
            ideology_changes=actual_changes["ideology"],
            analysis_text=analysis_result["analysis_text"],
        )
        self._decision_history.append(record)

        # 下一关
        self._current_level += 1
        is_complete = self._current_level > self._total_levels

        return {
            "choice": choice.to_dict(),
            "analysis": {
                "text": analysis_result["analysis_text"],
                "theory_references": analysis_result.get("theory_references", []),
            },
            "changes": actual_changes,
            "current_state": self._state_manager.current_state.to_dict(),
            "current_level": self._current_level,
            "is_complete": is_complete,
        }

    def evaluate(self) -> GameResult:
        """
        最终评估

        Returns:
            游戏结果
        """
        if not self._state_manager:
            raise RuntimeError("游戏未初始化")

        final_state = self._state_manager.current_state
        ideology = final_state.ideology_scores

        # 找出相似国家
        similar = self._ideology_matcher.find_similar(ideology, top_n=5)
        similar_countries = []

        # 计算最大可能的距离（12个维度，每个最大差100）
        import math
        max_distance = math.sqrt(12) * 100  # ≈ 346.4

        for rank, (country, distance) in enumerate(similar, 1):
            # 将距离转换为相似度百分比
            similarity = max(0, 100 * (1 - distance / max_distance))
            similar_countries.append({
                "rank": rank,
                "name": country.name,
                "name_en": country.name_en,
                "region": country.region,
                "tags": country.tags,
                "description": country.description,
                "similarity": round(similarity, 1),
                "ideology_scores": country.ideology_scores,
            })

        # 决策历史
        decision_history = [
            {
                "level_num": h.level_num,
                "level_title": h.level_title,
                "choice_description": h.choice_description,
            }
            for h in self._decision_history
        ]

        return GameResult(
            final_state=final_state,
            similar_countries=similar_countries,
            decision_history=decision_history,
        )

    @property
    def _total_levels(self) -> int:
        """获取关卡总数"""
        return self._level_manager.get_total_levels()
