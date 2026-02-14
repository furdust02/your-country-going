"""
REST API 服务

提供游戏 Web 接口。
所有大模型配置通过 src.config 统一管理。
"""

import os
import sys
import json
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

# 添加项目根目录到路径
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from src.config import LLMConfig, get_config
from src.game import GameEngine, GameResult

app = Flask(__name__)
CORS(app)

# 全局游戏会话
_sessions: dict = {}


def get_llm_config() -> LLMConfig:
    """获取并验证LLM配置"""
    config = get_config()
    try:
        config.validate()
        return config
    except ValueError as e:
        raise ValueError(
            f"LLM配置错误: {str(e)}\n"
            "请创建 .env 文件：DASHSCOPE_API_KEY=your_api_key"
        )


def serialize_country_state(state) -> dict:
    """序列化国家状态"""
    return {
        "name": state.name,
        "indicators": state.get_all_indicators(),
        "ideology_scores": state.get_all_ideology_scores(),
    }


def serialize_level(level) -> dict:
    """序列化关卡"""
    return {
        "level_num": level.level_num,
        "title": level.title,
        "crisis_type": level.crisis_type,
        "scenario": level.scenario,
        "choices": [
            {
                "id": c.id,
                "description": c.description,
                "impact_hints": c.impact_hints,
            }
            for c in level.choices
        ],
        "skill_reference": level.skill_reference,
    }


def serialize_evaluation(result: GameResult) -> dict:
    """序列化最终评估"""
    return {
        "country": serialize_country_state(result.final_state),
        "similar_countries": result.similar_countries,
        "decision_history": result.decision_history,
    }


# ==================== API 端点 ====================

@app.route("/api/health", methods=["GET"])
def health_check():
    """健康检查"""
    return jsonify({"status": "ok", "message": "游戏服务运行中"})


@app.route("/api/presets", methods=["GET"])
def get_presets():
    """获取预设国家"""
    presets = {
        "1": {
            "id": "1",
            "name": "新兴民主国家",
            "description": "经济: 50, 政治自由: 60, 社会稳定: 55",
            "indicators": {
                "economy": 50,
                "political_freedom": 60,
                "social_stability": 55,
                "international": 50,
                "public_support": 55,
            },
        },
        "2": {
            "id": "2",
            "name": "威权转型国家",
            "description": "经济: 55, 政治自由: 30, 社会稳定: 60",
            "indicators": {
                "economy": 55,
                "political_freedom": 30,
                "social_stability": 60,
                "international": 45,
                "public_support": 50,
            },
        },
        "3": {
            "id": "3",
            "name": "传统部落社会",
            "description": "经济: 30, 政治自由: 20, 社会稳定: 50",
            "indicators": {
                "economy": 30,
                "political_freedom": 20,
                "social_stability": 50,
                "international": 30,
                "public_support": 40,
            },
        },
    }
    return jsonify({"presets": presets})


@app.route("/api/game/init", methods=["POST"])
def init_game():
    """初始化游戏"""
    data = request.json or {}
    session_id = f"session_{datetime.now().strftime('%Y%m%d%H%M%S')}"

    # 获取LLM配置（会验证）
    config = get_llm_config()
    engine = GameEngine(llm_config=config)

    # 初始化国家
    if data.get("type") == "custom":
        name = data.get("name", "自定义国家")
        indicators = data.get("indicators", {})
        engine.initialize(name, indicators)
    else:
        preset = data.get("preset", "1")
        presets = {
            "1": ("新兴民主国家", {"economy": 50, "political_freedom": 60, "social_stability": 55, "international": 50, "public_support": 55}),
            "2": ("威权转型国家", {"economy": 55, "political_freedom": 30, "social_stability": 60, "international": 45, "public_support": 50}),
            "3": ("传统部落社会", {"economy": 30, "political_freedom": 20, "social_stability": 50, "international": 30, "public_support": 40}),
        }
        name, indicators = presets.get(preset, presets["1"])
        engine.initialize(name, indicators)

    _sessions[session_id] = engine

    return jsonify({
        "session_id": session_id,
        "country": serialize_country_state(engine.state),
        "current_level": engine.current_level,
        "total_levels": engine.total_levels,
    })


@app.route("/api/game/state/<session_id>", methods=["GET"])
def get_game_state(session_id: str):
    """获取游戏状态"""
    engine = _sessions.get(session_id)
    if not engine:
        return jsonify({"error": "session not found"}), 404

    return jsonify({
        "session_id": session_id,
        "country": serialize_country_state(engine.state),
        "current_level": engine.current_level,
        "total_levels": engine.total_levels,
    })


