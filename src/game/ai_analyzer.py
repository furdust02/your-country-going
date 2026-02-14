"""
AI分析器模块

职责：封装大模型调用，生成决策分析。
通过src.config统一配置，遵循依赖倒置原则。
"""

import os
import json
from typing import Dict, List, Any, Optional
import requests
from urllib3 import disable_warnings

from ..config import LLMConfig, get_config
from .models import Level, Choice, CountryState

# 禁用SSL警告（开发环境）
disable_warnings()


class AIAnalyzer:
    """
    AI分析器

    职责：
    - 加载政治经济学知识库
    - 构建分析Prompt
    - 调用大模型生成分析
    """

    def __init__(
        self,
        config: Optional[LLMConfig] = None,
        skills_dir: str = "skills",
    ):
        """
        初始化AI分析器

        Args:
            config: LLM配置实例，默认使用全局配置
            skills_dir: 知识库目录路径
        """
        self._config = config or get_config()
        self._skills_dir = skills_dir
        self._skills_knowledge = self._load_skills()
        self._headers = self._config.get_headers()

    def _load_skills(self) -> str:
        """加载知识库"""
        knowledge_parts = []

        if not os.path.exists(self._skills_dir):
            return ""

        for skill_name in sorted(os.listdir(self._skills_dir)):
            skill_path = os.path.join(self._skills_dir, skill_name)

            # 查找 SKILL.md 或 index.md
            skill_file = os.path.join(skill_path, "SKILL.md")
            if not os.path.exists(skill_file):
                skill_file = os.path.join(skill_path, "index.md")

            if os.path.exists(skill_file):
                try:
                    with open(skill_file, "r", encoding="utf-8") as f:
                        content = f.read()
                        # 限制知识库大小
                        if len(content) > 50000:
                            content = content[:50000] + "...(内容截断)"
                        knowledge_parts.append(f"【{skill_name}】\n{content}")
                except (IOError, UnicodeDecodeError):
                    continue

        return "\n\n".join(knowledge_parts)

    def _build_prompt(
        self,
        level: Level,
        choice: Choice,
        country_state: CountryState,
        history: List[Dict],
    ) -> List[Dict[str, str]]:
        """构建消息列表"""
        system_prompt = f"""你是政治经济学分析专家。

{self._skills_knowledge}

请基于以上理论框架，分析玩家的决策。

要求：
1. 简明扼要，200字以内
2. 引用相关理论
3. 分析决策的利弊"""

        user_prompt = f"""关卡 {level.level_num}: {level.title}

情境：{level.scenario}

玩家选择：{choice.description}

当前国家状态：
- 国家名称：{country_state.name}
- 治理指标：{country_state.get_all_indicators()}
- 意识形态倾向：{country_state.get_all_ideology_scores()}

历史决策数量：{len(history)}

请分析这个决策的影响和意义。"""

        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        """调用API"""
        data = {
            "model": self._config.model_name,
            "messages": messages,
            "temperature": self._config.temperature,
            "max_tokens": self._config.max_tokens,
        }

        response = requests.post(
            self._config.api_url + "/chat/completions",
            headers=self._headers,
            json=data,
            verify=False,
        )

        if response.status_code != 200:
            raise RuntimeError(f"API调用失败: {response.status_code}")

        return response.json()["choices"][0]["message"]["content"]

    def analyze_choice(
        self,
        level: Level,
        choice: Choice,
        country_state: CountryState,
        history: List[Dict],
    ) -> Dict[str, Any]:
        """
        分析玩家选择

        Returns:
            包含分析文本和理论引用的字典
        """
        messages = self._build_prompt(level, choice, country_state, history)

        try:
            analysis_text = self._call_api(messages)
        except Exception as e:
            analysis_text = f"分析生成失败: {str(e)}"

        return {
            "analysis_text": analysis_text,
            "theory_references": self._extract_references(analysis_text),
        }

    def _extract_references(self, text: str) -> List[str]:
        """提取理论引用（简化实现）"""
        # 简化：从文本中提取【】包围的内容
        import re
        references = re.findall(r"【([^】]+)】", text)
        return list(set(references)) if references else []

    @property
    def knowledge_length(self) -> int:
        """获取知识库长度"""
        return len(self._skills_knowledge)
