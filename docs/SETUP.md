# Getting Started

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- **FastAPI** - Backend API framework
- **Streamlit** - Frontend UI framework
- **LangChain** - RAG orchestration
- **ChromaDB** - Vector database
- **Uvicorn** - ASGI server for FastAPI
- **Requests** - HTTP client for frontend

### 2. Set Up Environment Variables

Create `.env` file in project root:

```env
# Required: Google Gemini API Key
GEMINI_API_KEY=your_api_key_here

# Optional: Customize document processing
PDF_PATH=notes.pdf
CHUNK_SIZE=500
CHUNK_OVERLAP=100

# Optional: Customize behavior
CHROMA_DB_PATH=chroma_db
RETRIEVAL_K=3
TEMPERATURE=0.7
```

#### Get Gemini API Key:
1. Go to https://ai.google.dev/
2. Click "Get API Key"
3. Create new project (or use existing)
4. Copy your API key
5. Paste into `.env`

### 3. Prepare Your PDF

Place your `notes.pdf` in the project root directory.

Supported formats:
- PDF files
- Single or multiple pages
- Text-based PDFs (not scanned images)

### 4. Start Backend (Terminal 1)

**Windows:**
```powershell
run_backend.bat
```

**Unix/Linux/Mac:**
```bash
bash run_backend.sh
```

**Manual:**
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### 5. Start Frontend (Terminal 2)

**Windows:**
```powershell
run_frontend.bat
```

**Unix/Linux/Mac:**
```bash
bash run_frontend.sh
```

**Manual:**
```bash
cd frontend
streamlit run app.py
```

Expected output:
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
```

### 6. Access the Application

Open your browser and go to:
- **Streamlit UI**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs

### 7. Initialize RAG Pipeline

In the Streamlit UI:
1. Click "🔄 Initialize RAG Pipeline" button in sidebar
2. Wait for initialization to complete
3. You'll see "✅ Ready to chat"

### 8. Start Chatting

Type your question in the chat input and press Enter!

---

## Troubleshooting

### "API Offline" Error
- **Solution**: Make sure backend is running (Terminal 1)
- Check: http://localhost:8000/health

### "RAG Pipeline not initialized"
- **Solution**: Click the blue "Initialize RAG Pipeline" button
- Wait for completion message

### "API Key Error"
- **Problem**: Check `.env` file
- Verify: `GEMINI_API_KEY=` has a valid key
- Solution: Get new key from https://ai.google.dev/

### "PDF File Not Found"
- **Check**: `PDF_PATH` in `.env`
- Verify: File exists in project root
- Solution: Update path or move file

### Port Already in Use
- **Backend (8000)**: Change port in `run_backend.bat` or manually
- **Frontend (8501)**: Streamlit auto-increments port

### Module Not Found Errors
- **Solution**: Reinstall packages
```bash
pip install --force-reinstall -r requirements.txt
```

---

## Architecture Overview

```
┌─────────────────────────────────────┐
│      Streamlit Frontend UI          │
│      (http://localhost:8501)        │
└──────────────────┬──────────────────┘
                   │ HTTP Requests
                   ↓
┌─────────────────────────────────────┐
│        FastAPI Backend API          │
│      (http://localhost:8000)        │
├─────────────────────────────────────┤
│   • Query Processing                │
│   • RAG Pipeline Management         │
│   • LLM Integration                 │
└──────────────┬──────────────────────┘
               │
      ╔────────┴────────╗
      ↓                 ↓
  ChromaDB          Gemini LLM
  (Vector DB)       (AI Model)
```

## What Happens When You Query

1. **Frontend** sends question to backend API
2. **Backend** receives request in `/api/query` endpoint
3. **RAG Service** retrieves similar documents from ChromaDB
4. **Gemini LLM** generates response based on context
5. **Backend** returns answer + source documents
6. **Frontend** displays formatted response with sources

---

## Next Steps

- Try asking different types of questions
- Check the API documentation at http://localhost:8000/docs
- Modify `CHUNK_SIZE` and `RETRIEVAL_K` to tune performance
- Explore the source code to understand the pipeline

Enjoy your RAG Chatbot! 🚀
