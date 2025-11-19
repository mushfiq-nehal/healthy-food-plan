from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.resource import Resource
from app.schemas.resource import ResourceResponse
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("", response_model=List[ResourceResponse])
async def list_resources(
    category: Optional[str] = Query(None),
    resource_type: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(50, le=200),
    skip: int = 0,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all resources with filters"""
    query = db.query(Resource)
    
    if category:
        query = query.filter(Resource.category == category)
    
    if resource_type:
        query = query.filter(Resource.resource_type == resource_type)
    
    if search:
        query = query.filter(
            (Resource.title.ilike(f"%{search}%")) |
            (Resource.description.ilike(f"%{search}%"))
        )
    
    resources = query.offset(skip).limit(limit).all()
    return resources

@router.get("/{resource_id}", response_model=ResourceResponse)
async def get_resource(
    resource_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific resource"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource
