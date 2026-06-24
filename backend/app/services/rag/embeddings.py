"""Hugging Face Inference API embeddings (hosted, no local model)."""

import time
from functools import lru_cache

import numpy as np
from huggingface_hub import InferenceClient
from huggingface_hub.errors import HfHubHTTPError

from app.core.config import settings

MODEL_ALIASES: dict[str, str] = {
    "all-MiniLM-L6-v2": "sentence-transformers/all-MiniLM-L6-v2",
}

MAX_RETRIES = 5
RETRY_DELAY_SECONDS = 10


@lru_cache
def get_inference_client() -> InferenceClient:
    if not settings.HF_API_KEY:
        raise ValueError(
            "HF_API_KEY is not set in .env. "
            "Create a free token at https://huggingface.co/settings/tokens"
        )
    return InferenceClient(api_key=settings.HF_API_KEY)


def _resolve_model() -> str:
    return MODEL_ALIASES.get(settings.EMBEDDING_MODEL, settings.EMBEDDING_MODEL)


def _mean_pool(embedding: np.ndarray) -> np.ndarray:
    arr = np.asarray(embedding, dtype=np.float32)
    if arr.ndim == 1:
        return arr
    if arr.ndim == 2:
        return arr.mean(axis=0)
    raise ValueError(f"Unexpected embedding shape: {arr.shape}")


def _parse_batch_response(response: object, batch_size: int) -> list[list[float]]:
    if batch_size == 1:
        return [_mean_pool(np.asarray(response)).tolist()]

    if isinstance(response, list):
        return [_mean_pool(np.asarray(item)).tolist() for item in response]

    arr = np.asarray(response, dtype=np.float32)
    if arr.ndim == 3:
        return [arr[i].mean(axis=0).tolist() for i in range(batch_size)]

    if arr.ndim == 2:
        # Common case for sentence embedding APIs: (batch_size, embedding_dim)
        if arr.shape[0] == batch_size:
            return [arr[i].tolist() for i in range(batch_size)]
        # Single input may return token-level matrix: (seq_len, hidden_dim)
        return [_mean_pool(arr).tolist()]

    raise ValueError(f"Unexpected batch embedding shape: {arr.shape}")


def _embed_batch(texts: list[str]) -> list[list[float]]:
    client = get_inference_client()
    model = _resolve_model()

    for attempt in range(MAX_RETRIES):
        try:
            response = client.feature_extraction(texts, model=model)
            return _parse_batch_response(response, len(texts))
        except HfHubHTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status in (503, 504) and attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY_SECONDS)
                continue
            raise

    raise RuntimeError("Failed to generate embeddings after retries")


def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    vectors: list[list[float]] = []
    batch_size = settings.EMBEDDING_BATCH_SIZE

    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        vectors.extend(_embed_batch(batch))

    return vectors


def embed_query(text: str) -> list[float]:
    return embed_texts([text])[0]
