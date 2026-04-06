# LangChain RAG Chatbot - Final Project Structure

## Project Directory Layout

```
langchain/
├── main.py                         ← Entry point (orchestrator)
├── config.py                       ← Configuration & environment variables
├── document_loader.py              ← Step 1: Load PDF documents
├── chunker.py                      ← Step 2: Split documents into chunks
├── embeddings_handler.py           ← Step 3: Create embeddings (HuggingFace)
├── vector_store.py                 ← Step 4: ChromaDB vector database
├── llm_chain.py                    ← Steps 5-7: LLM & retrieval setup
├── chat_interface.py               ← Step 8: Interactive chat interface
│
├── chroma_db/                      ← Vector database (created at runtime)
│   ├── index/                      ← Search index
│   ├── chroma-collections.parquet  ← Collection metadata
│   └── chroma-embeddings.parquet   ← Stored embeddings (795 vectors)
│
├── prompts/                        ← System prompts folder
│   ├── system_prompt.txt           ← LLM behavior instructions
│   └── README.md                   ← Prompt documentation
│
├── notes.pdf                       ← Knowledge base (155 pages)
├── .env                            ← API keys & configuration
├── requirements.txt                ← Python package dependencies
├── PROJECT_STEPS.md                ← Complete pipeline explanation
├── PROJECT_STRUCTURE.md            ← This file
├── run.bat                         ← Batch script to run chatbot
├── run.ps1                         ← PowerShell script
├── test_models.py                  ← Test available Gemini models
│
└── .venv/                          ← Virtual environment (isolated Python)
    ├── Scripts/
    │   ├── python.exe              ← Project Python interpreter
    │   ├── pip.exe                 ← Package manager
    │   └── Activate.ps1            ← Activation script (PowerShell)
    └── Lib/site-packages/          ← Installed packages
        ├── langchain/
        ├── chromadb/
        ├── sentence_transformers/
        └── ... (50+ packages)
```

---

## File Descriptions

### Core Implementation Files

**`main.py`** (Entry Point)
- Orchestrates the entire RAG pipeline
- Calls each step in sequence (1-8)
- Handles error management
- Starts interactive chat

**`config.py`** (Configuration)
- Centralized settings management
- Loads environment variables from `.env`
- Contains:
  - API keys
  - File paths
  - Chunk sizes
  - Model parameters
  - Database settings

**`document_loader.py`** (Step 1)
- Loads PDF documents using PyPDFLoader
- Returns: 155 pages of document content
- Each page has text and metadata (page number)

**`chunker.py`** (Step 2)
- Splits documents into manageable chunks
- Config: 500 characters per chunk, 100 character overlap
- Output: 795 total chunks
- Uses: RecursiveCharacterTextSplitter

**`embeddings_handler.py`** (Step 3)
- Creates text embeddings using HuggingFace
- Model: `all-MiniLM-L6-v2` (384-dimensional vectors)
- No API calls needed - runs locally
- Each chunk → 384-dimensional embedding

**`vector_store.py`** (Step 4)
- Creates and manages ChromaDB vector database
- Stores 795 embeddings with metadata
- Provides functions:
  - `create_vector_store()` - Create new DB
  - `load_vector_store()` - Load existing DB
- Saves to disk: `chroma_db/` folder

**`llm_chain.py`** (Steps 5-7)
- Sets up retriever from ChromaDB
- Initializes Gemini 2.5 Flash LLM
- Creates RAG chain using LCEL
- Custom wrapper to return source documents

**`chat_interface.py`** (Step 8)
- Interactive chat loop
- Processes user input
- Displays bot responses
- Shows source documents with page numbers
- Handles exit commands (quit/exit)

### Configuration Files

**`.env`**
```
GEMINI_API_KEY=your_api_key_here
PDF_PATH=notes.pdf
CHUNK_SIZE=500
CHUNK_OVERLAP=100
CHROMA_DB_PATH=chroma_db
CHROMA_COLLECTION_NAME=notes_collection
RETRIEVAL_K=3
TEMPERATURE=0.7
```

**`requirements.txt`**
```
langchain==0.1.14
langchain-google-genai==0.0.11
chromadb==0.4.24
pypdf==4.0.1
python-dotenv==1.0.0
sentence-transformers==3.0.0  (installed for embeddings)
google-generativeai>=0.4.1   (for Gemini API)
```

### Documentation Files

**`PROJECT_STEPS.md`**
- Complete explanation of RAG pipeline
- Interview preparation guide
- Technical concepts explained
- Setup instructions

**`PROJECT_STRUCTURE.md`** (This file)
- Project file organization
- File descriptions
- Data flow diagrams
- Technology stack

**`prompts/system_prompt.txt`**
- System instructions for Gemini LLM
- Controls behavior and response quality
- Prevents hallucinations
- Enforces document-based answers

**`prompts/README.md`**
- How to use system prompts
- Integration guide
- Interview talking points

### Runtime Files

