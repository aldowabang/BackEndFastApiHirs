# app/schemas/department.py
from pydantic import BaseModel
from typing import Optional


class DepartmentBase(BaseModel):
    """Schema dasar untuk Department"""
    name: str


class DepartmentCreate(DepartmentBase):
    """Schema untuk membuat Department baru"""
    pass


class DepartmentUpdate(BaseModel):
    """Schema untuk update Department"""
    name: Optional[str] = None


class DepartmentResponse(DepartmentBase):
    """Schema untuk response Department"""
    id: int

    class Config:
        from_attributes = True
