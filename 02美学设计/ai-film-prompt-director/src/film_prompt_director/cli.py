from pathlib import Path
import typer
from rich.console import Console

from film_prompt_director.models import GenerationMode, OutputFormat, ProjectRequest
from film_prompt_director.orchestrator import FilmPromptOrchestrator
from film_prompt_director.providers import OpenAICompatibleProvider, TemplateProvider
from film_prompt_director.templates.markdown import render_markdown


app = typer.Typer(help="AI电影 Seedance2.0 提示词导演系统")
console = Console()


def _build_orchestrator(provider: str, api_key: str | None, base_url: str | None, model: str | None) -> FilmPromptOrchestrator:
    if provider == "template":
        return FilmPromptOrchestrator(TemplateProvider())
    if provider == "openai":
        return FilmPromptOrchestrator(OpenAICompatibleProvider(api_key=api_key, base_url=base_url, model=model))
    raise typer.BadParameter("provider 仅支持 template 或 openai")


def _write_outputs(plan, markdown: str, output: Path | None, output_format: OutputFormat) -> None:

    if output is None:
        if output_format == OutputFormat.JSON:
            console.print(plan.model_dump_json(indent=2))
        else:
            console.print(markdown)
        return

    output.parent.mkdir(parents=True, exist_ok=True)
    if output_format in {OutputFormat.MARKDOWN, OutputFormat.BOTH}:
        md_path = output if output.suffix.lower() == ".md" else output.with_suffix(".md")
        md_path.write_text(markdown, encoding="utf-8")
        console.print(f"[green]已输出 Markdown：{md_path}[/green]")
    if output_format in {OutputFormat.JSON, OutputFormat.BOTH}:
        json_path = output if output.suffix.lower() == ".json" else output.with_suffix(".json")
        json_path.write_text(plan.model_dump_json(indent=2), encoding="utf-8")
        console.print(f"[green]已输出 JSON：{json_path}[/green]")


@app.command()
def generate(
    script_file: Path = typer.Argument(..., help="剧本文本文件路径"),
    output: Path | None = typer.Option(None, "--output", "-o", help="输出路径，不写则打印到终端"),
    duration: int = typer.Option(60, "--duration", "-d", help="目标视频时长，单位秒"),
    style: str = typer.Option("电影写实，高审美，高质感", "--style", "-s", help="整体视觉风格"),
    director_style: str = typer.Option("cold_suspense", "--director-style", help="导演风格：cold_suspense/wong_kar_wai/villeneuve_sci_fi/nolan_high_concept/hou_hsiao_hsien"),
    aspect_ratio: str = typer.Option("16:9", "--aspect-ratio", help="画幅比例"),
    mode: GenerationMode = typer.Option(GenerationMode.I2V, "--mode", help="生成模式"),
    shot_count: int | None = typer.Option(None, "--shot-count", help="指定镜头数量，不填则按时长自动估算"),
    output_format: OutputFormat = typer.Option(OutputFormat.MARKDOWN, "--format", help="输出格式：markdown/json/both"),
    provider: str = typer.Option("template", "--provider", help="生成引擎：template/openai"),
    api_key: str | None = typer.Option(None, "--api-key", help="OpenAI-compatible API Key"),
    base_url: str | None = typer.Option(None, "--base-url", help="OpenAI-compatible Base URL"),
    model: str | None = typer.Option(None, "--model", help="OpenAI-compatible 模型名"),
    remote_shot_json: bool = typer.Option(False, "--remote-shot-json", help="使用远程大模型直接生成完整分镜 JSON"),
    max_rewrites: int = typer.Option(0, "--max-rewrites", help="低分镜头自动返工次数，仅远程 Provider 生效"),
) -> None:
    """从剧本文件生成 Seedance2.0 电影级提示词。"""
    script = script_file.read_text(encoding="utf-8")
    request = ProjectRequest(
        script=script,
        duration=duration,
        style=style,
        director_style=director_style,
        aspect_ratio=aspect_ratio,
        mode=mode,
        shot_count=shot_count,
        remote_shot_json=remote_shot_json,
        max_rewrites=max_rewrites,
    )


    plan = _build_orchestrator(provider, api_key, base_url, model).generate(request)
    _write_outputs(plan, render_markdown(plan), output, output_format)



@app.command("generate-text")
def generate_text(
    script: str = typer.Argument(..., help="直接输入剧本文本"),
    output: Path | None = typer.Option(None, "--output", "-o", help="输出路径，不写则打印到终端"),
    duration: int = typer.Option(60, "--duration", "-d", help="目标视频时长，单位秒"),
    style: str = typer.Option("电影写实，高审美，高质感", "--style", "-s", help="整体视觉风格"),
    director_style: str = typer.Option("cold_suspense", "--director-style", help="导演风格：cold_suspense/wong_kar_wai/villeneuve_sci_fi/nolan_high_concept/hou_hsiao_hsien"),
    aspect_ratio: str = typer.Option("16:9", "--aspect-ratio", help="画幅比例"),
    mode: GenerationMode = typer.Option(GenerationMode.I2V, "--mode", help="生成模式"),
    shot_count: int | None = typer.Option(None, "--shot-count", help="指定镜头数量，不填则按时长自动估算"),
    output_format: OutputFormat = typer.Option(OutputFormat.MARKDOWN, "--format", help="输出格式：markdown/json/both"),
    provider: str = typer.Option("template", "--provider", help="生成引擎：template/openai"),
    api_key: str | None = typer.Option(None, "--api-key", help="OpenAI-compatible API Key"),
    base_url: str | None = typer.Option(None, "--base-url", help="OpenAI-compatible Base URL"),
    model: str | None = typer.Option(None, "--model", help="OpenAI-compatible 模型名"),
    remote_shot_json: bool = typer.Option(False, "--remote-shot-json", help="使用远程大模型直接生成完整分镜 JSON"),
    max_rewrites: int = typer.Option(0, "--max-rewrites", help="低分镜头自动返工次数，仅远程 Provider 生效"),
) -> None:
    """从命令行文本生成 Seedance2.0 电影级提示词。"""
    request = ProjectRequest(
        script=script,
        duration=duration,
        style=style,
        director_style=director_style,
        aspect_ratio=aspect_ratio,
        mode=mode,
        shot_count=shot_count,
        remote_shot_json=remote_shot_json,
        max_rewrites=max_rewrites,
    )


    plan = _build_orchestrator(provider, api_key, base_url, model).generate(request)
    _write_outputs(plan, render_markdown(plan), output, output_format)



if __name__ == "__main__":
    app()
