"""
FILE: endpoints/departments.py
KEGUNAAN: Endpoint REST API untuk mengelola data Department (departemen)
BERPENGARUH KE: api/v1/__init__.py, crud.py, schemas/department.py

Endpoints:
  GET    /api/v1/departments           → Ambil semua departments
  GET    /api/v1/departments/{id}      → Ambil department by ID  
  POST   /api/v1/departments           → Buat department baru
  PUT    /api/v1/departments/{id}      → Update department
  DELETE /api/v1/departments/{id}      → Hapus department
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from app import crud

# Router untuk endpoint departments
router = APIRouter()


# Dependency untuk mendapatkan sesi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[DepartmentResponse])
def read_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Ambil semua departments"""
    departments = crud.get_departments(db, skip=skip, limit=limit)
    return departments


@router.get("/{department_id}", response_model=DepartmentResponse)
def read_department(department_id: int, db: Session = Depends(get_db)):
    """Ambil department berdasarkan ID"""
    db_department = crud.get_department(db, department_id=department_id)
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department tidak ditemukan")
    return db_department


@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    """Buat department baru"""
    return crud.create_department(db=db, department=department)


@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(department_id: int, department: DepartmentUpdate, db: Session = Depends(get_db)):
    """Update department yang ada"""
    db_department = crud.update_department(db, department_id=department_id, department=department)
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department tidak ditemukan")
    return db_department


@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    """Hapus department"""
    success = crud.delete_department(db, department_id=department_id)
    if not success:
        raise HTTPException(status_code=404, detail="Department tidak ditemukan")
    return None
