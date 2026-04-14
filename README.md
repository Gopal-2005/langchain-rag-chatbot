# RAG Chatbot - Web Application 🤖

A modern **Retrieval-Augmented Generation (RAG)** chatbot with **Streamlit** frontend and **FastAPI** backend. Ask questions about your documents using AI-powered retrieval.

---

## 📖 **📖 Start Here: Read [docs/00_START_HERE.md](docs/00_START_HERE.md) First!** 

All documentation has been organized in the `docs/` folder:
- **[00_START_HERE.md](docs/00_START_HERE.md)** ⭐ Complete overview  
- **[QUICKSTART.md](docs/QUICKSTART.md)** ⚡ 5-minute setup
- **[SETUP.md](docs/SETUP.md)** 📚 Detailed instructions
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** 🏗️ System design

---

## ⚡ Quick Start (4 Steps)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env with your API key
echo GEMINI_API_KEY=your_key_here > .env

# 3. Start backend (Terminal 1)
run_backend.bat

# 4. Start frontend (Terminal 2)  
run_frontend.bat

# Open browser
http://localhost:8501
```

Get free API key: https://ai.google.dev/

---

## 🎯 Features

✅ **Streamlit Frontend** - Modern, responsive web UI  
✅ **FastAPI Backend** - High-performance REST API  
✅ **RAG Pipeline** - Retrieves relevant documents before generating answers  
✅ **ChromaDB** - Fast vector database for semantic search  
✅ **Gemini LLM** - Google's latest language model for answer generation  
✅ **HuggingFace Embeddings** - Local semantic embeddings (no external API)  
✅ **CORS Enabled** - Frontend-backend communication  
✅ **Document Sourcing** - Shows source documents with page numbers  
✅ **Auto-Initialization** - Initialize pipeline from UI  
✅ **Health Checks** - Real-time API status monitoring  

---

## 📁 Project Structure

```
langchain/
├── docs/              ← 📚 ALL DOCUMENTATION HERE
├── backend/           ← ⚙️ FastAPI API server
├── frontend/          ← 🎨 Streamlit web UI  
├── legacy/            ← 📦 Old CLI files (not used)
├── run_backend.bat/sh ← Start backend
├── run_frontend.bat/sh← Start frontend
├── notes.pdf          ← Your knowledge base
└── .env               ← Your settings
```

---

## 🔗 Quick Links

| Link | Purpose |
|------|---------|
| http://localhost:8501 | Web UI |
| http://localhost:8000 | API Server |
| http://localhost:8000/docs | API Documentation |

---

## 📊 Architecture

- **Frontend**: Streamlit (React-like UI framework)
- **Backend**: FastAPI (async Python web framework)
- **Database**: ChromaDB (vector database)
- **Embeddings**: HuggingFace (local, no API calls)
- **LLM**: Google Gemini 2.5 Flash
- **Infrastructure**: Python 3.11+

### Installation

1. **Clone Repository**
```bash
git clone https://github.com/yourusername/langchain-rag-chatbot.git
cd langchain-rag-chatbot
3. **Install Dependencies**
```powershell
pip install -r requirements.txt
```

4. **Configure Environment Variables**

Create `.env` in project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
PDF_PATH=notes.pdf
```

Get free Gemini API key: https://ai.google.dev/

5. **Run the Application**

**Terminal 1 - Backend:**
```powershell
run_backend.bat  # Windows
# or
bash run_backend.sh  # Unix/Linux/Mac
```

**Terminal 2 - Frontend:**
```powershell
run_frontend.bat  # Windows
# or
bash run_frontend.sh  # Unix/Linux/Mac
```

Or manually:

**Backend:**
```powershell
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend:**
```powershell
cd frontend
streamlit run app.py
```

6. **Access the Application**

- **UI**: http://localhost:8501
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

7. **Initialize & Chat**

Click "Initialize RAG Pipeline" button in the sidebar, then start asking questions!

