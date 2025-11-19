from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from datetime import date, timedelta
from app.database import get_db
from app.models.consumption_log import ConsumptionLog
from app.models.inventory import Inventory, InventoryStatus
from app.models.goal import Goal
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/dashboard")
async def get_dashboard_analytics(
    days: int = Query(30, le=365),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get comprehensive dashboard analytics"""
    start_date = date.today() - timedelta(days=days)
    
    # Inventory metrics
    total_inventory = db.query(Inventory).filter(
        Inventory.user_id == current_user.id
    ).count()
    
    expiring_soon = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == InventoryStatus.EXPIRING_SOON
    ).count()
    
    expired = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == InventoryStatus.EXPIRED
    ).count()
    
    # Consumption metrics
    total_consumed = db.query(ConsumptionLog).filter(
        ConsumptionLog.user_id == current_user.id,
        ConsumptionLog.consumption_date >= start_date
    ).count()
    
    # Goal metrics
    active_goals = db.query(Goal).filter(
        Goal.user_id == current_user.id,
        Goal.is_completed == False,
        Goal.end_date >= date.today()
    ).count()
    
    completed_goals = db.query(Goal).filter(
        Goal.user_id == current_user.id,
        Goal.is_completed == True
    ).count()
    
    # Consumption trend (last 7 days)
    consumption_trend = []
    for i in range(7):
        day = date.today() - timedelta(days=6-i)
        count = db.query(ConsumptionLog).filter(
            ConsumptionLog.user_id == current_user.id,
            ConsumptionLog.consumption_date == day
        ).count()
        consumption_trend.append({
            "date": day.isoformat(),
            "count": count
        })
    
    # Category distribution
    consumption_logs = db.query(ConsumptionLog).filter(
        ConsumptionLog.user_id == current_user.id,
        ConsumptionLog.consumption_date >= start_date
    ).all()
    
    category_distribution = {}
    for log in consumption_logs:
        if log.food_item:
            category = log.food_item.category
            category_distribution[category] = category_distribution.get(category, 0) + 1
    
    # Waste metrics (expired items)
    waste_items = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == InventoryStatus.EXPIRED
    ).all()
    
    waste_by_category = {}
    total_waste_value = 0.0
    for item in waste_items:
        if item.food_item:
            category = item.food_item.category
            waste_by_category[category] = waste_by_category.get(category, 0) + 1
            if item.food_item.cost_per_unit:
                total_waste_value += item.food_item.cost_per_unit * item.quantity
    
    return {
        "inventory": {
            "total": total_inventory,
            "expiring_soon": expiring_soon,
            "expired": expired,
            "active": total_inventory - expired
        },
        "consumption": {
            "total_period": total_consumed,
            "trend": consumption_trend,
            "by_category": category_distribution
        },
        "goals": {
            "active": active_goals,
            "completed": completed_goals
        },
        "waste": {
            "total_items": expired,
            "by_category": waste_by_category,
            "estimated_value": round(total_waste_value, 2)
        },
        "period_days": days
    }

@router.get("/waste-reduction")
async def get_waste_reduction_metrics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get waste reduction metrics and insights"""
    # Compare current month vs last month
    current_month_start = date.today().replace(day=1)
    last_month_start = (current_month_start - timedelta(days=1)).replace(day=1)
    
    current_month_waste = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == InventoryStatus.EXPIRED,
        Inventory.updated_at >= current_month_start
    ).count()
    
    last_month_waste = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == InventoryStatus.EXPIRED,
        Inventory.updated_at >= last_month_start,
        Inventory.updated_at < current_month_start
    ).count()
    
    waste_change = 0
    if last_month_waste > 0:
        waste_change = ((last_month_waste - current_month_waste) / last_month_waste) * 100
    
    # Get waste reduction goal progress
    waste_goals = db.query(Goal).filter(
        Goal.user_id == current_user.id,
        Goal.goal_type == "waste_reduction",
        Goal.is_completed == False
    ).all()
    
    goal_progress = []
    for goal in waste_goals:
        progress = 0
        if goal.target_value > 0:
            progress = (goal.current_value / goal.target_value) * 100
        goal_progress.append({
            "title": goal.title,
            "progress": round(progress, 2),
            "target": goal.target_value,
            "current": goal.current_value,
            "unit": goal.unit
        })
    
    return {
        "current_month_waste": current_month_waste,
        "last_month_waste": last_month_waste,
        "improvement_percentage": round(waste_change, 2),
        "goals": goal_progress,
        "message": "Great job!" if waste_change > 0 else "Keep working on reducing waste!"
    }
