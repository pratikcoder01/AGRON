from typing import List, Optional, Any
from pydantic import BaseModel

class DebateBase(BaseModel):
    belief_text: str
    initial_confidence: float

class DebateCreate(DebateBase):
    pass

class DebateUpdate(BaseModel):
    is_active: Optional[bool] = None
    final_confidence: Optional[float] = None
    
class DebateInDBBase(DebateBase):
    id: int
    user_id: int
    turn_count: int
    logic_score: float
    history: List[Any] = []
    
    class Config:
        from_attributes = True

class Debate(DebateInDBBase):
    pass
