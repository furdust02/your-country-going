"""
意识形态模块

职责：定义意识形态维度，计算国家相似度。
遵循单一职责原则，专注意识形态计算。
"""

import json
import os
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class Country:
    """现实国家数据"""
    name: str
    name_en: str
    region: str
    tags: List[str]
    description: str
    ideology_scores: Dict[str, float]


class IdeologyMatcher:
    """
    意识形态匹配器

    职责：
    - 加载国家数据库
    - 计算意识形态距离
    - 找出最相似的国家
    """

    def __init__(self, database_file: str = "ideology_database.json"):
        self._database_file = database_file
        self._countries: List[Country] = []

        # 如果是相对路径，尝试从项目根目录加载
        if not os.path.isabs(database_file):
            # 获取项目根目录（src的上级目录）
            src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            possible_paths = [
                database_file,  # 当前目录
                os.path.join(src_dir, database_file),  # 项目根目录
                os.path.join(src_dir, "src", database_file),  # src目录
            ]
            for path in possible_paths:
                if os.path.exists(path):
                    self._database_file = path
                    break

        self._load_database()

    def _load_database(self) -> None:
        """加载国家数据库"""
        if not os.path.exists(self._database_file):
            print(f"警告: 找不到国家数据库文件: {self._database_file}")
            return

        try:
            with open(self._database_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._countries = [
                    Country(
                        name=c["name"],
                        name_en=c["name_en"],
                        region=c["region"],
                        tags=c.get("tags", []),
                        description=c.get("description", ""),
                        ideology_scores=c.get("ideology_scores", {}),
                    )
                    for c in data
                ]
        except (IOError, json.JSONDecodeError) as e:
            print(f"加载国家数据库失败: {e}")
            self._countries = []

    def _calculate_distance(
        self,
        scores1: Dict[str, float],
        scores2: Dict[str, float],
    ) -> float:
        """计算两个意识形态向量的欧氏距离"""
        distance = 0.0
        for dim in scores1:
            if dim in scores2:
                diff = scores1[dim] - scores2[dim]
                distance += diff * diff
        return distance ** 0.5

    def find_similar(
        self,
        player_scores: Dict[str, float],
        top_n: int = 5,
    ) -> List[Tuple[Country, float]]:
        """
        找出最相似的国家

        Args:
            player_scores: 玩家意识形态分数
            top_n: 返回前N个最相似的国家

        Returns:
            国家及其距离的列表（按相似度排序）
        """
        scored = [
            (country, self._calculate_distance(player_scores, country.ideology_scores))
            for country in self._countries
        ]

        # 按距离升序排序
        scored.sort(key=lambda x: x[1])

        return scored[:top_n]

    @property
    def countries_count(self) -> int:
        """获取数据库中的国家数量"""
        return len(self._countries)


def find_most_similar_countries(
    player_scores: Dict[str, float],
    database_file: str = "ideology_database.json",
    top_n: int = 5,
) -> List[Tuple[Country, float]]:
    """
    便捷函数：找出最相似的国家

    Args:
        player_scores: 玩家意识形态分数
        database_file: 数据库文件路径
        top_n: 返回数量

    Returns:
        国家及距离的列表
    """
    matcher = IdeologyMatcher(database_file)
    return matcher.find_similar(player_scores, top_n)
