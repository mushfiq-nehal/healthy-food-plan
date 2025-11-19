from fastapi import APIRouter
from app.api.v1 import (
    auth,
    users,
    food_items,
    inventory,
    consumption,
    resources,
    recommendations,
    notifications,
    goals,
    meal_plans,
    household,
    analytics
)

api_router = APIRouter()

# Include all routers
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(food_items.router)
api_router.include_router(inventory.router)
api_router.include_router(consumption.router)
api_router.include_router(resources.router)
api_router.include_router(recommendations.router)
api_router.include_router(notifications.router)
api_router.include_router(goals.router)
api_router.include_router(meal_plans.router)
api_router.include_router(household.router)
api_router.include_router(analytics.router)
