# GenAI Fullstack Starter 🤖

A modern fullstack application template that combines **FastAPI backend**, **vanilla HTML/CSS/JS frontend**, and **LangChain/LLM integration** for building GenAI applications with RAG (Retrieval Augmented Generation) capabilities.

## 🌟 Features

- **Backend (FastAPI)**: RESTful API with health checks and chat endpoints
- **Frontend (Vanilla JS)**: Clean, responsive chat interface
- **LLM Integration**: Ready for OpenAI, Anthropic, or other LLM providers
- **Vector Database**: ChromaDB integration for document storage and retrieval
- **RAG Pipeline**: Document ingestion and similarity search
- **Development Ready**: Hot reload, CORS enabled, structured logging

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **LangChain** - Framework for developing LLM applications
- **ChromaDB** - Vector database for embeddings and similarity search
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI web server implementation

### Frontend
- **Vanilla HTML/CSS/JS** - No framework dependencies
- **Modern CSS** - Responsive design with animations
- **Fetch API** - For backend communication

## 🚀 Quick Start

### 1. Clone and Setup
```bash
# Already created! You're in the project directory
cd genai-fullstack-starter

# Create and activate virtual environment
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS/Linux
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### 3. Environment Configuration
```bash
# Copy the example environment file
cp backend/.env.example backend/.env

# Edit the .env file and add your API keys
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here (optional)
```

### 4. Run the Application
```bash
# From the backend directory
cd backend
python main.py

# Or using uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 5. Access the Application
- **Frontend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/health

## 📁 Project Structure

```
genai-fullstack-starter/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   ├── ingest_docs.py      # Document ingestion script
│   └── .env.example        # Environment template
├── frontend/
│   ├── index.html          # Main HTML page
│   ├── style.css           # Styles
│   └── script.js           # JavaScript functionality
├── data/
│   └── docs/               # Documents for RAG (auto-created)
├── .gitignore
└── README.md
```

## 🔧 Development Workflow

### Adding LLM Integration

1. **Update backend/main.py** - Replace the mock chat endpoint with real LLM calls:
```python
# Replace the TODO section in chat_endpoint()
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(temperature=request.temperature)
response = llm.invoke(request.message)
```

2. **Set up your API keys** in the `.env` file

### Document Ingestion (RAG)

1. **Add documents** to the `data/docs/` directory (PDF, TXT files)

2. **Run the ingestion script**:
```bash
cd backend
python ingest_docs.py
```

3. **Update the chat endpoint** to use RAG:
```python
# Query relevant documents
collection = setup_vector_store()
docs = collection.query(query_texts=[request.message], n_results=3)

# Include context in LLM prompt
context = "\\n".join(docs['documents'][0])
prompt = f"Context: {context}\\n\\nUser: {request.message}"
```

### Customization Ideas

- **Add user authentication** with FastAPI security
- **Implement conversation memory** with session storage
- **Add file upload** for document ingestion
- **Create different chat modes** (creative, analytical, etc.)
- **Add streaming responses** with WebSockets
- **Deploy with Docker** containers

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/chat` | Send message to LLM |
| GET | `/api/documents` | List available documents |

### Chat API Example
```bash
curl -X POST "http://localhost:8000/api/chat" \\
     -H "Content-Type: application/json" \\
     -d '{"message": "Hello!", "temperature": 0.7}'
```

## 🔒 Environment Variables

```bash
# Required for LLM functionality
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

# Database
CHROMA_PERSIST_DIRECTORY=./data/chroma_db

# Server
HOST=0.0.0.0
PORT=8000
DEBUG=True
```

## 🚀 Deployment

### Local Development
The application is configured for local development with hot reload enabled.

### Production Deployment Options
- **Cloud platforms**: Railway, Render, Heroku
- **VPS**: Ubuntu + Nginx + Systemd
- **Containers**: Docker + Docker Compose
- **Serverless**: Vercel (frontend) + Railway (backend)

## 🤝 Contributing

This is a starter template! Feel free to:
- Add new features
- Improve the UI/UX
- Add more LLM providers
- Enhance the RAG pipeline
- Add tests and CI/CD

## 📄 License

MIT License - feel free to use this template for your projects!

## 🆘 Troubleshooting

### Common Issues

**"Module not found" errors**
```bash
# Make sure virtual environment is activated
source .venv/bin/activate  # macOS/Linux
.venv\\Scripts\\activate   # Windows
pip install -r backend/requirements.txt
```

**CORS errors in browser**
- The backend is configured to allow all origins for development
- For production, update the `allow_origins` in `main.py`

**API not responding**
- Check that the backend server is running on port 8000
- Verify the API URL in `frontend/script.js`

**ChromaDB errors**
- Ensure the `data/` directory exists and is writable
- Check that your OpenAI API key is set for embeddings

---

Happy coding! 🚀 Build something amazing with GenAI!