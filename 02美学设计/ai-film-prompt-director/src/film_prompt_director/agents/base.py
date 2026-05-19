from dataclasses import dataclass
from film_prompt_director.providers import LLMProvider


@dataclass
class BaseAgent:
    name: str
    role: str
    provider: LLMProvider

    def run(self, task: str) -> str:
        return self.provider.generate(self.role, task)
