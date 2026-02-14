"""
数据模型模块

定义游戏核心数据结构：国家状态、关卡、选择等。
遵循单一职责原则，每个类职责明确。
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum


class Indicator(Enum):
    """治理指标枚举"""
    ECONOMY = "economy"
    POLITICAL_FREEDOM = "political_freedom"
    SOCIAL_STABILITY = "social_stability"
    INTERNATIONAL = "international"
    PUBLIC_SUPPORT = "public_support"

    @property
    def name_cn(self) -> str:
        """获取中文名称"""
        names = {
            Indicator.ECONOMY: "经济发展",
            Indicator.POLITICAL_FREEDOM: "政治自由度",
            Indicator.SOCIAL_STABILITY: "社会稳定",
            Indicator.INTERNATIONAL: "国际关系",
            Indicator.PUBLIC_SUPPORT: "民众支持度",
        }
        return names[self]


class IdeologyDimension(Enum):
    """意识形态维度枚举"""
    DEMOCRACY_AUTHORITY = "democracy_authority"
    CENTRALIZATION = "centralization"
    PLURALISM_MONISM = "pluralism_monism"
    MARKET_PLANNED = "market_planned"
    CAPITAL_LABOR = "capital_labor"
    GLOBAL_LOCAL = "global_local"
    EQUALITY_LIBERTY = "equality_liberty"
    UNIVERSAL_PARTICULAR = "universal_particular"
    SECULAR_RELIGIOUS = "secular_religious"
    NATIONALISM_COSMOPOLITAN = "nationalism_cosmopolitan"
    IDENTITY_REASON = "identity_reason"
    ASCRIPTIVE_ACHIEVED = "ascriptive_achieved"

    @property
    def name_cn(self) -> str:
        """获取中文名称"""
        names = {
            IdeologyDimension.DEMOCRACY_AUTHORITY: "民主-威权",
            IdeologyDimension.CENTRALIZATION: "集权-分权",
            IdeologyDimension.PLURALISM_MONISM: "多元-一元",
            IdeologyDimension.MARKET_PLANNED: "市场-计划",
            IdeologyDimension.CAPITAL_LABOR: "资本-劳动",
            IdeologyDimension.GLOBAL_LOCAL: "全球化-本土",
            IdeologyDimension.EQUALITY_LIBERTY: "平等-自由",
            IdeologyDimension.UNIVERSAL_PARTICULAR: "普遍-特殊",
            IdeologyDimension.SECULAR_RELIGIOUS: "世俗-宗教",
            IdeologyDimension.NATIONALISM_COSMOPOLITAN: "民族-世界",
            IdeologyDimension.IDENTITY_REASON: "身份-理性",
            IdeologyDimension.ASCRIPTIVE_ACHIEVED: "先赋-后致",
        }
        return names[self]


@dataclass
class CountryState:
    """
    国家状态类

    职责：
    - 管理国家的多维度指标
    - 管理意识形态倾向
    - 提供状态序列化/反序列化
    """
    name: str
    indicators: Dict[str, int] = field(default_factory=lambda: {
        "economy": 50,
        "political_freedom": 50,
        "social_stability": 50,
        "international": 50,
        "public_support": 50,
    })
    ideology_scores: Dict[str, int] = field(default_factory=lambda: {
        dim.value: 50 for dim in IdeologyDimension
    })

    def update_indicator(self, indicator: str, change: int) -> None:
        """更新指标值（范围 0-100）"""
        if indicator in self.indicators:
            self.indicators[indicator] = max(0, min(100, self.indicators[indicator] + change))

    def get_all_indicators(self) -> Dict[str, int]:
        """获取所有指标"""
        return self.indicators.copy()

    def get_ideology_score(self, dimension: str) -> int:
        """获取意识形态维度值"""
        return self.ideology_scores.get(dimension, 50)

    def get_all_ideology_scores(self) -> Dict[str, int]:
        """获取所有意识形态维度值"""
        return self.ideology_scores.copy()

    def update_ideology(self, dimension: str, change: int) -> None:
        """更新意识形态维度值（范围 0-100）"""
        if dimension in self.ideology_scores:
            self.ideology_scores[dimension] = max(0, min(100, self.ideology_scores[dimension] + change))

    def get_indicator(self, indicator: str) -> int:
        """获取指标值"""
        return self.indicators.get(indicator, 0)

    def get_ideology_score(self, dimension: str) -> int:
        """获取意识形态维度值"""
        return self.ideology_scores.get(dimension, 50)

    def to_dict(self) -> Dict[str, Any]:
        """序列化为字典"""
        return {
            "name": self.name,
            "indicators": self.indicators.copy(),
            "ideology_scores": self.ideology_scores.copy(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CountryState":
        """从字典反序列化"""
        state = cls(
            name=data["name"],
            indicators=data.get("indicators", {}),
        )
        if "ideology_scores" in data:
            state.ideology_scores = data["ideology_scores"]
        return state


@dataclass
class Choice:
    """
    选择类

    职责：封装玩家的决策选项及其影响
    """
    id: str
    description: str
    impact_hints: Dict[str, str] = field(default_factory=dict)
    indicator_changes: Dict[str, int] = field(default_factory=dict)
    ideology_changes: Dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """序列化为字典"""
        return {
            "id": self.id,
            "description": self.description,
            "impact_hints": self.impact_hints,
            "indicator_changes": self.indicator_changes,
            "ideology_changes": self.ideology_changes,
        }


@dataclass
class Level:
    """
    关卡类

    职责：封装单个关卡的所有信息
    """
    level_num: int
    title: str
    crisis_type: str
    scenario: str
    choices: List[Choice]
    skill_reference: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """序列化为字典"""
        return {
            "level_num": self.level_num,
            "title": self.title,
            "crisis_type": self.crisis_type,
            "scenario": self.scenario,
            "choices": [c.to_dict() for c in self.choices],
            "skill_reference": self.skill_reference,
        }
