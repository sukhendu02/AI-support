from google import genai

from app.core.config import settings
from app.llm.base import BaseLLMProvider

class GeminiProvider(BaseLLMProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    async def generate(self, prompt: str) -> str:

        response = await self.client.aio.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt
        )

        return response.text or ""