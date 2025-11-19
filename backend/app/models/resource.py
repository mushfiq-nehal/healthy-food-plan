from sqlalchemy import Column, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Resource(Base):
    __tablename__ = "resources"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    title = Column(String, nullable=False)
    description = Column(Text)
    url = Column(String)
    category = Column(String, nullable=False, index=True)  # waste_reduction, budget_tips, nutrition, storage
    resource_type = Column(String, nullable=False)  # article, video, tip, recipe
    tags = Column(JSON)  # ["dairy", "composting", etc.]
    image_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
