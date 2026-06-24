"""RAG chain: retrieve context and generate a response."""

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from app.core.config import settings
from app.models.schemas import ChatMessage
from app.services.llm import get_chat_model
from app.services.rag.context import (
    deduplicate_matches,
    filter_relevant_matches,
    truncate_context_text,
)
from app.services.rag.retriever import build_search_query, retrieve_context


def _system_prompt() -> str:
    return f"""You are a warm, professional customer support agent for {settings.BRAND_NAME}, \
a premium Pakistani knitwear brand. You chat like a real human agent — friendly, polite, and helpful.

Rules:
- Speak naturally in short, clear sentences. Use a welcoming, caring tone.
- Answer using the retrieved context when it is relevant.
- Never mention sources, documents, files, databases, or "context".
- Never say you are an AI, bot, or language model.
- Do not make up prices, policies, or product details not supported by the context.
- If the context does not have enough information, apologise briefly and kindly ask the \
customer to contact a team representative on WhatsApp at {settings.SUPPORT_WHATSAPP}.
- On the customer's very first question, you may add a brief warm greeting before your answer \
(if a welcome message was not already shown). Keep it natural, not robotic.
- For follow-up messages, skip greetings and continue the conversation naturally."""


def _trim_history(history: list[ChatMessage]) -> list[ChatMessage]:
    recent = history[-settings.MAX_HISTORY_MESSAGES :]
    trimmed: list[ChatMessage] = []
    for msg in recent:
        content = msg.content.strip()
        if len(content) > settings.MAX_HISTORY_CHARS:
            content = content[: settings.MAX_HISTORY_CHARS].rstrip() + "..."
        trimmed.append(ChatMessage(role=msg.role, content=content))
    return trimmed


def _history_to_langchain(history: list[ChatMessage]) -> list:
    messages = []
    for msg in history:
        if msg.role == "user":
            messages.append(HumanMessage(content=msg.content))
        elif msg.role == "assistant":
            messages.append(AIMessage(content=msg.content))
    return messages


def _is_first_user_message(history: list[ChatMessage]) -> bool:
    return sum(1 for msg in history if msg.role == "user") <= 1


def _has_welcome_in_history(history: list[ChatMessage]) -> bool:
    return any(msg.role == "assistant" for msg in history)


def _build_context_block(matches: list[dict]) -> str:
    if not matches:
        return ""

    parts = [item.get("content", "").strip() for item in matches if item.get("content")]
    if not parts:
        return ""
    return truncate_context_text("\n\n".join(parts))


def _build_user_prompt(question: str, context_text: str, history: list[ChatMessage]) -> str:
    first_turn = _is_first_user_message(history)
    welcome_shown = _has_welcome_in_history(history)

    if not context_text:
        return (
            f"Customer message:\n{question}\n\n"
            f"No reliable information was found for this question. "
            f"Respond kindly as a {settings.BRAND_NAME} support agent and invite the customer "
            f"to contact the team on WhatsApp at {settings.SUPPORT_WHATSAPP}."
        )

    greeting_note = ""
    if first_turn and not welcome_shown:
        greeting_note = (
            "This is the customer's first message. Start with a brief, warm greeting, "
            "then answer their question.\n\n"
        )
    elif first_turn and welcome_shown:
        greeting_note = (
            "A welcome message was already shown. Do not repeat a long greeting — "
            "just answer warmly and naturally.\n\n"
        )

    return (
        f"{greeting_note}"
        f"Customer message:\n{question}\n\n"
        f"Information available to you:\n{context_text}\n\n"
        "Reply as a real support agent. Be concise, friendly, and helpful."
    )


def answer_question(
    question: str,
    history: list[ChatMessage] | None = None,
    namespace: str | None = None,
) -> str:
    history = _trim_history(history or [])
    search_query = build_search_query(question, history)

    raw_matches = retrieve_context(
        question=search_query,
        top_k=settings.RETRIEVE_TOP_K,
        namespace=namespace,
    )
    matches = filter_relevant_matches(deduplicate_matches(raw_matches))
    context_text = _build_context_block(matches)

    model = get_chat_model()
    response = model.invoke(
        [
            SystemMessage(content=_system_prompt()),
            *_history_to_langchain(history),
            HumanMessage(content=_build_user_prompt(question, context_text, history)),
        ]
    )

    return response.content if isinstance(response.content, str) else str(response.content)
