# 🚀 Quick Start Guide - Healthy Food Plan

## Prerequisites Check
- ✅ Python 3.10 or higher installed
- ✅ Node.js 18 or higher installed
- ✅ Git installed (optional)

## 🎯 Option 1: Automated Setup (Recommended)

Run the automated setup script:

```powershell
.\setup.ps1
```

This will:
1. Create Python virtual environment
2. Install all Python dependencies
3. Install all Node.js dependencies
4. Set up environment files
5. Seed the database with sample data

Then start the servers:

```powershell
.\start.ps1
```

This will open two terminal windows running the backend and frontend servers.

## 🔧 Option 2: Manual Setup

### Step 1: Backend Setup

```powershell
# Navigate to backend
cd backend

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env

# Initialize database and seed data
python seed_db.py
```

### Step 2: Frontend Setup

Open a new terminal:

```powershell
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Set up environment
cp .env.example .env
```

### Step 3: Start Servers

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
npm run dev
```

## 🌐 Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📝 First Steps

1. **Register**: Create your account at http://localhost:5173/register
   - Fill in your name, email, password
   - Add household size and dietary preferences
   - Set your budget range

2. **Explore Dashboard**: View your personalized dashboard with:
   - Inventory overview
   - Consumption trends
   - Waste metrics
   - Personalized recommendations

3. **Add Inventory**: 
   - Click "Inventory" in navbar
   - Add food items from the pre-seeded list
   - Set quantities and purchase dates
   - Expiration dates are calculated automatically!

4. **Log Consumption**:
   - Navigate to "Consumption"
   - Select food items you've consumed
   - Specify meal type (breakfast, lunch, dinner, snack)
   - View your consumption history

5. **Set Goals**:
   - Go to "Goals"
   - Create waste reduction targets
   - Track your progress
   - Get achievement notifications

6. **Plan Meals**:
   - Visit "Meal Planning"
   - Get smart suggestions based on your inventory
   - Save meal plans
   - Prioritize expiring items

## 🎨 Features to Try

### Core Features
- ✅ Inventory management with expiration tracking
- ✅ Consumption logging with meal types
- ✅ Dashboard with analytics and charts
- ✅ Personalized resource recommendations
- ✅ Goal setting and progress tracking

### Advanced Features
- 🔔 Smart notifications for expiring items
- 📊 Interactive analytics with charts
- 🍽️ Meal planning with AI suggestions
- 👨‍👩‍👧‍👦 Household sharing and collaboration
- 🔍 Advanced search and filtering

## 🗄️ Pre-Seeded Data

The database comes with:

**30 Food Items:**
- Fruits: Apple, Banana, Orange, Strawberries, Blueberries, Grapes
- Vegetables: Carrot, Broccoli, Lettuce, Tomato, Cucumber, Spinach, Bell Pepper
- Dairy: Milk, Cheese, Yogurt, Butter, Eggs
- Grains: Rice, Bread, Pasta, Oats, Quinoa
- Proteins: Chicken, Beef, Salmon, Tofu, Lentils, Chickpeas, Black Beans

**23 Resources:**
- Waste reduction tips
- Budget management guides
- Nutrition advice
- Storage best practices
- Recipe ideas

## 🔑 Test Accounts

After registration, you can:
- Create your own account
- Test all features with your own data
- Create household and invite members (use household ID to join)

## 🐛 Troubleshooting

### Backend won't start
```powershell
# Re-run database seeding
cd backend
python seed_db.py

# Check if port 8000 is available
# Use different port if needed:
uvicorn app.main:app --reload --port 8001
```

### Frontend won't start
```powershell
# Clear node modules and reinstall
cd frontend
rm -rf node_modules
npm install

# Check if port 5173 is available
```

### Database errors
```powershell
# Delete database and reseed
cd backend
rm healthy_food_plan.db
python seed_db.py
```

### API connection errors
- Ensure backend is running on port 8000
- Check `.env` file in frontend has correct API URL
- Clear browser cache and reload

### Python module not found
```powershell
# Make sure virtual environment is activated
cd backend
.\venv\Scripts\Activate.ps1

# Reinstall dependencies
pip install -r requirements.txt
```

## 📚 API Documentation

Interactive API documentation available at:
http://localhost:8000/docs

Try out all endpoints directly from the Swagger UI!

## 🎯 Development Tips

### Backend Development
- Auto-reload enabled - changes reflect immediately
- Check terminal for errors and logs
- Use `/docs` endpoint to test APIs
- SQLite database file: `backend/healthy_food_plan.db`

### Frontend Development
- Hot module replacement enabled
- Check browser console for errors
- Use React DevTools for debugging
- Tailwind CSS classes for styling

### Adding New Features
1. **Backend**: Add new models, schemas, and API endpoints
2. **Frontend**: Create new services, components, and pages
3. **Test**: Use API docs to test backend, then integrate frontend

## 🏆 Hackathon Demo Script

1. **Show Landing Page** - Highlight SDG goals
2. **Register/Login** - Demonstrate authentication
3. **Dashboard** - Show analytics and charts
4. **Inventory** - Add items, show expiration tracking
5. **Notifications** - Display expiring item alerts
6. **Goals** - Create and track waste reduction goal
7. **Meal Planning** - Get suggestions based on inventory
8. **Resources** - Show personalized recommendations
9. **Household** - Demonstrate family sharing

## 📞 Support

For issues:
1. Check this guide
2. Review error messages in terminal
3. Check browser console (F12)
4. Review API documentation
5. Check code comments

## 🎉 You're Ready!

Your application is now running with:
- ✅ Secure authentication
- ✅ Full inventory management
- ✅ Advanced analytics
- ✅ Smart recommendations
- ✅ Meal planning
- ✅ Household sharing
- ✅ 30 food items
- ✅ 23 resources

**Happy coding! Let's reduce food waste together! 🌱**
