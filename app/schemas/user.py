"""
==============================================================================
FILE: schemas/user.py
KEGUNAAN: Mendefinisikan schema validasi request/response untuk User
BERPENGARUH KE:
  - crud.py (UserCreate, UserUpdate digunakan untuk validasi input)
  - endpoints/users.py (UserResponse digunakan untuk format response)
  - schemas/__init__.py (export schema untuk digunakan di file lain)

Schema adalah "kontrak" yang memastikan data yang masuk/keluar sesuai format.
Pydantic akan otomatis memvalidasi dan menolak data yang tidak sesuai.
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
# SCHEMA USER
# ============================================================================

class UserBase(BaseModel):
    """
    Schema dasar untuk User - Field-field yang dipakai bersama
    
    Class ini adalah "template" yang akan di-inherit oleh schema lain.
    Menghindari duplikasi kode dengan menyatukan field yang umum dipakai.
    """
    
    # username: Nama pengguna untuk login
    # - str: wajib string
    # VALIDASI: Pydantic akan error jika bukan string
    username: str
    
    # email: Alamat email user
    # - EmailStr: tipe khusus Pydantic untuk validasi format email
    # VALIDASI: Akan error jika format email tidak valid (contoh: "bukan-email")
    email: EmailStr
    
    # full_name: Nama lengkap user
    # - Optional[str]: boleh string atau None
    # - = None: default value jika tidak diisi
    full_name: Optional[str] = None
    
    # role: Peran user dalam sistem
    # - default="Employee": jika tidak diisi, otomatis "Employee"
    role: str = "Employee"


class UserCreate(UserBase):
    """
    Schema untuk membuat User baru
    
    Inherit dari UserBase + tambahan field password.
    Password hanya diperlukan saat create, tidak untuk update atau response.
    
    DIGUNAKAN OLEH:
    - endpoints/users.py (POST /users)
    - crud.py (create_user)
    
    Contoh request body:
    {
        "username": "johndoe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "password": "rahasia123"
    }
    """
    
    # password: Password plain text (akan di-hash sebelum disimpan)
    # CATATAN: Ini password plain text, HARUS di-hash sebelum simpan ke database!
    password: str


class UserUpdate(BaseModel):
    """
    Schema untuk update User yang sudah ada
    
    Semua field Optional karena user mungkin hanya mau update sebagian data.
    Tidak inherit UserBase karena semua field harus optional.
    
    DIGUNAKAN OLEH:
    - endpoints/users.py (PUT /users/{id})
    - crud.py (update_user)
    
    Contoh request body (update nama saja):
    {
        "full_name": "John Smith"
    }
    """
    
    # Semua field Optional - hanya field yang dikirim yang akan di-update
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[int] = None


class UserResponse(UserBase):
    """
    Schema untuk response User (data yang dikembalikan ke client)
    
    Inherit dari UserBase + tambahan id dan is_active.
    TIDAK menyertakan password untuk keamanan!
    
    DIGUNAKAN OLEH:
    - endpoints/users.py (semua endpoint yang return User)
    
    Contoh response:
    {
        "id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "role": "Employee",
        "is_active": 1
    }
    """
    
    # id: Primary key dari database
    id: int
    
    # is_active: Status aktif user (0 = tidak aktif, 1 = aktif)
    is_active: int

    class Config:
        # from_attributes=True: Mengizinkan konversi dari ORM model ke schema
        # Diperlukan karena response dibuat dari SQLAlchemy model, bukan dict
        from_attributes = True
