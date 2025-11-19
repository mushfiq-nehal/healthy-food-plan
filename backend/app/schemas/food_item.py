from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class FoodItemBase(BaseModel):
    name: str
    category: str
    typical_expiration_days: Optional[int] = None
    cost_per_unit: Optional[float] = None
    unit_type: Optional[str] = None
    nutrition_info: Optional[str] = None
    image_url: Optional[str] = None

class FoodItemCreate(FoodItemBase):
    pass

class FoodItemResponse(FoodItemBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True
