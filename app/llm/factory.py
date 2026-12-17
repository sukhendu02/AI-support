from app.core.config import settings
from app.llm.base import BaseLLMProvider
from app.llm.providers.gemini import GeminiProvider
from app.llm.providers.ollama import OllamaProvider

def get_llm_provider(
    provider: str | None = None
) -> BaseLLMProvider:

    provider = provider or settings.DEFAULT_LLM_PROVIDER

    if provider == "gemini":
        return GeminiProvider()

    if provider == "ollama":
        return OllamaProvider()

    raise ValueError(f"Unsupported LLM provider: {provider}")