**`chroma_db/`** (Created at First Run)
- Vector database storage
- `index/` - Faiss search index for fast similarity search
- `chroma-collections.parquet` - Collection metadata (name, config)
- `chroma-embeddings.parquet` - 795 embeddings (384-dim vectors each)

**`.venv/`** (Virtual Environment)
- Isolated Python environment
- Contains all project dependencies
- Scripts/python.exe - Project Python interpreter
- Scripts/Activate.ps1 - PowerShell activation script

---

## Data Flow Diagram

```
┌─────────────┐
│  notes.pdf  │ (155 pages)
└──────┬──────┘
       │
       ▼
┌──────────────────────────┐
│  document_loader.py      │
│  (Load documents)        │
└──────┬───────────────────┘
       │ → Documents with metadata
       │
       ▼
┌──────────────────────────┐
│  chunker.py              │
│  (Split into chunks)     │
└──────┬───────────────────┘
       │ → 795 chunks
       │
       ▼
┌──────────────────────────┐
│  embeddings_handler.py   │
│  (Create embeddings)     │
│  HuggingFace model       │
└──────┬───────────────────┘
       │ → 795 vectors (384-dim)
       │
       ▼
┌──────────────────────────┐
│  vector_store.py         │
│  (Store in ChromaDB)     │
└──────┬───────────────────┘
       │ → chroma_db/
       │
       ▼
┌──────────────────────────┐
│  llm_chain.py            │
│  (Setup LLM + Retriever) │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│  chat_interface.py       │
│  (Interactive chat)      │
└──────┬───────────────────┘
       │
       ▼
    USER
```

---

## Query Processing Flow

```
User Question: "What is Python?"
       │
       ▼
Convert to embedding (384-dim vector)
       │
       ▼
Search ChromaDB (Cosine similarity)
       │
       ▼
Retrieve top-3 similar chunks
       │
       └─→ Chunk 1 (page 45)
       └─→ Chunk 2 (page 67)
       └─→ Chunk 3 (page 89)
       │
       ▼
Create Prompt:
  - System instruction
  - Retrieved context
  - User question
       │
       ▼
Send to Gemini 2.5 Flash LLM
       │
       ▼
LLM generates answer
       │
       ▼
Display answer + sources
```

---

## Technology Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Framework** | LangChain | 0.1.14 | Orchestration |
| **Document Loading** | PyPDF | 4.0.1 | PDF parsing |
| **Text Splitting** | langchain_text_splitters | 0.0.2 | Chunking |
| **Embeddings** | sentence-transformers | 3.0.0 | Vector creation |
| **Vector DB** | ChromaDB | 0.4.24 | Storage & search |
| **LLM** | Google Gemini 2.5 Flash | Latest | Answer generation |
| **Language** | Python | 3.12.2 | Implementation |
| **Environment** | venv | Built-in | Isolation |

---

## System Requirements

- **Python**: 3.10+ (tested on 3.12.2)
- **RAM**: 4GB minimum, 8GB recommended
- **Disk**: ~2GB for models and dependencies
- **Internet**: Required for:
  - Downloading HuggingFace embeddings model (~50MB)
  - Gemini API calls
- **OS**: Windows/Mac/Linux

---

## How Everything Connects

```
main.py (ORCHESTRATOR)
  │
  ├─→ config.py
  │   (Loads settings from .env)
  │
  ├─→ document_loader.py
  │   (Load notes.pdf)
  │
  ├─→ chunker.py
  │   (Split into 795 chunks)
  │
  ├─→ embeddings_handler.py
  │   (Create HuggingFace embeddings)
  │
  ├─→ vector_store.py
  │   (Store in ChromaDB)
  │
  ├─→ llm_chain.py
  │   (Setup Retriever + Gemini LLM)
  │
  ├─→ chat_interface.py
  │   (Start interactive loop)
  │   │
  │   ▼ (User enters question)
  │   Retriever searches ChromaDB
  │   │
  │   ▼ (Gets relevant chunks)
  │   LLM generates answer
  │   │
  │   ▼ (Displays answer + sources)
  │   User reads response
```

---

## For Interview Preparation

**Key Talking Points:**
✅ Modular architecture - each file has single responsibility
✅ Clear separation of concerns - easy to test & maintain
✅ Technology choices justified (why HuggingFace, why ChromaDB, etc.)
✅ Scalable to larger datasets
✅ Error handling and fallbacks
✅ Production-ready patterns

**Be Ready To Explain:**
- Why we split the monolithic file into 8 modules
- How ChromaDB improves performance
- Trade-offs in embedding model selection
- Why temporary files (`.venv`, `chroma_db/`) aren't version controlled

---

## Quick Start Commands

```powershell
# 1. Navigate to project
cd C:\Users\gopal\Music\langchain

# 2. Activate virtual environment
.venv\Scripts\Activate.ps1

# 3. Run the chatbot
python main.py

# 4. Ask questions!
You: What is Python?
```

---

Complete! You're ready for your interview! 🚀

