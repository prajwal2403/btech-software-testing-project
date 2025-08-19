from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
import schemas
import crud
import models
import database
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

def get_db():
    try:
        db = database.SessionLocal()
        # Test the connection
        db.execute("SELECT 1 FROM DUAL")
        yield db
    except OperationalError as e:
        db.close()
        raise HTTPException(
            status_code=503, 
            detail="Database connection failed. Please check if Oracle database is running and accessible."
        )
    finally:
        db.close()

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_user(db, user)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Registration failed: {str(e)}")

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    try:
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
        return crud.create_feedback(db, feedback)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Feedback submission failed: {str(e)}")

@router.get("/feedback", response_model=list[schemas.FeedbackOut])
def get_feedback(db: Session = Depends(get_db)):
    try:
        return crud.get_all_feedback(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve feedback: {str(e)}")
