from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="GenAI Fullstack Starter", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    temperature: float = 0.7

class ChatResponse(BaseModel):
    response: str
    metadata: dict = {}

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "GenAI Fullstack Starter API is running"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Simple chat endpoint - replace with your LLM integration"""
    try:
        # TODO: Replace with actual LLM call (OpenAI, Anthropic, etc.)
        # For now, return a mock response
        mock_response = f"You said: '{request.message}'. This is a mock response. Replace with actual LLM integration."
        
        return ChatResponse(
            response=mock_response,
            metadata={
                "temperature": request.temperature,
                "model": "mock-model",
                "tokens_used": len(request.message.split())
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

@app.get("/api/documents")
async def list_documents():
    """List available documents for RAG"""
    # TODO: Implement document listing from vector store
    return {"documents": [], "message": "Document retrieval not implemented yet"}

# Mount static files (frontend) at the root
if os.path.exists("../frontend"):
    app.mount("/", StaticFiles(directory="../frontend", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)