# app/schemas/employee.py
from pydantic import BaseModel
from typing import Optional


class EmployeeBase(BaseModel):
    """Schema dasar untuk Employee"""
    user_id: int
    position_id: int
    department_id: int
    hire_date: str
    salary: int
    status: str = "Active"


class EmployeeCreate(EmployeeBase):
    """Schema untuk membuat Employee baru"""
    pass


class EmployeeUpdate(BaseModel):
    """Schema untuk update Employee"""
    position_id: Optional[int] = None
    department_id: Optional[int] = None
    salary: Optional[int] = None
    status: Optional[str] = None


class EmployeeResponse(EmployeeBase):
    """Schema untuk response Employee"""
    id: int

    class Config:
        from_attributes = True
