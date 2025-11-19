# 🥗 Healthy Food Plan - AI-Powered Food Management & Sustainability Platform

> **INNOVATEX Hackathon Project** - SDG 2 (Zero Hunger) & SDG 12 (Responsible Consumption)

A comprehensive full-stack web application that helps individuals and families reduce food waste, manage inventory, track consumption, and achieve sustainability goals through intelligent recommendations and analytics.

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

**Backend:** FastAPI + SQLite + SQLAlchemy + JWT Authentication  
**Frontend:** React 18 + Vite + Tailwind CSS + Recharts + React Router  
**Features:** Real-time analytics, responsive design, toast notifications

## 🚀 Quick Start

### Backend Setup
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
python seed_db.py
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup
```powershell
cd frontend
npm install
cp .env.example .env
npm run dev
```

**Access:**  
- Frontend: http://localhost:5173  
- Backend API: http://localhost:8000  
- API Docs: http://localhost:8000/docs  

## 📖 User Guide

1. **Register** → Create account with dietary preferences
2. **Dashboard** → View analytics, inventory, and recommendations  
3. **Inventory** → Add/manage food items with expiration tracking  
4. **Consumption** → Log meals and view consumption patterns  
5. **Goals** → Set waste reduction targets and monitor progress  
6. **Meal Planning** → Get smart meal suggestions  
7. **Household** → Share inventory with family members  
8. **Resources** → Browse sustainability tips and guides  

## 🔑 Key API Endpoints

- `POST /api/v1/auth/register` - User registration  
- `POST /api/v1/auth/login` - Authentication  
- `GET /api/v1/inventory` - List inventory  
- `GET /api/v1/analytics/dashboard` - Dashboard data  
- `GET /api/v1/recommendations` - Personalized tips  
- `GET /api/v1/meal-plans/suggestions` - Meal ideas  

Full documentation: http://localhost:8000/docs

## 📁 Project Structure

```
healthy-food-plan/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/v1/   # API endpoints (12 modules)
│   │   ├── models/   # Database models (10 tables)
│   │   ├── schemas/  # Pydantic validation
│   │   └── seed/     # Seed data scripts
│   └── seed_db.py    # Database initialization
├── frontend/         # React frontend
│   └── src/
│       ├── pages/    # 9 page components
│       ├── services/ # API integration
│       └── contexts/ # Auth state management
└── README.md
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

## 🧪 Testing

**Manual Testing:**
1. Register new user → Login  
2. Add inventory items → Set expiration  
3. Log consumption → View dashboard  
4. Create goals → Track progress  
5. Get meal suggestions → Plan meals  

**API Testing:** Use Swagger UI at http://localhost:8000/docs

## 🚧 Future (Part 2 - AI Integration)

- Receipt OCR scanning  
- Barcode recognition  
- ML-powered recommendations  
- Predictive waste analytics  
- Voice logging  
- Mobile app  

## 🤝 Hackathon Requirements Met

✅ Full-stack web application  
✅ User authentication & profiles  
✅ Food inventory management  
✅ Consumption logging & tracking  
✅ Seeded data (30 foods, 23 resources)  
✅ Rule-based recommendations  
✅ Image upload system  
✅ User dashboard with analytics  
✅ Clean, responsive UI  
✅ Comprehensive documentation  
✅ Easy local setup  

**Bonus Features Added:**  
- Advanced analytics with charts  
- Notifications system  
- Goal setting & tracking  
- Meal planning  
- Household sharing  
- Advanced search & filters  

## 🆘 Troubleshooting

**Backend not starting?**  
```powershell
python seed_db.py
pip install -r requirements.txt
```

**Frontend errors?**  
```powershell
npm install
```

**API connection failed?**  
Check `.env` files in both backend and frontend

## 📧 Support

Built for INNOVATEX Hackathon 2025 🏆

---

**Let's reduce food waste together! 🌱♻️**
