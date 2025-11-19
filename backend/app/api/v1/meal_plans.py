from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.database import get_db
from app.models.meal_plan import MealPlan
from app.models.food_item import FoodItem
from app.models.inventory import Inventory
from app.schemas.meal_plan import MealPlanCreate, MealPlanResponse
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/meal-plans", tags=["Meal Planning"])

@router.get("", response_model=List[MealPlanResponse])
async def list_meal_plans(
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    meal_type: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List meal plans"""
    query = db.query(MealPlan).filter(MealPlan.user_id == current_user.id)
    
    if start_date:
        query = query.filter(MealPlan.meal_date >= start_date)
    
    if end_date:
        query = query.filter(MealPlan.meal_date <= end_date)
    
    if meal_type:
        query = query.filter(MealPlan.meal_type == meal_type)
    
    meal_plans = query.order_by(MealPlan.meal_date.desc()).all()
    return meal_plans

@router.post("", response_model=MealPlanResponse)
async def create_meal_plan(
    meal_data: MealPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a meal plan"""
    new_meal_plan = MealPlan(
        user_id=current_user.id,
        title=meal_data.title,
        description=meal_data.description,
        meal_date=meal_data.meal_date,
        meal_type=meal_data.meal_type,
        ingredients=meal_data.ingredients,
        instructions=meal_data.instructions,
        servings=meal_data.servings
    )
    
    db.add(new_meal_plan)
    db.commit()
    db.refresh(new_meal_plan)
    
    return new_meal_plan

@router.get("/suggestions")
async def get_meal_suggestions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get meal suggestions based on available inventory"""
    # Get user's active inventory
    inventory_items = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.status == "active"
    ).all()
    
    if not inventory_items:
        return {"suggestions": [], "message": "No inventory items found. Add some items to get meal suggestions!"}
    
    # Group by category
    by_category = {}
    for item in inventory_items:
        if item.food_item:
            category = item.food_item.category
            if category not in by_category:
                by_category[category] = []
            by_category[category].append({
                "name": item.food_item.name,
                "quantity": item.quantity,
                "unit": item.food_item.unit_type
            })
    
    # Generate simple meal suggestions
    suggestions = []
    
    # Breakfast suggestions
    if "grain" in by_category or "dairy" in by_category:
        suggestions.append({
            "meal_type": "breakfast",
            "title": "Healthy Morning Bowl",
            "description": "Start your day with a nutritious breakfast using your available ingredients",
            "ingredients": by_category.get("grain", [])[:2] + by_category.get("dairy", [])[:1],
            "tip": "Add fruits if available for extra vitamins!"
        })
    
    # Lunch/Dinner suggestions
    if "protein" in by_category and "vegetable" in by_category:
        suggestions.append({
            "meal_type": "lunch",
            "title": "Balanced Protein Bowl",
            "description": "A well-balanced meal with protein and vegetables",
            "ingredients": by_category.get("protein", [])[:1] + by_category.get("vegetable", [])[:2],
            "tip": "Perfect for a filling lunch or light dinner"
        })
    
    if "grain" in by_category and "vegetable" in by_category:
        suggestions.append({
            "meal_type": "dinner",
            "title": "Grain & Veggie Delight",
            "description": "A hearty dinner combining grains and fresh vegetables",
            "ingredients": by_category.get("grain", [])[:1] + by_category.get("vegetable", [])[:3],
            "tip": "Add your favorite seasonings for extra flavor"
        })
    
    # Prioritize items expiring soon
    expiring_items = [item for item in inventory_items if item.expiration_date and item.status == "expiring_soon"]
    if expiring_items:
        expiring_names = [item.food_item.name for item in expiring_items if item.food_item]
        suggestions.append({
            "meal_type": "any",
            "title": "Use Items Expiring Soon!",
            "description": f"Create a meal with: {', '.join(expiring_names[:3])}",
            "ingredients": [{"name": item.food_item.name, "quantity": item.quantity} for item in expiring_items[:3] if item.food_item],
            "tip": "Reduce waste by using these items first!",
            "priority": "high"
        })
    
    return {
        "suggestions": suggestions,
        "available_categories": list(by_category.keys()),
        "total_items": len(inventory_items)
    }

@router.delete("/{meal_plan_id}")
async def delete_meal_plan(
    meal_plan_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a meal plan"""
    meal_plan = db.query(MealPlan).filter(
        MealPlan.id == meal_plan_id,
        MealPlan.user_id == current_user.id
    ).first()
    
    if not meal_plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")
    
    db.delete(meal_plan)
    db.commit()
    
    return {"message": "Meal plan deleted successfully"}