@app.route("/api/levels/<int:level_num>/<session_id>", methods=["GET"])
def get_level(level_num: int, session_id: str):
    """获取关卡信息"""
    engine = _sessions.get(session_id)
    if not engine:
        return jsonify({"error": "session not found"}), 404

    level = engine.get_level(level_num)
    if not level:
        return jsonify({"error": "level not found"}), 404

    return jsonify({
        "level": serialize_level(level),
        "current_state": serialize_country_state(engine.state),
    })


@app.route("/api/levels/<int:level_num>/choice/<session_id>", methods=["POST"])
def submit_choice(level_num: int, session_id: str):
    """提交决策"""
    engine = _sessions.get(session_id)
    if not engine:
        return jsonify({"error": "session not found"}), 404

    data = request.json or {}
    choice_id = data.get("choice_id")
    if not choice_id:
        return jsonify({"error": "choice_id required"}), 400

    try:
        result = engine.submit_choice(level_num, choice_id)
        return jsonify(result)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/evaluate/<session_id>", methods=["GET"])
def get_evaluation(session_id: str):
    """最终评估"""
    engine = _sessions.get(session_id)
    if not engine:
        return jsonify({"error": "session not found"}), 404

    try:
        result = engine.evaluate()
        return jsonify(serialize_evaluation(result))
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 400


# ==================== 存档管理 ====================

@app.route("/api/saves", methods=["GET"])
def list_saves():
    """列出存档"""
    save_dir = os.path.join(PROJECT_ROOT, "saves")
    if not os.path.exists(save_dir):
        return jsonify({"saves": []})

    saves = []
    for f in os.listdir(save_dir):
        if f.endswith(".json"):
            saves.append({
                "name": f[:-5],
                "created": datetime.fromtimestamp(
                    os.path.getctime(os.path.join(save_dir, f))
                ).isoformat(),
            })

    return jsonify({"saves": saves})


@app.route("/api/save/<session_id>", methods=["POST"])
def save_game(session_id: str):
    """保存游戏"""
    engine = _sessions.get(session_id)
    if not engine:
        return jsonify({"error": "session not found"}), 404

    data = request.json or {}
    save_name = data.get("name", f"save_{session_id}")

    save_data = {
        "session_id": session_id,
        "country_state": engine.state.to_dict(),
        "current_level": engine.current_level,
        "saved_at": datetime.now().isoformat(),
    }

    save_dir = os.path.join(PROJECT_ROOT, "saves")
    os.makedirs(save_dir, exist_ok=True)

    save_path = os.path.join(save_dir, f"{save_name}.json")
    with open(save_path, "w", encoding="utf-8") as f:
        json.dump(save_data, f, ensure_ascii=False, indent=2)

    return jsonify({"success": True, "save_name": save_name})


@app.route("/api/load/<save_name>", methods=["POST"])
def load_game(save_name: str):
    """加载存档"""
    save_path = os.path.join(PROJECT_ROOT, "saves", f"{save_name}.json")

    if not os.path.exists(save_path):
        return jsonify({"error": "save not found"}), 404

    with open(save_path, "r", encoding="utf-8") as f:
        save_data = json.load(f)

    # 验证配置
    config = get_llm_config()

    # 重建游戏
    engine = GameEngine(llm_config=config)
    engine.initialize(
        name=save_data["country_state"]["name"],
        indicators=save_data["country_state"]["indicators"],
        ideology_scores=save_data["country_state"].get("ideology_scores"),
    )

    session_id = f"session_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    _sessions[session_id] = engine

    return jsonify({
        "session_id": session_id,
        "country": serialize_country_state(engine.state),
        "current_level": engine.current_level,
        "total_levels": engine.total_levels,
        "saved_at": save_data.get("saved_at"),
    })


if __name__ == "__main__":
    print("=" * 60)
    print("  你的国家怎么走 - REST API 服务")
    print("=" * 60)

    # 验证配置
    try:
        get_llm_config()
        print("✓ LLM 配置有效")
    except ValueError as e:
        print(f"✗ {e}")
        exit(1)

    print("\nAPI 端点：")
    print("  GET  /api/health          - 健康检查")
    print("  POST /api/game/init       - 初始化游戏")
    print("  GET  /api/game/state/<id> - 获取游戏状态")
    print("  GET  /api/levels/<n>/<id> - 获取关卡信息")
    print("  POST /api/levels/<n>/choice/<id> - 提交决策")
    print("  GET  /api/evaluate/<id>   - 最终评估")
    print("  GET  /api/saves           - 列出存档")
    print("  POST /api/save/<id>       - 保存游戏")
    print("  POST /api/load/<name>     - 加载存档")
    print("  GET  /api/presets         - 获取预设列表")
    print("\n" + "=" * 60)

    app.run(host="0.0.0.0", port=5000, debug=True)
