"""
Configuration and environment variables
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Document Settings
PDF_PATH = os.getenv("PDF_PATH", "notes.pdf")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))

# ChromaDB Settings
CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "chroma_db")
CHROMA_COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME", "notes_collection")

# Retrieval Settings
RETRIEVAL_K = int(os.getenv("RETRIEVAL_K", 3))

# LLM Settings
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))
