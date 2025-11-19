from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import date, datetime, timedelta
from app.database import get_db
from app.models.inventory import Inventory, InventoryStatus
from app.models.food_item import FoodItem
from app.models.notification import Notification
from app.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse, InventorySummary
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.get("", response_model=List[InventoryResponse])
async def list_inventory(
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List user's inventory with optional filters"""
    query = db.query(Inventory).filter(Inventory.user_id == current_user.id)
    
    if category:
        query = query.join(FoodItem).filter(FoodItem.category == category)
    
    if status:
        query = query.filter(Inventory.status == status)
    
    if location:
        query = query.filter(Inventory.location == location)
    
    items = query.all()
    
    # Enrich with food item data
    result = []
    for item in items:
        item_dict = {
            "id": item.id,
            "user_id": item.user_id,
            "food_item_id": item.food_item_id,
            "quantity": item.quantity,
            "purchase_date": item.purchase_date,
            "expiration_date": item.expiration_date,
            "status": item.status.value if isinstance(item.status, InventoryStatus) else item.status,
            "location": item.location,
            "notes": item.notes,
            "created_at": item.created_at,
            "food_item": {
                "id": item.food_item.id,
                "name": item.food_item.name,
                "category": item.food_item.category,
                "unit_type": item.food_item.unit_type,
                "image_url": item.food_item.image_url
            } if item.food_item else None
        }
        result.append(item_dict)
    
    return result

@router.post("", response_model=InventoryResponse)
async def add_inventory_item(
    inventory_data: InventoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add a new inventory item"""
    # Get food item to calculate expiration
    food_item = db.query(FoodItem).filter(FoodItem.id == inventory_data.food_item_id).first()
    if not food_item:
        raise HTTPException(status_code=404, detail="Food item not found")
    
    # Calculate expiration date if not provided
    expiration_date = inventory_data.expiration_date
    if not expiration_date and food_item.typical_expiration_days:
        purchase_date = inventory_data.purchase_date or date.today()
        expiration_date = purchase_date + timedelta(days=food_item.typical_expiration_days)
    
    # Create inventory item
    new_item = Inventory(
        user_id=current_user.id,
        food_item_id=inventory_data.food_item_id,
        quantity=inventory_data.quantity,
        purchase_date=inventory_data.purchase_date or date.today(),
        expiration_date=expiration_date,
        location=inventory_data.location,
        notes=inventory_data.notes,
        status=InventoryStatus.ACTIVE
    )
    
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    
    return new_item

@router.put("/{inventory_id}", response_model=InventoryResponse)
async def update_inventory_item(
    inventory_id: str,
    inventory_data: InventoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update an inventory item"""
    item = db.query(Inventory).filter(
        Inventory.id == inventory_id,
        Inventory.user_id == current_user.id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    
    update_data = inventory_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        if field == "status" and isinstance(value, str):
            value = InventoryStatus[value.upper()]
        setattr(item, field, value)
    
    db.commit()
    db.refresh(item)
    
    return item

@router.delete("/{inventory_id}")
async def delete_inventory_item(
    inventory_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete an inventory item"""
    item = db.query(Inventory).filter(
        Inventory.id == inventory_id,
        Inventory.user_id == current_user.id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    
    db.delete(item)
    db.commit()
    
    return {"message": "Inventory item deleted successfully"}

@router.get("/summary", response_model=InventorySummary)
async def get_inventory_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get inventory summary with statistics"""
    items = db.query(Inventory).filter(Inventory.user_id == current_user.id).all()
    
    total_items = len(items)
    expiring_soon_count = 0
    expired_count = 0
    by_category = {}
    total_value = 0.0
    
    today = date.today()
    expiring_threshold = today + timedelta(days=3)
    
    for item in items:
        # Update status based on expiration
        if item.expiration_date:
            if item.expiration_date < today:
                item.status = InventoryStatus.EXPIRED
                expired_count += 1
            elif item.expiration_date <= expiring_threshold:
                item.status = InventoryStatus.EXPIRING_SOON
                expiring_soon_count += 1
        
        # Category count
        if item.food_item:
            category = item.food_item.category
            by_category[category] = by_category.get(category, 0) + 1
            
            # Calculate value
            if item.food_item.cost_per_unit:
                total_value += item.food_item.cost_per_unit * item.quantity
    
    db.commit()
    
    return {
        "total_items": total_items,
        "expiring_soon_count": expiring_soon_count,
        "expired_count": expired_count,
        "by_category": by_category,
        "total_value": total_value
    }
