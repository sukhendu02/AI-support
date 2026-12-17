from app.core.exceptions import AppException
class LLMException(AppException):
    def __init__(
        self,
        message: str = "LLM generation failed",
        status_code: int = 502,
        error_code: str = "LLM_ERROR"
    ):
        super().__init__(message, status_code, error_code)


class LLMProviderUnavailable(LLMException):
    def __init__(self):
        super().__init__(
            message="LLM provider is unavailable",
            status_code=503,
            error_code="LLM_PROVIDER_UNAVAILABLE"
        )

class LLMTimeoutError(LLMException):
    def __init__(self):
        super().__init__(
            message="LLM request timed out",
            status_code=504,
            error_code="LLM_TIMEOUT"
        )

class LLMRateLimitError(LLMException):
    def __init__(self):
        super().__init__(
            message="LLM provider rate limit exceeded",
            status_code=429,
            error_code="LLM_RATE_LIMIT"
        )