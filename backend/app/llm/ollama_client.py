import requests
from app.core.config import settings

def generate_answer(question: str, context: str) -> str:
    """Generate answer using Ollama"""
    try:
        prompt = f"""You are a helpful assistant. Answer the question based on the provided context.
        
Context:
{context}

Question: {question}

Answer:"""
         
        response = requests.post(
            f"{settings.OLLAMA_BASE_URL}/api/generate",
            json={
                "model": settings.MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "No response generated")
        else:
            return "Error: Failed to generate response"
    except Exception as e:
        return f"Error: {str(e)}"