"""
命令行入口

提供终端交互式游戏体验。
所有配置通过 src.config 统一管理。
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from src.config import get_config
from src.game import GameEngine


def main():
    """主函数"""
    print("\n" + "=" * 70)
    print("  你的国家怎么走 - 意识形态模拟游戏")
    print("=" * 70)
    print("\n在这个游戏中，你将扮演一个国家的领导人，")
    print("通过10个关卡的决策，引导国家的发展方向。")
    print("\n每个决策都会影响国家的治理指标和意识形态倾向。")
    print("\n最终，系统会根据你的选择，找出与你意识形态最相近的现实国家。")
    print("=" * 70 + "\n")

    # 加载配置
    config = get_config()
    try:
        config.validate()
    except ValueError as e:
        print(f"\n❌ 配置错误：{str(e)}")
        print("\n请创建 .env 文件：")
        print("  DASHSCOPE_API_KEY=your_api_key")
        print("\n获取 API Key: https://bailian.console.aliyun.com/")
        return

    print(f"✓ 模型：{config.model_name}")
    print(f"✓ API地址：{config.api_url}\n")

    # 初始化游戏
    engine = GameEngine(llm_config=config)

    # 选择初始化方式
    print("【国家初始化】")
    print("\n请选择初始化方式：")
    print("  1. 使用预设国家")
    print("  2. 自定义国家")

    while True:
        choice = input("\n请输入选项编号 (1-2): ").strip()
        if choice == "1":
            _choose_preset(engine)
            break
        elif choice == "2":
            _create_custom(engine)
            break
        else:
            print("无效输入，请输入1或2")

    # 游戏主循环
    while engine.current_level <= engine.total_levels:
        _play_level(engine)

    # 最终评估
    _show_evaluation(engine)


def _choose_preset(engine: GameEngine) -> None:
    """选择预设国家"""
    print("\n【预设国家】")
    print("\n1. 新兴民主国家")
    print("   经济: 50, 政治自由: 60, 社会稳定: 55, 国际关系: 50")
    print("\n2. 威权转型国家")
    print("   经济: 55, 政治自由: 30, 社会稳定: 60, 国际关系: 45")
    print("\n3. 传统部落社会")
    print("   经济: 30, 政治自由: 20, 社会稳定: 50, 国际关系: 30")

    presets = {
        "1": ("新兴民主国家", {"economy": 50, "political_freedom": 60, "social_stability": 55, "international": 50, "public_support": 55}),
        "2": ("威权转型国家", {"economy": 55, "political_freedom": 30, "social_stability": 60, "international": 45, "public_support": 50}),
        "3": ("传统部落社会", {"economy": 30, "political_freedom": 20, "social_stability": 50, "international": 30, "public_support": 40}),
    }

    while True:
        choice = input("\n请选择预设 (1-3): ").strip()
        if choice in presets:
            name, indicators = presets[choice]
            print(f"\n已选择: {name}")
            engine.initialize(name, indicators)
            break
        else:
            print("无效输入，请输入1-3")


def _create_custom(engine: GameEngine) -> None:
    """创建自定义国家"""
    print("\n【自定义国家】")
    name = input("\n请输入国家名称: ").strip() or "自定义国家"

    print("\n请设置初始指标（0-100，直接回车使用默认值50）：")
    indicators = {}
    names = {
        "economy": "经济发展",
        "political_freedom": "政治自由度",
        "social_stability": "社会稳定",
        "international": "国际关系",
        "public_support": "民众支持度",
    }

    for key, display_name in names.items():
        while True:
            value_str = input(f"  {display_name}: ").strip()
            if not value_str:
                indicators[key] = 50
                break
            try:
                value = int(value_str)
                if 0 <= value <= 100:
                    indicators[key] = value
                    break
                else:
                    print("    请输入0-100之间的数字")
            except ValueError:
                print("    请输入有效的数字")

    print(f"\n国家 '{name}' 创建成功！")
    engine.initialize(name, indicators)


def _play_level(engine: GameEngine) -> None:
    """执行单个关卡"""
    level = engine.get_level(engine.current_level)
    if not level:
        return

    print("\n" + "=" * 70)
    print(f"  第 {level.level_num} 关：{level.title}")
    print("=" * 70)

    # 显示当前状态
    state = engine.state
    print(f"\n【当前国家状态：{state.name}】")

    print("\n【治理指标】")
    for key, value in state.get_all_indicators().items():
        bar = "█" * (value // 5) + "░" * (20 - value // 5)
        print(f"  {key:12s}: [{bar}] {value:3d}/100")

    # 显示情境
    print("\n【危机情境】")
    print(level.scenario)

    # 显示选项
    print("\n【可选决策】")
    for i, choice in enumerate(level.choices, 1):
        print(f"\n{i}. {choice.description}")
        if choice.impact_hints:
            print("   影响提示:")
            for indicator, hint in choice.impact_hints.items():
                print(f"     - {indicator}: {hint}")

    # 获取选择
    while True:
        choice_input = input(f"\n请输入你的选择 (1-{len(level.choices)}): ").strip()
        try:
            choice_num = int(choice_input)
            if 1 <= choice_num <= len(level.choices):
                choice_id = level.choices[choice_num - 1].id
                break
            else:
                print(f"无效输入，请输入1-{len(level.choices)}")
        except ValueError:
            print("请输入有效的数字")

    # 提交选择
    print("\n" + "-" * 70)
    print("  正在分析你的决策...")
    print("-" * 70)

    result = engine.submit_choice(level.level_num, choice_id)

    # 显示分析
    print("\n【AI分析】")
    print(result["analysis"]["text"])

    # 显示变化
    print("\n【治理指标变化】")
    for indicator, change in result["changes"]["indicators"].items():
        if change > 0:
            print(f"  {indicator}: +{change}")
        elif change < 0:
            print(f"  {indicator}: {change}")

    if result["changes"]["ideology"]:
        print("\n【意识形态倾向变化】")
        for dim, change in result["changes"]["ideology"].items():
            name = engine.IDEOLOGY_NAMES.get(dim, dim)
            if change > 0:
                print(f"  {name}: +{change}")
            elif change < 0:
                print(f"  {name}: {change}")

    input("\n按回车键继续...")


def _show_evaluation(engine: GameEngine) -> None:
    """显示最终评估"""
    print("\n" + "=" * 70)
    print("  最终评估")
    print("=" * 70)

    result = engine.evaluate()

    # 显示最终状态
    state = result.final_state
    print(f"\n【你的国家最终状态：{state.name}】")

    print("\n【治理指标】")
    for key, value in state.get_all_indicators().items():
        bar = "█" * (value // 5) + "░" * (20 - value // 5)
        print(f"  {key:12s}: [{bar}] {value:3d}/100")

    # 相似国家
    print("\n" + "=" * 70)
    print("  🎯 与你意识形态最相近的现实国家")
    print("=" * 70)

    for country in result.similar_countries:
        print(f"\n  {country['name']} ({country['name_en']})")
        print(f"      相似度：{country['similarity']}%")
        print(f"      区域：{country['region']}")
        print(f"      标签：{', '.join(country['tags'])}")

    print("\n" + "=" * 70)
    print("  游戏结束，感谢游玩！")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n游戏已中断")
    except Exception as e:
        print(f"\n游戏出错: {e}")
        import traceback
        traceback.print_exc()
