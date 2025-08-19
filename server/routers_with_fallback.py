"""
Alternative routers with fallback to mock database
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
import schemas
import crud
import models
import database
import mock_db
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

def get_db():
    """Database dependency with fallback to mock"""
    try:
        # Check if database engine was created successfully
        if database.SessionLocal is None:
            yield None
            return
            
        db = database.SessionLocal()
        # Test the connection
        db.execute("SELECT 1 FROM DUAL")
        yield db
    except (OperationalError, Exception):
        if 'db' in locals():
            db.close()
        # Use mock database instead
        yield None
    finally:
        if 'db' in locals() and db:
            db.close()

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        if db is None:
            # Use mock database
            mock_user = mock_db.create_user(
                username=user.username,
                email=user.email,
                password_hash=f"mock_hash_{user.password}"  # Simplified for demo
            )
            return {
                "id": mock_user.id,
                "username": mock_user.username,
                "email": mock_user.email,
                "is_admin": mock_user.is_admin,
                "message": "User registered successfully (using mock database)"
            }
        else:
            # Use real database
            return crud.create_user(db, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Registration failed: {str(e)}")

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    try:
        if db is None:
            # Use mock database
            user = mock_db.authenticate_user(form_data.username, form_data.password)
            if not user:
                raise HTTPException(status_code=400, detail="Invalid credentials")
            return {
                "user_id": user.id,
                "email": user.email,
                "username": user.username,
                "is_admin": user.is_admin,
                "message": "Login successful (using mock database)"
            }
        else:
            # Use real database
            user = crud.authenticate_user(db, form_data.username, form_data.password)
            if not user:
                raise HTTPException(status_code=400, detail="Invalid credentials")
            return {"user_id": user.id, "email": user.email, "is_admin": user.is_admin}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Login failed: {str(e)}")

@router.post("/feedback")
def submit_feedback(feedback: schemas.FeedbackCreate, db: Session = Depends(get_db)):
    try:
        if db is None:
            # Use mock database
            mock_feedback = mock_db.create_feedback(
                user_id=feedback.user_id,
                service_type=feedback.service_type,
                rating=feedback.rating,
                comments=feedback.comments
            )
            return {
                "id": mock_feedback.id,
                "user_id": mock_feedback.user_id,
                "service_type": mock_feedback.service_type,
                "rating": mock_feedback.rating,
                "comments": mock_feedback.comments,
                "message": "Feedback submitted successfully (using mock database)"
            }
        else:
            # Use real database
            return crud.create_feedback(db, feedback)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Feedback submission failed: {str(e)}")

@router.get("/feedback")
def get_feedback(db: Session = Depends(get_db)):
    try:
        if db is None:
            # Use mock database
            feedback_list = mock_db.get_all_feedback()
            return [
                {
                    "id": f.id,
                    "user_id": f.user_id,
                    "service_type": f.service_type,
                    "rating": f.rating,
                    "comments": f.comments,
                    "created_at": f.created_at.isoformat()
                }
                for f in feedback_list
            ]
        else:
            # Use real database
            return crud.get_all_feedback(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve feedback: {str(e)}")

@router.get("/database-status")
def database_status(db: Session = Depends(get_db)):
    if db is None:
        return {
            "status": "mock",
            "message": "Using mock database (Oracle connection not available)",
            "note": "This is for testing purposes. Please fix Oracle connection for production."
        }
    else:
        return {
            "status": "oracle", 
            "message": "Connected to Oracle database successfully"
        }
