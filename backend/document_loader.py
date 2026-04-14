"""
Step 1: Load documents from PDF
"""

from langchain_community.document_loaders import PyPDFLoader
from config import PDF_PATH


def load_documents():
    """Load PDF documents"""
    print("📄 Step 1: Loading documents from notes.pdf...")
    
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    
    print(f"✅ Loaded {len(documents)} pages\n")
    return documents
