# app/main.py

from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.core.exception_handlers import register_exception_handlers

app = FastAPI(title="AI Support Service")

# Register exception handlers
register_exception_handlers(app)


app.include_router(health_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")