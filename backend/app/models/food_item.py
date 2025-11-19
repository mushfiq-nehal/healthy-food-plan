from sqlalchemy import Column, String, Integer, Float, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy import DateTime
from app.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class FoodItem(Base):
    __tablename__ = "food_items"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False, index=True)
    category = Column(String, nullable=False, index=True)  # fruit, vegetable, dairy, grain, protein
    typical_expiration_days = Column(Integer)
    cost_per_unit = Column(Float)
    unit_type = Column(String)  # kg, liter, piece, etc.
    nutrition_info = Column(Text)  # JSON string with calories, protein, etc.
    image_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    inventories = relationship("Inventory", back_populates="food_item")
    consumption_logs = relationship("ConsumptionLog", back_populates="food_item")
