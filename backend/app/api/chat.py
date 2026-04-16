from fastapi import APIRouter, HTTPException
from app.schemas.chat_schema import ChatRequest
from app.services.rag_service import answer_question
from app.vectorstore.faiss_store import get_vector_store

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/")
def chat_endpoint(request: ChatRequest):
    try:
        if not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        if request.user_type not in ["employee", "client"]:
            raise HTTPException(status_code=400, detail="Invalid user type")
        
        vector_store = get_vector_store()
        answer = answer_question(request.question, vector_store, request.user_type)
        
        return {
            "question": request.question,
            "answer": answer,
            "user_type": request.user_type
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))