"""
FILE: endpoints/positions.py
KEGUNAAN: Endpoint REST API untuk mengelola data Position (jabatan)
BERPENGARUH KE: api/v1/__init__.py, crud.py, schemas/position.py

Endpoints:
  GET    /api/v1/positions           → Ambil semua positions
  GET    /api/v1/positions/{id}      → Ambil position by ID  
  POST   /api/v1/positions           → Buat position baru
  PUT    /api/v1/positions/{id}      → Update position
  DELETE /api/v1/positions/{id}      → Hapus position
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.schemas.position import PositionCreate, PositionUpdate, PositionResponse
from app import crud

# Router untuk endpoint positions
router = APIRouter()


# Dependency untuk mendapatkan sesi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[PositionResponse])
def read_positions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Ambil semua positions"""
    positions = crud.get_positions(db, skip=skip, limit=limit)
    return positions


@router.get("/{position_id}", response_model=PositionResponse)
def read_position(position_id: int, db: Session = Depends(get_db)):
    """Ambil position berdasarkan ID"""
    db_position = crud.get_position(db, position_id=position_id)
    if db_position is None:
        raise HTTPException(status_code=404, detail="Position tidak ditemukan")
    return db_position


@router.post("/", response_model=PositionResponse, status_code=status.HTTP_201_CREATED)
def create_position(position: PositionCreate, db: Session = Depends(get_db)):
    """Buat position baru"""
    return crud.create_position(db=db, position=position)


@router.put("/{position_id}", response_model=PositionResponse)
def update_position(position_id: int, position: PositionUpdate, db: Session = Depends(get_db)):
    """Update position yang ada"""
    db_position = crud.update_position(db, position_id=position_id, position=position)
    if db_position is None:
        raise HTTPException(status_code=404, detail="Position tidak ditemukan")
    return db_position


@router.delete("/{position_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_position(position_id: int, db: Session = Depends(get_db)):
    """Hapus position"""
    success = crud.delete_position(db, position_id=position_id)
    if not success:
        raise HTTPException(status_code=404, detail="Position tidak ditemukan")
    return None
