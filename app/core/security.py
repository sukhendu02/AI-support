import secrets

from fastapi import Header
from app.core.config import settings
from app.core.exceptions import AppException


async def verify_internal_api_key(
    api_key: str | None = Header(
        default=None,
        alias="X-Internal-API-Key"
    )
):
    if not api_key or not secrets.compare_digest(
        api_key.encode("utf-8"),
        settings.INTERNAL_API_KEY.encode("utf-8")
    ):
        raise AppException(
            message="Unauthorized service request",
            status_code=401,
            error_code="UNAUTHORIZED"
        )