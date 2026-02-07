"""
FILE: endpoints/employees.py
KEGUNAAN: Endpoint REST API untuk mengelola data Employee (kepegawaian)
BERPENGARUH KE: api/v1/__init__.py, crud.py, schemas/employee.py

Endpoints:
  GET    /api/v1/employees           → Ambil semua employees
  GET    /api/v1/employees/{id}      → Ambil employee by ID  
  POST   /api/v1/employees           → Buat employee baru
  PUT    /api/v1/employees/{id}      → Update employee
  DELETE /api/v1/employees/{id}      → Hapus employee
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app import crud

# Router untuk endpoint employees
router = APIRouter()


# Dependency untuk mendapatkan sesi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[EmployeeResponse])
def read_employees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Ambil semua employees"""
    employees = crud.get_employees(db, skip=skip, limit=limit)
    return employees


@router.get("/{employee_id}", response_model=EmployeeResponse)
def read_employee(employee_id: int, db: Session = Depends(get_db)):
    """Ambil employee berdasarkan ID"""
    db_employee = crud.get_employee(db, employee_id=employee_id)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee tidak ditemukan")
    return db_employee


@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    """Buat employee baru"""
    # Cek apakah user_id sudah memiliki employee
    db_employee = crud.get_employee_by_user_id(db, user_id=employee.user_id)
    if db_employee:
        raise HTTPException(status_code=400, detail="User ini sudah memiliki data employee")
    
    return crud.create_employee(db=db, employee=employee)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: EmployeeUpdate, db: Session = Depends(get_db)):
    """Update employee yang ada"""
    db_employee = crud.update_employee(db, employee_id=employee_id, employee=employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee tidak ditemukan")
    return db_employee


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    """Hapus employee"""
    success = crud.delete_employee(db, employee_id=employee_id)
    if not success:
        raise HTTPException(status_code=404, detail="Employee tidak ditemukan")
    return None
