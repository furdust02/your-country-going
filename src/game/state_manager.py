"""
状态管理模块

职责：管理国家状态的变更历史和决策追踪。
遵循单一职责原则，专注状态变更管理。
"""

from typing import Dict, List, Optional
from dataclasses import dataclass, field
from .models import CountryState


@dataclass
class DecisionRecord:
    """单次决策记录"""
    level_num: int
    level_title: str
    choice_id: str
    choice_description: str
    indicator_changes: Dict[str, int]
    ideology_changes: Dict[str, int]
    analysis_text: str = ""


class StateManager:
    """
    状态管理器

    职责：
    - 应用指标和意识形态变化
    - 维护决策历史
    - 提供状态快照
    """

    def __init__(self, initial_state: CountryState):
        self._state = initial_state
        self._history: List[DecisionRecord] = []

    @property
    def current_state(self) -> CountryState:
        """获取当前状态（只读）"""
        return self._state

    @property
    def history(self) -> List[DecisionRecord]:
        """获取决策历史"""
        return self._history.copy()

    @history.setter
    def history(self, value: List[Dict]) -> None:
        """从字典列表加载历史"""
        self._history = [
            DecisionRecord(
                level_num=d["level_num"],
                level_title=d["level_title"],
                choice_id=d["choice_id"],
                choice_description=d["choice_description"],
                indicator_changes=d.get("indicator_changes", {}),
                ideology_changes=d.get("ideology_changes", {}),
                analysis_text=d.get("analysis_text", ""),
            )
            for d in value
        ]

    def apply_changes(
        self,
        indicator_changes: Dict[str, int],
        ideology_changes: Dict[str, int],
        decision_description: str,
    ) -> Dict[str, Dict[str, int]]:
        """
        应用变化并记录历史

        Returns:
            实际应用的变化（考虑边界限制）
        """
        actual_indicators = {}
        actual_ideology = {}

        # 应用指标变化
        for key, change in indicator_changes.items():
            old_val = self._state.get_indicator(key)
            self._state.update_indicator(key, change)
            new_val = self._state.get_indicator(key)
            actual_indicators[key] = new_val - old_val

        # 应用意识形态变化
        for key, change in ideology_changes.items():
            old_val = self._state.get_ideology_score(key)
            self._state.update_ideology(key, change)
            new_val = self._state.get_ideology_score(key)
            actual_ideology[key] = new_val - old_val

        return {
            "indicators": actual_indicators,
            "ideology": actual_ideology,
        }

    def snapshot(self) -> Dict:
        """获取状态快照"""
        return {
            "state": self._state.to_dict(),
            "history_count": len(self._history),
        }
