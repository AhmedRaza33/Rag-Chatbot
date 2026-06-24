"""Document upload and management endpoints."""

from fastapi import APIRouter, UploadFile

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile):
    """Upload and ingest a document into the vector store."""
    # TODO: Implement document ingestion pipeline
    return {"filename": file.filename, "status": "pending"}


@router.get("/")
async def list_documents():
    """List all ingested documents."""
    # TODO: Return indexed documents from vector store
    return {"documents": []}
