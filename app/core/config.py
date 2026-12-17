from pydantic_settings import BaseSettings, SettingsConfigDict

from pydantic import Field


GEMINI_TIMEOUT: float = 20.0
OLLAMA_TIMEOUT: float = 60.0

class Settings(BaseSettings):

    GEMINI_API_KEY: str 
    GEMINI_MODEL: str = "gemini-3.6-flash"

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2"

    DEFAULT_LLM_PROVIDER: str = "gemini"

    LLM_MAX_RETRIES: int = 2
    LLM_RETRY_DELAY: float = 1.0
    LLM_TOTAL_TIMEOUT: float = 45.0

    INTERNAL_API_KEY: str = Field(min_length=32)



    model_config = SettingsConfigDict(
               env_file= ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

