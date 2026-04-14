# 🚀 Quick Start Guide

## 60-Second Setup

### 1. Install Packages
```bash
pip install -r requirements.txt
```

### 2. Add API Key
Create `.env` file with your Gemini key:
```env
GEMINI_API_KEY=paste_your_key_here
PDF_PATH=notes.pdf
```

Get free key: https://ai.google.dev/

### 3. Start Backend (Terminal 1)
```bash
run_backend.bat  # Windows
bash run_backend.sh  # Mac/Linux
```

Wait for: `Application startup complete`

### 4. Start Frontend (Terminal 2)
```bash
run_frontend.bat  # Windows
bash run_frontend.sh  # Mac/Linux
```

### 5. Open Browser
Go to: **http://localhost:8501**

### 6. Initialize
Click "🔄 Initialize RAG Pipeline" button

### 7. Chat!
Ask questions. Get instant answers with sources.

---

## What You Get

✅ **Smart Q&A** - Ask about your PDF documents  
✅ **Source Citations** - See where answers come from  
✅ **Web Interface** - Modern UI, no CLI needed  
✅ **REST API** - Build apps with the backend  
✅ **Auto Docs** - API documentation at http://localhost:8000/docs

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "API Offline" | Start backend first |
| Empty response | Initialize pipeline first |
| Can't find PDF | Check PDF_PATH in .env |
| API key error | Verify GEMINI_API_KEY in .env |

---

## Next Steps

1. Explore API docs: http://localhost:8000/docs
2. Try different question types
3. Check out SETUP.md for advanced config
4. See ARCHITECTURE.md for system design

---

**That's it! Happy chatting! 🎉**
