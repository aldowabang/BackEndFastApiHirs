"""
==============================================================================
FILE: config.py
KEGUNAAN: Menyimpan semua konfigurasi aplikasi dalam satu tempat
BERPENGARUH KE:
  - main.py (mengambil APP_NAME, APP_VERSION untuk inisialisasi FastAPI)
  - File-file lain yang membutuhkan konfigurasi (SECRET_KEY, dll)

File ini menggunakan Pydantic Settings untuk:
1. Memvalidasi tipe data konfigurasi
2. Memuat nilai dari file .env
3. Menyediakan nilai default jika tidak ada di .env
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# os: Untuk mengakses variabel environment
import os

# BaseSettings: Class dari Pydantic untuk membuat konfigurasi
# Secara otomatis membaca nilai dari environment variables dan .env file
from pydantic_settings import BaseSettings

# load_dotenv: Memuat variabel dari file .env
from dotenv import load_dotenv


# ============================================================================
# MEMUAT ENVIRONMENT VARIABLES
# ============================================================================

# Memuat file .env ke environment
# File .env berisi nilai-nilai rahasia yang tidak boleh di-commit ke git
# BERPENGARUH KE: file .env di root folder
load_dotenv()


# ============================================================================
# CLASS KONFIGURASI
# ============================================================================

class Settings(BaseSettings):
    """
    Konfigurasi global aplikasi HRIS API
    
    Semua pengaturan aplikasi dikumpulkan di sini agar:
    1. Mudah dikelola dalam satu tempat
    2. Mudah diubah tanpa mengedit banyak file
    3. Nilai rahasia bisa disimpan di .env (tidak di-hardcode)
    
    DIGUNAKAN OLEH:
    - main.py (APP_NAME, APP_VERSION)
    - Semua file yang butuh konfigurasi
    """
    
    # ========================================================================
    # INFORMASI APLIKASI
    # ========================================================================
    
    # APP_NAME: Nama aplikasi yang ditampilkan di Swagger UI
    # Nilai bisa diubah melalui environment variable APP_NAME
    # DIGUNAKAN OLEH: main.py (title parameter)
    APP_NAME: str = "HRIS API"
    
    # APP_VERSION: Versi aplikasi saat ini
    # Format: MAJOR.MINOR.PATCH (Semantic Versioning)
    # DIGUNAKAN OLEH: main.py (version parameter, response root endpoint)
    APP_VERSION: str = "1.0.0"
    
    # DEBUG: Mode debug aplikasi
    # True = tampilkan error detail (untuk development)
    # False = sembunyikan error detail (untuk production)
    DEBUG: bool = True
    
    
    # ========================================================================
    # KONFIGURASI DATABASE
    # ========================================================================
    
    # DATABASE_URL: String koneksi ke database PostgreSQL
    # Format: postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME
    #
    # Nilai diambil dari:
    # 1. Environment variable DATABASE_URL (prioritas utama)
    # 2. File .env
    # 3. Nilai default jika keduanya tidak ada
    #
    # BERPENGARUH KE: database.py (SQLALCHEMY_DATABASE_URL)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/db")
    
    
    # ========================================================================
    # KONFIGURASI KEAMANAN (untuk implementasi autentikasi nanti)
    # ========================================================================
    
    # SECRET_KEY: Kunci rahasia untuk enkripsi JWT token
    # PENTING: Ganti dengan nilai yang kuat dan rahasia di production!
    # Gunakan: openssl rand -hex 32 untuk generate
    #
    # AKAN DIGUNAKAN OLEH: sistem autentikasi (belum diimplementasi)
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here")
    
    # ALGORITHM: Algoritma yang digunakan untuk enkripsi JWT
    # HS256 = HMAC dengan SHA-256 (standar dan aman)
    #
    # AKAN DIGUNAKAN OLEH: sistem autentikasi JWT
    ALGORITHM: str = "HS256"
    
    # ACCESS_TOKEN_EXPIRE_MINUTES: Berapa lama access token berlaku (dalam menit)
    # Setelah expired, user harus login ulang
    #
    # AKAN DIGUNAKAN OLEH: sistem autentikasi JWT
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    
    # ========================================================================
    # KONFIGURASI PYDANTIC
    # ========================================================================
    
    class Config:
        # env_file: Path ke file .env yang akan dibaca
        env_file = ".env"
        
        # case_sensitive: Nama variabel case-sensitive (APP_NAME ≠ app_name)
        case_sensitive = True


# ============================================================================
# INSTANCE KONFIGURASI
# ============================================================================

# settings: Instance dari class Settings yang digunakan di seluruh aplikasi
# 
# Cara penggunaan di file lain:
#   from app.core.config import settings
#   print(settings.APP_NAME)
#   print(settings.DATABASE_URL)
#
# DIGUNAKAN OLEH:
# - main.py (settings.APP_NAME, settings.APP_VERSION)
# - File-file lain yang membutuhkan akses ke konfigurasi
settings = Settings()
