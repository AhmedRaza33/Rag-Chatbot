"""
Ingest documents into Pinecone:
1) load files from data/documents
2) chunk text
3) create embeddings
4) upsert vectors to Pinecone

Run from backend folder:
    python scripts/ingest_documents.py --subdir "velaro files"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from uuid import uuid4

# Allow imports from backend/app when run as a script
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.services.document_loader import load_and_split_documents
from app.services.rag.embeddings import embed_texts
from app.services.rag.vector_store import create_index, index_exists, upsert_vectors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest documents into Pinecone.")
    parser.add_argument(
        "--subdir",
        default="",
        help='Optional subdirectory inside data/documents (example: "velaro files").',
    )
    parser.add_argument(
        "--namespace",
        default="default",
        help="Pinecone namespace to store vectors in.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    base_dir = Path("data") / "documents"
    documents_dir = base_dir / args.subdir if args.subdir else base_dir
    documents_dir = documents_dir.resolve()

    print(f"Loading documents from: {documents_dir}")
    chunks = load_and_split_documents(documents_dir)
    if not chunks:
        print("No supported content found. Add .txt or .md files and try again.")
        return

    print(f"Prepared {len(chunks)} chunks for embedding.")

    if not index_exists():
        print("Pinecone index not found. Creating index first...")
        create_index()
        print("Index created.")

    texts = [c.content for c in chunks]
    vectors = embed_texts(texts)

    ids = [f"doc-{uuid4().hex}" for _ in chunks]
    metadatas = [
        {
            "content": chunk.content,
            "source": chunk.source,
            "chunk_index": chunk.chunk_index,
        }
        for chunk in chunks
    ]

    upserted = upsert_vectors(
        ids=ids,
        vectors=vectors,
        metadatas=metadatas,
        namespace=args.namespace,
    )
    print(f"Upserted {upserted} vectors to Pinecone namespace '{args.namespace}'.")


if __name__ == "__main__":
    main()

