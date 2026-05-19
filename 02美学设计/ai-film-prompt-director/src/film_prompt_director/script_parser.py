from __future__ import annotations

import re


ROLE_ALIASES = {
    "她": "女主角",
    "他": "男主角",
    "女儿": "女儿",
    "父亲": "父亲",
    "母亲": "母亲",
    "男人": "男人",
    "女人": "女人",
    "孩子": "孩子",
    "主角": "主角",
}


def split_script_units(script: str) -> list[str]:
    normalized = re.sub(r"\s+", " ", script.strip())
    if not normalized:
        return ["镜头中主体保持静止，环境发生细微变化"]
    units = [item.strip() for item in re.split(r"[。！？!?；;\n]+", normalized) if item.strip()]
    return units or [normalized]


def split_script_scenes(script: str, max_units_per_scene: int = 6) -> list[str]:
    text = script.strip()
    if not text:
        return ["镜头中主体保持静止，环境发生细微变化"]

    explicit_parts = [part.strip() for part in re.split(r"(?:\n\s*){2,}|第[一二三四五六七八九十百\d]+场[：:]?", text) if part.strip()]
    if len(explicit_parts) > 1:
        return explicit_parts

    units = split_script_units(text)
    if len(units) <= max_units_per_scene:
        return [text]

    scenes: list[str] = []
    for index in range(0, len(units), max_units_per_scene):
        scenes.append("。".join(units[index : index + max_units_per_scene]) + "。")
    return scenes


def infer_location(script: str) -> str:
    compound = [
        ("老宅", "门口", "老宅门口"),
        ("楼梯", "尽头", "楼梯尽头"),
        ("老宅", "客厅", "老宅客厅"),
        ("医院", "走廊", "医院走廊"),
        ("雨", "街", "雨夜街道"),
        ("车", "内", "车内空间"),
    ]
    for a, b, result in compound:
        if a in script and b in script:
            return result
    candidates = [
        "楼梯尽头",
        "老宅门口",
        "老宅",
        "客厅",
        "楼梯",
        "门口",
        "走廊",
        "医院",
        "办公室",
        "街道",
        "雨夜",
        "房间",
        "车内",
        "天台",
        "码头",
        "仓库",
        "学校",
        "庭院",
    ]
    for item in candidates:
        if item in script:
            if item == "雨夜":
                return "雨夜街道"
            return item
    if "门" in script and "黑暗" in script:
        return "昏暗室内空间"
    return "核心场景"


def infer_characters(script: str) -> list[str]:
    names: list[str] = []
    explicit_roles = [key for key in ROLE_ALIASES if key not in {"她", "他"} and key in script]
    for key, alias in ROLE_ALIASES.items():
        if key == "她" and any(role in script for role in ["女儿", "母亲", "女人"]):
            continue
        if key == "他" and any(role in script for role in ["父亲", "男人", "孩子", "主角"]):
            continue
        if key in script and alias not in names:
            names.append(alias)
    if "她" in script and "父亲" in script and "女主角" in names:
        names[names.index("女主角")] = "女儿"
    if explicit_roles:
        names = [name for name in names if name not in {"女主角", "男主角"} or name in [ROLE_ALIASES[role] for role in explicit_roles]]
    if not names:
        names.append("主角")
    return names[:4]


def infer_props(script: str) -> list[str]:
    props = []
    for item in ["遗书", "信", "照片", "手机", "钥匙", "杯", "刀", "枪", "伞", "药", "戒指", "箱子"]:
        if item in script and item not in props:
            props.append(item)
    return props or ["关键道具"]


def infer_genre(script: str) -> str:
    genre_map = [
        (["遗书", "黑暗", "尸", "血", "死", "门", "失踪"], "悬疑惊悚"),
        (["追", "逃", "爆炸", "枪", "撞", "杀"], "动作犯罪"),
        (["哭", "离开", "分手", "婚礼", "拥抱"], "情感剧情"),
        (["飞船", "机器人", "星球", "未来", "AI"], "科幻电影"),
        (["皇帝", "王爷", "宫", "剑", "江湖"], "古风权谋"),
    ]
    for keys, genre in genre_map:
        if any(key in script for key in keys):
            return genre
    return "作者电影短片"


def infer_mood(script: str) -> str:
    mood_map = [
        (["遗书", "黑暗", "尸", "血", "死", "门"], "悬疑、压抑"),
        (["追", "逃", "爆炸", "枪", "撞"], "紧张、危险"),
        (["哭", "离开", "分手", "雨"], "悲伤、孤独"),
        (["拥抱", "笑", "回家"], "温暖、释然"),
    ]
    for keys, mood in mood_map:
        if any(key in script for key in keys):
            return mood
    return "克制、电影感"


def choose_shot_count(duration: int, requested: int | None) -> int:
    if requested:
        return max(3, min(requested, 20))
    if duration <= 20:
        return 4
    if duration <= 45:
        return 6
    if duration <= 90:
        return 8
    return 12
