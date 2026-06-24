"""Filter and trim retrieved chunks before sending them to the LLM."""

from app.core.config import settings


def deduplicate_matches(matches: list[dict]) -> list[dict]:
    seen: set[str] = set()
    unique: list[dict] = []

    for match in matches:
        key = f"{match.get('source', '')}:{match.get('content', '')[:120]}"
        if key in seen:
            continue
        seen.add(key)
        unique.append(match)

    return unique


def filter_relevant_matches(matches: list[dict]) -> list[dict]:
    filtered = [
        m for m in matches
        if m.get("score") is None or m["score"] >= settings.MIN_RELEVANCE_SCORE
    ]
    return filtered[: settings.MAX_CONTEXT_CHUNKS]


def truncate_context_text(context: str) -> str:
    if len(context) <= settings.MAX_CONTEXT_CHARS:
        return context
    return context[: settings.MAX_CONTEXT_CHARS].rstrip() + "\n...[truncated]"
