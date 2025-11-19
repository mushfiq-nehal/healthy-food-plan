from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class InventoryBase(BaseModel):
    food_item_id: str
    quantity: float
    purchase_date: Optional[date] = None
    expiration_date: Optional[date] = None
    location: Optional[str] = None
    notes: Optional[str] = None

class InventoryCreate(InventoryBase):
    pass

class InventoryUpdate(BaseModel):
    quantity: Optional[float] = None
    expiration_date: Optional[date] = None
    location: Optional[str] = None
    notes: Optional[str] = None
    status: Optional[str] = None

class InventoryResponse(InventoryBase):
    id: str
    user_id: str
    status: str
    created_at: datetime
    food_item: Optional[dict] = None
    
    class Config:
        from_attributes = True

class InventorySummary(BaseModel):
    total_items: int
    expiring_soon_count: int
    expired_count: int
    by_category: dict
    total_value: Optional[float] = None
