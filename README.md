# LangChain RAG Chatbot 🤖

A production-ready **Retrieval-Augmented Generation (RAG)** chatbot that answers questions based on custom documents using LangChain, ChromaDB, and Google Gemini API.

## 🎯 Features

✅ **RAG Pipeline** - Retrieves relevant documents before generating answers
✅ **ChromaDB** - Fast vector database for semantic search
✅ **Gemini 2.5 Flash** - Latest Google LLM for answer generation
✅ **HuggingFace Embeddings** - Local semantic embeddings (no external API)
✅ **Chain-of-Thought** - Explicit reasoning for better accuracy
✅ **Modular Architecture** - Clean, maintainable code structure
✅ **Document Sourcing** - Shows where answers come from
✅ **Production-Ready** - Includes error handling and logging

## 📊 Project Stats

- **Documents Loaded**: 155 pages
- **Text Chunks**: 795 chunks (500 chars each)
- **Embedding Dimension**: 384-dimensional vectors
- **Retrieval**: Top-3 most relevant documents
- **LLM Model**: Gemini 2.5 Flash
- **Infrastructure**: Python 3.12 + LangChain 0.1.14

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Gemini API key (free from [ai.google.dev](https://ai.google.dev/))
- 1GB free disk space

### Installation

1. **Clone Repository**
```bash
git clone https://github.com/yourusername/langchain-rag-chatbot.git
cd langchain-rag-chatbot
```

2. **Create Virtual Environment**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. **Install Dependencies**
```powershell
pip install -r requirements.txt
pip install sentence-transformers google-generativeai
```

4. **Configure API Key**
```powershell
# Copy template
Copy .env.example .env

# Edit .env and add your Gemini API key
# Get free API key from: https://ai.google.dev/
```

5. **Run Chatbot**
```powershell
python main.py
```

Then ask questions about your documents!

```
🤖 RAG Chatbot is ready! Ask questions about your notes.
You: What is Python?

⏳ Searching ChromaDB for relevant documents...

🤖 Bot: Python is a high-level programming language...

📚 Source Documents:
  1. Page 45
  2. Page 67
```

## 📁 Project Structure

```
langchain-rag-chatbot/
├── main.py                    # Entry point
├── config.py                  # Configuration
├── document_loader.py         # Step 1: Load PDFs
├── chunker.py                 # Step 2: Split chunks
├── embeddings_handler.py      # Step 3: Create embeddings
├── vector_store.py            # Step 4: Store in ChromaDB
├── llm_chain.py               # Steps 5-7: LLM + Retrieval
├── chat_interface.py          # Step 8: Chat UI
├── prompts/
│   ├── system_prompt.txt      # LLM behavior instructions
│   └── README.md              # Prompt documentation
├── notes.pdf                  # Your knowledge base
├── .env.example               # Config template
├── requirements.txt           # Python dependencies
├── PROJECT_STEPS.md           # Pipeline explanation
├── PROJECT_STRUCTURE.md       # Architecture guide
└── GITHUB_SETUP.md            # GitHub preparation
```

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed architecture.

## 🔄 RAG Pipeline

```
User Question
    ↓
[Document Loading] → Load PDFs
    ↓
[Chunking] → Split into 795 chunks
    ↓
[Embeddings] → Create 384-dim vectors (HuggingFace)
    ↓
[Vector Storage] → Store in ChromaDB
    ↓
User asks: "What is Python?"
    ↓
[Embedding] → Convert question to vector
    ↓
[Retrieval] → Search ChromaDB (top-3 similar)
    ↓
[LLM] → Gemini 2.5 Flash generates answer
    ↓
[Output] → Display answer + sources
```

## 🛠️ Technologies Used

| Component | Technology | Why? |
|-----------|-----------|------|
| Framework | LangChain 0.1.14 | Orchestrates RAG pipeline |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) | Fast, free, local |
| Vector DB | ChromaDB 0.4.24 | Lightweight, persistent |
| LLM | Gemini 2.5 Flash | Latest, fast, free tier |
| PDF Parser | PyPDF 4.0.1 | Reliable PDF reading |
| Language | Python 3.12 | Modern, stable |

## 💡 Key Concepts

### RAG (Retrieval-Augmented Generation)
Combines document retrieval with LLM generation. LLM answers based on actual documents instead of training data, reducing hallucinations.

### Embeddings
Numerical representations (vectors) of text that capture semantic meaning. Similar texts have similar embeddings, enabling similarity-based search.

### Vector Database (ChromaDB)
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
