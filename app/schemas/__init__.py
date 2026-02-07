"""
FILE: schemas/__init__.py
KEGUNAAN: Export semua schema agar mudah diimport dari satu tempat
BERPENGARUH KE: crud.py, semua file di endpoints/

Contoh penggunaan:
    from app.schemas import UserCreate, EmployeeCreate
"""

# Schema untuk User (akun pengguna)
from app.schemas.user import UserCreate, UserUpdate, UserResponse, UserBase

# Schema untuk Employee (data kepegawaian)
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse, EmployeeBase

# Schema untuk Position (jabatan)
from app.schemas.position import PositionCreate, PositionUpdate, PositionResponse, PositionBase

# Schema untuk Department (departemen)
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentResponse, DepartmentBase
