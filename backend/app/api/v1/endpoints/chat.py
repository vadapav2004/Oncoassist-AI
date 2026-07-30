from fastapi import APIRouter

from app.schemas.chat import ChatRequest
from app.rag.query import ask_question

router = APIRouter()


@router.post("/ask")
def ask(request: ChatRequest):
    return ask_question(request.question)
