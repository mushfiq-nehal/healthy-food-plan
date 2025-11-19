from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class GoalBase(BaseModel):
    title: str
    description: Optional[str] = None
    goal_type: str
    target_value: float
    unit: str
    start_date: date
    end_date: date

class GoalCreate(GoalBase):
    pass

class GoalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    target_value: Optional[float] = None
    current_value: Optional[float] = None
    end_date: Optional[date] = None
    is_completed: Optional[bool] = None

class GoalResponse(GoalBase):
    id: str
    user_id: str
    current_value: float
    is_completed: bool
    created_at: datetime
    progress_percentage: Optional[float] = None
    
    class Config:
        from_attributes = True
