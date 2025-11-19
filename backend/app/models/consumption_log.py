from sqlalchemy import Column, String, Float, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class ConsumptionLog(Base):
    __tablename__ = "consumption_logs"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    food_item_id = Column(String, ForeignKey("food_items.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Float, nullable=False)
    consumption_date = Column(Date, nullable=False)
    meal_type = Column(String)  # breakfast, lunch, dinner, snack
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="consumption_logs")
    food_item = relationship("FoodItem", back_populates="consumption_logs")
