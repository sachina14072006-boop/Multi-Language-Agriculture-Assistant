from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from app.config import settings
from app.rag.chroma_db import chroma_manager
from app.rag.groq_client import groq_client

# Create FastAPI application
app = FastAPI(
    title="Farmer AI Assistant API",
    description="Backend API for Voice-First Multilingual AI Assistant for Indian Farmers",
    version="1.0.0"
)

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative React port
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    query: str
    language_code: str = "en"
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "What is the best fertilizer for rice cultivation?",
                "language_code": "en"
            }
        }

class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    answer: str
    language_code: str
    model: str
    has_context: bool
    timestamp: str

class HealthResponse(BaseModel):
    """Response model for health check"""
    status: str
    timestamp: str
    chroma_db_docs: int
    groq_model: str

# API Endpoints

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Farmer AI Assistant API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint
    
    Returns system status and configuration info
    """
    try:
        doc_count = chroma_manager.collection.count()
    except Exception as e:
        print(f"Error getting document count: {e}")
        doc_count = -1
    
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        chroma_db_docs=doc_count,
        groq_model=settings.groq_model
    )

@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest):
    """
    Chat endpoint with translation and RAG
    """
    try:
        from deep_translator import GoogleTranslator
        
        # Validate input
        if not request.query or not request.query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        # 1. Translate Input (if not English)
        query_en = request.query
        if request.language_code != 'en':
            try:
                query_en = GoogleTranslator(source=request.language_code, target='en').translate(request.query)
                print(f"Translated query to EN: {query_en}")
            except Exception as e:
                print(f"Translation Error (Input): {e}")
                # Fallback to original query
        
        # 2. RAG Process
        print(f"Processing query: {query_en}")
        context = chroma_manager.get_context_for_query(query_en)
        
        # 3. Generate Response (in English)
        result = groq_client.generate_answer(query_en, context)
        answer_en = result["answer"]
        
        # 4. Translate Output (if not English)
        final_answer = answer_en
        if request.language_code != 'en':
            try:
                final_answer = GoogleTranslator(source='en', target=request.language_code).translate(answer_en)
                print(f"Translated response back to {request.language_code}")
            except Exception as e:
                print(f"Translation Error (Output): {e}")
                # Fallback to English answer
        
        return ChatResponse(
            answer=final_answer,
            language_code=request.language_code,
            model=result["model"],
            has_context=result["has_context"],
            timestamp=datetime.now().isoformat()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

# Startup event
@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    print("=" * 50)
    print("🌾 Farmer AI Assistant API Starting...")
    print("=" * 50)
    print(f"Groq Model: {settings.groq_model}")
    print(f"ChromaDB Path: {settings.chroma_db_path}")
    try:
        doc_count = chroma_manager.collection.count()
    except Exception as e:
        print(f"Error connecting to ChromaDB: {e}")
        doc_count = 0

    print(f"Documents in DB: {doc_count}")
    print("=" * 50)
    
    if doc_count == 0:
        print("⚠️  WARNING: No documents in ChromaDB!")
        print("   Run 'python scripts/ingest_pdfs.py' to add documents")
        print("=" * 50)

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print("Shutting down Farmer AI Assistant API...")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
