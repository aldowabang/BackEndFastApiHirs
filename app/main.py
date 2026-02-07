"""
==============================================================================
FILE: main.py
KEGUNAAN: File utama (entry point) aplikasi FastAPI
BERPENGARUH KE: Semua file dalam proyek - ini adalah titik awal aplikasi

File ini adalah "otak" dari aplikasi yang:
1. Menginisialisasi aplikasi FastAPI
2. Membuat tabel database
3. Mendaftarkan semua router/endpoint
4. Menyediakan endpoint dasar (root dan health check)
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY & MODULE
# ============================================================================

# FastAPI: Framework utama untuk membuat REST API
from fastapi import FastAPI

# engine: Object koneksi ke database PostgreSQL (dari database.py)
# Base: Class dasar untuk semua model ORM (dari database.py)
from app.database import engine, Base

# models: Import semua model database (User, Employee, Position, Department)
# Dibutuhkan agar SQLAlchemy mengenali model saat create_all()
from app import models

# api_v1_router: Router yang berisi semua endpoint API versi 1
# Berisi endpoint: /users, /employees, /positions, /departments, /register
from app.api.v1 import router as api_v1_router

# settings: Object konfigurasi aplikasi (nama, versi, database URL, dll)
# Diambil dari file config.py
from app.core.config import settings


# ============================================================================
# INISIALISASI DATABASE
# ============================================================================

# create_all(): Membuat semua tabel di database berdasarkan model yang didefinisikan
# - Membaca semua class yang inherit dari Base (User, Employee, Position, Department)
# - Membuat tabel jika belum ada di database
# - Tidak akan mengubah tabel yang sudah ada (tidak menghapus data)
# BERPENGARUH KE: models/user.py, models/employee.py, models/position.py, models/department.py
Base.metadata.create_all(bind=engine)


# ============================================================================
# INISIALISASI APLIKASI FASTAPI
# ============================================================================

# app: Instance utama aplikasi FastAPI
# Semua konfigurasi dan endpoint didaftarkan ke object ini
app = FastAPI(
    # title: Nama aplikasi yang ditampilkan di dokumentasi Swagger
    # Diambil dari settings.APP_NAME (default: "HRIS API")
    title=settings.APP_NAME,
    
    # version: Versi API yang ditampilkan di dokumentasi
    # Diambil dari settings.APP_VERSION (default: "1.0.0")
    version=settings.APP_VERSION,
    
    # description: Deskripsi aplikasi untuk dokumentasi
    description="HRIS (Human Resource Information System) API",
    
    # docs_url: URL untuk akses Swagger UI (dokumentasi interaktif)
    # Akses di: http://localhost:8000/docs
    docs_url="/docs",
    
    # redoc_url: URL untuk akses ReDoc (dokumentasi alternatif)
    # Akses di: http://localhost:8000/redoc
    redoc_url="/redoc"
)


# ============================================================================
# MENDAFTARKAN ROUTER API
# ============================================================================

# include_router(): Mendaftarkan semua endpoint dari api_v1_router
# api_v1_router sudah memiliki prefix "/api/v1"
# Setelah ini, endpoint yang tersedia:
# - /api/v1/users (CRUD user)
# - /api/v1/employees (CRUD employee)
# - /api/v1/positions (CRUD position)
# - /api/v1/departments (CRUD department)
# - /api/v1/register/employee (registrasi karyawan baru)
# BERPENGARUH KE: api/v1/__init__.py, dan semua file di api/v1/endpoints/
app.include_router(api_v1_router)


# ============================================================================
# ENDPOINT ROOT & HEALTH CHECK
# ============================================================================

@app.get("/", tags=["Root"])
def read_root():
    """
    Root Endpoint - Menampilkan pesan selamat datang
    
    URL: GET /
    Response: JSON dengan pesan selamat datang, versi API, dan link dokumentasi
    
    Contoh Response:
    {
        "message": "Selamat datang di HRIS API!",
        "version": "1.0.0",
        "docs": "/docs"
    }
    """
    return {
        "message": "Selamat datang di HRIS API!",
        "version": settings.APP_VERSION,  # Diambil dari config.py
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """
    Health Check Endpoint - Mengecek apakah server berjalan dengan baik
    
    URL: GET /health
    Response: {"status": "healthy"}
    
    Digunakan untuk:
    - Monitoring server
    - Load balancer health check
    - Docker health check
    """
    return {"status": "healthy"}