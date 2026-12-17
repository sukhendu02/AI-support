from ollama import AsyncClient

from app.core.config import settings
from app.llm.base import BaseLLMProvider

class OllamaProvider(BaseLLMProvider):

    def __init__(self):
        self.client = AsyncClient(
            host=settings.OLLAMA_BASE_URL
        )

    async def generate(self, prompt: str) -> str:

        response = await self.client.generate(
            model=settings.OLLAMA_MODEL,
            prompt=prompt
        )

        return response.response