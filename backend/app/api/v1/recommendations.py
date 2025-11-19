from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.resource import Resource
from app.models.inventory import Inventory
from app.models.consumption_log import ConsumptionLog
from app.schemas.resource import RecommendedResource
from app.dependencies import get_current_user
from app.models.user import User
from datetime import date, timedelta

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])

@router.get("", response_model=List[RecommendedResource])
async def get_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get personalized resource recommendations based on user activity"""
    recommendations = []
    
    # Get user's recent consumption patterns
    recent_logs = db.query(ConsumptionLog).filter(
        ConsumptionLog.user_id == current_user.id
    ).order_by(ConsumptionLog.consumption_date.desc()).limit(20).all()
    
    consumed_categories = set()
    for log in recent_logs:
        if log.food_item:
            consumed_categories.add(log.food_item.category)
    
    # Get expiring items
    expiring_threshold = date.today() + timedelta(days=3)
    expiring_items = db.query(Inventory).filter(
        Inventory.user_id == current_user.id,
        Inventory.expiration_date <= expiring_threshold,
        Inventory.expiration_date >= date.today()
    ).all()
    
    expiring_categories = set()
    for item in expiring_items:
        if item.food_item:
            expiring_categories.add(item.food_item.category)
    
    # Get all resources
    all_resources = db.query(Resource).all()
    
    # Score and filter resources
    for resource in all_resources:
        relevance_score = 0.0
        reasons = []
        
        # Check if resource tags match consumed categories
        if resource.tags:
            for category in consumed_categories:
                if category.lower() in [tag.lower() for tag in resource.tags]:
                    relevance_score += 2.0
                    reasons.append(f"Related to your {category} consumption")
        
        # Prioritize waste reduction tips if items are expiring
        if expiring_items and resource.category == "waste_reduction":
            relevance_score += 3.0
            reasons.append(f"You have {len(expiring_items)} items expiring soon")
        
        # Budget tips for users with budget preferences
        if current_user.budget_range == "low" and resource.category == "budget_tips":
            relevance_score += 2.5
            reasons.append("Budget-friendly tips for you")
        
        # Storage tips for items in inventory
        if resource.category == "storage" and expiring_categories:
            for category in expiring_categories:
                if resource.tags and category.lower() in [tag.lower() for tag in resource.tags]:
                    relevance_score += 2.0
                    reasons.append(f"Storage tips for {category} items")
        
        # Nutrition tips based on dietary preferences
        if current_user.dietary_preferences and resource.category == "nutrition":
            for pref in current_user.dietary_preferences:
                if resource.tags and pref.lower() in [tag.lower() for tag in resource.tags]:
                    relevance_score += 1.5
                    reasons.append(f"Matches your {pref} preference")
        
        # Add to recommendations if relevant
        if relevance_score > 0:
            recommendation = RecommendedResource(
                id=resource.id,
                title=resource.title,
                description=resource.description,
                url=resource.url,
                category=resource.category,
                resource_type=resource.resource_type,
                tags=resource.tags,
                image_url=resource.image_url,
                created_at=resource.created_at,
                relevance_score=relevance_score,
                reason="; ".join(reasons) if reasons else "Recommended for you"
            )
            recommendations.append(recommendation)
    
    # Sort by relevance score
    recommendations.sort(key=lambda x: x.relevance_score, reverse=True)
    
    # Return top 10
    return recommendations[:10]
