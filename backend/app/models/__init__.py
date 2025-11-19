# Import all models here for Alembic to detect them
from app.models.user import User
from app.models.food_item import FoodItem
from app.models.inventory import Inventory, InventoryStatus
from app.models.consumption_log import ConsumptionLog
from app.models.resource import Resource
from app.models.upload import Upload
from app.models.notification import Notification
from app.models.goal import Goal
from app.models.household import HouseholdMember
from app.models.meal_plan import MealPlan

__all__ = [
    "User",
    "FoodItem",
    "Inventory",
    "InventoryStatus",
    "ConsumptionLog",
    "Resource",
    "Upload",
    "Notification",
    "Goal",
    "HouseholdMember",
    "MealPlan",
]
