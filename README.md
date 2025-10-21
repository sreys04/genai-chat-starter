# GenAI Chat Starter

Minimal full‑stack starter: FastAPI backend + vanilla HTML/CSS/JS frontend with optional RAG via ChromaDB and OpenAI embeddings.

## Quick Start
```bash
# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux

# Install backend dependencies
pip install -r backend/requirements.txt

# Configure environment
cp backend/.env.example backend/.env
# Set OPENAI_API_KEY in backend/.env if using embeddings/RAG
```

## Run
```bash
cd backend
python main.py
# or
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
- Frontend: [http://localhost:8000](http://localhost:8000)
- API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Health: [http://localhost:8000/api/health](http://localhost:8000/api/health)

## RAG (optional)
```bash
# Add documents (txt) to data/docs/
cd backend
python ingest_docs.py
```
Integrate retrieval in `backend/main.py` by querying the collection from `ingest_docs.setup_vector_store()` and including results as context in the chat prompt.

## API
- GET `/api/health`
- POST `/api/chat` body: `{ "message": string, "temperature": number }`
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello","temperature":0.7}'
```

## Structure
```
backend/
  main.py            # FastAPI app (serves frontend)
  ingest_docs.py     # ChromaDB ingestion (OpenAI embeddings)
  requirements.txt
frontend/
  index.html
  script.js
  style.css
```

## Env Vars
```
OPENAI_API_KEY=...              # required for embeddings/RAG
CHROMA_PERSIST_DIRECTORY=./data/chroma_db
```
