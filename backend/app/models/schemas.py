"""Pydantic request/response schemas."""

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str = Field(..., pattern="^(user|assistant)$")
    content: str = Field(..., min_length=1)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="User message")
    session_id: str | None = Field(None, description="Optional conversation session ID")
    history: list[ChatMessage] = Field(
        default_factory=list,
        description="Recent chat turns; backend keeps only the last few messages",
    )


class ChatResponse(BaseModel):
    message: str
