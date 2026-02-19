from sqlalchemy import Boolean, Column, Integer, String, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.db.base import Base

class Debate(Base):
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    belief_text = Column(String, nullable=False)
    
    # State
    is_active = Column(Boolean, default=True)
    turn_count = Column(Integer, default=0)
    
    # Analysis
    initial_confidence = Column(Float)
    final_confidence = Column(Float, nullable=True)
    logic_score = Column(Float, default=0.0)
    
    # JSON blobs for flexibility
    history = Column(JSON, default=[]) # List of turns
    bias_report = Column(JSON, default={}) # Accumulated biases
    
    user = relationship("User", backref="debates")
