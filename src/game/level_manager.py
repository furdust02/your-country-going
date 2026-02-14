"""
关卡管理模块

职责：定义和管理10个游戏关卡。
遵循单一职责原则，专注关卡数据管理。
"""

from typing import Dict, List, Optional
from .models import Level, Choice


class LevelManager:
    """
    关卡管理器

    职责：
    - 定义10个游戏关卡
    - 提供关卡查询接口
    - 管理关卡总数
    """

    # 技能模块映射
    SKILL_MAP = {
        "democratic": "democratic-transition-management",
        "identity": "identity-logic-override-mechanism",
        "constitutional": "constitutional-design-models",
        "economic": "india-economic-policy-transition-analysis",
        "migration": "migration-integration-assessment",
        "legitimacy": "political-legitimacy-bundling",
        "horizontal": "horizontal-social-oppression",
        "regime": "regime-limited-theory",
        "south-africa": "south-africa-democratic-transition-analysis",
        "comparative": "comparative-politics-analysis",
    }

    def __init__(self):
        """初始化关卡管理器"""
        self._levels = self._define_levels()

    def _define_levels(self) -> Dict[int, Level]:
        """定义10个关卡"""
        levels = {}

        # === 关卡1: 政治体制选择 ===
        levels[1] = Level(
            level_num=1,
            title="建国之路",
            crisis_type="political",
            scenario="""你是新独立国家的建国者。面临着最根本的选择：

1. 建立一个多党制民主国家，让人民通过选举选择领导人
2. 建立一党主导的"民主"制度，号称代表全体人民利益
3. 建立强有力的中央集权政府，由精英治理国家
4. 回到传统部落/宗族治理模式

民众期待你的选择，历史将铭记这一刻。""",
            choices=[
                Choice(
                    id="l1_c1",
                    description="建立多党制民主制度",
                    impact_hints={
                        "political_freedom": "大幅提升",
                        "social_stability": "短期动荡",
                        "public_support": "多元分化"
                    },
                    indicator_changes={
                        "political_freedom": 25,
                        "social_stability": -10,
                        "public_support": 5
                    },
                    ideology_changes={
                        "democracy_authority": 30,
                        "centralization": -15,
                        "pluralism_monism": 25
                    }
                ),
                Choice(
                    id="l1_c2",
                    description="建立一党主导体制",
                    impact_hints={
                        "political_freedom": "大幅下降",
                        "social_stability": "稳定",
                        "public_support": "统一"
                    },
                    indicator_changes={
                        "political_freedom": -30,
                        "social_stability": 15,
                        "public_support": 10
                    },
                    ideology_changes={
                        "democracy_authority": -25,
                        "centralization": 20,
                        "pluralism_monism": -20
                    }
                ),
                Choice(
                    id="l1_c3",
                    description="中央集权的精英治理",
                    impact_hints={
                        "political_freedom": "下降",
                        "social_stability": "稳定",
                        "international": "不确定"
                    },
                    indicator_changes={
                        "political_freedom": -15,
                        "social_stability": 10,
                        "international": 0
                    },
                    ideology_changes={
                        "democracy_authority": -20,
                        "centralization": 30,
                        "pluralism_monism": -10
                    }
                ),
                Choice(
                    id="l1_c4",
                    description="传统部落/宗族治理",
                    impact_hints={
                        "political_freedom": "身份决定",
                        "social_stability": "群体内部稳定",
                        "public_support": "群体认同"
                    },
                    indicator_changes={
                        "political_freedom": -25,
                        "social_stability": 5,
                        "public_support": 5
                    },
                    ideology_changes={
                        "democracy_authority": -30,
                        "centralization": -25,
                        "pluralism_monism": -30
                    }
                ),
            ],
            skill_reference="democratic-transition-management"
        )

        # === 关卡2: 经济体制选择 ===
        levels[2] = Level(
            level_num=2,
            title="经济道路",
            crisis_type="economic",
            scenario="""国家百废待兴，必须选择经济发展模式：

1. 全面拥抱自由市场，鼓励私有化和对外开放
2. 实施国家主导的计划经济，由政府指导发展方向
3. 走"社会主义市场经济"道路，公有为主私营为辅
4. 保护本土产业，抵制外国资本入侵

每个选择都将深刻影响国家的未来走向。""",
            choices=[
                Choice(
                    id="l2_c1",
                    description="全面自由市场",
                    impact_hints={
                        "economy": "长期增长",
                        "social_stability": "贫富分化",
                        "public_support": "资本支持"
                    },
                    indicator_changes={
                        "economy": 15,
                        "social_stability": -5,
                        "public_support": 5
                    },
                    ideology_changes={
                        "market_planned": 25,
                        "capital_labor": 30,
                        "global_local": 20
                    }
                ),
                Choice(
                    id="l2_c2",
                    description="计划经济",
                    impact_hints={
                        "economy": "短期管控",
                        "political_freedom": "国家控制",
                        "social_stability": "平均主义"
                    },
                    indicator_changes={
                        "economy": -5,
                        "political_freedom": -10,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "market_planned": -30,
                        "capital_labor": -20,
                        "global_local": -15
                    }
                ),
                Choice(
                    id="l2_c3",
                    description="社会主义市场经济",
                    impact_hints={
                        "economy": "平衡发展",
                        "political_freedom": "有限",
                        "social_stability": "福利保障"
                    },
                    indicator_changes={
                        "economy": 10,
                        "political_freedom": -5,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "market_planned": 10,
                        "capital_labor": -10,
                        "global_local": 5
                    }
                ),
                Choice(
                    id="l2_c4",
                    description="本土保护主义",
                    impact_hints={
                        "economy": "短期保护",
                        "international": "孤立",
                        "social_stability": "内部稳定"
                    },
                    indicator_changes={
                        "economy": 5,
                        "international": -15,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "market_planned": 5,
                        "global_local": -30
                    }
                ),
            ],
            skill_reference="india-economic-policy-transition-analysis"
        )

        # === 关卡3: 文化认同政策 ===
        levels[3] = Level(
            level_num=3,
            title="我们是谁",
            crisis_type="cultural",
            scenario="""国家内部存在多元民族和文化群体。面临认同危机：

1. 推行多元文化主义，鼓励各群体保留独特文化
2. 建立统一的国家认同，淡化民族差异
3. 实行"文化熔炉"政策，鼓励文化融合
4. 基于历史传统确立单一文化主体地位

这将定义"我们是谁"。""",
            choices=[
                Choice(
                    id="l3_c1",
                    description="多元文化自治",
                    impact_hints={
                        "social_stability": "多元分化",
                        "public_support": "群体认同"
                    },
                    indicator_changes={
                        "social_stability": -5,
                        "public_support": 10
                    },
                    ideology_changes={
                        "pluralism_monism": 30,
                        "universal_particular": -20,
                        "identity_reason": -10
                    }
                ),
                Choice(
                    id="l3_c2",
                    description="统一国家认同",
                    impact_hints={
                        "social_stability": "短期冲突",
                        "international": "民族主义"
                    },
                    indicator_changes={
                        "social_stability": -10,
                        "international": 5
                    },
                    ideology_changes={
                        "pluralism_monism": -25,
                        "nationalism_cosmopolitan": 20
                    }
                ),
                Choice(
                    id="l3_c3",
                    description="文化熔炉融合",
                    impact_hints={
                        "social_stability": "渐进",
                        "political_freedom": "文化自由"
                    },
                    indicator_changes={
                        "social_stability": 5,
                        "political_freedom": 5
                    },
                    ideology_changes={
                        "universal_particular": 15,
                        "identity_reason": 10
                    }
                ),
                Choice(
                    id="l3_c4",
                    description="确立文化主体",
                    impact_hints={
                        "social_stability": "群体排斥",
                        "political_freedom": "限制"
                    },
                    indicator_changes={
                        "social_stability": -15,
                        "political_freedom": -10
                    },
                    ideology_changes={
                        "pluralism_monism": -30,
                        "universal_particular": 25,
                        "secular_religious": 10
                    }
                ),
            ],
            skill_reference="identity-logic-override-mechanism"
        )

        # === 关卡4: 政治参与制度 ===
        levels[4] = Level(
            level_num=4,
            title="民主的考验",
            crisis_type="political",
            scenario="""民主制度建立后面临考验。极端政治力量开始活跃：

1. 保持完全开放的民主，所有政党平等竞争
2. 设置门槛限制极端政党参与
3. 加强政府对政治的引导和控制
4. 建立强有力的监察体系监督政治

民主如何应对自身的挑战？""",
            choices=[
                Choice(
                    id="l4_c1",
                    description="完全开放民主",
                    impact_hints={
                        "political_freedom": "充分保障",
                        "social_stability": "极端风险"
                    },
                    indicator_changes={
                        "political_freedom": 10,
                        "social_stability": -10
                    },
                    ideology_changes={
                        "democracy_authority": 15,
                        "equality_liberty": 10
                    }
                ),
                Choice(
                    id="l4_c2",
                    description="限制极端政党",
                    impact_hints={
                        "political_freedom": "部分限制",
                        "social_stability": "维护稳定"
                    },
                    indicator_changes={
                        "political_freedom": -10,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "democracy_authority": -10,
                        "centralization": 10
                    }
                ),
                Choice(
                    id="l4_c3",
                    description="政府引导政治",
                    impact_hints={
                        "political_freedom": "引导而非强制",
                        "public_support": "塑造共识"
                    },
                    indicator_changes={
                        "political_freedom": -5,
                        "public_support": 5
                    },
                    ideology_changes={
                        "centralization": 15,
                        "nationalism_cosmopolitan": 10
                    }
                ),
                Choice(
                    id="l4_c4",
                    description="强力监察体系",
                    impact_hints={
                        "political_freedom": "约束",
                        "social_stability": "防腐"
                    },
                    indicator_changes={
                        "political_freedom": -15,
                        "social_stability": 5
                    },
                    ideology_changes={
                        "centralization": 20,
                        "equality_liberty": -10
                    }
                ),
            ],
            skill_reference="regime-limited-theory"
        )

        # === 关卡5: 财富分配政策 ===
        levels[5] = Level(
            level_num=5,
            title="分蛋糕的艺术",
            crisis_type="economic",
            scenario="""经济有所发展后，贫富差距开始拉大。民众对分配问题日益敏感：

1. 实施高福利政策，大幅缩小贫富差距
2. 坚持"先富带动后富"，让市场决定分配
3. 建立累进税制和转移支付
4. 对富豪和企业实行严厉再分配

效率与公平，如何平衡？""",
            choices=[
                Choice(
                    id="l5_c1",
                    description="高福利政策",
                    impact_hints={
                        "economy": "负担加重",
                        "public_support": "广泛支持",
                        "social_stability": "保障底线"
                    },
                    indicator_changes={
                        "economy": -10,
                        "public_support": 15,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "equality_liberty": 25,
                        "capital_labor": -20
                    }
                ),
                Choice(
                    id="l5_c2",
                    description="先富带动后富",
                    impact_hints={
                        "economy": "激励增长",
                        "public_support": "分化",
                        "social_stability": "分化"
                    },
                    indicator_changes={
                        "economy": 15,
                        "public_support": -5,
                        "social_stability": -10
                    },
                    ideology_changes={
                        "equality_liberty": -15,
                        "capital_labor": 20
                    }
                ),
                Choice(
                    id="l5_c3",
                    description="累进税制",
                    impact_hints={
                        "economy": "适度",
                        "public_support": "中产支持",
                        "social_stability": "缓和矛盾"
                    },
                    indicator_changes={
                        "economy": 0,
                        "public_support": 10,
                        "social_stability": 5
                    },
                    ideology_changes={
                        "equality_liberty": 15,
                        "capital_labor": -5
                    }
                ),
                Choice(
                    id="l5_c4",
                    description="严厉再分配",
                    impact_hints={
                        "economy": "资本外流风险",
                        "public_support": "底层支持",
                        "social_stability": "可能引发反弹"
                    },
                    indicator_changes={
                        "economy": -20,
                        "public_support": 10,
                        "social_stability": -5
                    },
                    ideology_changes={
                        "equality_liberty": 30,
                        "capital_labor": -30
                    }
                ),
            ],
            skill_reference="horizontal-social-oppression"
        )

        # === 关卡6: 宗教与世俗 ===
        levels[6] = Level(
            level_num=6,
            title="神圣与世俗",
            crisis_type="cultural",
            scenario="""宗教在社会中影响巨大，不同群体对宗教角色有不同期待：

1. 确立严格的世俗主义，政教完全分离
2. 给予宗教一定公共空间，但不赋予政治权力
3. 建立政教协商机制，宗教参与社会治理
4. 确立国教地位，其他宗教受保护但地位较低

如何处理宗教与国家的关系？""",
            choices=[
                Choice(
                    id="l6_c1",
                    description="严格世俗主义",
                    impact_hints={
                        "political_freedom": "宗教自由",
                        "social_stability": "可能引发反弹"
                    },
                    indicator_changes={
                        "political_freedom": 5,
                        "social_stability": -5
                    },
                    ideology_changes={
                        "secular_religious": 30,
                        "universal_particular": 10
                    }
                ),
                Choice(
                    id="l6_c2",
                    description="宗教有限公共空间",
                    impact_hints={
                        "social_stability": "和谐",
                        "international": "因宗教政策而异"
                    },
                    indicator_changes={
                        "social_stability": 5,
                        "international": 0
                    },
                    ideology_changes={
                        "secular_religious": -10
                    }
                ),
                Choice(
                    id="l6_c3",
                    description="政教协商机制",
                    impact_hints={
                        "political_freedom": "受限",
                        "social_stability": "宗教群体满意"
                    },
                    indicator_changes={
                        "political_freedom": -10,
                        "public_support": 5
                    },
                    ideology_changes={
                        "secular_religious": -25,
                        "centralization": 10
                    }
                ),
                Choice(
                    id="l6_c4",
                    description="确立国教地位",
                    impact_hints={
                        "social_stability": "群体分化",
                        "political_freedom": "宗教少数受限"
                    },
                    indicator_changes={
                        "social_stability": -10,
                        "political_freedom": -15
                    },
                    ideology_changes={
                        "secular_religious": -30,
                        "universal_particular": -20
                    }
                ),
            ],
            skill_reference="comparative-politics-analysis"
        )

        # === 关卡7: 国际关系定位 ===
        levels[7] = Level(
            level_num=7,
            title="站在哪边",
            crisis_type="international",
            scenario="""国际格局复杂，大国博弈日益激烈。你的国家面临选边站的压力：

1. 全面倒向西方阵营，与民主国家结盟
2. 坚持不结盟政策，保持战略自主
3. 深化与新兴大国合作，平衡外交
4. 利用地缘优势，在大国间左右逢源

如何在强国博弈中自处？""",
            choices=[
                Choice(
                    id="l7_c1",
                    description="倒向西方",
                    impact_hints={
                        "international": "西方支持",
                        "political_freedom": "外部压力",
                        "economy": "可能受益"
                    },
                    indicator_changes={
                        "international": 15,
                        "political_freedom": 10,
                        "economy": 5
                    },
                    ideology_changes={
                        "global_local": 20,
                        "nationalism_cosmopolitan": 15
                    }
                ),
                Choice(
                    id="l7_c2",
                    description="不结盟政策",
                    impact_hints={
                        "international": "独立自主",
                        "economy": "可能受限",
                        "social_stability": "减少外部干预"
                    },
                    indicator_changes={
                        "international": 0,
                        "economy": -5,
                        "social_stability": 5
                    },
                    ideology_changes={
                        "global_local": -15,
                        "nationalism_cosmopolitan": -10
                    }
                ),
                Choice(
                    id="l7_c3",
                    description="深化与新兴大国合作",
                    impact_hints={
                        "international": "平衡",
                        "economy": "合作红利",
                        "political_freedom": "可能受限"
                    },
                    indicator_changes={
                        "international": 10,
                        "economy": 10,
                        "political_freedom": -5
                    },
                    ideology_changes={
                        "global_local": 10,
                        "nationalism_cosmopolitan": 5
                    }
                ),
                Choice(
                    id="l7_c4",
                    description="左右逢源",
                    impact_hints={
                        "international": "灵活",
                        "economy": "多方受益",
                        "social_stability": "减少直接对抗"
                    },
                    indicator_changes={
                        "international": 5,
                        "economy": 5,
                        "social_stability": 5
                    },
                    ideology_changes={
                        "global_local": 5,
                        "nationalism_cosmopolitan": 0
                    }
                ),
            ],
            skill_reference="comparative-politics-analysis"
        )

        # === 关卡8: 政治合法性 ===
        levels[8] = Level(
            level_num=8,
            title="权力的来源",
            crisis_type="political",
            scenario="""执政若干年后，面临政治合法性问题。民众开始质疑权力来源：

1. 强调经济发展成就，以此作为合法性基础
2. 诉诸民族主义和国家复兴叙事
3. 逐步开放更多政治参与，建立选举合法性
4. 加强意识形态教育，塑造共同价值观

如何确保政权的长期稳定？""",
            choices=[
                Choice(
                    id="l8_c1",
                    description="经济发展成就",
                    impact_hints={
                        "economy": "持续增长",
                        "public_support": "物质支持",
                        "social_stability": "物质基础"
                    },
                    indicator_changes={
                        "economy": 10,
                        "public_support": 10,
                        "social_stability": 5
                    },
                    ideology_changes={
                        "market_planned": 5,
                        "capital_labor": 5
                    }
                ),
                Choice(
                    id="l8_c2",
                    description="民族主义叙事",
                    impact_hints={
                        "nationalism": "高涨",
                        "international": "可能恶化",
                        "social_stability": "内部团结"
                    },
                    indicator_changes={
                        "nationalism_cosmopolitan": -15,
                        "international": -10,
                        "social_stability": 10
                    },
                    ideology_changes={
                        "nationalism_cosmopolitan": 25,
                        "global_local": -20
                    }
                ),
                Choice(
                    id="l8_c3",
                    description="选举政治",
                    impact_hints={
                        "political_freedom": "充分保障",
                        "social_stability": "选举风险",
                        "public_support": "民意导向"
                    },
                    indicator_changes={
                        "political_freedom": 15,
                        "social_stability": -10,
                        "public_support": 10
                    },
                    ideology_changes={
                        "democracy_authority": 20,
                        "equality_liberty": 15
                    }
                ),
                Choice(
                    id="l8_c4",
                    description="意识形态教育",
                    impact_hints={
                        "political_freedom": "思想引导",
                        "social_stability": "共识",
                        "public_support": "价值观支撑"
                    },
                    indicator_changes={
                        "political_freedom": -10,
                        "social_stability": 10,
                        "public_support": 5
                    },
                    ideology_changes={
                        "centralization": 15,
                        "pluralism_monism": -15
                    }
                ),
            ],
            skill_reference="political-legitimacy-bundling"
        )

        # === 关卡9: 异见与秩序 ===
        levels[9] = Level(
            level_num=9,
            title="反对的声音",
            crisis_type="political",
            scenario="""社会出现不同声音。反对派、知识分子、公民社会组织开始活跃：

1. 严厉镇压异见，维护政治稳定
2. 有限容忍，给不同声音一定空间
3. 完全开放言论，允许尖锐批评
4. 将异见者纳入体制，参与政治协商

如何处理反对力量？""",
            choices=[
                Choice(
                    id="l9_c1",
                    description="严厉镇压",
                    impact_hints={
                        "political_freedom": "大幅下降",
                        "social_stability": "短期稳定",
                        "international": "批评"
                    },
                    indicator_changes={
                        "political_freedom": -25,
                        "social_stability": 10,
                        "international": -15
                    },
                    ideology_changes={
                        "democracy_authority": -25,
                        "centralization": 25
                    }
                ),
                Choice(
                    id="l9_c2",
                    description="有限容忍",
                    impact_hints={
                        "political_freedom": "有限",
                        "social_stability": "可控",
                        "public_support": "部分支持"
                    },
                    indicator_changes={
                        "political_freedom": -5,
                        "social_stability": 0,
                        "public_support": 5
                    },
                    ideology_changes={
                        "democracy_authority": 5,
                        "centralization": 5
                    }
                ),
                Choice(
                    id="l9_c3",
                    description="完全开放",
                    impact_hints={
                        "political_freedom": "充分",
                        "social_stability": "风险",
                        "public_support": "表达空间"
                    },
                    indicator_changes={
                        "political_freedom": 20,
                        "social_stability": -15,
                        "public_support": 10
                    },
                    ideology_changes={
                        "democracy_authority": 25,
                        "equality_liberty": 20
                    }
                ),
                Choice(
                    id="l9_c4",
                    description="纳入体制协商",
                    impact_hints={
                        "political_freedom": "有限",
                        "social_stability": "和谐",
                        "public_support": "参与感"
                    },
                    indicator_changes={
                        "political_freedom": 0,
                        "social_stability": 10,
                        "public_support": 10
                    },
                    ideology_changes={
                        "democracy_authority": 10,
                        "pluralism_monism": 10
                    }
                ),
            ],
            skill_reference="south-africa-democratic-transition-analysis"
        )

        # === 关卡10: 历史抉择 ===
        levels[10] = Level(
            level_num=10,
            title="历史关口",
            crisis_type="comprehensive",
            scenario="""执政多年后，国家来到新的历史关口。回顾过往，你面临最终抉择：

1. 深化改革，向更民主化方向迈进
2. 巩固现有模式，强化国家治理能力
3. 寻求突破，走一条新路
4. 保持现状，避免激进变革

你的选择将决定国家的未来走向。""",
            choices=[
                Choice(
                    id="l10_c1",
                    description="深化民主改革",
                    impact_hints={
                        "political_freedom": "大幅提升",
                        "social_stability": "转型风险",
                        "public_support": "改革期待"
                    },
                    indicator_changes={
                        "political_freedom": 20,
                        "social_stability": -5,
                        "public_support": 15
                    },
                    ideology_changes={
                        "democracy_authority": 30,
                        "equality_liberty": 15,
                        "global_local": 10
                    }
                ),
                Choice(
                    id="l10_c2",
                    description="巩固现有模式",
                    impact_hints={
                        "political_freedom": "保持",
                        "social_stability": "稳定",
                        "economy": "持续发展"
                    },
                    indicator_changes={
                        "political_freedom": 0,
                        "social_stability": 10,
                        "economy": 10
                    },
                    ideology_changes={
                        "centralization": 10,
                        "nationalism_cosmopolitan": 5
                    }
                ),
                Choice(
                    id="l10_c3",
                    description="寻求新突破",
                    impact_hints={
                        "political_freedom": "探索",
                        "social_stability": "不确定性",
                        "public_support": "期待"
                    },
                    indicator_changes={
                        "political_freedom": 10,
                        "social_stability": -5,
                        "public_support": 5
                    },
                    ideology_changes={
                        "identity_reason": 15,
                        "ascriptive_achieved": 10
                    }
                ),
                Choice(
                    id="l10_c4",
                    description="保持现状",
                    impact_hints={
                        "political_freedom": "维持",
                        "social_stability": "延续",
                        "economy": "惯性"
                    },
                    indicator_changes={
                        "political_freedom": 0,
                        "social_stability": 5,
                        "economy": 5
                    },
                    ideology_changes={
                        "democracy_authority": 0,
                        "centralization": 0,
                        "pluralism_monism": 0
                    }
                ),
            ],
            skill_reference="comparative-politics-analysis"
        )

        return levels

    def get_level(self, level_num: int) -> Optional[Level]:
        """获取指定关卡"""
        return self._levels.get(level_num)

    def get_total_levels(self) -> int:
        """获取关卡总数"""
        return len(self._levels)

    @property
    def all_levels(self) -> List[Level]:
        """获取所有关卡（按序号排序）"""
        return [self._levels[i] for i in sorted(self._levels.keys())]
