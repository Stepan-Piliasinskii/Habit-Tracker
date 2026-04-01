from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime
from enum import Enum

class Frequency(str, Enum):
    DAILY = "daily"
    WEEKLY = "weekly"

class HabitBase(BaseModel):
    name: str
    description: Optional[str] = None
    frequency: Frequency = Frequency.DAILY

class HabitCreate(HabitBase):
    pass

class HabitResponse(HabitBase):
    id: int
    class Config:
        from_attributes = True

class HabitLogResponse(BaseModel):
    id: int
    habit_id: int
    completed_date: date
    created_at: datetime
    class Config:
        from_attributes = True

class HabitWithLogsResponse(HabitResponse):
    logs: List[HabitLogResponse] = []
    streak: int = 0

class HabitInsightResponse(BaseModel):
    insight: str

class MessageResponse(BaseModel):
    message: str

class StreakResponse(BaseModel):
    streak: int
