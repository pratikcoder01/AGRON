from typing import List, Dict
from app.services.ai_engine import ai_engine

BIAS_SYSTEM_PROMPT = """
You are a Cognitive Bias Detector.
Analyze the provided text for the following biases:
- Confirmation Bias
- Strawman Fallacy
- Ad Hominem
- Appeal to Emotion
- False Dilemma

Return a JSON object with:
{
    "detected_biases": ["Bias Name"],
    "explanation": "Why..."
}
"""

class BiasDetector:
    async def detect_biases(self, text: str) -> Dict[str, Any]:
        # In a real impl, we'd enforce JSON schema or use function calling
        response = await ai_engine.get_response(
            system_prompt=BIAS_SYSTEM_PROMPT,
            user_input=text
        )
        # Parse JSON from response (mocking return for now to avoid parsing complexity in this step)
        return {"raw_analysis": response}

bias_detector = BiasDetector()
