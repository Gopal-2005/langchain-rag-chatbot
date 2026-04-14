"""
FastAPI Backend - RAG Chatbot API
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
import sys

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from rag_service import rag_pipeline

# Initialize FastAPI app
app = FastAPI(
    title="RAG Chatbot API",
    description="FastAPI backend for RAG Chatbot",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class QueryRequest(BaseModel):
    """Query request model"""
    question: str

class SourceDocument(BaseModel):
    """Source document model"""
    content: str
    page: Optional[int] = None

class QueryResponse(BaseModel):
    """Query response model"""
    answer: str
    sources: List[SourceDocument]

# Routes
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "RAG Chatbot API",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "query": "/api/query",
            "initialize": "/api/initialize"
        }
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "rag_initialized": rag_pipeline.initialized
    }

@app.post("/api/initialize")
async def initialize():
    """Initialize the RAG pipeline"""
    try:
        success = rag_pipeline.initialize()
        if success:
            return {
                "status": "success",
                "message": "RAG Pipeline initialized successfully",
                "initialized": True
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to initialize RAG pipeline")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/query", response_model=QueryResponse)
async def query(request: QueryRequest):
    """Query the RAG chatbot"""
    try:
        if not rag_pipeline.initialized:
            await initialize()
        
        if not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        # Get response from RAG pipeline
        response = rag_pipeline.query(request.question)
        
        # Format source documents
        sources = []
        if "source_documents" in response:
            for doc in response["source_documents"]:
                sources.append(SourceDocument(
                    content=doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                    page=doc.metadata.get("page", None)
                ))
        
        return QueryResponse(
            answer=response["result"],
            sources=sources
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/status")
async def status():
    """Get RAG pipeline status"""
    return {
        "initialized": rag_pipeline.initialized,
        "message": "RAG Pipeline is ready" if rag_pipeline.initialized else "RAG Pipeline not initialized"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
