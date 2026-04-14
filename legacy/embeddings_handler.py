"""
Step 3: Create embeddings using sentence-transformers (local, no API needed)
"""

from langchain_community.embeddings import HuggingFaceEmbeddings


def get_embeddings():
    """Initialize embeddings model - using local sentence-transformers"""
    print("🧠 Step 3: Creating embeddings using HuggingFace model...")
    print("   (Using local all-MiniLM-L6-v2 - no API calls needed)")
    
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    print("✅ Embeddings model initialized\n")
    return embeddings
