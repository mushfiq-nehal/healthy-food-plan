from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.goal import Goal
from app.schemas.goal import GoalCreate, GoalUpdate, GoalResponse
from app.dependencies import get_current_user
from app.models.user import User
from datetime import date

router = APIRouter(prefix="/goals", tags=["Goals"])

@router.get("", response_model=List[GoalResponse])
async def list_goals(
    active_only: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List user's goals"""
    query = db.query(Goal).filter(Goal.user_id == current_user.id)
    
    if active_only:
        query = query.filter(Goal.is_completed == False, Goal.end_date >= date.today())
    
    goals = query.order_by(Goal.end_date).all()
    
    # Calculate progress percentage
    result = []
    for goal in goals:
        progress_percentage = 0
        if goal.target_value > 0:
            progress_percentage = min((goal.current_value / goal.target_value) * 100, 100)
        
        goal_dict = {
            "id": goal.id,
            "user_id": goal.user_id,
            "title": goal.title,
            "description": goal.description,
            "goal_type": goal.goal_type,
            "target_value": goal.target_value,
            "current_value": goal.current_value,
            "unit": goal.unit,
            "start_date": goal.start_date,
            "end_date": goal.end_date,
            "is_completed": goal.is_completed,
            "created_at": goal.created_at,
            "progress_percentage": round(progress_percentage, 2)
        }
        result.append(goal_dict)
    
    return result

@router.post("", response_model=GoalResponse)
async def create_goal(
    goal_data: GoalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new goal"""
    new_goal = Goal(
        user_id=current_user.id,
        title=goal_data.title,
        description=goal_data.description,
        goal_type=goal_data.goal_type,
        target_value=goal_data.target_value,
        unit=goal_data.unit,
        start_date=goal_data.start_date,
        end_date=goal_data.end_date,
        current_value=0.0
    )
    
    db.add(new_goal)
    db.commit()
    db.refresh(new_goal)
    
    return new_goal

@router.put("/{goal_id}", response_model=GoalResponse)
async def update_goal(
    goal_id: str,
    goal_data: GoalUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a goal"""
    goal = db.query(Goal).filter(
        Goal.id == goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    update_data = goal_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(goal, field, value)
    
    # Auto-complete if target reached
    if goal.current_value >= goal.target_value:
        goal.is_completed = True
    
    db.commit()
    db.refresh(goal)
    
    return goal

@router.delete("/{goal_id}")
async def delete_goal(
    goal_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a goal"""
    goal = db.query(Goal).filter(
        Goal.id == goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    db.delete(goal)
    db.commit()
    
    return {"message": "Goal deleted successfully"}
