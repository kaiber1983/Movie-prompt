from film_prompt_director.director_styles import get_director_style
from film_prompt_director.models import ProjectPlan


def render_markdown(plan: ProjectPlan) -> str:
    lines: list[str] = []
    lines.append("# AI电影 Seedance2.0 提示词方案")
    lines.append("")
    lines.append("## 项目参数")
    lines.append(f"- 时长：{plan.request.duration}s")
    lines.append(f"- 画幅：{plan.request.aspect_ratio}")
    lines.append(f"- 模式：{plan.request.mode}")
    lines.append(f"- 类型：{plan.genre}")
    director_style = get_director_style(plan.request.director_style)
    lines.append(f"- 导演风格：{director_style.name}（{director_style.key}）")
    lines.append(f"- 风格：{plan.request.style}")
    lines.append(f"- 镜头数：{len(plan.shots)}")
    lines.append("")

    for section in plan.sections:
        lines.append(f"## {section.title}")
        lines.append(section.content.strip())
        lines.append("")

    if plan.scenes:
        lines.append("## 场次拆解")
        lines.append("| 场次 | 标题 | 地点 | 人物 | 道具 | 情绪 | 时长 | 镜头数 | 摘要 |")
        lines.append("|---|---|---|---|---|---|---:|---:|---|")
        for scene in plan.scenes:
            lines.append(
                f"| {scene.scene_id} | {scene.heading} | {scene.location} | {'、'.join(scene.characters)} | "
                f"{'、'.join(scene.props)} | {scene.mood} | {scene.duration:g}s | {scene.shot_count} | {scene.summary} |"
            )
        lines.append("")

    lines.append("## 参考图生成清单")
    lines.append("| ID | 类型 | 名称 | 路径 |")
    lines.append("|---|---|---|---|")
    for asset in plan.assets:
        lines.append(f"| {asset.asset_id} | {asset.asset_type} | {asset.name} | `{asset.path}` |")
    lines.append("")

    lines.append("## 参考图提示词")
    for asset in plan.assets:
        lines.append(f"### {asset.asset_id}｜{asset.name}")
        lines.append(f"路径：`{asset.path}`")
        lines.append("")
        lines.append("正向提示词：")
        lines.append("")
        lines.append(asset.prompt)
        if asset.negative_prompt:
            lines.append("")
            lines.append("负向提示词：")
            lines.append("")
            lines.append(asset.negative_prompt)
        lines.append("")

    lines.append("## 分镜总表")
    lines.append("| 镜头 | 场次 | 时间 | 功能 | 景别 | 焦段 | 取景 | 运镜 | 机位 | 构图 | 情绪 | 质检 |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---:|")
    for shot in plan.shots:
        lines.append(
            f"| {shot.shot_id} | {shot.scene_id} | {shot.start:g}-{shot.end:g}s | {shot.story_function} | {shot.shot_size} | "
            f"{shot.lens_size} | {shot.shot_framing} | {shot.camera_movement} | {shot.camera_angle} | "
            f"{shot.composition} | {shot.emotion} | {shot.quality_score}/10 |"
        )
    lines.append("")

    lines.append("## ShotBench 八维镜头评分")
    lines.append("| 镜头 | SS景别 | SF取景 | CA机位 | LS焦段 | LT光型 | LC光况 | SC构图 | CM运动 | 平均 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for shot in plan.shots:
        score = shot.shotbench_score
        lines.append(
            f"| {shot.shot_id} | {score.shot_size} | {score.shot_framing} | {score.camera_angle} | "
            f"{score.lens_size} | {score.lighting_type} | {score.lighting_condition} | "
            f"{score.composition} | {score.camera_movement} | {score.average} |"
        )
    lines.append("")

    lines.append("## Seedance2.0 单镜头提示词")
    for shot in plan.shots:
        lines.append(f"### {shot.shot_id}")
        lines.append(shot.prompt.strip())
        lines.append("")

    lines.append("## JSON 结构化数据提示")
    lines.append("如需机器读取，可使用 CLI 的 `--format json` 或 `--format both` 输出结构化版本。")
    lines.append("")

    lines.append("## 质量检查报告")
    for shot in plan.shots:
        lines.append(f"### {shot.shot_id}｜{shot.quality_score}/10")
        for note in shot.quality_notes:
            lines.append(f"- {note}")
        lines.append("")

    return "\n".join(lines).strip() + "\n"
