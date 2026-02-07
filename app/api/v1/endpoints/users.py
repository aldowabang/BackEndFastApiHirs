"""
==============================================================================
FILE: endpoints/users.py
KEGUNAAN: Menyediakan endpoint REST API untuk mengelola data User
BERPENGARUH KE:
  - api/v1/__init__.py (router di-include di sana)
  - crud.py (memanggil fungsi CRUD)
  - schemas/user.py (menggunakan schema untuk validasi)
  - database.py (menggunakan SessionLocal untuk koneksi DB)

Endpoint yang tersedia:
  - GET    /api/v1/users           → Ambil semua users
  - GET    /api/v1/users/{id}      → Ambil user by ID  
  - POST   /api/v1/users           → Buat user baru
  - PUT    /api/v1/users/{id}      → Update user
  - DELETE /api/v1/users/{id}      → Hapus user
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# APIRouter: Membuat router untuk mengelompokkan endpoint
# Depends: Dependency injection untuk menyediakan database session
# HTTPException: Untuk mengembalikan error HTTP (404, 400, dll)
# status: Konstanta HTTP status code (HTTP_201_CREATED, dll)
from fastapi import APIRouter, Depends, HTTPException, status

# Session: Tipe data untuk session database
from sqlalchemy.orm import Session

# List: Tipe untuk return value berupa daftar
from typing import List

# SessionLocal: Factory untuk membuat session database
from app.database import SessionLocal

# Schema untuk validasi request/response
from app.schemas.user import UserCreate, UserUpdate, UserResponse

# Import modul CRUD yang berisi fungsi-fungsi operasi database
from app import crud


# ============================================================================
# INISIALISASI ROUTER
# ============================================================================

# router: Instance APIRouter untuk endpoint users
# Akan di-include di api/v1/__init__.py dengan prefix "/users"
router = APIRouter()


# ============================================================================
# DATABASE DEPENDENCY
# ============================================================================

def get_db():
    """
    Dependency untuk mendapatkan session database
    
    Fungsi ini dipanggil setiap kali ada request ke endpoint.
    Menggunakan pattern "dependency injection" dari FastAPI.
    
    Cara kerja:
    1. Buat session database baru (SessionLocal())
    2. Berikan session ke endpoint (yield db)
    3. Setelah request selesai, tutup session (db.close())
    
    'yield' memastikan session ditutup meskipun ada error.
    """
    # Buat session database baru
    db = SessionLocal()
    try:
        # Berikan session ke endpoint yang membutuhkan
        yield db
    finally:
        # Pastikan session ditutup setelah selesai
        db.close()


# ============================================================================
# ENDPOINT: GET ALL USERS
# ============================================================================

@router.get("/", response_model=List[UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Ambil semua users dengan pagination
    
    URL: GET /api/v1/users
    URL: GET /api/v1/users?skip=0&limit=10
    
    Parameter Query:
        skip (int): Jumlah data yang dilewati (default: 0)
        limit (int): Maksimal data yang diambil (default: 100)
    
    Response: List[UserResponse]
        Daftar user dalam format JSON array
    
    Contoh response:
    [
        {"id": 1, "username": "john", "email": "john@example.com", ...},
        {"id": 2, "username": "jane", "email": "jane@example.com", ...}
    ]
    """
    # Panggil fungsi CRUD untuk mengambil data dari database
    users = crud.get_users(db, skip=skip, limit=limit)
    return users


# ============================================================================
# ENDPOINT: GET USER BY ID
# ============================================================================

@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    """
    Ambil user berdasarkan ID
    
    URL: GET /api/v1/users/{user_id}
    Contoh: GET /api/v1/users/1
    
    Parameter Path:
        user_id (int): ID user yang dicari
    
    Response: UserResponse
        Data user jika ditemukan
    
    Error:
        404 Not Found - Jika user tidak ditemukan
    """
    # Panggil fungsi CRUD untuk mencari user
    db_user = crud.get_user(db, user_id=user_id)
    
    # Jika tidak ditemukan, kembalikan error 404
    if db_user is None:
        raise HTTPException(status_code=404, detail="User tidak ditemukan")
    
    return db_user


# ============================================================================
# ENDPOINT: CREATE USER
# ============================================================================

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Buat user baru
    
    URL: POST /api/v1/users
    
    Request Body: UserCreate
        {
            "username": "johndoe",
            "email": "john@example.com",
            "password": "rahasia123",
            "full_name": "John Doe"  (opsional)
        }
    
    Response: UserResponse
        Data user yang baru dibuat (dengan id)
    
    Error:
        400 Bad Request - Jika email atau username sudah terdaftar
    """
    # Cek apakah email sudah digunakan
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")
    
    # Cek apakah username sudah digunakan
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username sudah terdaftar")
    
    # Jika validasi OK, buat user baru
    return crud.create_user(db=db, user=user)


# ============================================================================
# ENDPOINT: UPDATE USER
# ============================================================================

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    """
    Update user yang sudah ada
    
    URL: PUT /api/v1/users/{user_id}
    Contoh: PUT /api/v1/users/1
    
    Parameter Path:
        user_id (int): ID user yang akan di-update
    
    Request Body: UserUpdate (partial - hanya field yang ingin diubah)
        {
            "full_name": "John Smith"
        }
    
    Response: UserResponse
        Data user setelah di-update
    
    Error:
        404 Not Found - Jika user tidak ditemukan
    """
    # Panggil fungsi CRUD untuk update
    db_user = crud.update_user(db, user_id=user_id, user=user)
    
    if db_user is None:
        raise HTTPException(status_code=404, detail="User tidak ditemukan")
    
    return db_user


# ============================================================================
# ENDPOINT: DELETE USER
# ============================================================================

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """
    Hapus user
    
    URL: DELETE /api/v1/users/{user_id}
    Contoh: DELETE /api/v1/users/1
    
    Parameter Path:
        user_id (int): ID user yang akan dihapus
    
    Response: 204 No Content
        Tidak ada body response (hanya status code)
    
    Error:
        404 Not Found - Jika user tidak ditemukan
    """
    # Panggil fungsi CRUD untuk hapus
    success = crud.delete_user(db, user_id=user_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="User tidak ditemukan")
    
    # Return None untuk response 204 No Content
    return None
