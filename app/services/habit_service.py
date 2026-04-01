from sqlalchemy.orm import Session
from app.repositories.habit_repository import HabitRepository
from app.repositories.models.habit import Habit
from app.api.models.habit import HabitCreate
from datetime import date, timedelta
from typing import List

class HabitService:
    def __init__(self, db: Session):
        self.repository = HabitRepository(db)

    def create_habit(self, habit_in: HabitCreate) -> Habit:
        return self.repository.create_habit(habit_in.model_dump())

    def get_habits(self) -> List[Habit]:
        return self.repository.get_habits()

    def get_habit_by_id(self, habit_id: int):
        return self.repository.get_habit_by_id(habit_id)

    def delete_habit(self, habit_id: int):
        return self.repository.delete_habit(habit_id)

    def complete_habit_today(self, habit_id: int):
        return self.repository.add_log(habit_id, date.today())

    def get_habit_history(self, habit_id: int, days: int = 30):
        return self.repository.get_logs_for_habit(habit_id, days)

    def calculate_streak(self, habit_id: int) -> int:
        logs = self.repository.get_logs_for_habit(habit_id, days=365)
        if not logs:
            return 0
        sorted_logs = sorted(logs, key=lambda x: x.completed_date, reverse=True)
        today = date.today()
        yesterday = today - timedelta(days=1)
        latest_date = sorted_logs[0].completed_date
        if latest_date not in (today, yesterday):
            return 0
        streak = 0
        current_check_date = latest_date
        log_dates = {log.completed_date for log in sorted_logs}
        while current_check_date in log_dates:
            streak += 1
            current_check_date -= timedelta(days=1)
        return streak
