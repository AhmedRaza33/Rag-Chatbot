"""
Create and verify the Pinecone index for this project.

Run from the backend folder:
    python scripts/setup_pinecone.py
"""

import sys
from pathlib import Path

# Allow imports from backend/app when run as a script
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.config import settings
from app.services.rag.vector_store import create_index, get_index_stats, index_exists


def main() -> None:
    if not settings.PINECONE_API_KEY:
        print("ERROR: PINECONE_API_KEY is missing. Add it to backend/.env")
        sys.exit(1)

    print("Pinecone setup")
    print(f"  Index name:  {settings.PINECONE_INDEX_NAME}")
    print(f"  Dimension:   {settings.embedding_dimension}")
    print(f"  Embedding:   {settings.EMBEDDING_MODEL}")
    print(f"  Region:      {settings.PINECONE_REGION} ({settings.PINECONE_CLOUD})")
    print()

    if index_exists():
        print(f"Index '{settings.PINECONE_INDEX_NAME}' already exists.")
    else:
        print("Creating index (this may take ~30 seconds)...")
        create_index()
        print("Index created successfully.")

    stats = get_index_stats()
    print(f"Total vectors in index: {stats['total_vectors']}")
    print("\nPinecone is ready. Next: add documents to data/documents/ and run ingestion.")


if __name__ == "__main__":
    main()
