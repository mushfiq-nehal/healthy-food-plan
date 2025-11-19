from sqlalchemy import Column, String, Float, Date, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import uuid
import enum

def generate_uuid():
    return str(uuid.uuid4())

class InventoryStatus(enum.Enum):
    ACTIVE = "active"
    EXPIRING_SOON = "expiring_soon"
    EXPIRED = "expired"
    CONSUMED = "consumed"

class Inventory(Base):
    __tablename__ = "inventory"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    food_item_id = Column(String, ForeignKey("food_items.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Float, nullable=False)
    purchase_date = Column(Date)
    expiration_date = Column(Date)
    status = Column(SQLEnum(InventoryStatus), default=InventoryStatus.ACTIVE)
    location = Column(String)  # fridge, freezer, pantry
    notes = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="inventories")
    food_item = relationship("FoodItem", back_populates="inventories")
