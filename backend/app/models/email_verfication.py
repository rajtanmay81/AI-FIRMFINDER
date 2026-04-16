from sqlalchemy import Column, String, DateTime, Integer
from sqlalchemy.sql import func
from app.db.database import Base

class EmailVerification(Base):
    __tablename__ = "email_verification"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, index=True)
    otp_code = Column(String)
    expires_at = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())
