from sqlalchemy import Column, Integer, String, Float, JSON
from app.db.database import Base

class Chunk(Base):
    __tablename__ = "chunks"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    embedding = Column(String)  # Store as string (JSON)
    user_type = Column(String)  # "employee" or "client"
    similarity_score = Column(Float, default=0.0)
    metadata = Column(JSON, default={})