# app/schemas/user.py
from pydantic import BaseModel, EmailStr
from typing import Optional


class UserBase(BaseModel):
    """Schema dasar untuk User"""
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    role: str = "Employee"


class UserCreate(UserBase):
    """Schema untuk membuat User baru"""
    password: str


class UserUpdate(BaseModel):
    """Schema untuk update User"""
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[int] = None


class UserResponse(UserBase):
    """Schema untuk response User"""
    id: int
    is_active: int

    class Config:
        from_attributes = True
