"""
Mock database for testing without Oracle connection
"""
from typing import List, Optional
import hashlib
from datetime import datetime

# In-memory storage for testing
users_db = [
    {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com", 
        "password_hash": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewVdyJK.U6HLfhZe",
        "is_admin": True,
        "created_at": datetime.now()
    },
    {
        "id": 2,
        "username": "testuser",
        "email": "user@example.com",
        "password_hash": "$2b$12$EixZxYyQX4nj1YZ1d1yQZ.ZJqKJ8YQ8YQ8YQ8YQ8YQ8YQ8YQ8YQ8Y",
        "is_admin": False,
        "created_at": datetime.now()
    }
]

feedback_db = [
    {
        "id": 1,
        "user_id": 1,
        "service_type": "Customer Service",
        "rating": 5,
        "comments": "Excellent service!",
        "created_at": datetime.now()
    },
    {
        "id": 2,
        "user_id": 2,
        "service_type": "Technical Support", 
        "rating": 4,
        "comments": "Good support, resolved my issue quickly.",
        "created_at": datetime.now()
    }
]

next_user_id = 3
next_feedback_id = 3

class MockUser:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

class MockFeedback:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

def get_user_by_username(username: str) -> Optional[MockUser]:
    for user in users_db:
        if user["username"] == username:
            return MockUser(**user)
    return None

def get_user_by_email(email: str) -> Optional[MockUser]:
    for user in users_db:
        if user["email"] == email:
            return MockUser(**user)
    return None

def create_user(username: str, email: str, password_hash: str) -> MockUser:
    global next_user_id
    
    # Check if user already exists
    if get_user_by_username(username) or get_user_by_email(email):
        raise ValueError("User already exists")
    
    user_data = {
        "id": next_user_id,
        "username": username,
        "email": email,
        "password_hash": password_hash,
        "is_admin": False,
        "created_at": datetime.now()
    }
    
    users_db.append(user_data)
    next_user_id += 1
    
    return MockUser(**user_data)

def create_feedback(user_id: int, service_type: str, rating: int, comments: str) -> MockFeedback:
    global next_feedback_id
    
    feedback_data = {
        "id": next_feedback_id,
        "user_id": user_id,
        "service_type": service_type,
        "rating": rating,
        "comments": comments,
        "created_at": datetime.now()
    }
    
    feedback_db.append(feedback_data)
    next_feedback_id += 1
    
    return MockFeedback(**feedback_data)

def get_all_feedback() -> List[MockFeedback]:
    return [MockFeedback(**feedback) for feedback in feedback_db]

def authenticate_user(username: str, password: str) -> Optional[MockUser]:
    user = get_user_by_username(username)
    if user:
        # For demo purposes, accept simple passwords
        # In real implementation, you'd verify the hash
        if (username == "admin" and password == "admin123") or \
           (username == "testuser" and password == "user123"):
            return user
    return None
