"""Pinecone vector database for storing and querying document embeddings."""

import time

from pinecone import Pinecone, ServerlessSpec

from app.core.config import settings

_pc: Pinecone | None = None


def get_pinecone_client() -> Pinecone:
    global _pc
    if _pc is None:
        if not settings.PINECONE_API_KEY:
            raise ValueError("PINECONE_API_KEY is not set in .env")
        _pc = Pinecone(api_key=settings.PINECONE_API_KEY)
    return _pc


def index_exists() -> bool:
    pc = get_pinecone_client()
    return settings.PINECONE_INDEX_NAME in pc.list_indexes().names()


def create_index() -> None:
    """Create the Pinecone serverless index if it does not exist."""
    pc = get_pinecone_client()
    name = settings.PINECONE_INDEX_NAME

    if name in pc.list_indexes().names():
        return

    pc.create_index(
        name=name,
        dimension=settings.embedding_dimension,
        metric="cosine",
        spec=ServerlessSpec(
            cloud=settings.PINECONE_CLOUD,
            region=settings.PINECONE_REGION,
        ),
    )

    while True:
        desc = pc.describe_index(name)
        if desc.status.ready:
            break
        time.sleep(1)


def get_index():
    """Return a connected Pinecone index client."""
    if not index_exists():
        raise ValueError(
            f"Pinecone index '{settings.PINECONE_INDEX_NAME}' not found. "
            "Run: python scripts/setup_pinecone.py"
        )
    pc = get_pinecone_client()
    return pc.Index(settings.PINECONE_INDEX_NAME)


def upsert_vectors(
    ids: list[str],
    vectors: list[list[float]],
    metadatas: list[dict],
    namespace: str = "",
) -> int:
    """Insert or update vectors in Pinecone. Returns number of vectors upserted."""
    index = get_index()
    records = [
        {"id": id_, "values": vector, "metadata": meta}
        for id_, vector, meta in zip(ids, vectors, metadatas)
    ]
    index.upsert(vectors=records, namespace=namespace)
    return len(records)


def query_vectors(
    vector: list[float],
    top_k: int | None = None,
    namespace: str = "",
    filter: dict | None = None,
) -> list[dict]:
    """Search for similar vectors. Returns matches with id, score, and metadata."""
    index = get_index()
    results = index.query(
        vector=vector,
        top_k=top_k or settings.TOP_K_RESULTS,
        namespace=namespace,
        include_metadata=True,
        filter=filter,
    )
    return [
        {
            "id": match.id,
            "score": match.score,
            "content": match.metadata.get("content", ""),
            "source": match.metadata.get("source", ""),
        }
        for match in results.matches
    ]


def get_index_stats() -> dict:
    """Return vector count and namespace info for the index."""
    index = get_index()
    stats = index.describe_index_stats()
    return {
        "total_vectors": stats.total_vector_count,
        "namespaces": dict(stats.namespaces) if stats.namespaces else {},
    }
