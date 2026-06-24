"""Load and split documents for ingestion into the vector store."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from app.core.config import settings

SUPPORTED_SUFFIXES = {".txt", ".md"}


@dataclass
class DocumentChunk:
    content: str
    source: str
    chunk_index: int


def _chunk_text(text: str, chunk_size: int, chunk_overlap: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap must be >= 0")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    cleaned = text.strip()
    if not cleaned:
        return []

    chunks: list[str] = []
    step = chunk_size - chunk_overlap

    start = 0
    while start < len(cleaned):
        end = start + chunk_size
        chunk = cleaned[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(cleaned):
            break
        start += step

    return chunks


def load_text_documents(documents_dir: Path) -> list[tuple[str, str]]:
    """Return (source_path, file_text) for supported document files."""
    if not documents_dir.exists():
        raise FileNotFoundError(f"Documents directory not found: {documents_dir}")

    documents: list[tuple[str, str]] = []
    for path in sorted(documents_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if text.strip():
            documents.append((str(path), text))

    return documents


def load_and_split_documents(documents_dir: Path) -> list[DocumentChunk]:
    """Load documents and split them into overlapping chunks."""
    raw_documents = load_text_documents(documents_dir)

    chunks: list[DocumentChunk] = []
    for source, text in raw_documents:
        parts = _chunk_text(
            text,
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
        )
        for idx, content in enumerate(parts):
            chunks.append(DocumentChunk(content=content, source=source, chunk_index=idx))

    return chunks
