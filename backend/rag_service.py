"""
RAG Pipeline Service - Initialize and manage the RAG chatbot
"""

import os
from document_loader import load_documents
from chunker import split_documents
from embeddings_handler import get_embeddings
from vector_store import create_vector_store, load_vector_store
from llm_chain import setup_retrieval_chain


class RAGPipeline:
    """Manages the complete RAG pipeline"""
    
    def __init__(self):
        self.qa_chain = None
        self.initialized = False
    
    def initialize(self):
        """Initialize the complete RAG pipeline"""
        if self.initialized:
            return True
        
        try:
            print("🚀 Initializing RAG Chatbot Pipeline...\n")
            
            # Step 1: Load documents
            documents = load_documents()
            
            # Step 2: Split into chunks
            chunks = split_documents(documents)
            
            # Step 3: Create embeddings
            embeddings = get_embeddings()
            
            # Step 4: Store in ChromaDB
            chroma_db_path = "chroma_db"
            if os.path.exists(os.path.join(chroma_db_path, "index")):
                print("📂 ChromaDB vector store already exists.\n")
                vector_store = load_vector_store(embeddings)
            else:
                vector_store = create_vector_store(chunks, embeddings)
            
            # Steps 5-7: Setup retrieval chain
            self.qa_chain = setup_retrieval_chain(vector_store)
            self.initialized = True
            
            print("=" * 60)
            print("✅ RAG Pipeline Initialized Successfully!\n")
            return True
            
        except Exception as e:
            print(f"❌ Error initializing pipeline: {e}")
            return False
    
    def query(self, question: str):
        """Query the RAG pipeline"""
        if not self.initialized:
            raise Exception("RAG Pipeline not initialized. Call initialize() first.")
        
        response = self.qa_chain({"query": question})
        return response


# Global instance
rag_pipeline = RAGPipeline()
