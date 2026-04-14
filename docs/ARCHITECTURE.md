# Architecture & Design Guide

## System Overview

```
┌──────────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                        │
│                  (User Interface Layer)                      │
│                                                              │
│  • Chat interface                                            │
│  • Source document display                                   │
│  • Pipeline initialization                                   │
│  • Health monitoring                                         │
└────────────────────────────┬─────────────────────────────────┘
                             │ HTTP/JSON
                             ↓
┌──────────────────────────────────────────────────────────────┐
│                     FastAPI Backend                          │
│                  (API & Logic Layer)                         │
│                                                              │
│  • /api/query → Process user question                        │
│  • /api/initialize → Setup RAG pipeline                      │
│  • /health → System status checks                            │
│  • CORS handling for frontend communication                  │
└────────────────────┬─────────────────────────────────────────┘
                     │
         ┌───────────┴──────────┐
         ↓                      ↓
    ┌─────────────┐      ┌──────────────┐
    │  ChromaDB   │      │ Gemini LLM   │
    │             │      │              │
    │ • Vectors   │      │ • Generate   │
    │ • Retrieval │      │   answers    │
    │ • FastSearch│      │ • Reasoning  │
    └─────────────┘      └──────────────┘
```

## Data Flow

### Query Processing Flow

```
1. User Input (Frontend)
   └─ Question text from Streamlit chat input

2. HTTP Request (Frontend → Backend)
   └─ POST /api/query
   └─ Body: {"question": "What is...?"}

3. Embedding (Backend - RAG Service)
   └─ Convert question to 384-dim vector
   └─ Using HuggingFace model

4. Retrieval (Backend - ChromaDB)
   └─ Search vector store
   └─ Find top-3 similar documents
   └─ Retrieve text snippets

5. LLM Processing (Backend - Gemini)
   └─ Combine context + question
   └─ Generate natural language response
   └─ Include reasoning

6. Response Formatting (Backend)
   └─ Structure answer + sources
   └─ Extract page numbers
   └─ Prepare for display

7. HTTP Response (Backend → Frontend)
   └─ JSON with answer and sources

8. Display (Frontend - Streamlit)
   └─ Show answer in chat
   └─ Expandable source snippets
   └─ Page references
```

## Component Architecture

### Backend Structure

```
FastAPI App (main.py)
├─ Routes
│  ├─ GET / (health)
│  ├─ GET /health
│  ├─ POST /api/initialize
│  ├─ POST /api/query
│  └─ GET /api/status
│
└─ RAG Service (rag_service.py)
   └─ RAGPipeline Class
      ├─ initialize()
      │  ├─ Load Documents (document_loader.py)
      │  ├─ Split Chunks (chunker.py)
      │  ├─ Get Embeddings (embeddings_handler.py)
      │  ├─ Create Vector Store (vector_store.py)
      │  └─ Setup Retrieval Chain (llm_chain.py)
      │
      └─ query(question)
         ├─ Convert to embedding
         ├─ Retrieve from ChromaDB
         ├─ Get LLM response
         └─ Return with sources
```

### Frontend Structure

```
Streamlit App (app.py)
├─ Page Configuration
├─ Session State Management
│  ├─ messages[]
│  └─ rag_initialized flag
│
├─ Sidebar Panel
│  ├─ Initialize Button
│  ├─ Status Indicator
│  ├─ Clear History
│  └─ Info Panel
│
├─ Chat Display
│  ├─ Message History
│  └─ Source Documents (expandable)
│
└─ Chat Input
   └─ Question Input Field
```

## API Contract

### Query Endpoint

**Request:**
```json
{
  "question": "What is machine learning?"
}
```

**Response (200 OK):**
```json
{
  "answer": "Machine learning is a subset of artificial intelligence...",
  "sources": [
    {
      "content": "Machine learning deals with systems that learn from data...",
      "page": 15
    },
    {
      "content": "ML algorithms can be supervised or unsupervised...",
      "page": 23
    }
  ]
}
```

**Response (400 Bad Request):**
```json
{
  "detail": "Question cannot be empty"
}
```

**Response (500 Server Error):**
```json
{
  "detail": "Failed to process query: ..."
}
```

## Data Models

### Request Models (Pydantic)

```python
class QueryRequest(BaseModel):
    question: str  # User's question
```

### Response Models (Pydantic)

```python
class SourceDocument(BaseModel):
    content: str        # Document snippet (first 200 chars)
    page: Optional[int] # Page number (if available)

class QueryResponse(BaseModel):
    answer: str                      # LLM-generated answer
    sources: List[SourceDocument]    # Retrieved documents
```

## RAG Pipeline Stages

