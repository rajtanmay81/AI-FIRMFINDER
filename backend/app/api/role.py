from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from app.core.config import settings

router = APIRouter(prefix="/role", tags=["role"])

class RoleSelectRequest(BaseModel):
    email: EmailStr
    role: str
    password: str = None

@router.post("/select")
def select_role(request: RoleSelectRequest):
    """Validate and select employee role"""
    if request.role == "employee":
        if not request.password or request.password != settings.EMPLOYEE_PASSWORD:
            raise HTTPException(status_code=401, detail="Invalid employee password")
    
    return {
        "message": "Role selected successfully",
        "role": request.role,
        "email": request.email
    }