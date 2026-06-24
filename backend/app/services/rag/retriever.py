"""Retrieve relevant document chunks for a given query."""

from app.core.config import settings
from app.models.schemas import ChatMessage
from app.services.rag.embeddings import embed_query
from app.services.rag.vector_store import query_vectors


def build_search_query(question: str, history: list[ChatMessage]) -> str:
    """Build a retrieval query; expand short follow-ups with prior user message."""
    question = question.strip()
    if not history:
        return question

    if len(question.split()) > 8:
        return question

    last_user = next((m.content for m in reversed(history) if m.role == "user"), None)
    if last_user:
        return f"{last_user} {question}"
    return question


def retrieve_context(
    question: str,
    top_k: int | None = None,
    namespace: str | None = None,
) -> list[dict]:
    query_vector = embed_query(question)
    return query_vectors(
        vector=query_vector,
        top_k=top_k or settings.RETRIEVE_TOP_K,
        namespace=namespace or settings.RAG_NAMESPACE,
    )
