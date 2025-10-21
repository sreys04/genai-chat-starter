# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Development Commands

### Environment Setup
```bash
# Create and activate virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux  
source .venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
```

### Running the Application
```bash
# From backend directory - serves both API and frontend
cd backend
python main.py

# Alternative using uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Development server with auto-reload is enabled by default
```

### Document Ingestion (RAG)
```bash
# Run document ingestion script
cd backend
python ingest_docs.py

# Add documents to data/docs/ directory first (PDF, TXT files)
```

### Environment Configuration
```bash
# Copy environment template
cp backend/.env.example backend/.env

# Required environment variables:
# OPENAI_API_KEY - for LLM integration and embeddings
# ANTHROPIC_API_KEY - optional alternative LLM provider
# CHROMA_PERSIST_DIRECTORY - vector database storage location
```

## Architecture Overview

### Project Structure
- **backend/** - FastAPI application with LangChain/ChromaDB integration
- **frontend/** - Vanilla HTML/CSS/JS served as static files by FastAPI
- **data/docs/** - Documents for RAG ingestion (auto-created)
- **data/chroma_db/** - Vector database storage (auto-created)

### Key Components

**FastAPI Backend (`backend/main.py`)**
- RESTful API with CORS enabled for development
- Serves static frontend files at root path
- Chat endpoint at `/api/chat` (currently mock implementation)
- Health check at `/api/health`
- Documents endpoint at `/api/documents` (placeholder)

**RAG Pipeline (`backend/ingest_docs.py`)**
- ChromaDB vector store with OpenAI embeddings
- Document chunking with 1000 char chunks, 200 char overlap
- Supports text files (PDF/DOCX integration ready but commented)
- Creates sample document if data/docs/ doesn't exist

**Frontend (`frontend/`)**
- Vanilla JavaScript chat interface
- Temperature control for LLM responses
- Real-time status indicators and health checks
- Keyboard shortcuts (Enter to send, Ctrl+K to clear)

### Technology Stack
- **Backend**: FastAPI + Uvicorn + LangChain + ChromaDB + Pydantic
- **LLM Integration**: OpenAI (primary), Anthropic (optional)
- **Vector DB**: ChromaDB with OpenAI embeddings
- **Frontend**: Vanilla HTML/CSS/JS with Fetch API

### Development Notes

**LLM Integration Status**
- Chat endpoint currently returns mock responses
- Replace TODO sections in `main.py` to enable real LLM calls
- API keys must be configured in `.env` file

**RAG Implementation**
- Vector store setup function available in `ingest_docs.py`
- Query functionality implemented but not integrated into chat endpoint
- Ready for integration with context retrieval in chat responses

**Frontend-Backend Communication**
- Frontend automatically detects API base URL from window.location
- All API calls use `/api/` prefix
- CORS configured to allow all origins for development

### Access Points
- **Frontend**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs (FastAPI auto-generated)
- **Health Check**: http://localhost:8000/api/health

### Common Development Tasks

**Adding LLM Integration**
1. Configure API keys in `.env`
2. Replace mock response in `/api/chat` endpoint
3. Import and use LangChain ChatOpenAI or similar

**Implementing RAG**
1. Add documents to `data/docs/`
2. Run `python ingest_docs.py` 
3. Update chat endpoint to query vector store and include context
4. Use `setup_vector_store()` and collection.query() functions

**Frontend Customization**
- All static files in `frontend/` directory
- CSS uses modern design with animations
- JavaScript handles real-time chat interface
- Temperature slider and status indicators included