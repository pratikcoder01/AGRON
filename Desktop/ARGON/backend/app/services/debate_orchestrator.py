from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.debate import Debate
from app.schemas.debate import DebateCreate, DebateUpdate
from app.models.user import User
from app.services.ai_engine import ai_engine
from app.services.bias_detector import bias_detector
from app.services.scoring_engine import scoring_engine

class DebateOrchestrator:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def create_debate(self, debate_in: DebateCreate, user: User) -> Debate:
        db_debate = Debate(
            user_id=user.id,
            belief_text=debate_in.belief_text,
            initial_confidence=debate_in.initial_confidence,
            history=[],
            is_active=True
        )
        self.db.add(db_debate)
        await self.db.commit()
        await self.db.refresh(db_debate)
        return db_debate
        
    async def process_turn(self, debate_id: int, user_input: str) -> Debate:
        # 1. Fetch debate
        statement = select(Debate).where(Debate.id == debate_id)
        result = await self.db.execute(statement)
        debate = result.scalars().first()
        
        if not debate or not debate.is_active:
            raise ValueError("Debate not found or inactive")

        # 2. Analyze User Input
        bias_analysis = await bias_detector.detect_biases(user_input)
        
        # 3. Generate AI Response
        # Construct context primarily from history
        context = [{"role": "system", "content": "You are ARGON. See prompts.md for behavior."}] 
        # In a real app, I'd parse the history JSON into the context format.
        # For now, just appending the user input to get a response.
        ai_response_text = await ai_engine.get_response(
            system_prompt="You are ARGON. Ruthless logic. No emotion.",
            user_input=user_input
        )
        
        # 4. Update State
        new_history = list(debate.history) if debate.history else []
        new_history.append({"role": "user", "content": user_input, "analysis": bias_analysis})
        new_history.append({"role": "ai", "content": ai_response_text})
        
        debate.history = new_history
        debate.turn_count += 1
        
        # 5. Score
        debate.logic_score = scoring_engine.calculate_logic_score(bias_analysis)
        
        self.db.add(debate)
        await self.db.commit()
        await self.db.refresh(debate)
        
        return debate

async def get_debate_orchestrator(db: AsyncSession) -> DebateOrchestrator:
    return DebateOrchestrator(db)
