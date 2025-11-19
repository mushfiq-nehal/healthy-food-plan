from app.seed.food_items_seed import seed_food_items
from app.seed.resources_seed import seed_resources

def seed_all():
    """Run all seed scripts"""
    print("Starting database seeding...")
    print("\n1. Seeding food items...")
    seed_food_items()
    
    print("\n2. Seeding resources...")
    seed_resources()
    
    print("\n✓ All data seeded successfully!")

if __name__ == "__main__":
    seed_all()
