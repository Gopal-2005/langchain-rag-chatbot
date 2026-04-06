"""
Steps 5-7: Setup LLM and Retrieval Chain
"""

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from config import RETRIEVAL_K, TEMPERATURE


def setup_retrieval_chain(vector_store):
    """Setup LLM and retrieval chain"""
    print("⚙️  Steps 5-7: Setting up retrieval and LLM...\n")
    
    # Step 5: Setup Retriever from Vector Store
    print("  • Creating retriever from ChromaDB vector store...")
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": RETRIEVAL_K}
    )
    print(f"    ✅ Retriever will fetch top-{RETRIEVAL_K} similar documents\n")
    
    # Step 6: Initialize Google Gemini LLM
    print("  • Initializing Gemini LLM...")
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=TEMPERATURE
    )
    print("    ✅ LLM initialized\n")
    
    # Step 7: Create RAG Chain with simple prompt
    print("  • Creating RAG chain...")
    
    # Simple RAG prompt template
    prompt = PromptTemplate(
        template="""Answer the question based on the context provided.

Context: {context}

Question: {question}

Answer:""",
        input_variables=["context", "question"]
    )
    
    # Create a simple RAG chain using LCEL
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])
    
    qa_chain = {
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough()
    } | prompt | llm | StrOutputParser()
    
    # Custom wrapper to return source documents
    class RAGChainWrapper:
        def __init__(self, chain, retriever):
            self.chain = chain
            self.retriever = retriever
        
        def __call__(self, query_dict):
            query = query_dict.get("query", "")
            result = self.chain.invoke(query)
            docs = self.retriever.invoke(query)
            return {
                "result": result,
                "source_documents": docs
            }
    
    wrapped_chain = RAGChainWrapper(qa_chain, retriever)
    print("    ✅ RAG Chain created\n")
    
    return wrapped_chain
