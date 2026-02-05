# app/crud.py
from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.user import User
from app.models.employee import Employee
from app.models.position import Position
from app.models.department import Department
from app.schemas import (
    UserCreate, UserUpdate,
    EmployeeCreate, EmployeeUpdate,
    PositionCreate, PositionUpdate,
    DepartmentCreate, DepartmentUpdate
)


# =====================
# USER CRUD Operations
# =====================

def get_user(db: Session, user_id: int) -> Optional[User]:
    """Ambil user berdasarkan ID"""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Ambil user berdasarkan email"""
    return db.query(User).filter(User.email == email).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Ambil user berdasarkan username"""
    return db.query(User).filter(User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Ambil semua user dengan pagination"""
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> User:
    """Buat user baru"""
    # Catatan: hash password harus dilakukan sebelum memanggil fungsi ini
    hashed_password = user.password  # Ganti dengan hashing yang sebenarnya
    db_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user: UserUpdate) -> Optional[User]:
    """Update user yang ada"""
    db_user = get_user(db, user_id)
    if db_user:
        update_data = user.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """Hapus user"""
    db_user = get_user(db, user_id)
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False


# ========================
# EMPLOYEE CRUD Operations
# ========================

def get_employee(db: Session, employee_id: int) -> Optional[Employee]:
    """Ambil employee berdasarkan ID"""
    return db.query(Employee).filter(Employee.id == employee_id).first()


def get_employee_by_user_id(db: Session, user_id: int) -> Optional[Employee]:
    """Ambil employee berdasarkan user_id"""
    return db.query(Employee).filter(Employee.user_id == user_id).first()


def get_employees(db: Session, skip: int = 0, limit: int = 100) -> List[Employee]:
    """Ambil semua employee dengan pagination"""
    return db.query(Employee).offset(skip).limit(limit).all()


def create_employee(db: Session, employee: EmployeeCreate) -> Employee:
    """Buat employee baru"""
    db_employee = Employee(**employee.model_dump())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def update_employee(db: Session, employee_id: int, employee: EmployeeUpdate) -> Optional[Employee]:
    """Update employee yang ada"""
    db_employee = get_employee(db, employee_id)
    if db_employee:
        update_data = employee.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_employee, key, value)
        db.commit()
        db.refresh(db_employee)
    return db_employee


def delete_employee(db: Session, employee_id: int) -> bool:
    """Hapus employee"""
    db_employee = get_employee(db, employee_id)
    if db_employee:
        db.delete(db_employee)
        db.commit()
        return True
    return False


# ========================
# POSITION CRUD Operations
# ========================

def get_position(db: Session, position_id: int) -> Optional[Position]:
    """Ambil position berdasarkan ID"""
    return db.query(Position).filter(Position.id == position_id).first()


def get_positions(db: Session, skip: int = 0, limit: int = 100) -> List[Position]:
    """Ambil semua position dengan pagination"""
    return db.query(Position).offset(skip).limit(limit).all()


def create_position(db: Session, position: PositionCreate) -> Position:
    """Buat position baru"""
    db_position = Position(**position.model_dump())
    db.add(db_position)
    db.commit()
    db.refresh(db_position)
    return db_position


def update_position(db: Session, position_id: int, position: PositionUpdate) -> Optional[Position]:
    """Update position yang ada"""
    db_position = get_position(db, position_id)
    if db_position:
        update_data = position.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_position, key, value)
        db.commit()
        db.refresh(db_position)
    return db_position


def delete_position(db: Session, position_id: int) -> bool:
    """Hapus position"""
    db_position = get_position(db, position_id)
    if db_position:
        db.delete(db_position)
        db.commit()
        return True
    return False


# ==========================
# DEPARTMENT CRUD Operations
# ==========================

def get_department(db: Session, department_id: int) -> Optional[Department]:
    """Ambil department berdasarkan ID"""
    return db.query(Department).filter(Department.id == department_id).first()


def get_departments(db: Session, skip: int = 0, limit: int = 100) -> List[Department]:
    """Ambil semua department dengan pagination"""
    return db.query(Department).offset(skip).limit(limit).all()


def create_department(db: Session, department: DepartmentCreate) -> Department:
    """Buat department baru"""
    db_department = Department(**department.model_dump())
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department


def update_department(db: Session, department_id: int, department: DepartmentUpdate) -> Optional[Department]:
    """Update department yang ada"""
    db_department = get_department(db, department_id)
    if db_department:
        update_data = department.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_department, key, value)
        db.commit()
        db.refresh(db_department)
    return db_department


def delete_department(db: Session, department_id: int) -> bool:
    """Hapus department"""
    db_department = get_department(db, department_id)
    if db_department:
        db.delete(db_department)
        db.commit()
        return True
    return False
