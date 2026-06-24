"""Chat endpoints for the RAG chatbot."""

from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag.chain import answer_question

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """Send a user message and receive a RAG-augmented response."""
    message = answer_question(
        question=request.message,
        history=request.history,
    )
    return ChatResponse(message=message)
