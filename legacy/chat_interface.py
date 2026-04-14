"""
Step 8: Interactive Chat Interface
"""


def start_chat(qa_chain):
    """
    Interactive chat loop
    Handles user input and displays bot responses
    """
    print("\n" + "=" * 60)
    print("🤖 RAG Chatbot is ready! Ask questions about your notes.")
    print("Type 'exit' or 'quit' to stop.\n")
    print("=" * 60 + "\n")
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Handle exit commands
        if user_input.lower() in ["exit", "quit"]:
            print("\n👋 Goodbye!")
            break
        
        # Skip empty input
        if not user_input:
            continue
        
        print("\n⏳ Searching ChromaDB for relevant documents...\n")
        
        try:
            # Run the full RAG pipeline
            response = qa_chain({"query": user_input})
            
            # Display bot response
            print(f"🤖 Bot: {response['result']}\n")
            
            # Show source documents retrieved from ChromaDB
            print("📚 Source Documents (Retrieved from ChromaDB):")
            for i, doc in enumerate(response["source_documents"], 1):
                print(f"  {i}. Page {doc.metadata.get('page', 'N/A')}")
                print(f"     Snippet: {doc.page_content[:100]}...")
            
            print("\n" + "=" * 60 + "\n")
            
        except Exception as e:
            print(f"❌ Error: {e}\n")
