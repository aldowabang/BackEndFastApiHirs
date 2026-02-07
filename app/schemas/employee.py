"""
==============================================================================
FILE: schemas/employee.py
KEGUNAAN: Mendefinisikan schema validasi request/response untuk Employee
BERPENGARUH KE:
  - crud.py (EmployeeCreate, EmployeeUpdate digunakan untuk validasi input)
  - endpoints/employees.py (EmployeeResponse digunakan untuk format response)
  - schemas/__init__.py (export schema untuk digunakan di file lain)

Schema memastikan data kepegawaian yang masuk/keluar sesuai format.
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
# SCHEMA EMPLOYEE
# ============================================================================

class EmployeeBase(BaseModel):
    """
    Schema dasar untuk Employee - Field-field yang dipakai bersama
    
    Berisi semua informasi kepegawaian yang diperlukan.
    """
    
    # user_id: ID user yang terhubung dengan employee ini
    # - int: harus angka bulat
    # RELASI KE: tabel users (harus valid/ada di database)
    user_id: int
    
    # position_id: ID jabatan karyawan
    # RELASI KE: tabel positions (harus valid/ada di database)
    position_id: int
    
    # department_id: ID departemen karyawan
    # RELASI KE: tabel departments (harus valid/ada di database)
    department_id: int
    
    # hire_date: Tanggal mulai bekerja
    # - Format string: "YYYY-MM-DD", contoh: "2024-01-15"
    hire_date: str
    
    # salary: Gaji karyawan dalam Rupiah
    # - int: angka bulat, contoh: 5000000
    salary: int
    
    # status: Status kepegawaian
    # - "Active": aktif bekerja
    # - "Inactive": tidak aktif
    # - "On Leave": sedang cuti
    # - default="Active"
    status: str = "Active"


class EmployeeCreate(EmployeeBase):
    """
    Schema untuk membuat Employee baru
    
    Inherit semua field dari EmployeeBase tanpa perubahan.
    'pass' berarti tidak ada field tambahan.
    
    DIGUNAKAN OLEH:
    - endpoints/employees.py (POST /employees)
    - crud.py (create_employee)
    
    Contoh request body:
    {
        "user_id": 1,
        "position_id": 2,
        "department_id": 1,
        "hire_date": "2024-01-15",
        "salary": 5000000,
        "status": "Active"
    }
    """
    pass


class EmployeeUpdate(BaseModel):
    """
    Schema untuk update Employee yang sudah ada
    
    Semua field Optional karena mungkin hanya update sebagian.
    user_id dan hire_date tidak bisa diupdate (data permanen).
    
    DIGUNAKAN OLEH:
    - endpoints/employees.py (PUT /employees/{id})
    - crud.py (update_employee)
    
    Contoh request body (update gaji saja):
    {
        "salary": 6000000
    }
    """
    
    # Field yang bisa diupdate (opsional)
    position_id: Optional[int] = None      # Pindah jabatan
    department_id: Optional[int] = None    # Pindah departemen
    salary: Optional[int] = None           # Naik/turun gaji
    status: Optional[str] = None           # Ubah status


class EmployeeResponse(EmployeeBase):
    """
    Schema untuk response Employee (data yang dikembalikan ke client)
    
    Inherit dari EmployeeBase + tambahan id.
    
    DIGUNAKAN OLEH:
    - endpoints/employees.py (semua endpoint yang return Employee)
    
    Contoh response:
    {
        "id": 1,
        "user_id": 1,
        "position_id": 2,
        "department_id": 1,
        "hire_date": "2024-01-15",
        "salary": 5000000,
        "status": "Active"
    }
    """
    
    # id: Primary key dari database
    id: int

    class Config:
        # from_attributes=True: Mengizinkan konversi dari ORM model ke schema
        from_attributes = True
