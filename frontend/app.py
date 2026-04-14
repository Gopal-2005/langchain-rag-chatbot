"""
Streamlit Frontend - RAG Chatbot UI
"""

import streamlit as st
import requests
import os
from typing import List, Dict

# Page configuration
st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# API Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
API_ENDPOINT = f"{API_BASE_URL}/api/query"
HEALTH_ENDPOINT = f"{API_BASE_URL}/health"
INITIALIZE_ENDPOINT = f"{API_BASE_URL}/api/initialize"

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag_initialized" not in st.session_state:
    st.session_state.rag_initialized = False

# Helper functions
def check_api_health():
    """Check if API is running"""
    try:
        response = requests.get(HEALTH_ENDPOINT, timeout=2)
        return response.status_code == 200
    except:
        return False

def initialize_rag():
    """Initialize RAG pipeline"""
    try:
        response = requests.post(INITIALIZE_ENDPOINT, timeout=30)
        if response.status_code == 200:
            st.session_state.rag_initialized = True
            return True
    except:
        pass
    return False

def query_rag(question: str) -> Dict:
    """Query the RAG API"""
    try:
        response = requests.post(
            API_ENDPOINT,
            json={"question": question},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": response.json().get("detail", "Failed to get response")}
    except requests.exceptions.Timeout:
        return {"error": "Request timeout. Please try again."}
    except Exception as e:
        return {"error": str(e)}

# Main UI
def main():
    # Header
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.markdown("# 🤖 RAG Chatbot")
        st.markdown("Ask questions about your documents using AI-powered retrieval")
    
    with col2:
        # Status indicator
        if check_api_health():
            st.success("✅ API Connected")
        else:
            st.error("❌ API Offline")
    
    # Sidebar
    with st.sidebar:
        st.markdown("## Settings")
        
        # API Connection info
        st.markdown(f"**API Base URL:** `{API_BASE_URL}`")
        
        # Initialize button
        if st.button("🔄 Initialize RAG Pipeline", use_container_width=True):
            with st.spinner("Initializing RAG pipeline..."):
                if initialize_rag():
                    st.success("✅ RAG Pipeline initialized!")
                else:
                    st.error("❌ Failed to initialize RAG Pipeline")
        
        # Status
        st.markdown("---")
        st.markdown("### Pipeline Status")
        if check_api_health():
            health_response = requests.get(HEALTH_ENDPOINT).json()
            if health_response.get("rag_initialized"):
                st.success("✅ Ready to chat")
                st.session_state.rag_initialized = True
            else:
                st.warning("⏳ RAG Pipeline not initialized")
        else:
            st.error("❌ API not available")
        
        # Clear chat
        st.markdown("---")
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        # Information
        st.markdown("---")
        st.markdown("### About")
        st.markdown("""
        This is a **RAG Chatbot** that uses:
        - 📄 **Document Retrieval** from your knowledge base
        - 🧠 **AI Language Model** (Gemini)
        - 🔍 **Vector Search** (ChromaDB)
        
        Enhanced with LangChain for seamless integration.
        """)

    # Main chat area
    st.markdown("---")
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message["role"] == "assistant" and "sources" in message:
                with st.expander(f"📚 Sources ({len(message['sources'])} documents)"):
                    for i, source in enumerate(message["sources"], 1):
                        st.markdown(f"**Source {i}:**")
                        st.markdown(f"```\n{source['content']}\n```")
                        if source.get("page"):
                            st.caption(f"Page: {source['page']}")
    
    # Chat input
    st.markdown("---")
    
    col1, col2 = st.columns([0.9, 0.1])
    
    with col1:
        user_input = st.chat_input(
            "Ask a question about your documents...",
            key="user_input"
        )
    
    with col2:
        st.empty()  # Placeholder for alignment
    
    # Process user input
    if user_input:
        # Add user message to history
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Get response from API
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                response = query_rag(user_input)
            
            if "error" in response:
                st.error(f"❌ Error: {response['error']}")
                st.info("💡 Make sure the API is running: `uvicorn backend.main:app --reload`")
            else:
                # Display answer
                st.markdown(response.get("answer", "No response"))
                
                # Display sources
                sources = response.get("sources", [])
                if sources:
                    with st.expander(f"📚 Sources ({len(sources)} documents)"):
                        for i, source in enumerate(sources, 1):
                            st.markdown(f"**Source {i}:**")
                            st.markdown(f"```\n{source['content']}\n```")
                            if source.get("page"):
                                st.caption(f"Page: {source['page']}")
                
                # Add assistant message to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response.get("answer", "No response"),
                    "sources": sources
                })

if __name__ == "__main__":
    main()
