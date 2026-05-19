from film_prompt_director.models import ProjectRequest
from film_prompt_director.providers import LLMProvider, TemplateProvider
from film_prompt_director.workflows import SeedanceFilmWorkflow


class FilmPromptOrchestrator:
    def __init__(self, provider: LLMProvider | None = None):
        self.provider = provider or TemplateProvider()

    def generate(self, request: ProjectRequest):
        workflow = SeedanceFilmWorkflow(self.provider)
        return workflow.run(request)
