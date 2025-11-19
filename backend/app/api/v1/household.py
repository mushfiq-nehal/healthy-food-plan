from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.household import HouseholdMember
from app.models.user import User
from app.dependencies import get_current_user
import uuid

router = APIRouter(prefix="/household", tags=["Household"])

@router.get("/members")
async def list_household_members(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List household members"""
    # Get user's household membership
    membership = db.query(HouseholdMember).filter(
        HouseholdMember.user_id == current_user.id
    ).first()
    
    if not membership:
        return {"members": [], "household_id": None, "message": "You are not part of any household"}
    
    # Get all members of the household
    members = db.query(HouseholdMember).filter(
        HouseholdMember.household_id == membership.household_id,
        HouseholdMember.is_active == True
    ).all()
    
    result = []
    for member in members:
        member_data = {
            "id": member.id,
            "user_id": member.user_id,
            "role": member.role,
            "joined_at": member.joined_at,
            "user": {
                "full_name": member.user.full_name,
                "email": member.user.email
            } if member.user else None
        }
        result.append(member_data)
    
    return {
        "household_id": membership.household_id,
        "members": result,
        "your_role": membership.role
    }

@router.post("/create")
async def create_household(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new household"""
    # Check if user already has a household
    existing = db.query(HouseholdMember).filter(
        HouseholdMember.user_id == current_user.id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="You are already part of a household")
    
    # Create new household
    household_id = str(uuid.uuid4())
    
    new_member = HouseholdMember(
        household_id=household_id,
        user_id=current_user.id,
        role="admin"
    )
    
    db.add(new_member)
    db.commit()
    
    return {
        "message": "Household created successfully",
        "household_id": household_id,
        "role": "admin"
    }

@router.post("/join/{household_id}")
async def join_household(
    household_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Join an existing household"""
    # Check if user already has a household
    existing = db.query(HouseholdMember).filter(
        HouseholdMember.user_id == current_user.id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="You are already part of a household. Leave it first to join another.")
    
    # Verify household exists
    household_exists = db.query(HouseholdMember).filter(
        HouseholdMember.household_id == household_id
    ).first()
    
    if not household_exists:
        raise HTTPException(status_code=404, detail="Household not found")
    
    # Add user to household
    new_member = HouseholdMember(
        household_id=household_id,
        user_id=current_user.id,
        role="member"
    )
    
    db.add(new_member)
    db.commit()
    
    return {
        "message": "Successfully joined household",
        "household_id": household_id,
        "role": "member"
    }

@router.post("/leave")
async def leave_household(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Leave current household"""
    membership = db.query(HouseholdMember).filter(
        HouseholdMember.user_id == current_user.id
    ).first()
    
    if not membership:
        raise HTTPException(status_code=404, detail="You are not part of any household")
    
    db.delete(membership)
    db.commit()
    
    return {"message": "Successfully left household"}

@router.get("/shared-inventory")
async def get_shared_inventory(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get shared inventory from all household members"""
    from app.models.inventory import Inventory
    
    # Get user's household
    membership = db.query(HouseholdMember).filter(
        HouseholdMember.user_id == current_user.id
    ).first()
    
    if not membership:
        return {"items": [], "message": "You are not part of any household"}
    
    # Get all household members
    members = db.query(HouseholdMember).filter(
        HouseholdMember.household_id == membership.household_id,
        HouseholdMember.is_active == True
    ).all()
    
    member_ids = [m.user_id for m in members]
    
    # Get inventory from all members
    inventory_items = db.query(Inventory).filter(
        Inventory.user_id.in_(member_ids)
    ).all()
    
    # Format response
    result = []
    for item in inventory_items:
        item_data = {
            "id": item.id,
            "owner": item.user.full_name if item.user else "Unknown",
            "food_item": {
                "name": item.food_item.name,
                "category": item.food_item.category
            } if item.food_item else None,
            "quantity": item.quantity,
            "expiration_date": item.expiration_date,
            "status": item.status.value if hasattr(item.status, 'value') else item.status
        }
        result.append(item_data)
    
    return {
        "household_id": membership.household_id,
        "items": result,
        "total_items": len(result)
    }
