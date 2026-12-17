import asyncio
import logging
import random

from app.core.config import settings
from app.llm.exceptions import (
    LLMTimeoutError,
    LLMProviderUnavailable
)

logger = logging.getLogger(__name__)

RETRYABLE_EXCEPTIONS = (
    LLMTimeoutError,
    LLMProviderUnavailable
)

async def execute_with_retry(operation):

    for attempt in range(settings.LLM_MAX_RETRIES + 1):

        try:
            return await operation()

        except RETRYABLE_EXCEPTIONS:

            if attempt >= settings.LLM_MAX_RETRIES:
                raise

            delay = (
                settings.LLM_RETRY_DELAY * (2 ** attempt)
                + random.uniform(0, 0.5)
            )

            logger.warning(
                "LLM request failed. Retrying attempt %s",
                attempt + 1
            )

            await asyncio.sleep(delay)