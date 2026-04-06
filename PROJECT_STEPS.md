# LangChain RAG Chatbot Project - Complete Implementation & Interview Explanation

## What is RAG (Retrieval-Augmented Generation)?
RAG combines document retrieval with LLM generation. Instead of relying on training data alone, it retrieves relevant documents and uses them as context for accurate answers.

---

## Sequential Pipeline Breakdown

### 1. **User Question** 
- User provides a query/question in the interactive chat
- Example: "What is Python?"
- Entered through: `chat_interface.py`

### 2. **Load Documents** (Step 1: `document_loader.py`)
- Reads source documents (in our case: `notes.pdf`)
- Loads all 155 pages using PyPDFLoader
- Returns: List of document objects with text content and metadata

### 3. **Split into Chunks** (Step 2: `chunker.py`)
- Documents are split into smaller, manageable pieces (795 total chunks)
- Config: 500 characters per chunk with 100 character overlap
- Why? Handles token limits and retrieves relevant sections
- Tool: `RecursiveCharacterTextSplitter` from langchain_text_splitters

### 4. **Create Embeddings** (Step 3: `embeddings_handler.py`)
- Convert text chunks into numerical vectors (384-dimensional embeddings)
- Model: `all-MiniLM-L6-v2` from HuggingFace
- Why this model?
  - Lightweight and fast
  - Works locally (no API calls)
  - Free, no quota limits
  - Good semantic understanding
- Process: Each chunk → 384-dimensional vector capturing semantic meaning

### 5. **Store in Vector DB** (Step 4: `vector_store.py`)
- Store all 795 embeddings in ChromaDB
- Location: `chroma_db/` folder (created at runtime)
- Features:
  - Fast similarity search
  - Persistent storage to disk
  - Collection name: `notes_collection`
- Files created:
  - `chroma_db/index/` - search index
  - `chroma_db/chroma-collections.parquet` - metadata
  - `chroma_db/chroma-embeddings.parquet` - embeddings

### 6. **Retrieve Relevant Docs** (Part of Steps 5-7: `llm_chain.py`)
- When user asks a question, it's converted to embeddings (same 384-dim format)
- ChromaDB searches for similar embeddings using cosine similarity
- Returns top-3 most relevant chunks
- These become the "context" for the LLM

### 7. **Generate Answer (LLM)** (Steps 5-7: `llm_chain.py`)
- Uses Google Gemini 2.5 Flash API
- Create prompt with:
  - System instruction (from `prompts/system_prompt.txt`)
  - Retrieved context documents
  - User's original question
- LLM generates answer grounded in actual document content

### 8. **Display Final Output** (Step 8: `chat_interface.py`)
- Return the generated answer to user
- Show source documents with page numbers
- Format: Clean, user-friendly display

---

## Project Architecture

```
langchain/
├── main.py                    ← Entry point (orchestrator)
├── config.py                  ← All config & environment variables
├── document_loader.py         ← Step 1: Load PDF (155 pages)
├── chunker.py                 ← Step 2: Split into chunks (795 chunks)
├── embeddings_handler.py      ← Step 3: Create embeddings (HuggingFace)
├── vector_store.py            ← Step 4: ChromaDB storage
├── llm_chain.py               ← Steps 5-7: LLM + Retrieval
├── chat_interface.py          ← Step 8: User interaction
├── chroma_db/                 ← Vector database (created at runtime)
├── prompts/                   ← System prompts folder
│   ├── system_prompt.txt      ← LLM behavior instructions
│   └── README.md              ← Prompt documentation
├── notes.pdf                  ← Knowledge base
├── .env                       ← API keys & settings
├── requirements.txt           ← Python dependencies
├── PROJECT_STEPS.md           ← This file
└── PROJECT_STRUCTURE.md       ← Architecture documentation
```

---

## Technologies Used

