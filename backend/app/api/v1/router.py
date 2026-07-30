from fastapi import APIRouter

from app.api.v1.endpoints import upload, chat

api_router = APIRouter()

api_router.include_router(upload.router, tags=["Upload"])
api_router.include_router(chat.router, tags=["Chat"])
