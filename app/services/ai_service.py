import httpx
import os
from typing import List
from app.repositories.models.habit_log import HabitLog

class AIService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.api_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

    async def get_habit_insight(self, habit_name: str, logs: List[HabitLog]) -> str:
        if not self.api_key:
            return "Gemini API key not configured."

        history = ", ".join([log.completed_date.strftime("%Y-%m-%d") for log in logs])
        prompt = f"""
        Habit: {habit_name}
        Completion History (last 30 days): {history if history else "No completions yet"}

        Provide a short motivational analysis and advice (max 3 sentences) in plain text based on this history.
        """

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{self.api_url}?key={self.api_key}",
                    headers={"Content-Type": "application/json"},
                    json={"contents": [{"parts": [{"text": prompt}]}]}
                )
                response.raise_for_status()
                result = response.json()
                return result["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                return "AI insight temporarily unavailable. Please try again later."
