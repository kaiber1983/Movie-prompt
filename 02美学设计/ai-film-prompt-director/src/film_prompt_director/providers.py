from __future__ import annotations

from abc import ABC, abstractmethod
import json
import os
from urllib import error, request


class LLMProvider(ABC):
    @property
    def is_remote(self) -> bool:
        return False

    @abstractmethod
    def generate(self, system: str, prompt: str) -> str:
        raise NotImplementedError


class TemplateProvider(LLMProvider):
    """本地模板 Provider，用于无外部 API 的 MVP。"""

    def generate(self, system: str, prompt: str) -> str:
        return f"{system}\n\n{prompt}"


class OpenAICompatibleProvider(LLMProvider):
    """OpenAI-compatible Chat Completions Provider。"""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
        timeout: int = 60,
    ):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY") or os.getenv("LLM_API_KEY")
        self.base_url = (base_url or os.getenv("OPENAI_BASE_URL") or os.getenv("LLM_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        self.model = model or os.getenv("OPENAI_MODEL") or os.getenv("LLM_MODEL") or "gpt-4o-mini"
        self.timeout = timeout
        if not self.api_key:
            raise ValueError("缺少 API Key：请设置 OPENAI_API_KEY 或 LLM_API_KEY，或使用 --api-key 传入。")

    @property
    def is_remote(self) -> bool:
        return True

    def generate(self, system: str, prompt: str) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.7,
        }
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = request.Request(
            f"{self.base_url}/chat/completions",
            data=data,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="ignore")
            raise RuntimeError(f"LLM 请求失败：HTTP {exc.code} {detail}") from exc
        except error.URLError as exc:
            raise RuntimeError(f"LLM 请求失败：{exc.reason}") from exc
        return body["choices"][0]["message"]["content"].strip()