| Component | Tool | Why? |
|-----------|------|------|
| Framework | LangChain | Orchestrates RAG pipeline |
| Document Loading | PyPDF | Parse PDF files |
| Text Splitting | langchain_text_splitters | Chunk management |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) | Local, free, fast |
| Vector DB | ChromaDB | Lightweight, persistent storage |
| LLM | Google Gemini 2.5 Flash | Latest, free tier, fast |
| Language | Python 3.12 | Modern, stable |
| Environment | Python venv | Dependency isolation |

---

## How to Run

### First Time Setup:
```powershell
# 1. Navigate to project
cd C:\Users\gopal\Music\langchain

# 2. Activate virtual environment
.venv\Scripts\Activate.ps1

# 3. Run chatbot
python main.py
```

### After First Time:
```powershell
# Virtual environment already created, just activate and run
.venv\Scripts\Activate.ps1
python main.py
```

### Add Your Gemini API Key:
Update `.env` file:
```
GEMINI_API_KEY=your_key_here
```

---

## Interview Talking Points

### Q: What problem does RAG solve?
**A:** RAG allows LLMs to answer questions based on custom/private documents without retraining the model. It grounds answers in actual document content, reducing hallucinations.

### Q: Why split documents into chunks?
**A:** 
- Token limits (LLMs have max context length)
- Precision: Retrieve only relevant sections
- Standard practice: 500-char chunks with overlap

### Q: What are embeddings?
**A:** Numerical representations of text (384-dimensional vectors) that capture semantic meaning. Similar texts have similar vectors, enabling similarity-based search.

### Q: Why HuggingFace embeddings instead of Gemini API?
**A:** 
- Works offline (no API calls)
- Free tier (no quota limits)
- Lightweight and fast
- Reliably available
- Good performance for semantic search

### Q: What does ChromaDB do?
**A:** Vector database that stores embeddings and enables fast similarity search. Perfect for RAG because we need to find similar document chunks to a user query.

### Q: Flow when user asks a question?
**A:** 
1. Question → Convert to embeddings
2. Search ChromaDB for similar chunks
3. Retrieve top-3 relevant documents
4. Send to LLM with context
5. LLM generates answer
6. Display answer + sources

### Q: How do you prevent hallucinations?
**A:** 
- Ground answers in retrieved documents
- Use system prompt to enforce document-based answers
- If info not in docs, tell user: "Not enough information..."

### Q: What's the role of system prompts?
**A:** Instructs the LLM on behavior:
- Only answer from provided context
- Cite sources
- Handle edge cases (unknown answers)
- Maintain consistency

---

## Key Metrics

- Documents loaded: **155 pages**
- Chunks created: **795 chunks**
- Embedding dimension: **384 dimensions**
- Retrieval: **Top-3 relevant documents**
- LLM Model: **Gemini 2.5 Flash**
- Temperature: **0.7** (balanced creativity/accuracy)

---

## Workflow Summary

```
START
  ↓
User enters question ("What is Python?")
  ↓
Load notes.pdf → 155 pages
  ↓
Split into 795 chunks (500 char each)
  ↓
Create embeddings using HuggingFace model
  ↓
Store in ChromaDB vector database
  ↓
Convert user question to embeddings
  ↓
Search ChromaDB: Find top-3 similar chunks
  ↓
Create prompt: System instruction + Context + Question
  ↓
Send to Gemini 2.5 Flash LLM
  ↓
LLM generates answer based on context
  ↓
Display answer + source documents
  ↓
Ask next question or exit
  ↓
END
```

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Activate venv first: `.venv\Scripts\Activate.ps1` |
| ChromaDB not found | Runs on first execution, creates `chroma_db/` folder |
| API key errors | Check `.env` file has valid `GEMINI_API_KEY` |
| Model not found | Using `gemini-2.5-flash` - must have API access |
| Slow embedding creation | First run downloads HuggingFace model (~50MB) |

---

## Interview Preparation Checklist

✅ Understand RAG concept and why it's useful
✅ Explain each step of the pipeline
✅ Know the technology choices and why
✅ Be able to discuss trade-offs
✅ Understand how to prevent AI hallucinations
✅ Ready to discuss ChromaDB and embeddings
✅ Can explain system prompts and their importance
✅ Know how to scale/improve the system

Good luck with your interview! 🚀


