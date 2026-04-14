"""
Step 4: Store embeddings in ChromaDB Vector Database
"""

from langchain_community.vectorstores import Chroma
from config import CHROMA_DB_PATH, CHROMA_COLLECTION_NAME


def create_vector_store(chunks, embeddings):
    """
    Create and persist ChromaDB vector store
    
    What is ChromaDB?
    - Lightweight vector database
    - Stores embeddings (numerical vectors of text)
    - Enables fast similarity search
    - Stores data in: chroma_db/ folder
    """
    print("💾 Step 4: Storing embeddings in ChromaDB...")
    print(f"   📍 Database Location: {CHROMA_DB_PATH}/")
    print(f"   📚 Collection Name: {CHROMA_COLLECTION_NAME}")
    
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB_PATH,
        collection_name=CHROMA_COLLECTION_NAME
    )
    
    # Persist to disk
    vector_store.persist()
    
    print(f"✅ Stored {len(chunks)} embeddings in ChromaDB\n")
    
    return vector_store


def load_vector_store(embeddings):
    """Load existing ChromaDB vector store"""
    print("📂 Loading existing ChromaDB vector store...")
    
    vector_store = Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embeddings,
        collection_name=CHROMA_COLLECTION_NAME
    )
    
    print("✅ Vector store loaded\n")
    return vector_store
