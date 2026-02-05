# app/schemas/position.py
from pydantic import BaseModel
from typing import Optional


class PositionBase(BaseModel):
    """Schema dasar untuk Position"""
    title: str
    description: Optional[str] = None


class PositionCreate(PositionBase):
    """Schema untuk membuat Position baru"""
    pass


class PositionUpdate(BaseModel):
    """Schema untuk update Position"""
    title: Optional[str] = None
    description: Optional[str] = None


class PositionResponse(PositionBase):
    """Schema untuk response Position"""
    id: int

    class Config:
        from_attributes = True
