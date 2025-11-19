from app.database import SessionLocal
from app.models.resource import Resource

def seed_resources():
    """Seed the database with resources"""
    db = SessionLocal()
    
    # Check if already seeded
    existing = db.query(Resource).first()
    if existing:
        print("Resources already seeded!")
        db.close()
        return
    
    resources = [
        # Waste Reduction Tips
        {
            "title": "How to Properly Store Fresh Vegetables",
            "description": "Learn the best methods to keep your vegetables fresh longer and reduce waste",
            "url": "https://example.com/vegetable-storage",
            "category": "waste_reduction",
            "resource_type": "article",
            "tags": ["vegetable", "storage", "freshness"]
        },
        {
            "title": "Creative Ways to Use Leftover Food",
            "description": "Transform your leftovers into delicious new meals",
            "url": "https://example.com/leftover-recipes",
            "category": "waste_reduction",
            "resource_type": "article",
            "tags": ["leftovers", "recipes", "creativity"]
        },
        {
            "title": "Understanding Expiration Dates",
            "description": "Learn the difference between 'best before' and 'use by' dates",
            "url": "https://example.com/expiration-dates",
            "category": "waste_reduction",
            "resource_type": "tip",
            "tags": ["expiration", "dates", "safety"]
        },
        {
            "title": "Composting 101: Turn Food Waste into Gold",
            "description": "Start composting at home to reduce waste and enrich your garden",
            "url": "https://example.com/composting-guide",
            "category": "waste_reduction",
            "resource_type": "video",
            "tags": ["composting", "sustainability", "garden"]
        },
        {
            "title": "Freezing Guide: What Foods Can You Freeze?",
            "description": "Comprehensive guide on freezing different food types",
            "url": "https://example.com/freezing-guide",
            "category": "waste_reduction",
            "resource_type": "article",
            "tags": ["freezing", "storage", "preservation"]
        },
        
        # Budget Tips
        {
            "title": "Meal Planning on a Budget",
            "description": "Save money by planning your meals weekly",
            "url": "https://example.com/budget-meal-planning",
            "category": "budget_tips",
            "resource_type": "article",
            "tags": ["budget", "meal planning", "savings"]
        },
        {
            "title": "Best Times to Buy Seasonal Produce",
            "description": "Save money by buying fruits and vegetables in season",
            "url": "https://example.com/seasonal-produce",
            "category": "budget_tips",
            "resource_type": "tip",
            "tags": ["seasonal", "fruit", "vegetable", "budget"]
        },
        {
            "title": "Bulk Buying: What's Worth It?",
            "description": "Learn which items are cost-effective to buy in bulk",
            "url": "https://example.com/bulk-buying",
            "category": "budget_tips",
            "resource_type": "article",
            "tags": ["bulk", "shopping", "savings"]
        },
        {
            "title": "10 Budget-Friendly Protein Sources",
            "description": "Affordable protein options for every diet",
            "url": "https://example.com/budget-protein",
            "category": "budget_tips",
            "resource_type": "article",
            "tags": ["protein", "budget", "nutrition"]
        },
        {
            "title": "How to Shop Smart at the Grocery Store",
            "description": "Tips to avoid impulse purchases and stick to your budget",
            "url": "https://example.com/smart-shopping",
            "category": "budget_tips",
            "resource_type": "tip",
            "tags": ["shopping", "budget", "planning"]
        },
        
        # Nutrition Tips
        {
            "title": "Balanced Diet Basics",
            "description": "Understanding the fundamentals of a nutritious diet",
            "url": "https://example.com/balanced-diet",
            "category": "nutrition",
            "resource_type": "article",
            "tags": ["nutrition", "health", "diet"]
        },
        {
            "title": "Plant-Based Nutrition Guide",
            "description": "Essential nutrients for vegetarian and vegan diets",
            "url": "https://example.com/plant-based-nutrition",
            "category": "nutrition",
            "resource_type": "article",
            "tags": ["vegetarian", "vegan", "nutrition"]
        },
        {
            "title": "Superfoods You Should Know About",
            "description": "Nutrient-dense foods that boost your health",
            "url": "https://example.com/superfoods",
            "category": "nutrition",
            "resource_type": "video",
            "tags": ["superfoods", "nutrition", "health"]
        },
        {
            "title": "Reading Nutrition Labels Like a Pro",
            "description": "Decode nutrition facts to make healthier choices",
            "url": "https://example.com/nutrition-labels",
            "category": "nutrition",
            "resource_type": "tip",
            "tags": ["labels", "nutrition", "shopping"]
        },
        {
            "title": "Meal Prep for Beginners",
            "description": "How to prepare healthy meals for the week",
            "url": "https://example.com/meal-prep",
            "category": "nutrition",
            "resource_type": "video",
            "tags": ["meal prep", "planning", "health"]
        },
        
        # Storage Tips
        {
            "title": "The Ultimate Fridge Organization Guide",
            "description": "Organize your refrigerator for maximum freshness",
            "url": "https://example.com/fridge-organization",
            "category": "storage",
            "resource_type": "article",
            "tags": ["fridge", "organization", "storage"]
        },
        {
            "title": "Pantry Storage Best Practices",
            "description": "Keep your dry goods fresh and pest-free",
            "url": "https://example.com/pantry-storage",
            "category": "storage",
            "resource_type": "tip",
            "tags": ["pantry", "storage", "organization"]
        },
        {
            "title": "How to Store Dairy Products Properly",
            "description": "Extend the life of milk, cheese, and yogurt",
            "url": "https://example.com/dairy-storage",
            "category": "storage",
            "resource_type": "article",
            "tags": ["dairy", "storage", "freshness"]
        },
        {
            "title": "Storing Fresh Herbs: Tips and Tricks",
            "description": "Keep your herbs fresh and flavorful",
            "url": "https://example.com/herb-storage",
            "category": "storage",
            "resource_type": "tip",
            "tags": ["herbs", "storage", "freshness"]
        },
        {
            "title": "Meat and Fish Storage Safety",
            "description": "Safe storage practices for protein products",
            "url": "https://example.com/protein-storage",
            "category": "storage",
            "resource_type": "article",
            "tags": ["protein", "meat", "fish", "safety"]
        },
        
        # Recipe Ideas
        {
            "title": "5-Ingredient Easy Dinners",
            "description": "Quick and delicious recipes with minimal ingredients",
            "url": "https://example.com/easy-dinners",
            "category": "waste_reduction",
            "resource_type": "recipe",
            "tags": ["recipes", "quick", "easy"]
        },
        {
            "title": "Zero-Waste Cooking: Using Every Part",
            "description": "Recipes that use vegetable scraps and food parts often discarded",
            "url": "https://example.com/zero-waste-cooking",
            "category": "waste_reduction",
            "resource_type": "recipe",
            "tags": ["zero waste", "recipes", "sustainability"]
        },
        {
            "title": "One-Pot Meals for Busy Families",
            "description": "Easy cleanup and family-friendly recipes",
            "url": "https://example.com/one-pot-meals",
            "category": "budget_tips",
            "resource_type": "recipe",
            "tags": ["recipes", "family", "easy"]
        },
    ]
    
    for resource_data in resources:
        resource = Resource(**resource_data)
        db.add(resource)
    
    db.commit()
    print(f"✓ Successfully seeded {len(resources)} resources!")
    db.close()

if __name__ == "__main__":
    seed_resources()
