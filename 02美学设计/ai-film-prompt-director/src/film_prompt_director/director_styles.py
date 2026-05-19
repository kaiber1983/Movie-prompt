from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DirectorStyleProfile:
    key: str
    name: str
    description: str
    visual_keywords: str
    movement_bias: str
    composition_bias: str
    lighting_bias: str
    lens_bias: str
    sound_bias: str


DIRECTOR_STYLES: dict[str, DirectorStyleProfile] = {
    "cold_suspense": DirectorStyleProfile(
        key="cold_suspense",
        name="冷峻悬疑",
        description="低调光、克制表演、延迟揭示，用暗部、门框、局部细节制造压迫感。",
        visual_keywords="冷峻悬疑，高反差低照度，暗部保留，克制写实",
        movement_bias="固定机位、慢推入、焦点转移、缓慢拉出",
        composition_bias="前景遮挡、门框取景、主体偏离中心、暗部留白",
        lighting_bias="低调光、侧逆光、局部硬光、轮廓光",
        lens_bias="35mm自然广角、50mm标准镜头、70mm中长焦、100mm微距感",
        sound_bias="低频环境音、细微拟音放大、音乐戛然而止",
    ),
    "wong_kar_wai": DirectorStyleProfile(
        key="wong_kar_wai",
        name="王家卫式情绪",
        description="霓虹、玻璃反射、慢动作和情绪独白感，强调人物孤独和暧昧距离。",
        visual_keywords="霓虹色彩，玻璃反射，潮湿街灯，情绪化慢动作，高级胶片感",
        movement_bias="慢推入、横向跟拍、轻微手持、慢动作停顿",
        composition_bias="玻璃/镜面遮挡，人物被空间切割，偏侧构图，大面积色块",
        lighting_bias="霓虹混合光、彩色侧光、雨夜反射光、低照度柔光",
        lens_bias="35mm环境人像、50mm标准镜头、85mm情绪特写",
        sound_bias="环境声贴近、旧唱片质感、呼吸和衣料摩擦被放大",
    ),
    "villeneuve_sci_fi": DirectorStyleProfile(
        key="villeneuve_sci_fi",
        name="维伦纽瓦式科幻",
        description="宏大空间、极简构图、雾化光线和缓慢运动，强调人被环境吞没。",
        visual_keywords="极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感",
        movement_bias="极慢推轨、缓慢升降、远景固定、缓慢拉出",
        composition_bias="中心对称、大留白、人物极小化、建筑压迫感",
        lighting_bias="体积光、扩散冷光、沙尘/雾气透光、高反差轮廓光",
        lens_bias="24mm广角、35mm自然广角、70mm压缩空间",
        sound_bias="深低频无人机音、空间混响、机械远鸣",
    ),
    "nolan_high_concept": DirectorStyleProfile(
        key="nolan_high_concept",
        name="诺兰式高概念",
        description="清晰因果、强节奏推进、IMAX感大画幅和时间压力，强调结构性悬念。",
        visual_keywords="高概念悬念，IMAX质感，清晰空间逻辑，冷硬现实主义",
        movement_bias="推轨、跟拍、快速切入、稳定环绕、压迫式推进",
        composition_bias="强透视线、几何中心、人物与结构形成对抗",
        lighting_bias="自然硬光、冷色环境光、高反差实景光",
        lens_bias="24mm广角、35mm广角叙事、50mm标准镜头",
        sound_bias="时钟脉冲、低频上升、节奏型打击乐",
    ),
    "hou_hsiao_hsien": DirectorStyleProfile(
        key="hou_hsiao_hsien",
        name="侯孝贤式静观",
        description="长镜头、固定机位、空间纵深和生活流动作，让情绪在距离中自然浮现。",
        visual_keywords="静观长镜头，自然光，空间纵深，生活流写实，含蓄克制",
        movement_bias="固定机位、极慢摇摄、长时间停留、少切换",
        composition_bias="纵深调度、门窗分层、人物在空间中自然进出",
        lighting_bias="自然窗光、低对比柔光、环境光保留真实层次",
        lens_bias="35mm自然广角、50mm标准镜头",
        sound_bias="真实环境声、远处人声、空间自然混响",
    ),
}


def get_director_style(key: str) -> DirectorStyleProfile:
    return DIRECTOR_STYLES.get(key, DIRECTOR_STYLES["cold_suspense"])


def director_style_options() -> str:
    return "/".join(DIRECTOR_STYLES.keys())
