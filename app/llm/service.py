import asyncio

from app.core.config import settings
from app.llm.factory import get_llm_provider
from app.llm.exceptions import LLMTimeoutError


async def generate_response(
    prompt: str,
    provider: str | None = None
) -> str:

    provider = provider or settings.DEFAULT_LLM_PROVIDER
    llm = get_llm_provider(provider)

    timeout = (
        settings.GEMINI_TIMEOUT
        if provider == "gemini"
        else settings.OLLAMA_TIMEOUT
    )

    async def operation():
        try:
            return await asyncio.wait_for(
                llm.generate(prompt),
                timeout=timeout
            )

        except TimeoutError as exc:
            raise LLMTimeoutError() from exc

    try:
        async with asyncio.timeout(settings.LLM_TOTAL_TIMEOUT):
            return await execute_with_retry(operation)

    except TimeoutError as exc:
        raise LLMTimeoutError() from exc

   