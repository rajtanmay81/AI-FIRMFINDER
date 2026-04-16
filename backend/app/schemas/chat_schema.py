from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str
    user_type: str   # "employee" or "client"
