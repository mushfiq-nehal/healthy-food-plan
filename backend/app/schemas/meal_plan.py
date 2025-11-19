from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime

class MealPlanBase(BaseModel):
    title: str
    description: Optional[str] = None
    meal_date: date
    meal_type: Optional[str] = None
    ingredients: Optional[List[dict]] = None
    instructions: Optional[str] = None
    servings: Optional[str] = None

class MealPlanCreate(MealPlanBase):
    pass

class MealPlanResponse(MealPlanBase):
    id: str
    user_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True
