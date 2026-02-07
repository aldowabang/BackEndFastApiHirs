"""
==============================================================================
FILE: schemas/department.py
KEGUNAAN: Mendefinisikan schema validasi request/response untuk Department
BERPENGARUH KE:
  - crud.py (DepartmentCreate, DepartmentUpdate digunakan untuk validasi input)
  - endpoints/departments.py (DepartmentResponse digunakan untuk format response)
  - schemas/__init__.py (export schema untuk digunakan di file lain)

Schema memastikan data departemen yang masuk/keluar sesuai format.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# BaseModel: Class dasar Pydantic untuk membuat schema validasi
from pydantic import BaseModel

# Optional: Menandakan field boleh None (opsional)
from typing import Optional


# ============================================================================
# SCHEMA DEPARTMENT
# ============================================================================

class DepartmentBase(BaseModel):
    """
    Schema dasar untuk Department - Field-field yang dipakai bersama
    """
    
    # name: Nama departemen
    # - str: wajib string
    # Contoh: "IT", "Human Resources", "Finance"
    name: str


class DepartmentCreate(DepartmentBase):
    """
    Schema untuk membuat Department baru
    
    Inherit semua field dari DepartmentBase tanpa perubahan.
    
    DIGUNAKAN OLEH:
    - endpoints/departments.py (POST /departments)
    - crud.py (create_department)
    
    Contoh request body:
    {
        "name": "IT"
    }
    """
    pass


class DepartmentUpdate(BaseModel):
    """
    Schema untuk update Department yang sudah ada
    
    DIGUNAKAN OLEH:
    - endpoints/departments.py (PUT /departments/{id})
    - crud.py (update_department)
    
    Contoh request body:
    {
        "name": "Information Technology"
    }
    """
    
    name: Optional[str] = None


class DepartmentResponse(DepartmentBase):
    """
    Schema untuk response Department (data yang dikembalikan ke client)
    
    Inherit dari DepartmentBase + tambahan id.
    
    DIGUNAKAN OLEH:
    - endpoints/departments.py (semua endpoint yang return Department)
    
    Contoh response:
    {
        "id": 1,
        "name": "IT"
    }
    """
    
    # id: Primary key dari database
    id: int

    class Config:
        # from_attributes=True: Mengizinkan konversi dari ORM model ke schema
        from_attributes = True
