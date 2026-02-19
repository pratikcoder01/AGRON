from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.services.debate_orchestrator import get_debate_orchestrator, DebateOrchestrator
from app.schemas.debate import DebateCreate, Debate
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=Debate)
async def create_debate(
    *,
    debate_in: DebateCreate,
    current_user: User = Depends(deps.get_current_active_user),
    orchestrator: DebateOrchestrator = Depends(get_debate_orchestrator)
) -> Any:
    """
    Create a new debate.
    """
    debate = await orchestrator.create_debate(debate_in, current_user)
    return debate

@router.post("/{debate_id}/turn", response_model=Debate)
async def process_debate_turn(
    *,
    debate_id: int,
    user_input: str,
    current_user: User = Depends(deps.get_current_active_user),
    orchestrator: DebateOrchestrator = Depends(get_debate_orchestrator)
) -> Any:
    """
    Submit a turn in the debate.
    """
    try:
        debate = await orchestrator.process_turn(debate_id, user_input)
        return debate
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
