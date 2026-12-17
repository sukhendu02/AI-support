from fastapi import APIRouter

from app.core.config import settings
from app.llm.factory import get_llm_provider
from app.schemas.chat import ChatRequest, ChatResponse
from app.llm.exception import LLMTimeoutError
router = APIRouter(
    dependencies=[Depends(verify_internal_api_key)]
)

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    provider = request.provider or settings.DEFAULT_LLM_PROVIDER

    llm = get_llm_provider(provider)

    response = await llm.generate(request.message)

    return ChatResponse(
        provider=provider,
        response=response
    )

@router.get("/test-error")
async def test_error():
    raise LLMTimeoutError()