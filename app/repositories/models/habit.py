from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import relationship
import enum
from app.repositories.models.base import Base

class Frequency(enum.Enum):
    DAILY = "daily"
    WEEKLY = "weekly"

class Habit(Base):
    __tablename__ = "habits"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    frequency = Column(Enum(Frequency, values_callable=lambda x: [e.value for e in x]), default=Frequency.DAILY)
    logs = relationship("HabitLog", back_populates="habit", cascade="all, delete-orphan")
