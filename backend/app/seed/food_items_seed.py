from app.database import SessionLocal
from app.models.food_item import FoodItem

def seed_food_items():
    """Seed the database with food items"""
    db = SessionLocal()
    
    # Check if already seeded
    existing = db.query(FoodItem).first()
    if existing:
        print("Food items already seeded!")
        db.close()
        return
    
    food_items = [
        # Fruits (Prices in BDT)
        {"name": "Apple", "category": "fruit", "typical_expiration_days": 14, "cost_per_unit": 50.00, "unit_type": "piece"},
        {"name": "Banana", "category": "fruit", "typical_expiration_days": 7, "cost_per_unit": 8.00, "unit_type": "piece"},
        {"name": "Orange", "category": "fruit", "typical_expiration_days": 14, "cost_per_unit": 60.00, "unit_type": "piece"},
        {"name": "Strawberries", "category": "fruit", "typical_expiration_days": 5, "cost_per_unit": 450.00, "unit_type": "kg"},
        {"name": "Blueberries", "category": "fruit", "typical_expiration_days": 7, "cost_per_unit": 650.00, "unit_type": "kg"},
        {"name": "Grapes", "category": "fruit", "typical_expiration_days": 7, "cost_per_unit": 350.00, "unit_type": "kg"},
        
        # Vegetables (Prices in BDT)
        {"name": "Carrot", "category": "vegetable", "typical_expiration_days": 21, "cost_per_unit": 60.00, "unit_type": "kg"},
        {"name": "Broccoli", "category": "vegetable", "typical_expiration_days": 7, "cost_per_unit": 180.00, "unit_type": "kg"},
        {"name": "Lettuce", "category": "vegetable", "typical_expiration_days": 7, "cost_per_unit": 80.00, "unit_type": "piece"},
        {"name": "Tomato", "category": "vegetable", "typical_expiration_days": 7, "cost_per_unit": 80.00, "unit_type": "kg"},
        {"name": "Cucumber", "category": "vegetable", "typical_expiration_days": 7, "cost_per_unit": 50.00, "unit_type": "kg"},
        {"name": "Spinach", "category": "vegetable", "typical_expiration_days": 5, "cost_per_unit": 40.00, "unit_type": "kg"},
        {"name": "Bell Pepper", "category": "vegetable", "typical_expiration_days": 10, "cost_per_unit": 120.00, "unit_type": "kg"},
        
        # Dairy (Prices in BDT)
        {"name": "Milk", "category": "dairy", "typical_expiration_days": 7, "cost_per_unit": 100.00, "unit_type": "liter"},
        {"name": "Cheese", "category": "dairy", "typical_expiration_days": 30, "cost_per_unit": 800.00, "unit_type": "kg"},
        {"name": "Yogurt", "category": "dairy", "typical_expiration_days": 14, "cost_per_unit": 80.00, "unit_type": "piece"},
        {"name": "Butter", "category": "dairy", "typical_expiration_days": 60, "cost_per_unit": 400.00, "unit_type": "kg"},
        {"name": "Eggs", "category": "dairy", "typical_expiration_days": 28, "cost_per_unit": 12.00, "unit_type": "piece"},
        
        # Grains (Prices in BDT)
        {"name": "Rice", "category": "grain", "typical_expiration_days": 365, "cost_per_unit": 70.00, "unit_type": "kg"},
        {"name": "Bread", "category": "grain", "typical_expiration_days": 7, "cost_per_unit": 60.00, "unit_type": "piece"},
        {"name": "Pasta", "category": "grain", "typical_expiration_days": 365, "cost_per_unit": 150.00, "unit_type": "kg"},
        {"name": "Oats", "category": "grain", "typical_expiration_days": 180, "cost_per_unit": 250.00, "unit_type": "kg"},
        {"name": "Quinoa", "category": "grain", "typical_expiration_days": 180, "cost_per_unit": 500.00, "unit_type": "kg"},
        
        # Protein (Prices in BDT)
        {"name": "Chicken Breast", "category": "protein", "typical_expiration_days": 2, "cost_per_unit": 280.00, "unit_type": "kg"},
        {"name": "Ground Beef", "category": "protein", "typical_expiration_days": 2, "cost_per_unit": 650.00, "unit_type": "kg"},
        {"name": "Salmon", "category": "protein", "typical_expiration_days": 2, "cost_per_unit": 1200.00, "unit_type": "kg"},
        {"name": "Tofu", "category": "protein", "typical_expiration_days": 14, "cost_per_unit": 180.00, "unit_type": "kg"},
        {"name": "Lentils", "category": "protein", "typical_expiration_days": 365, "cost_per_unit": 120.00, "unit_type": "kg"},
        {"name": "Chickpeas", "category": "protein", "typical_expiration_days": 365, "cost_per_unit": 100.00, "unit_type": "kg"},
        {"name": "Black Beans", "category": "protein", "typical_expiration_days": 365, "cost_per_unit": 150.00, "unit_type": "kg"},
    ]
    
    for item_data in food_items:
        food_item = FoodItem(**item_data)
        db.add(food_item)
    
    db.commit()
    print(f"✓ Successfully seeded {len(food_items)} food items!")
    db.close()

if __name__ == "__main__":
    seed_food_items()
