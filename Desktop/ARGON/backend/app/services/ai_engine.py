from typing import List, Dict, Any
import openai
from app.core.config import settings

openai.api_key = settings.OPENAI_API_KEY

class AIEngine:
    def __init__(self, model: str = "gpt-4-turbo"):
        self.model = model
        
    async def get_response(self, system_prompt: str, user_input: str, context: List[Dict[str, str]] = None) -> str:
        messages = [{"role": "system", "content": system_prompt}]
        if context:
            messages.extend(context)
        messages.append({"role": "user", "content": user_input})
        
        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            # Fallback for now or re-raise
            print(f"AI Engine Error: {e}")
            return "Error generating response from AI Engine."

    async def analyze_text(self, text: str, analysis_type: str) -> Dict[str, Any]:
        # Specialized function for structured analysis (JSON mode)
        pass

ai_engine = AIEngine()
