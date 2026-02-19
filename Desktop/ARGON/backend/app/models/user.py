from sqlalchemy import Boolean, Column, Integer, String, Float, JSON
from app.db.base import Base

class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    is_superuser = Column(Boolean(), default=False)
    
    # Cognitive Profile
    flexibility_score = Column(Float, default=50.0) # 0-100
    logic_score = Column(Float, default=50.0) # 0-100
    
    # Meta
    stats = Column(JSON, default={})
