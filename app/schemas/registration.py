# app/schemas/registration.py
from pydantic import BaseModel, EmailStr
from typing import Optional


class EmployeeRegistration(BaseModel):
    """Schema untuk registrasi User + Employee sekaligus"""
    
    # User data
    username: str
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    
    # Employee data
    position_id: int
    department_id: int
    hire_date: str
    salary: int
    status: str = "Active"


class EmployeeRegistrationResponse(BaseModel):
    """Response untuk registrasi Employee"""
    message: str
    user_id: int
    employee_id: int
    username: str
    email: str
    full_name: Optional[str]
    position_id: int
    department_id: int
    hire_date: str
    salary: int
    status: str

    class Config:
        from_attributes = True
