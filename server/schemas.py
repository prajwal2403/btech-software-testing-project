from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class FeedbackCreate(BaseModel):
    name: str
    email: EmailStr
    rating: int = Field(..., ge=1, le=5)
    message: str

class FeedbackOut(BaseModel):
    id: int
    name: str
    email: str
    rating: int
    message: str

    class Config:
        from_attributes = True
