from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.food_item import FoodItem
from app.schemas.food_item import FoodItemResponse
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/food-items", tags=["Food Items"])

@router.get("", response_model=List[FoodItemResponse])
async def list_food_items(
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(100, le=200),
    skip: int = 0,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all food items with optional filters"""
    query = db.query(FoodItem)
    
    if category:
        query = query.filter(FoodItem.category == category)
    
    if search:
        query = query.filter(FoodItem.name.ilike(f"%{search}%"))
    
    food_items = query.offset(skip).limit(limit).all()
    return food_items

@router.get("/{food_item_id}", response_model=FoodItemResponse)
async def get_food_item(
    food_item_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific food item"""
    food_item = db.query(FoodItem).filter(FoodItem.id == food_item_id).first()
    if not food_item:
        raise HTTPException(status_code=404, detail="Food item not found")
    return food_item
