"""Initialize database and seed data"""
from app.database import Base, engine
from app.seed.food_items_seed import seed_food_items
from app.seed.resources_seed import seed_resources

def init_database():
    """Create all tables and seed initial data"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created!")
    
    print("\nSeeding food items...")
    seed_food_items()
    
    print("\nSeeding resources...")
    seed_resources()
    
    print("\n✓ Database initialization complete!")

if __name__ == "__main__":
    init_database()
