from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ResourceBase(BaseModel):
    title: str
    description: Optional[str] = None
    url: Optional[str] = None
    category: str
    resource_type: str
    tags: Optional[List[str]] = None
    image_url: Optional[str] = None

class ResourceCreate(ResourceBase):
    pass

class ResourceResponse(ResourceBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class RecommendedResource(ResourceResponse):
    relevance_score: float
    reason: str