## 📁 Project Structure

```
langchain/
├── backend/                      # FastAPI Backend
│   ├── main.py                  # FastAPI app & routes
│   ├── rag_service.py           # RAG pipeline manager
│   ├── config.py                # Configuration
│   ├── document_loader.py       # Step 1: Load PDFs
│   ├── chunker.py               # Step 2: Split chunks
│   ├── embeddings_handler.py    # Step 3: Create embeddings
│   ├── vector_store.py          # Step 4: Store in ChromaDB
│   ├── llm_chain.py             # Steps 5-7: LLM + Retrieval
│   └── requirements.txt
├── frontend/                     # Streamlit Frontend
│   ├── app.py                   # Streamlit UI
│   └── requirements.txt
├── .env                         # Environment variables
├── requirements.txt             # All dependencies
├── run_backend.bat              # Windows: Run backend
├── run_backend.sh               # Unix: Run backend
├── run_frontend.bat             # Windows: Run frontend
├── run_frontend.sh              # Unix: Run frontend
├── notes.pdf                    # Your knowledge base
├── PROJECT_STEPS.md             # Pipeline explanation
├── PROJECT_STRUCTURE.md         # Architecture guide
└── README.md                    # This file
```

## 🔄 RAG Pipeline

```
1. Document Loading
   └─ Load PDF from PDF_PATH
   
2. Text Chunking  
   └─ Split into ~500 char chunks with overlap
   
3. Embedding Generation
   └─ Convert chunks to 384-dim vectors (HuggingFace)
   
4. Vector Storage
   └─ Store embeddings in ChromaDB
   
5. User Query
   ├─ Frontend sends question to backend API
   │
   ├─ Backend converts question to embedding
   │
   ├─ ChromaDB retrieves top-3 similar chunks
   │
   ├─ Gemini LLM generates answer from context
   │
   └─ Return answer + sources to frontend
   
6. Display Results
   └─ Streamlit shows answer and source documents
```

## 🛠️ Technologies Used

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Backend | FastAPI | RESTful API server |
| Frontend | Streamlit | Web UI |
| Framework | LangChain | RAG orchestration |
| Embeddings | HuggingFace | Local embeddings |
| Vector DB | ChromaDB | Semantic search |
| LLM | Gemini 2.5 Flash | Answer generation |
| PDF Parser | PyPDF | Document loading |

## 📡 API Endpoints

### Health & Status
- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /api/status` - RAG pipeline status

### RAG Operations
- `POST /api/initialize` - Initialize RAG pipeline
- `POST /api/query` - Query RAG chatbot

**Query Request:**
```json
{
  "question": "What is machine learning?"
}
```

**Query Response:**
```json
{
  "answer": "Machine learning is a subset of AI that...",
  "sources": [
    {
      "content": "Machine learning enables computers to learn...",
      "page": 42
    }
  ]
}
```

## 🎯 Streamlit Features

✅ **Chat Interface** - Familiar conversation UI  
✅ **Source Documents** - View retrieved documents  
✅ **Health Status** - Real-time backend status  
✅ **One-Click Init** - Initialize pipeline from UI  
✅ **Chat History** - Maintain conversation context  
✅ **Clear History** - Start fresh conversations  
✅ **Error Handling** - Clear error messages  
✅ **Responsive Design** - Works on mobile & desktop  

## ⚙️ Configuration

Edit `.env` to customize behavior:

```env
# API Key (Required)
GEMINI_API_KEY=sk-...

# Documents
PDF_PATH=notes.pdf
CHUNK_SIZE=500
CHUNK_OVERLAP=100

# Vector Database
CHROMA_DB_PATH=chroma_db
CHROMA_COLLECTION_NAME=notes_collection

# Retrieval
RETRIEVAL_K=3

# LLM Behavior
TEMPERATURE=0.7

