"""
Main Entry Point - Orchestrates the entire RAG Pipeline
"""

import os
from document_loader import load_documents
from chunker import split_documents
from embeddings_handler import get_embeddings
from vector_store import create_vector_store, load_vector_store
from llm_chain import setup_retrieval_chain
from chat_interface import start_chat


def initialize_rag_pipeline():
    """
    Initialize the complete RAG pipeline
    
    Flow:
    1. Load Documents (PDF)
    2. Split into Chunks
    3. Create Embeddings (Gemini API)
    4. Store in ChromaDB
    5. Setup Retriever
    6. Setup LLM
    7. Create RAG Chain
    """
    print("🚀 Initializing RAG Chatbot Pipeline...\n")
    print("=" * 60 + "\n")
    
    # Step 1: Load documents
    documents = load_documents()
    
    # Step 2: Split into chunks
    chunks = split_documents(documents)
    
    # Step 3: Create embeddings
    embeddings = get_embeddings()
    
    # Step 4: Store in ChromaDB
    # Check if vector store already exists
    chroma_db_path = "chroma_db"
    if os.path.exists(os.path.join(chroma_db_path, "index")):
        print("📂 ChromaDB vector store already exists.\n")
        use_existing = input("Use existing ChromaDB? (yes/no): ").lower()
        if use_existing == "yes":
            vector_store = load_vector_store(embeddings)
        else:
            vector_store = create_vector_store(chunks, embeddings)
    else:
        vector_store = create_vector_store(chunks, embeddings)
    
    # Steps 5-7: Setup retrieval chain
    qa_chain = setup_retrieval_chain(vector_store)
    
    print("=" * 60)
    print("✅ RAG Pipeline Initialized Successfully!\n")
    
    return qa_chain


def main():
    """Main function"""
    try:
        # Initialize RAG pipeline
        qa_chain = initialize_rag_pipeline()
        
        # Start interactive chat
        start_chat(qa_chain)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n⚠️  Troubleshooting:")
        print("  1. ✅ Make sure .env file exists with GEMINI_API_KEY")
        print("  2. ✅ Ensure notes.pdf is in the project folder")
        print("  3. ✅ Run: pip install -r requirements.txt")
        print("  4. ✅ Check API key is valid and has sufficient quota")


if __name__ == "__main__":
    main()
