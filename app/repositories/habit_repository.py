from sqlalchemy.orm import Session
from app.repositories.models.habit import Habit
from app.repositories.models.habit_log import HabitLog
from datetime import date, timedelta
from typing import List

class HabitRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_habit(self, habit_data: dict) -> Habit:
        habit = Habit(**habit_data)
        self.db.add(habit)
        self.db.commit()
        self.db.refresh(habit)
        return habit

    def get_habits(self) -> List[Habit]:
        return self.db.query(Habit).all()

    def get_habit_by_id(self, habit_id: int) -> Habit:
        return self.db.query(Habit).filter(Habit.id == habit_id).first()

    def delete_habit(self, habit_id: int):
        habit = self.get_habit_by_id(habit_id)
        if habit:
            self.db.delete(habit)
            self.db.commit()
        return habit

    def add_log(self, habit_id: int, completed_date: date) -> HabitLog:
        existing_log = self.db.query(HabitLog).filter(
            HabitLog.habit_id == habit_id,
            HabitLog.completed_date == completed_date
        ).first()
        if existing_log:
            return existing_log
        log = HabitLog(habit_id=habit_id, completed_date=completed_date)
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    def get_logs_for_habit(self, habit_id: int, days: int = 30) -> List[HabitLog]:
        start_date = date.today() - timedelta(days=days)
        return self.db.query(HabitLog).filter(
            HabitLog.habit_id == habit_id,
            HabitLog.completed_date >= start_date
        ).order_by(HabitLog.completed_date.desc()).all()
