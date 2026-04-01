from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api.models.habit import HabitCreate, HabitResponse, HabitWithLogsResponse, HabitInsightResponse, MessageResponse, StreakResponse
from app.services.habit_service import HabitService
from app.services.ai_service import AIService
from app.repositories.db import get_db

router = APIRouter(prefix="/habits", tags=["habits"])

@router.post("/", response_model=HabitResponse)
def create_habit(habit_in: HabitCreate, db: Session = Depends(get_db)):
    service = HabitService(db)
    return service.create_habit(habit_in)

@router.get("/", response_model=List[HabitWithLogsResponse])
def get_habits(db: Session = Depends(get_db)):
    service = HabitService(db)
    habits = service.get_habits()
    result = []
    for habit in habits:
        habit_dict = {
            "id": habit.id,
            "name": habit.name,
            "description": habit.description,
            "frequency": habit.frequency.value,
            "logs": [
                {
                    "id": log.id,
                    "habit_id": log.habit_id,
                    "completed_date": log.completed_date,
                    "created_at": log.created_at
                } for log in habit.logs
            ],
            "streak": service.calculate_streak(habit.id)
        }
        result.append(habit_dict)
    return result

@router.delete("/{habit_id}", response_model=MessageResponse)
def delete_habit(habit_id: int, db: Session = Depends(get_db)):
    service = HabitService(db)
    habit = service.delete_habit(habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return MessageResponse(message="Habit deleted")

@router.post("/{habit_id}/complete", response_model=MessageResponse)
def complete_habit(habit_id: int, db: Session = Depends(get_db)):
    service = HabitService(db)
    habit = service.get_habit_by_id(habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    service.complete_habit_today(habit_id)
    return MessageResponse(message="Habit marked as completed for today")

@router.get("/{habit_id}/streak", response_model=StreakResponse)
def get_streak(habit_id: int, db: Session = Depends(get_db)):
    service = HabitService(db)
    habit = service.get_habit_by_id(habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    streak = service.calculate_streak(habit_id)
    return StreakResponse(streak=streak)

@router.post("/{habit_id}/insight", response_model=HabitInsightResponse)
async def get_insight(habit_id: int, db: Session = Depends(get_db)):
    service = HabitService(db)
    habit = service.get_habit_by_id(habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    logs = service.get_habit_history(habit_id)
    ai_service = AIService()
    insight = await ai_service.get_habit_insight(habit.name, logs)
    return {"insight": insight}
