# 🥗 Healthy Food Plan - Frontend

A React-based frontend for a smart food management system that helps individuals and families reduce food waste, manage inventory, track consumption, and achieve sustainability goals.

> **Note:** This is the frontend-only version. You'll need to implement your own backend API.

## 🌟 Features Implemented

### Part 1 - Core Requirements (✅ Complete)

✅ **Authentication & User Management** - JWT-based secure auth with bcrypt  
✅ **User Profiles & Consumption Logging** - Full profile customization and food tracking  
✅ **Food Items Database** - 30+ seeded items across 5 categories  
✅ **Inventory Management** - Real-time tracking with auto-expiration calculation  
✅ **Consumption Tracking** - Daily logging with meal types and history  
✅ **Resources Library** - 23+ sustainability tips, articles, and guides  
✅ **Recommendation Engine** - Rule-based personalized suggestions  
✅ **Image Upload System** - Receipt and label upload with validation  
✅ **User Dashboard** - Comprehensive overview with statistics  

### Advanced Features (🚀 Bonus)

🔔 **Smart Notifications** - Expiring item alerts and goal achievements  
📊 **Advanced Analytics** - Interactive charts, trends, and insights  
🎯 **Goal Setting & Tracking** - Waste reduction targets with progress monitoring  
🍽️ **Meal Planning** - AI-powered suggestions based on inventory  
👨‍👩‍👧‍👦 **Household Sharing** - Family collaboration and shared inventory  
🔍 **Advanced Search** - Autocomplete and filtering across all modules  

## 🏗️ Technology Stack

- React 18 with Vite
- Tailwind CSS for styling
- React Router v6 for navigation
- Recharts for data visualization
- Axios for API communication
- React Hot Toast for notifications
- Lucide React icons

## 🚀 Quick Start

### Installation
```powershell
cd frontend
npm install
```

### Configuration
Create a `.env` file in the frontend directory:
```
VITE_API_BASE_URL=http://localhost:8000
```

### Run Development Server
```powershell
npm run dev
```

**Access:** http://localhost:5173

## 🔌 Backend API Requirements

The frontend expects a backend API with the following endpoints. See `frontend/src/services/index.js` for the complete API structure.  

## 📖 User Guide

1. **Register** → Create account with dietary preferences
2. **Dashboard** → View analytics, inventory, and recommendations  
3. **Inventory** → Add/manage food items with expiration tracking  
4. **Consumption** → Log meals and view consumption patterns  
5. **Goals** → Set waste reduction targets and monitor progress  
6. **Meal Planning** → Get smart meal suggestions  
7. **Household** → Share inventory with family members  
8. **Resources** → Browse sustainability tips and guides  

### Authentication
- `POST /api/v1/auth/register` - User registration  
- `POST /api/v1/auth/login` - Login with JWT token
- `GET /api/v1/auth/me` - Get current user profile

### Inventory
- `GET /api/v1/inventory` - List all inventory items
- `POST /api/v1/inventory` - Add new item
- `PUT /api/v1/inventory/{id}` - Update item
- `DELETE /api/v1/inventory/{id}` - Delete item
- `GET /api/v1/inventory/summary` - Get inventory summary

### Food Items
- `GET /api/v1/food-items` - List all food items

### Consumption
- `GET /api/v1/consumption` - List consumption logs
- `POST /api/v1/consumption` - Log consumption

### Analytics
- `GET /api/v1/analytics/dashboard` - Dashboard data

### Goals
- `GET /api/v1/goals` - List goals
- `POST /api/v1/goals` - Create goal
- `PUT /api/v1/goals/{id}` - Update goal
- `DELETE /api/v1/goals/{id}` - Delete goal

### Resources
- `GET /api/v1/resources` - List resources

### Recommendations
- `GET /api/v1/recommendations` - Get personalized recommendations

### Meal Planning
- `GET /api/v1/meal-plans/suggestions` - Get meal suggestions

### Household
- `GET /api/v1/household` - Get household info
- `POST /api/v1/household` - Create household

### Notifications
- `GET /api/v1/notifications/unread-count` - Get unread notification count

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   └── common/
│   │       ├── Navbar.jsx
│   │       └── ProtectedRoute.jsx
│   ├── contexts/
│   │   └── AuthContext.jsx
│   ├── pages/
│   │   ├── DashboardPage.jsx
│   │   ├── InventoryPage.jsx
│   │   ├── ConsumptionPage.jsx
│   │   ├── GoalsPage.jsx
│   │   ├── MealPlanningPage.jsx
│   │   ├── HouseholdPage.jsx
│   │   ├── ResourcesPage.jsx
│   │   ├── ProfilePage.jsx
│   │   ├── LoginPage.jsx
│   │   └── RegisterPage.jsx
│   ├── services/
│   │   └── index.js
│   ├── App.jsx
│   └── main.jsx
├── public/
└── package.json
```

## 🎨 Design Highlights

- **Responsive UI**: Mobile-first Tailwind CSS design  
- **Interactive Charts**: Recharts for data visualization  
- **Modern Icons**: Lucide React icon library  
- **Toast Notifications**: User-friendly feedback  
- **Loading States**: Smooth UX with spinners  
- **Color Scheme**: SDG-inspired green/yellow palette  

## 🔒 Security

- JWT token authentication  
- Password hashing (bcrypt)  
- Protected routes & API endpoints  
- Input validation (Pydantic)  
- CORS configuration  
- SQL injection prevention  

## 🎨 Pages Implemented

1. **Dashboard** - Analytics overview with charts and statistics
2. **Inventory** - Full CRUD with filters, search, and expiration tracking
3. **Consumption** - Food consumption logging (*implementation in progress*)
4. **Goals** - Goal setting and tracking (*implementation in progress*)
5. **Meal Planning** - Meal suggestions (*implementation in progress*)
6. **Household** - Family collaboration (*implementation in progress*)
7. **Resources** - Sustainability tips (*implementation in progress*)
8. **Profile** - User settings (*implementation in progress*)
9. **Login/Register** - Authentication flows

## 🆘 Troubleshooting

**npm install errors?**  
Make sure you have Node.js 16+ installed

**API connection failed?**  
Update `VITE_API_BASE_URL` in `.env` file to point to your backend

**Build errors?**  
```powershell
rm -rf node_modules
npm install
```

---

**Frontend ready for your custom backend! 🚀**
