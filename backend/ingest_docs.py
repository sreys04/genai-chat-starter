"""
Sample document ingestion script for RAG functionality.
This script demonstrates how to load documents and store them in a vector database.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions

# Uncomment when ready to use:
# from langchain.document_loaders import TextLoader, PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.embeddings import OpenAIEmbeddings

load_dotenv()

def setup_vector_store():
    """Initialize ChromaDB vector store"""
    client = chromadb.PersistentClient(path=os.getenv("CHROMA_PERSIST_DIRECTORY", "./data/chroma_db"))
    
    # Create collection with OpenAI embeddings
    collection_name = "documents"
    
    try:
        collection = client.get_collection(collection_name)
        print(f"Using existing collection: {collection_name}")
    except:
        # Create new collection if it doesn't exist
        embedding_function = embedding_functions.OpenAIEmbeddingFunction(
            api_key=os.getenv("OPENAI_API_KEY"),
            model_name="text-embedding-ada-002"
        )
        collection = client.create_collection(
            name=collection_name,
            embedding_function=embedding_function
        )
        print(f"Created new collection: {collection_name}")
    
    return collection

def ingest_documents(docs_directory: str = "../data/docs"):
    """Ingest documents from a directory into the vector store"""
    docs_path = Path(docs_directory)
    
    if not docs_path.exists():
        print(f"Documents directory {docs_directory} does not exist. Creating sample file...")
        docs_path.mkdir(parents=True, exist_ok=True)
        
        # Create a sample document
        sample_doc = docs_path / "sample.txt"
        sample_doc.write_text("""
This is a sample document for the GenAI Fullstack Starter project.

This project demonstrates:
- FastAPI backend with LangChain integration
- Simple HTML/CSS/JS frontend
- Vector database for document storage and retrieval
- Basic RAG (Retrieval Augmented Generation) functionality

You can replace this file with your own documents (PDF, TXT, etc.) 
and run this script to ingest them into the vector database.

Key features:
- RESTful API endpoints
- Document chunking and embedding
- Similarity search
- Chat interface with context retrieval
        """.strip())
        print(f"Created sample document: {sample_doc}")
    
    collection = setup_vector_store()
    
    # Simple text ingestion (expand this for PDF, DOCX, etc.)
    documents = []
    metadatas = []
    ids = []
    
    for i, file_path in enumerate(docs_path.glob("*.txt")):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
            # Simple chunking (use LangChain's text splitters for better results)
            chunks = [content[i:i+1000] for i in range(0, len(content), 800)]  # 200 char overlap
            
            for j, chunk in enumerate(chunks):
                documents.append(chunk)
                metadatas.append({
                    "source": str(file_path),
                    "chunk": j,
                    "total_chunks": len(chunks)
                })
                ids.append(f"{file_path.stem}_{j}")
    
    if documents:
        collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Ingested {len(documents)} document chunks from {len(list(docs_path.glob('*.txt')))} files")
    else:
        print("No documents found to ingest")

def query_documents(query: str, n_results: int = 3):
    """Query the vector store for relevant documents"""
    collection = setup_vector_store()
    
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    print(f"\nQuery: {query}")
    print("Results:")
    for i, (doc, metadata) in enumerate(zip(results['documents'][0], results['metadatas'][0])):
        print(f"\n{i+1}. Source: {metadata['source']}")
        print(f"   Chunk: {metadata['chunk']}")
        print(f"   Content: {doc[:200]}...")

if __name__ == "__main__":
    print("GenAI Fullstack Starter - Document Ingestion")
    print("=" * 50)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not found in environment variables.")
        print("Please set your OpenAI API key in the .env file or environment.")
        print("For now, proceeding with mock setup...")
    
    # Ingest documents
    ingest_documents()
    
    # Test query (uncomment to test)
    # query_documents("What is this project about?")