from typing import Literal
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    provider: Literal["gemini", "ollama"] | None = None

class ChatResponse(BaseModel):
    provider: str
    response: str