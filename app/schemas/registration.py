"""
==============================================================================
FILE: schemas/registration.py
KEGUNAAN: Schema untuk registrasi User + Employee sekaligus dalam satu request
BERPENGARUH KE:
  - endpoints/registration.py (digunakan untuk endpoint registrasi)

Schema ini berbeda dari schema user/employee karena menggabungkan
data user dan employee dalam satu request registrasi.
Memudahkan proses onboarding karyawan baru.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# BaseModel: Class dasar Pydantic untuk membuat schema validasi
from pydantic import BaseModel, EmailStr

# Optional: Menandakan field boleh None (opsional)
from typing import Optional


# ============================================================================
# SCHEMA REGISTRATION
# ============================================================================

class EmployeeRegistration(BaseModel):
    """
    Schema untuk registrasi User + Employee sekaligus
    
    Menggabungkan data user (akun) dan employee (kepegawaian) dalam satu request.
    Lebih praktis daripada harus registrasi user dulu, baru buat employee.
    
    DIGUNAKAN OLEH:
    - endpoints/registration.py (POST /register/employee)
    
    Contoh request body:
    {
        "username": "johndoe",
        "email": "john@example.com",
        "password": "rahasia123",
        "full_name": "John Doe",
        "position_id": 1,
        "department_id": 2,
        "hire_date": "2024-01-15",
        "salary": 5000000,
        "status": "Active"
    }
    """
    
    # ========================================================================
    # DATA USER (untuk tabel users)
    # ========================================================================
    
    # username: Nama pengguna untuk login
    username: str
    
    # email: Alamat email (format akan divalidasi oleh EmailStr)
    email: EmailStr
    
    # password: Password plain text (akan di-hash sebelum disimpan)
    password: str
    
    # full_name: Nama lengkap (opsional)
    full_name: Optional[str] = None
    
    # ========================================================================
    # DATA EMPLOYEE (untuk tabel employees)
    # ========================================================================
    
    # position_id: ID jabatan di tabel positions
    # RELASI KE: tabel positions (harus valid/ada di database)
    position_id: int
    
    # department_id: ID departemen di tabel departments
    # RELASI KE: tabel departments (harus valid/ada di database)
    department_id: int
    
    # hire_date: Tanggal mulai bekerja (format: "YYYY-MM-DD")
    hire_date: str
    
    # salary: Gaji dalam Rupiah
    salary: int
    
    # status: Status kepegawaian (default: "Active")
    status: str = "Active"


class EmployeeRegistrationResponse(BaseModel):
    """
    Response setelah registrasi Employee berhasil
    
    Mengembalikan semua data yang berhasil dibuat beserta pesan sukses.
    
    DIGUNAKAN OLEH:
    - endpoints/registration.py (response POST /register/employee)
    
    Contoh response:
    {
        "message": "Employee berhasil didaftarkan!",
        "user_id": 1,
        "employee_id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "position_id": 1,
        "department_id": 2,
        "hire_date": "2024-01-15",
        "salary": 5000000,
        "status": "Active"
    }
    """
    
    # Pesan sukses
    message: str
    
    # ID yang dihasilkan dari database
    user_id: int        # ID user yang baru dibuat
    employee_id: int    # ID employee yang baru dibuat
    
    # Data user
    username: str
    email: str
    full_name: Optional[str]
    
    # Data employee
    position_id: int
    department_id: int
    hire_date: str
    salary: int
    status: str

    class Config:
        # from_attributes=True: Mengizinkan konversi dari ORM model
        from_attributes = True
