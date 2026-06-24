"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings

# Embedding model name → vector dimension (must match Pinecone index)
EMBEDDING_DIMENSIONS: dict[str, int] = {
    "all-MiniLM-L6-v2": 384,
    "sentence-transformers/all-MiniLM-L6-v2": 384,
    "BAAI/bge-small-en-v1.5": 384,
    "text-embedding-3-small": 1536,
}


class Settings(BaseSettings):
    # DeepSeek LLM (OpenAI-compatible API)
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_BASE_URL: str = "https://api.deepseek.com"
    LLM_MODEL: str = "deepseek-chat"

    # Hugging Face Inference API (hosted embeddings)
    HF_API_KEY: str = ""
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # Pinecone
    PINECONE_API_KEY: str = ""
    PINECONE_INDEX_NAME: str = "rag-chatbot"
    PINECONE_CLOUD: str = "aws"
    PINECONE_REGION: str = "us-east-1"  # Required for Pinecone free tier

    # RAG
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    RETRIEVE_TOP_K: int = 8
    MAX_CONTEXT_CHUNKS: int = 3
    MIN_RELEVANCE_SCORE: float = 0.4
    MAX_CONTEXT_CHARS: int = 2400
    MAX_HISTORY_MESSAGES: int = 4
    MAX_HISTORY_CHARS: int = 250
    TOP_K_RESULTS: int = 5  # used by vector_store default query
    EMBEDDING_BATCH_SIZE: int = 32
    RAG_NAMESPACE: str = "velaro"

    # Support
    BRAND_NAME: str = "Velaro"
    SUPPORT_WHATSAPP: str = "03157182949"

    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    CORS_ALLOW_ALL: bool = True  # Allow widget embed from any website

    @property
    def embedding_dimension(self) -> int:
        return EMBEDDING_DIMENSIONS.get(self.EMBEDDING_MODEL, 384)

    class Config:
        env_file = ".env"


settings = Settings()
