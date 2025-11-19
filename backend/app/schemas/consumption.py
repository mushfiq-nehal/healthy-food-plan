from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class ConsumptionLogBase(BaseModel):
    food_item_id: str
    quantity: float
    consumption_date: date
    meal_type: Optional[str] = None
    notes: Optional[str] = None

class ConsumptionLogCreate(ConsumptionLogBase):
    pass

class ConsumptionLogResponse(ConsumptionLogBase):
    id: str
    user_id: str
    created_at: datetime
    food_item: Optional[dict] = None
    
    class Config:
        from_attributes = True

class ConsumptionSummary(BaseModel):
    total_items_consumed: int
    by_category: dict
    by_meal_type: dict
    recent_trend: list
