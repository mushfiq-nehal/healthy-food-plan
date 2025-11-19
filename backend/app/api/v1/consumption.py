from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import date, timedelta
from app.database import get_db
from app.models.consumption_log import ConsumptionLog
from app.models.food_item import FoodItem
from app.schemas.consumption import ConsumptionLogCreate, ConsumptionLogResponse, ConsumptionSummary
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/consumption", tags=["Consumption"])

@router.get("", response_model=List[ConsumptionLogResponse])
async def list_consumption_logs(
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    meal_type: Optional[str] = Query(None),
    limit: int = Query(50, le=200),
    skip: int = 0,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List consumption logs with filters"""
    query = db.query(ConsumptionLog).filter(ConsumptionLog.user_id == current_user.id)
    
    if start_date:
        query = query.filter(ConsumptionLog.consumption_date >= start_date)
    
    if end_date:
        query = query.filter(ConsumptionLog.consumption_date <= end_date)
    
    if meal_type:
        query = query.filter(ConsumptionLog.meal_type == meal_type)
    
    logs = query.order_by(ConsumptionLog.consumption_date.desc()).offset(skip).limit(limit).all()
    
    # Enrich with food item data
    result = []
    for log in logs:
        log_dict = {
            "id": log.id,
            "user_id": log.user_id,
            "food_item_id": log.food_item_id,
            "quantity": log.quantity,
            "consumption_date": log.consumption_date,
            "meal_type": log.meal_type,
            "notes": log.notes,
            "created_at": log.created_at,
            "food_item": {
                "id": log.food_item.id,
                "name": log.food_item.name,
                "category": log.food_item.category,
                "unit_type": log.food_item.unit_type
            } if log.food_item else None
        }
        result.append(log_dict)
    
    return result

@router.post("", response_model=ConsumptionLogResponse)
async def log_consumption(
    log_data: ConsumptionLogCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Log food consumption"""
    # Verify food item exists
    food_item = db.query(FoodItem).filter(FoodItem.id == log_data.food_item_id).first()
    if not food_item:
        raise HTTPException(status_code=404, detail="Food item not found")
    
    # Create consumption log
    new_log = ConsumptionLog(
        user_id=current_user.id,
        food_item_id=log_data.food_item_id,
        quantity=log_data.quantity,
        consumption_date=log_data.consumption_date,
        meal_type=log_data.meal_type,
        notes=log_data.notes
    )
    
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    return new_log

@router.get("/summary", response_model=ConsumptionSummary)
async def get_consumption_summary(
    days: int = Query(30, le=365),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get consumption summary and statistics"""
    start_date = date.today() - timedelta(days=days)
    
    logs = db.query(ConsumptionLog).filter(
        ConsumptionLog.user_id == current_user.id,
        ConsumptionLog.consumption_date >= start_date
    ).all()
    
    total_items_consumed = len(logs)
    by_category = {}
    by_meal_type = {}
    
    for log in logs:
        if log.food_item:
            category = log.food_item.category
            by_category[category] = by_category.get(category, 0) + 1
        
        if log.meal_type:
            by_meal_type[log.meal_type] = by_meal_type.get(log.meal_type, 0) + 1
    
    # Recent trend (last 7 days)
    recent_trend = []
    for i in range(7):
        day = date.today() - timedelta(days=i)
        count = len([log for log in logs if log.consumption_date == day])
        recent_trend.append({"date": day.isoformat(), "count": count})
    
    recent_trend.reverse()
    
    return {
        "total_items_consumed": total_items_consumed,
        "by_category": by_category,
        "by_meal_type": by_meal_type,
        "recent_trend": recent_trend
    }
