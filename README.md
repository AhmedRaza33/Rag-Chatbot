# RAG Chatbot

A retrieval-augmented generation (RAG) chatbot for your website. Users ask questions and get answers grounded in your own content.

## Project Structure

```
RAG Chatbot/
├── backend/                    # Python FastAPI server
│   ├── app/
│   │   ├── main.py             # App entry point
│   │   ├── api/routes/         # REST endpoints (chat, documents)
│   │   ├── core/               # Config & settings
│   │   ├── models/             # Request/response schemas
│   │   └── services/
│   │       ├── rag/            # Embeddings, vector store, retriever, chain
│   │       ├── document_loader.py
│   │       └── llm.py
│   ├── data/
│   │   ├── documents/          # Source files to ingest
│   │   └── vector_db/          # Persisted embeddings
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/                   # React + Vite chat widget
│   ├── src/
│   │   ├── components/         # ChatWindow, MessageBubble, ChatInput
│   │   ├── hooks/              # useChat
│   │   ├── services/           # API client
│   │   └── styles/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## Quick Start

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env       # Add your OPENAI_API_KEY
uvicorn app.main:app --reload
```

API runs at `http://localhost:8000` — docs at `/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

UI runs at `http://localhost:5173`.

## How It Works

1. **Ingest** — Upload website content (PDFs, text, pages) into `backend/data/documents/`.
2. **Embed** — Documents are chunked, embedded, and stored in the vector database.
3. **Retrieve** — User questions are embedded and matched against relevant chunks.
4. **Generate** — The LLM answers using retrieved context, with source citations.

## Next Steps

- [ ] Implement document ingestion pipeline
- [ ] Set up ChromaDB vector store
- [ ] Wire up the RAG chain (retriever + LLM)
- [ ] Add your website content to `backend/data/documents/`
- [ ] Style the chat widget to match your site
