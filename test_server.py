"""
Simplified FastAPI Server for Testing
"""
from fastapi import FastAPI, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from typing import Optional
import json

app = FastAPI(title="Online Feedback Collection System - Test Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock database
mock_users = [
    {"id": 1, "username": "admin", "password": "admin123", "role": "admin"},
    {"id": 2, "username": "testuser", "password": "user123", "role": "user"}
]

mock_feedback = []

@app.get("/")
def read_root():
    return {"message": "Online Feedback Collection System API - Test Server", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "mock", "total_feedback": len(mock_feedback)}

@app.get("/database-status")
def database_status():
    return {"status": "mock_database", "users": len(mock_users), "feedback": len(mock_feedback)}

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    user = next((u for u in mock_users if u["username"] == username and u["password"] == password), None)
    if user:
        return {
            "message": "Login successful",
            "user_id": user["id"],
            "username": user["username"],
            "role": user["role"]
        }
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/register")
def register(username: str = Form(...), password: str = Form(...), email: str = Form(...)):
    # Check if user exists
    if any(u["username"] == username for u in mock_users):
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Validation
    if len(username) < 3 or len(username) > 50:
        raise HTTPException(status_code=422, detail="Username must be 3-50 characters")
    
    if len(password) < 6:
        raise HTTPException(status_code=422, detail="Password must be at least 6 characters")
    
    if "@" not in email:
        raise HTTPException(status_code=422, detail="Invalid email format")
    
    new_user = {
        "id": len(mock_users) + 1,
        "username": username,
        "password": password,
        "email": email,
        "role": "user"
    }
    mock_users.append(new_user)
    
    return {"message": "Registration successful", "user_id": new_user["id"]}

@app.post("/feedback")
def submit_feedback(feedback_data: dict):
    # Validation
    user_id = feedback_data.get("user_id")
    service_type = feedback_data.get("service_type")
    rating = feedback_data.get("rating")
    comments = feedback_data.get("comments", "")
    
    if not user_id:
        raise HTTPException(status_code=422, detail="User ID required")
    
    if not service_type:
        raise HTTPException(status_code=422, detail="Service type required")
    
    if not isinstance(rating, (int, float)) or rating < 1 or rating > 5:
        raise HTTPException(status_code=422, detail="Rating must be between 1 and 5")
    
    # Boundary value checks
    if isinstance(rating, float) and rating != int(rating):
        # Handle decimal ratings
        if rating < 1 or rating > 5:
            raise HTTPException(status_code=422, detail="Rating must be between 1 and 5")
    
    new_feedback = {
        "id": len(mock_feedback) + 1,
        "user_id": user_id,
        "service_type": service_type,
        "rating": rating,
        "comments": comments[:1000] if len(comments) > 1000 else comments  # Limit comments
    }
    mock_feedback.append(new_feedback)
    
    return {"message": "Feedback submitted successfully", "feedback_id": new_feedback["id"]}

@app.get("/admin/feedback")
def get_all_feedback():
    return {"feedback": mock_feedback, "total": len(mock_feedback)}

@app.get("/admin/users")
def get_all_users():
    return {"users": [{"id": u["id"], "username": u["username"], "role": u["role"]} for u in mock_users]}

if __name__ == "__main__":
    print("🚀 Starting Test Server for Black-Box Testing")
    print("📍 Server URL: http://127.0.0.1:8001")
    print("📋 API Docs: http://127.0.0.1:8001/docs")
    print("👤 Test Users: admin/admin123, testuser/user123")
    uvicorn.run(app, host="127.0.0.1", port=8002)