### Stage 1: Document Loading
- **Input**: PDF file path
- **Process**: PyPDFLoader reads PDF
- **Output**: List of Document objects with metadata
- **Where**: `document_loader.py`

### Stage 2: Text Chunking
- **Input**: Full documents
- **Process**: RecursiveCharacterTextSplitter
  - Split size: 500 chars
  - Overlap: 100 chars
- **Output**: List of text chunks
- **Where**: `chunker.py`

### Stage 3: Embeddings
- **Input**: Text chunks
- **Process**: HuggingFace model (all-MiniLM-L6-v2)
  - Local execution (no API)
  - Output: 384-dimensional vectors
- **Output**: Embedding function
- **Where**: `embeddings_handler.py`

### Stage 4: Vector Storage
- **Input**: Chunks + Embeddings
- **Process**: ChromaDB persistence
  - Create vector store
  - Persist to disk
- **Output**: Searchable vector database
- **Where**: `vector_store.py`

### Stage 5: Retrieval
- **Input**: Question
- **Process**: Similarity search in ChromaDB
  - Convert question to embedding
  - Find top-K similar documents
  - K = 3 (configurable)
- **Output**: Relevant document snippets
- **Where**: `llm_chain.py` (retriever)

### Stage 6: LLM Processing
- **Input**: Context (retrieved docs) + Question
- **Process**: Gemini 2.5 Flash
  - Use provided context
  - Generate natural language answer
  - Stay grounded in documents
- **Output**: Answer text
- **Where**: `llm_chain.py` (llm)

### Stage 7: Response Formatting
- **Input**: Answer + Retrieved documents
- **Process**: Extract metadata, truncate content
- **Output**: Formatted QueryResponse
- **Where**: `main.py` route handler

## Configuration Management

### Config Loading Hierarchy

1. **Environment Variables** (highest priority)
   ```env
   GEMINI_API_KEY=...
   ```

2. **.env File** (via python-dotenv)
   ```env
   PDF_PATH=notes.pdf
   ```

3. **Hardcoded Defaults** (lowest priority)
   ```python
   CHUNK_SIZE = 500  # if not in env
   ```

### Where config is used:

- **Backend**: `backend/config.py` loads all settings
- **Frontend**: `API_BASE_URL` env variable only
- **LangChain**: Uses env variables directly

## Error Handling

### Frontend Error Handling
- API connection errors → Show "API Offline"
- Empty question → Skip processing
- Network timeout → User-friendly message
- RAG not initialized → Prompt to initialize

### Backend Error Handling
- Missing API key → HTTPException 500
- PDF not found → HTTPException 500
- Empty question → HTTPException 400
- LLM error → HTTPException 500
- Generic exceptions → HTTPException 500

## Performance Considerations

### Optimization Points

1. **Embedding Caching**
   - ChromaDB caches embeddings
   - No re-computation on restart

2. **Lazy Initialization**
   - RAG pipeline loads on first query
   - Not required at startup

3. **Async Processing**
   - FastAPI handles concurrent requests
   - Uvicorn uses async workers

4. **Vector Search**
   - O(log n) with ChromaDB indexing
   - Fast similarity search

### Bottlenecks

1. **LLM API latency** (~2-5 seconds per query)
2. **Initial embedding creation** (~1 min for large PDFs)
3. **Document loading** (depends on PDF size)

## Deployment Architecture

### Development
```
Single Machine
├─ Backend: localhost:8000
└─ Frontend: localhost:8501
```

### Production
```
├─ Frontend: CDN + Streamlit Cloud
├─ Backend: Cloud VM (Uvicorn + Gunicorn)
├─ Database: Managed ChromaDB / PostgreSQL
└─ LLM: Gemini API (managed by Google)
```

### Docker Deployment
```
Docker Host
├─ Backend Container (port 8000)
├─ Frontend Container (port 8501)
└─ Shared volumes for ChromaDB
```

## Security Considerations

1. **API Key Protection**
   - Store in environment variables
   - Never commit .env file
   - Use secrets manager in production

2. **CORS Configuration**
   - Currently: "*" (open)
   - Production: Specific origins only

3. **Input Validation**
   - Pydantic models validate all inputs
   - Empty questions rejected

4. **Error Messages**
   - Don't expose sensitive info
   - Generic error messages to users

## Scalability

### Horizontal Scaling
- **Backend**: Run multiple Uvicorn instances + load balancer
- **Frontend**: Streamlit Cloud handles scaling
- **Database**: Use managed ChromaDB service

### Vertical Scaling
- Increase server resources
- Higher GPU for LLM (optional)
- More RAM for embeddings caching

---

For implementation details, see source files in `backend/` and `frontend/` directories.
