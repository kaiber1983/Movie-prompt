import json
import re

from film_prompt_director.director_styles import DirectorStyleProfile, get_director_style
from film_prompt_director.models import AgentSection, ProjectPlan, ProjectRequest, SceneBreakdown, Shot, ShotBenchScore, VisualAsset

from film_prompt_director.providers import LLMProvider
from film_prompt_director.script_parser import (
    choose_shot_count,
    infer_characters,
    infer_genre,
    infer_location,
    infer_mood,
    infer_props,
    split_script_scenes,
    split_script_units,
)


class SeedanceFilmWorkflow:
    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def run(self, request: ProjectRequest) -> ProjectPlan:
        scene_texts = split_script_scenes(request.script)
        characters = self._unique_items(item for scene in scene_texts for item in infer_characters(scene))
        location = infer_location(request.script)
        mood = infer_mood(request.script)
        genre = infer_genre(request.script)
        props = self._unique_items(item for scene in scene_texts for item in infer_props(scene))
        director_style = get_director_style(request.director_style)
        scenes = self._build_scene_breakdowns(scene_texts, request, characters, props)
        plan = ProjectPlan(request=request, genre=genre)
        plan.scenes.extend(scenes)
        plan.assets.extend(self._build_assets(characters, scenes, props, mood, genre, director_style))
        plan.sections.extend(self._build_sections(request, characters, location, props, mood, genre, director_style))
        plan.sections.extend(self._build_remote_sections(request, characters, location, props, mood, genre, director_style))
        plan.shots.extend(self._build_shots(request, scene_texts, scenes, characters, location, mood, props, director_style))
        return plan

    def _unique_items(self, items) -> list[str]:
        result: list[str] = []
        for item in items:
            if item and item not in result:
                result.append(item)
        return result or ["主角"]

    def _build_scene_breakdowns(
        self, scene_texts: list[str], request: ProjectRequest, fallback_characters: list[str], fallback_props: list[str]
    ) -> list[SceneBreakdown]:
        total_units = sum(len(split_script_units(scene)) for scene in scene_texts) or 1
        breakdowns: list[SceneBreakdown] = []
        for index, scene in enumerate(scene_texts, start=1):
            units = split_script_units(scene)
            scene_duration = round(request.duration * len(units) / total_units, 1)
            scene_shots = max(1, round(choose_shot_count(request.duration, request.shot_count) * len(units) / total_units))
            characters = infer_characters(scene) or fallback_characters
            props = infer_props(scene) or fallback_props
            location = infer_location(scene)
            breakdowns.append(
                SceneBreakdown(
                    scene_id=f"SC{index:03d}",
                    heading=f"第{index}场｜{location}",
                    summary="；".join(units[:3]),
                    location=location,
                    characters=characters,
                    props=props,
                    mood=infer_mood(scene),
                    duration=scene_duration,
                    shot_count=scene_shots,
                )
            )
        return breakdowns


    def _build_assets(
        self, characters: list[str], scenes: list[SceneBreakdown], props: list[str], mood: str, genre: str, director_style: DirectorStyleProfile
    ) -> list[VisualAsset]:
        assets: list[VisualAsset] = []
        for index, character in enumerate(characters, start=1):
            assets.append(
                VisualAsset(
                    asset_id=f"CHAR{index:02d}",
                    asset_type="角色参考图（三视图）",
                    name=character,
                    path=f"outputs/ref/角色_{character}_三视图.jpg",
                    prompt=(
                        "masterpiece, best quality, highly detailed, consistent character identity, "
                        "three-view character sheet, front view, side view, back view on one canvas, "
                        "same character, same outfit, neutral pose, clean white background, "
                        f"cinematic realistic character design, {character}, {genre}, {mood}, {director_style.visual_keywords}, "
                        "subtle facial features, production-ready costume, commercial photography, 8k resolution"
                    ),
                    negative_prompt=(
                        "low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, "
                        "cropped, watermark, text, logo, oversaturated"
                    ),
                )
            )
        for scene in scenes:
            assets.append(
                VisualAsset(
                    asset_id=f"SCENE_{scene.scene_id}",
                    asset_type="场次场景参考图",
                    name=f"{scene.scene_id}_{scene.location}",
                    path=self._scene_reference_path(scene.scene_id, scene.location),
                    prompt=(
                        f"cinematic realistic environment concept art, {scene.location}, {genre}, {scene.mood or mood}, "
                        f"scene summary: {scene.summary}, characters: {'、'.join(scene.characters)}, "
                        f"key props: {'、'.join(scene.props)}, {director_style.visual_keywords}, high aesthetic, "
                        "professional film lighting, coherent production design, rich material texture, clear spatial layout, 16:9"
                    ),
                    negative_prompt="low quality, messy composition, inconsistent lighting, watermark, text, duplicated room layout",
                )
            )
        for scene in scenes:
            for index, prop in enumerate(scene.props or props, start=1):
                assets.append(
                    VisualAsset(
                        asset_id=f"PROP_{scene.scene_id}_{index:02d}",
                        asset_type="场次道具参考图",
                        name=f"{scene.scene_id}_{prop}",
                        path=self._prop_reference_path(scene.scene_id, prop),
                        prompt=(
                            f"cinematic prop reference, {prop}, key story object in {scene.scene_id}, scene location: {scene.location}, "
                            f"scene mood: {scene.mood or mood}, realistic texture, clean isolated presentation, "
                            "high detail, neutral background, production design ready, consistent with scene lighting"
                        ),
                        negative_prompt="low quality, blurry, watermark, text, extra objects, inconsistent material",
                    )
                )
        return assets

    def _build_sections(
        self, request: ProjectRequest, characters: list[str], location: str, props: list[str], mood: str, genre: str, director_style: DirectorStyleProfile
    ) -> list[AgentSection]:
        script = request.script.strip()
        return [
            AgentSection(
                title="剧本理解 Agent 输出",
                content=(
                    f"原始剧本：{script}\n"
                    f"影片类型：{genre}\n"
                    f"识别人物：{'、'.join(characters)}\n"
                    f"核心场景：{location}\n"
                    f"关键道具：{'、'.join(props)}\n"
                    f"情绪基调：{mood}\n"
                    "处理原则：把文学解释转化为可见动作、表情、道具变化、空间关系和光影变化。"
                ),
            ),
            AgentSection(
                title="导演风格库输出",
                content=(
                    f"当前导演风格：{director_style.name}（{director_style.key}）。{director_style.description}\n"
                    f"视觉关键词：{director_style.visual_keywords}\n"
                    f"运镜倾向：{director_style.movement_bias}\n"
                    f"构图倾向：{director_style.composition_bias}\n"
                    f"灯光倾向：{director_style.lighting_bias}\n"
                    f"焦段倾向：{director_style.lens_bias}\n"
                    f"声音倾向：{director_style.sound_bias}"
                ),
            ),
            AgentSection(
                title="导演 Agent 输出",
                content=(
                    "采用电影短片式叙事：开场建立空间和情绪，中段通过细节推进信息，后段用动作或道具变化形成转折。"
                    "镜头遵循延迟揭示原则，先给气氛，再给线索，最后给悬念；每个镜头只承担一个清晰叙事功能。"
                ),
            ),
            AgentSection(
                title="摄影指导 Agent 输出",
                content=(
                    "每个镜头按 ShotBench 八维度设计：景别、取景、机位、焦段感、光照类型、光照条件、构图、运动。"
                    f"本片采用{director_style.name}镜头法：{director_style.movement_bias}；{director_style.composition_bias}。"
                ),
            ),
            AgentSection(
                title="美术灯光 Agent 输出",
                content=(
                    f"视觉风格：{request.style}。导演风格：{director_style.visual_keywords}。主场景为{location}，类型为{genre}，整体情绪为{mood}。"
                    f"灯光执行：{director_style.lighting_bias}。参考图先行：角色必须三视图，场景负责静态空间，道具负责关键视觉符号。"
                ),
            ),
            AgentSection(
                title="连续性管理 Agent 输出",
                content=(
                    "同一角色全片使用同一三视图；同一场景使用同一场景参考图；关键道具在相关镜头保持一致；"
                    "光源方向、人物站位、镜头轴线和色调不跳变。"
                ),
            ),
            AgentSection(
                title="质检总监 Agent 输出",
                content=(
                    "所有镜头均输出 Seedance2.0 六标签提示词。I2V 模式下，静态外观由参考图承担，"
                    "提示词只强化动态动作、运镜、声音和情绪变化。"
                ),
            ),
        ]

    def _build_remote_sections(
        self, request: ProjectRequest, characters: list[str], location: str, props: list[str], mood: str, genre: str, director_style: DirectorStyleProfile
    ) -> list[AgentSection]:
        if not self.provider.is_remote:
            return []
        task = (
            "请基于以下剧本，为 Seedance2.0 AI电影生成专业多Agent补充建议。\n"
            f"剧本：{request.script.strip()}\n"
            f"类型：{genre}\n人物：{'、'.join(characters)}\n场景：{location}\n道具：{'、'.join(props)}\n情绪：{mood}\n"
            f"导演风格：{director_style.name}。{director_style.description}\n"
            f"风格规则：运镜={director_style.movement_bias}；构图={director_style.composition_bias}；灯光={director_style.lighting_bias}；焦段={director_style.lens_bias}；声音={director_style.sound_bias}\n"
            "输出必须包含：1导演处理 2摄影镜头 3美术灯光 4Seedance提示词风险 5可执行优化建议。"
        )
        content = self.provider.generate(
            "你是电影导演、摄影指导、美术指导和AI视频提示词总监组成的专家组，回答要专业、具体、可执行。",
            task,
        )
        return [AgentSection(title="真实大模型多 Agent 补充输出", content=content)]

    def _build_shots(
        self, request: ProjectRequest, scene_texts: list[str], scenes: list[SceneBreakdown], characters: list[str], location: str, mood: str, props: list[str], director_style: DirectorStyleProfile
    ) -> list[Shot]:
        if request.remote_shot_json and self.provider.is_remote:
            remote_shots = self._build_remote_json_shots(request, characters, scenes, location, mood, props, director_style)
            if remote_shots:
                return remote_shots

        shot_count = choose_shot_count(request.duration, request.shot_count)
        total = float(request.duration)
        unit_time = round(total / shot_count, 1)
        blueprint = self._apply_director_style_to_blueprint(self._shot_blueprint(shot_count), director_style)
        scene_units = [split_script_units(scene) for scene in scene_texts]
        unit_counts = [len(units) for units in scene_units]
        total_units = sum(unit_counts) or 1
        scene_shot_counts = [max(1, round(shot_count * count / total_units)) for count in unit_counts]
        while sum(scene_shot_counts) > shot_count:
            index = max(range(len(scene_shot_counts)), key=lambda i: scene_shot_counts[i])
            if scene_shot_counts[index] > 1:
                scene_shot_counts[index] -= 1
            else:
                break
        while sum(scene_shot_counts) < shot_count:
            index = max(range(len(unit_counts)), key=lambda i: unit_counts[i])
            scene_shot_counts[index] += 1

        shots: list[Shot] = []
        global_index = 0
        for scene_index, units in enumerate(scene_units):
            scene = scenes[scene_index] if scene_index < len(scenes) else SceneBreakdown(
                scene_id=f"SC{scene_index + 1:03d}",
                heading=f"第{scene_index + 1}场｜{location}",
                summary="；".join(units[:3]),
                location=location,
                characters=characters,
                props=props,
                mood=mood,
            )
            scene_id = scene.scene_id
            scene_characters = scene.characters or characters
            scene_props = scene.props or props
            for local_index in range(scene_shot_counts[scene_index]):
                start = round(global_index * unit_time, 1)
                end = total if global_index == shot_count - 1 else round((global_index + 1) * unit_time, 1)
                bp = blueprint[global_index]
                local_count = scene_shot_counts[scene_index]
                script_unit = self._script_unit_for_local_shot(units, local_index, local_count)
                beat = self._beat_for_local_shot(local_index, local_count)
                main_character = self._main_character_for_unit(script_unit, scene_characters)
                action = self._action_from_unit(script_unit, main_character, global_index, shot_count, beat)
                score = self._shotbench_score(bp)
                shot = Shot(
                    shot_id=f"S{global_index + 1:03d}",
                    scene_id=scene_id,
                    start=start,
                    end=end,
                    story_function=f"{scene_id}｜{bp['function']}",
                    shot_size=bp["shot_size"],
                    shot_framing=bp["framing"],
                    camera_movement=bp["movement"],
                    camera_angle=bp["angle"],
                    lens_size=bp["lens"],
                    composition=bp["composition"],
                    lighting_type=bp["lighting_type"],
                    lighting_condition=bp["lighting_condition"],
                    lighting=bp["lighting"],
                    action=action,
                    emotion=bp["emotion"] if global_index < shot_count - 1 else f"{mood}、悬念收束",
                    sound=bp["sound"],
                    style=f"{request.style}，{director_style.name}，{director_style.visual_keywords}，{bp['lighting']}，电影写实风格，画面清晰流畅",
                    references=self._shot_references(scene_characters, scene, scene_props),
                    shotbench_score=score,
                )
                self._remote_refine_shot(shot, request, script_unit)
                shot.prompt = self._render_seedance_prompt(shot)
                shot.quality_score, shot.quality_notes = self._quality_check(shot)
                self._rewrite_until_pass(shot, request, script_unit)
                shots.append(shot)
                global_index += 1

        return shots

    def _build_remote_json_shots(
        self, request: ProjectRequest, characters: list[str], scenes: list[SceneBreakdown], location: str, mood: str, props: list[str], director_style: DirectorStyleProfile
    ) -> list[Shot]:
        shot_count = choose_shot_count(request.duration, request.shot_count)
        prompt = (
            "请直接生成完整电影分镜 JSON。只输出 JSON，不要解释，不要 Markdown。\n"
            "JSON 根对象格式：{\"shots\":[...]}。每个 shot 必须包含："
            "story_function, shot_size, shot_framing, camera_movement, camera_angle, lens_size, "
            "composition, lighting_type, lighting_condition, lighting, action, emotion, sound, style。\n"
            "要求：镜头语言专业；动作可拍摄；I2V 动静分离；不要重复参考图静态外观；中文输出。\n"
            f"剧本：{request.script.strip()}\n"
            f"时长：{request.duration}s\n镜头数：{shot_count}\n风格：{request.style}\n"
            f"导演风格：{director_style.name}。{director_style.description}\n"
            f"风格规则：运镜={director_style.movement_bias}；构图={director_style.composition_bias}；灯光={director_style.lighting_bias}；焦段={director_style.lens_bias}；声音={director_style.sound_bias}\n"
            f"人物：{'、'.join(characters)}\n场景：{location}\n道具：{'、'.join(props)}\n情绪：{mood}"
        )
        content = self.provider.generate(
            "你是电影导演、摄影指导和 Seedance2.0 提示词专家，擅长输出严格 JSON 分镜。",
            prompt,
        )
        data = self._extract_json_object(content)
        if not data:
            return []
        items = data.get("shots", [])
        if not isinstance(items, list) or not items:
            return []

        total = float(request.duration)
        unit_time = round(total / shot_count, 1)
        shots: list[Shot] = []
        for index, item in enumerate(items[:shot_count]):
            if not isinstance(item, dict):
                continue
            scene = self._scene_for_shot_index(index, shot_count, scenes)
            start = round(index * unit_time, 1)
            end = total if index == shot_count - 1 else round((index + 1) * unit_time, 1)
            references = self._shot_references(scene.characters or characters, scene, scene.props or props)
            shot = self._shot_from_remote_item(item, index, start, end, request, references, scene.scene_id)
            shot.prompt = self._render_seedance_prompt(shot)
            shot.quality_score, shot.quality_notes = self._quality_check(shot)
            self._rewrite_until_pass(shot, request, str(item))
            shots.append(shot)

        return shots if len(shots) == shot_count else []

    def _extract_json_object(self, content: str) -> dict | None:
        text = content.strip()
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", text, re.DOTALL)
            if not match:
                return None
            try:
                data = json.loads(match.group(0))
            except json.JSONDecodeError:
                return None
        return data if isinstance(data, dict) else None

    def _shot_from_remote_item(
        self, item: dict, index: int, start: float, end: float, request: ProjectRequest, references: list[str], scene_id: str = "SC001"
    ) -> Shot:
        fallback = self._shot_blueprint(index + 1)[index]

        def value(key: str, fallback_key: str | None = None) -> str:
            raw = item.get(key)
            if isinstance(raw, str) and raw.strip():
                return raw.strip()
            return fallback[fallback_key or key]

        bp = {
            "shot_size": value("shot_size"),
            "framing": value("shot_framing", "framing"),
            "angle": value("camera_angle", "angle"),
            "lens": value("lens_size", "lens"),
            "lighting_type": value("lighting_type"),
            "lighting_condition": value("lighting_condition"),
            "composition": value("composition"),
            "movement": value("camera_movement", "movement"),
        }
        return Shot(
            shot_id=f"S{index + 1:03d}",
            scene_id=scene_id,
            start=start,
            end=end,
            story_function=value("story_function", "function"),
            shot_size=bp["shot_size"],
            shot_framing=bp["framing"],
            camera_movement=bp["movement"],
            camera_angle=bp["angle"],
            lens_size=bp["lens"],
            composition=bp["composition"],
            lighting_type=bp["lighting_type"],
            lighting_condition=bp["lighting_condition"],
            lighting=value("lighting"),
            action=value("action"),
            emotion=value("emotion"),
            sound=value("sound"),
            style=value("style") if request.style in value("style") else f"{request.style}，{value('style')}",
            references=references,
            shotbench_score=self._shotbench_score(bp),
        )

    def _shot_blueprint(self, shot_count: int) -> list[dict[str, str]]:

        base = [
            ("建立空间气氛", "中远景", "前景遮挡取景", "缓慢推轨", "平视机位", "35mm自然广角", "主体位于三分线，前景形成遮挡", "低调光", "低照度硬光", "低调光，环境暗部保留层次", "低频环境音铺底", "迟疑、压抑"),
            ("给出关键线索", "特写", "中心取景", "固定机位", "略俯视45度", "70mm中长焦", "关键道具占据画面中心", "局部硬光", "弱光局部照明", "局部硬光突出材质", "细微拟音被放大", "不安、预兆"),
            ("捕捉人物反应", "近景", "脸部偏侧取景", "慢推入", "平视机位", "50mm标准镜头", "浅景深，背景信息虚化", "侧光", "冷色低照度", "侧向光切过眼部", "呼吸声轻微增强", "震惊、克制"),
            ("推进关系与空间", "中景", "过肩/门框取景", "轻微摇摄", "低角度", "35mm自然广角", "人物与空间形成压迫关系", "侧逆光", "高反差低照度", "高反差侧逆光", "环境声短暂抽空", "紧张、逼近"),
            ("制造转折", "极特写", "细节取景", "焦点转移", "贴近低角度", "100mm微距感", "动作细节占据画面下半部", "硬边光", "低照度点状反光", "硬边光形成反光点", "短促低频冲击", "惊悚、反转"),
            ("情绪爆发", "中近景", "主体压迫取景", "手持轻微晃动", "平视机位", "50mm标准镜头", "主体压近画面中心", "闪动环境光", "不稳定光照", "光影轻微闪动", "音乐进入高点", "失控、冲击"),
            ("信息回收", "全景", "大留白取景", "缓慢拉出", "高角度", "24mm广角", "人物被空间吞没，大留白", "环境冷光", "低对比扩散光", "冷色环境光扩散", "声音变空旷", "孤独、后劲"),
            ("留下结尾钩子", "中景", "暗部保留取景", "缓慢拉出", "低角度", "50mm标准镜头", "主体停在画面中央，暗部保留未知信息", "轮廓光", "低照度剪影", "轮廓光压住面部细节", "音乐戛然而止后保留环境音", "压迫、悬念"),
        ]
        while len(base) < shot_count:
            base.insert(-1, base[-3])
        keys = [
            "function",
            "shot_size",
            "framing",
            "movement",
            "angle",
            "lens",
            "composition",
            "lighting_type",
            "lighting_condition",
            "lighting",
            "sound",
            "emotion",
        ]
        return [dict(zip(keys, item, strict=True)) for item in base[:shot_count]]

    def _apply_director_style_to_blueprint(
        self, blueprint: list[dict[str, str]], director_style: DirectorStyleProfile
    ) -> list[dict[str, str]]:
        movements = [item.strip() for item in director_style.movement_bias.split("、") if item.strip()]
        compositions = [item.strip() for item in director_style.composition_bias.split("、") if item.strip()]
        lights = [item.strip() for item in director_style.lighting_bias.split("、") if item.strip()]
        lenses = [item.strip() for item in director_style.lens_bias.split("、") if item.strip()]
        sounds = [item.strip() for item in director_style.sound_bias.split("、") if item.strip()]
        styled: list[dict[str, str]] = []
        for index, item in enumerate(blueprint):
            bp = item.copy()
            if movements:
                bp["movement"] = movements[index % len(movements)]
            if compositions:
                bp["composition"] = f"{compositions[index % len(compositions)]}，{bp['composition']}"
                bp["framing"] = compositions[index % len(compositions)]
            if lights:
                light = lights[index % len(lights)]
                bp["lighting_type"] = light
                bp["lighting"] = f"{light}，{bp['lighting']}"
            if lenses:
                bp["lens"] = lenses[index % len(lenses)]
            if sounds:
                bp["sound"] = f"{sounds[index % len(sounds)]}，{bp['sound']}"
            styled.append(bp)
        return styled

    def _main_character_for_unit(self, script_unit: str, scene_characters: list[str]) -> str:
        if not scene_characters:
            return "主角"
        mentioned_only_markers = ["来自", "短信", "显示", "写着", "提到", "说起", "关于", "别相信"]
        for character in scene_characters:
            if character not in script_unit:
                continue
            position = script_unit.find(character)
            context = script_unit[max(0, position - 8) : position + len(character) + 8]
            if any(marker in context for marker in mentioned_only_markers):
                continue
            if re.search(rf"{re.escape(character)}[^。！？；，,]{{0,12}}(冲|走|站|坐|看|推|喊|伸|拿|转|跑|停|抬|低|握|靠|退|听|发现|打开|关上|进入|离开)", script_unit):
                return character
            if position <= 8:
                return character
        pronoun_map = {
            "她": ["女儿", "女主角", "女人"],
            "他": ["父亲", "男主角", "男人"],
        }
        for pronoun, candidates in pronoun_map.items():
            if pronoun not in script_unit:
                continue
            position = script_unit.find(pronoun)
            context = script_unit[max(0, position - 8) : position + 8]
            if any(marker in context for marker in mentioned_only_markers):
                continue
            if re.search(rf"{pronoun}[^。！？；，,]{{0,12}}(冲|走|站|坐|看|推|喊|伸|拿|转|跑|停|抬|低|握|靠|退|听|发现|打开|关上|进入|离开)", script_unit):
                for candidate in candidates:
                    if candidate in scene_characters:
                        return candidate
        return scene_characters[0]

    def _script_unit_for_local_shot(self, units: list[str], local_index: int, local_count: int) -> str:
        if not units:
            return "镜头中主体保持静止，环境发生细微变化"
        if local_count <= 1 or len(units) == 1:
            return units[0]
        unit_index = round(local_index * (len(units) - 1) / max(local_count - 1, 1))
        return units[min(unit_index, len(units) - 1)]

    def _beat_for_local_shot(self, local_index: int, local_count: int) -> str:
        if local_count <= 1:
            return "单镜头完成这个动作，保留明确起落。"
        ratio = local_index / max(local_count - 1, 1)
        if ratio <= 0.25:
            return "这一镜头只负责建立动作前的空间压力。"
        if ratio <= 0.55:
            return "这一镜头推进动作过程，让观众看清关键变化。"
        if ratio <= 0.8:
            return "这一镜头放大动作后的反应和迟疑。"
        return "这一镜头把未解信息留到画面末端。"

    def _action_type_for_unit(self, script_unit: str, index: int, shot_count: int) -> str:
        if any(key in script_unit for key in ["冲", "跑", "追", "逃", "扑", "撞"]):
            return "escape_or_chase"
        if any(key in script_unit for key in ["手机", "短信", "屏幕", "亮起", "显示", "电话", "铃声"]):
            return "signal"
        if any(key in script_unit for key in ["伸手", "拿", "握", "推开", "拉开", "触", "按", "捡"]):
            return "touch"
        if any(key in script_unit for key in ["裂开", "露出", "漏出", "出现", "动了一下", "掉落", "吹动", "打开", "脚步声"]):
            return "reveal"
        if any(key in script_unit for key in ["想喊", "喊", "停", "愣", "哭", "笑", "抬头", "低头"]):
            return "reaction"
        if any(key in script_unit for key in ["看见", "听见", "发现", "望", "盯", "看", "察觉"]):
            return "observe"
        if any(key in script_unit for key in ["推门", "进", "走进", "进入", "来到", "回到"]):
            return "enter"
        if index == 0:
            return "enter"
        if index == shot_count - 1:
            return "hook"
        return "reaction"

    def _action_from_unit(self, script_unit: str, main_character: str, index: int, shot_count: int, beat: str = "") -> str:
        prefix = f"@{main_character}"
        action_type = self._action_type_for_unit(script_unit, index, shot_count)
        beat_suffix = f"{beat}" if beat else ""
        templates = {
            "enter": f"{prefix}从画面边缘进入空间，脚步压低，视线先扫过暗处再落到关键位置；{beat_suffix}{script_unit}",
            "observe": f"{prefix}停下动作，视线被新出现的信息牵住，镜头跟随目光完成一次延迟揭示；{beat_suffix}{script_unit}",
            "touch": f"{prefix}伸手接近关键物件，指尖动作放慢，触碰瞬间带出细节变化；{beat_suffix}{script_unit}",
            "signal": f"{prefix}被突发信号打断，目光转向亮起的信息源，画面重心从人物移到屏幕或声源；{beat_suffix}{script_unit}",
            "reaction": f"{prefix}把情绪压在细小动作里，呼吸、眼神和肩颈变化推动镜头继续靠近；{beat_suffix}{script_unit}",
            "reveal": f"{prefix}保持半拍迟疑，环境或道具先发生异常变化，镜头把真相压到最后一秒露出；{beat_suffix}{script_unit}",
            "escape_or_chase": f"{prefix}突然加速穿过画面，镜头跟随动作产生压迫感，空间关系迅速被打乱；{beat_suffix}{script_unit}",
            "hook": f"{prefix}停在画面中心，动作没有继续，新的信息从暗处或屏幕里浮出形成结尾钩子；{beat_suffix}{script_unit}",
        }
        return templates[action_type]


    def _remote_refine_shot(self, shot: Shot, request: ProjectRequest, script_unit: str) -> None:
        if not self.provider.is_remote:
            return
        prompt = (
            "请优化一个 Seedance2.0 I2V 单镜头。只输出4行，格式必须严格如下：\n"
            "ACTION: 动态动作，不重复角色静态外观，不超过80字\n"
            "EMOTION: 情绪目标，不超过24字\n"
            "SOUND: 声音设计，不超过30字\n"
            "STYLE: 风格补充，不超过40字\n"
            f"\n原剧本片段：{script_unit}\n"
            f"镜头功能：{shot.story_function}\n景别：{shot.shot_size}\n取景：{shot.shot_framing}\n"
            f"运镜：{shot.camera_movement}\n机位：{shot.camera_angle}\n焦段：{shot.lens_size}\n"
            f"构图：{shot.composition}\n灯光：{shot.lighting}\n整体风格：{request.style}"
        )
        self._apply_remote_shot_update(shot, request, prompt)

    def _rewrite_until_pass(self, shot: Shot, request: ProjectRequest, script_unit: str) -> None:
        if not self.provider.is_remote or request.max_rewrites <= 0:
            return
        for attempt in range(1, request.max_rewrites + 1):
            if shot.quality_score >= 10:
                return
            prompt = (
                "请返工这个不合格的 Seedance2.0 单镜头。只输出4行：ACTION / EMOTION / SOUND / STYLE。\n"
                f"返工轮次：{attempt}\n"
                f"当前扣分原因：{'；'.join(shot.quality_notes)}\n"
                f"原剧本片段：{script_unit}\n"
                f"当前提示词：{shot.prompt}\n"
                "必须补齐缺失标签、增强动作清晰度、保持 I2V 动静分离，不要写解释。"
            )
            self._apply_remote_shot_update(shot, request, prompt)
            shot.prompt = self._render_seedance_prompt(shot)
            shot.quality_score, shot.quality_notes = self._quality_check(shot)
            shot.quality_notes.append(f"自动返工第{attempt}轮后评分：{shot.quality_score}/10")

    def _apply_remote_shot_update(self, shot: Shot, request: ProjectRequest, prompt: str) -> None:
        content = self.provider.generate(
            "你是电影分镜导演和AI视频提示词专家，必须输出可直接执行、可拍摄、动作清晰的中文短句。",
            prompt,
        )
        updates = self._parse_remote_shot_update(content)
        shot.action = updates.get("ACTION", shot.action)
        shot.emotion = updates.get("EMOTION", shot.emotion)
        shot.sound = updates.get("SOUND", shot.sound)
        style_extra = updates.get("STYLE")
        if style_extra:
            shot.style = f"{request.style}，{shot.lighting}，{style_extra}，电影写实风格，画面清晰流畅"

    def _parse_remote_shot_update(self, content: str) -> dict[str, str]:

        updates: dict[str, str] = {}
        for line in content.splitlines():
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            key = key.strip().upper()
            value = value.strip()
            if key in {"ACTION", "EMOTION", "SOUND", "STYLE"} and value:
                updates[key] = value
        return updates

    def _scene_reference_path(self, scene_id: str, location: str) -> str:
        safe_location = re.sub(r"[\\/:*?\"<>|\s]+", "_", location).strip("_") or "核心场景"
        return f"outputs/ref/场景_{scene_id}_{safe_location}.jpg"

    def _prop_reference_path(self, scene_id: str, prop: str) -> str:
        safe_prop = re.sub(r"[\\/:*?\"<>|\s]+", "_", prop).strip("_") or "关键道具"
        return f"outputs/ref/道具_{scene_id}_{safe_prop}.jpg"

    def _scene_for_shot_index(self, shot_index: int, shot_count: int, scenes: list[SceneBreakdown]) -> SceneBreakdown:
        if not scenes:
            return SceneBreakdown(scene_id="SC001", heading="第1场｜核心场景", summary="", location="核心场景")
        total_scene_shots = sum(max(scene.shot_count, 1) for scene in scenes) or len(scenes)
        scaled_index = round(shot_index * total_scene_shots / max(shot_count, 1))
        cursor = 0
        for scene in scenes:
            cursor += max(scene.shot_count, 1)
            if scaled_index < cursor:
                return scene
        return scenes[-1]

    def _shot_references(self, characters: list[str], scene: SceneBreakdown, props: list[str]) -> list[str]:

        refs = [f"【角色参考图（三视图）】outputs/ref/角色_{character}_三视图.jpg" for character in characters]
        refs.append(f"【场景参考图】{self._scene_reference_path(scene.scene_id, scene.location)}")
        refs.extend([f"【道具参考图】{self._prop_reference_path(scene.scene_id, prop)}" for prop in props])
        return refs

    def _render_seedance_prompt(self, shot: Shot) -> str:
        refs = "\n".join(shot.references)
        return (
            f"【{shot.start:g}-{shot.end:g}s】\n"
            f"【运镜】{shot.shot_size}，{shot.camera_movement}，{shot.camera_angle}，{shot.lens_size}\n"
            f"【画面】{shot.action}（取景：{shot.shot_framing}；位置关系：{shot.composition}；情绪目标：{shot.emotion}）\n"
            f"【参考图】\n{refs}\n"
            f"【音效】{shot.sound}\n"
            f"【风格】{shot.style}"
        )


    def _shotbench_score(self, bp: dict[str, str]) -> ShotBenchScore:
        return ShotBenchScore(
            shot_size=10 if bp["shot_size"] else 0,
            shot_framing=10 if bp["framing"] else 0,
            camera_angle=10 if bp["angle"] else 0,
            lens_size=10 if bp["lens"] else 0,
            lighting_type=10 if bp["lighting_type"] else 0,
            lighting_condition=10 if bp["lighting_condition"] else 0,
            composition=10 if bp["composition"] else 0,
            camera_movement=10 if bp["movement"] else 0,
        )

    def _quality_check(self, shot: Shot) -> tuple[int, list[str]]:
        score = 10
        notes: list[str] = []
        required = ["【运镜】", "【画面】", "【参考图】", "【音效】", "【风格】"]

        for item in required:
            if item not in shot.prompt:
                score -= 2
                notes.append(f"缺少{item}")
        if not shot.references:
            score -= 2
            notes.append("缺少参考图")
        if shot.shotbench_score.average < 8:
            score -= 2
            notes.append("ShotBench 八维镜头信息不足")
        if "，" not in shot.prompt:
            score -= 1
            notes.append("提示词细节不足")
        if not notes:
            notes.append("通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。")
        return max(score, 0), notes
