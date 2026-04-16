from app.vectorstore.faiss_store import vector_store
from app.llm.ollama_client import generate_answer

def answer_question(question: str, store, user_type: str = "client"):
    """Answer question using RAG"""
    try:
        # Retrieve relevant chunks
        retrieved_chunks = store.search(question, top_k=3, user_type=user_type)
        
        if not retrieved_chunks:
            return "Sorry, I don't have information about that."
        
        # Combine chunks into context
        context = "\n".join([chunk["content"] for chunk in retrieved_chunks])
        
        # Generate answer
        answer = generate_answer(question, context)
        
        return answer
    except Exception as e:
        return f"Error: {str(e)}"