# Frontend
API_BASE_URL=http://localhost:8000
```
Stores embeddings and enables fast similarity search. When user asks a question, we search the vector database for similar document chunks.

### Chain-of-Thought
Explicit reasoning process:
1. IDENTIFY what info is needed
2. LOCATE relevant sections
3. ANALYZE relationships
4. SYNTHESIZE information
5. RESPOND with evidence

## 📚 Documentation

- **[PROJECT_STEPS.md](PROJECT_STEPS.md)** - Complete explanation for interviews
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Architecture and file descriptions
- **[GITHUB_SETUP.md](GITHUB_SETUP.md)** - Security and GitHub instructions
- **[prompts/README.md](prompts/README.md)** - System prompt guide

## 🎓 Interview Preparation

This project covers important concepts:

✅ **RAG Architecture** - How retrieval improves LLM accuracy
✅ **Vector Databases** - Similarity search and embeddings
✅ **Semantic Search** - Finding relevant documents
✅ **LLM Integration** - Using APIs effectively
✅ **Chain-of-Thought** - Explicit reasoning for transparency
✅ **Error Handling** - Graceful edge case handling
✅ **System Prompts** - Controlling LLM behavior
✅ **Production Concerns** - API keys, secrets, scalability

See [PROJECT_STEPS.md](PROJECT_STEPS.md) for interview Q&A.

## 🔒 Security

- **`.env`** - Contains API keys (NOT in git, use .env.example)
- **`.gitignore`** - Excludes sensitive files and caches
- **`chroma_db/`** - Generated at runtime (excluded from git)

**Before committing:**
```powershell
git status  # Verify .env is NOT listed
git diff --cached  # Check no API keys in commits
```

## 📈 Performance

- **Document Loading**: ~2 seconds (155 pages)
- **Embedding Creation**: ~30 seconds (795 chunks, first run)
- **Vector Search**: <100ms (ChromaDB)
- **LLM Response**: 2-5 seconds (Gemini API)
- **Total Query Time**: 3-6 seconds

## 🚀 Scaling & Improvements

### Short-term
- [ ] Add conversation history
- [ ] Implement result ranking
- [ ] Add document metadata filtering
- [ ] Support multiple document formats

### Medium-term
- [ ] Web UI (Streamlit/Flask)
- [ ] Batch processing
- [ ] Custom fine-tuned embeddings
- [ ] Local LLM support

### Long-term
- [ ] Distributed vector database
- [ ] Real-time document indexing
- [ ] Multi-user authentication
- [ ] Analytics dashboard

## 🐛 Troubleshooting

### API Key Errors
```
Error: models/gemini-2.5-flash is not found
→ Verify API key in .env is correct
→ Check API has access to Gemini models
```

### ChromaDB Not Found
```
Error: chroma_db folder missing
→ Normal on first run, will be created
→ First execution takes 1-2 minutes
```

### Module Import Errors
```
ModuleNotFoundError: No module named 'langchain'
→ Activate virtual environment first:
   .venv\Scripts\Activate.ps1
```

## 📝 License

MIT License - See LICENSE file

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repo
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 👨‍💼 Author

Created for interview preparation and RAG learning.

## 📞 Support

For issues or questions:
1. Check [PROJECT_STEPS.md](PROJECT_STEPS.md) for explanations
2. Review [GITHUB_SETUP.md](GITHUB_SETUP.md) for setup issues
3. See code comments in each file
4. Open a GitHub issue

## 🎉 What You'll Learn

- ✅ How to build RAG systems
- ✅ Working with vector databases
- ✅ LLM API integration
- ✅ Production-ready Python code
- ✅ System prompt engineering
- ✅ Document processing pipeline
- ✅ Error handling & debugging
- ✅ Git & GitHub workflow

Perfect for portfolio and interviews! 🚀

---

**Start chatting with your documents now!**
```powershell
.venv\Scripts\Activate.ps1
python main.py
```
