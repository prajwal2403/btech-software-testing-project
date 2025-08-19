# Online Feedback Collection System

A complete feedback management system built with React.js frontend and FastAPI backend for B.Tech Software Testing project.

## 🚀 **Current Status: FULLY FUNCTIONAL**

✅ **Backend (FastAPI):** Running at http://127.0.0.1:8000  
✅ **Frontend (React):** Ready to start  
✅ **Database:** Mock database active (Oracle fallback available)  
✅ **API Documentation:** Available at http://127.0.0.1:8000/docs  

## 📁 Project Structure

```
testing/
├── server/          # FastAPI Backend
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers_with_fallback.py
│   ├── crud.py
│   ├── database.py
│   ├── mock_db.py
│   └── .env
├── client/          # React Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── FeedbackForm.js
│   │   │   ├── FeedbackList.js
│   │   │   └── AdminDashboard.js
│   │   ├── services/
│   │   │   └── api.js
│   │   └── App.js
│   └── package.json
└── docs/            # Testing Documentation
```

## 🔧 Setup & Installation

### Backend Setup (Already Running)
```bash
cd server
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy oracledb python-dotenv python-multipart passlib[bcrypt]
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd client
npm install axios
npm start
```

## 🎯 Features

### **User Features:**
- User Registration & Login
- Submit Feedback with ratings (1-5 stars)
- View feedback history
- Service type categorization

### **Admin Features:**
- Admin Dashboard with analytics
- View all feedback entries
- System status monitoring
- Rating distribution analysis
- Service performance metrics

### **System Features:**
- Mock database for testing
- Oracle database integration (optional)
- RESTful API with FastAPI
- CORS enabled for frontend
- Input validation and error handling

## 🧪 Testing Credentials

### Test Users (Mock Database):
- **Admin:** `username: admin`, `password: admin123`
- **User:** `username: testuser`, `password: user123`

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Basic health check |
| GET | `/docs` | API documentation |
| GET | `/health` | System health status |
| GET | `/database-status` | Database connection status |
| POST | `/register` | User registration |
| POST | `/login` | User authentication |
| POST | `/feedback` | Submit feedback |
| GET | `/feedback` | Get all feedback |

## 🎨 Frontend Components

1. **Login Component** - User authentication
2. **Register Component** - New user registration
3. **FeedbackForm Component** - Submit new feedback
4. **FeedbackList Component** - Display feedback history
5. **AdminDashboard Component** - Admin analytics panel

## 📊 Black-Box Testing Implementation

### Testing Techniques Implemented:
1. **Boundary Value Analysis (BVA)**
2. **Equivalence Class Testing**
3. **Decision Table Testing**
4. **Error Guessing**

See `/docs/black-box-testing.md` for detailed testing documentation.

## 🚀 Quick Start

1. **Start Backend (if not running):**
   ```bash
   cd server
   uvicorn main:app --reload
   ```

2. **Start Frontend:**
   ```bash
   cd client
   npm install axios  # Install dependencies
   npm start
   ```

3. **Access Application:**
   - Frontend: http://localhost:3000
   - Backend API: http://127.0.0.1:8000
   - API Docs: http://127.0.0.1:8000/docs

4. **Test Login:**
   - Use test credentials provided above
   - Admin users see dashboard, regular users see feedback form

## 📝 Development Notes

- **Database:** Currently using mock database for demonstration
- **Authentication:** Simple password verification for testing
- **CORS:** Enabled for local development
- **Error Handling:** Comprehensive error handling implemented
- **Validation:** Input validation on both frontend and backend

## 🔮 Next Steps

1. Implement Black-Box Testing cases
2. Add comprehensive test documentation
3. Enhance UI/UX design
4. Add more detailed analytics
5. Implement export functionality

---

**Project Status:** ✅ Backend Running | 🔄 Frontend Ready | 🧪 Testing Phase
