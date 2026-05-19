from film_prompt_director.agents.base import BaseAgent
from film_prompt_director.providers import LLMProvider


class ScriptAnalysisAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "剧本理解Agent",
            "你是电影剧本分析师，负责把文学剧本拆成可拍摄动作、场景、人物、情绪和视觉符号。",
            provider,
        )


class DirectorAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "导演Agent",
            "你是电影导演，负责叙事策略、场面调度、情绪推进和镜头功能设计。",
            provider,
        )


class CinematographerAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "摄影指导Agent",
            "你是电影摄影指导，负责景别、机位、焦段感、构图、镜头运动和空间关系。",
            provider,
        )


class ArtLightingAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "美术灯光Agent",
            "你是电影美术指导和灯光指导，负责角色、场景、道具、色彩、光影和质感统一。",
            provider,
        )


class ContinuityAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "连续性管理Agent",
            "你是场记和连续性总监，负责检查人物、服装、道具、光源方向、空间轴线和参考图一致性。",
            provider,
        )


class QualityAgent(BaseAgent):
    def __init__(self, provider: LLMProvider):
        super().__init__(
            "质检总监Agent",
            "你是AI电影质检总监，负责检查电影感、审美、Seedance可执行性和动态/静态冲突。",
            provider,
        )
