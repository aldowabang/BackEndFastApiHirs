"""
==============================================================================
FILE: database.py
KEGUNAAN: Mengatur koneksi dan konfigurasi database PostgreSQL
BERPENGARUH KE:
  - main.py (menggunakan engine dan Base untuk create_all)
  - crud.py (menggunakan Session untuk query database)
  - Semua file di endpoints/ (menggunakan SessionLocal untuk get_db)
  - Semua file di models/ (menggunakan Base sebagai parent class)

File ini adalah "jembatan" antara aplikasi Python dengan database PostgreSQL.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# os: Untuk mengakses variabel environment (DATABASE_URL)
import os

# create_engine: Membuat koneksi ke database
# Engine adalah "pool" koneksi yang mengelola banyak koneksi sekaligus
from sqlalchemy import create_engine

# declarative_base: Membuat base class untuk model ORM
# Semua model (User, Employee, dll) akan inherit dari Base
from sqlalchemy.ext.declarative import declarative_base

# sessionmaker: Factory untuk membuat session database
# Session digunakan untuk melakukan query dan transaksi
from sqlalchemy.orm import sessionmaker

# load_dotenv: Memuat variabel dari file .env ke environment
from dotenv import load_dotenv


# ============================================================================
# KONFIGURASI ENVIRONMENT
# ============================================================================

# Memuat variabel dari file .env ke os.environ
# Contoh isi .env:
#   DATABASE_URL=postgresql://user:password@localhost:5432/database_name
# BERPENGARUH KE: file .env di root folder
load_dotenv()


# ============================================================================
# DATABASE URL
# ============================================================================

# SQLALCHEMY_DATABASE_URL: String koneksi ke database PostgreSQL
# Format: postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME
# Contoh: postgresql://hris_user:secret123@localhost:5432/hris_db
#
# Komponen URL:
# - postgresql://  → Jenis database (PostgreSQL)
# - USERNAME       → Username database
# - PASSWORD       → Password database
# - HOST           → Alamat server database (localhost atau IP)
# - PORT           → Port PostgreSQL (default: 5432)
# - DATABASE_NAME  → Nama database yang digunakan
#
# BERPENGARUH KE: file .env (nilai diambil dari sana)
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")


# ============================================================================
# ENGINE (KONEKSI DATABASE)
# ============================================================================

# engine: Object SQLAlchemy yang mengelola koneksi ke database
#
# Fungsi engine:
# 1. Membuat pool koneksi (banyak koneksi yang bisa dipakai bersamaan)
# 2. Mengeksekusi SQL query ke database
# 3. Mengelola transaksi database
#
# DIGUNAKAN OLEH:
# - main.py (Base.metadata.create_all(bind=engine) - membuat tabel)
# - SessionLocal (terhubung ke engine untuk menjalankan query)
engine = create_engine(SQLALCHEMY_DATABASE_URL)


# ============================================================================
# SESSION FACTORY
# ============================================================================

# SessionLocal: Factory (pabrik) untuk membuat session database
#
# Session adalah "pekerja" yang melakukan operasi database:
# - Query data (SELECT)
# - Insert data baru
# - Update data
# - Delete data
# - Commit/rollback transaksi
#
# Parameter:
# - autocommit=False: Perubahan tidak otomatis disimpan, harus panggil commit()
# - autoflush=False: Query tidak otomatis di-flush ke database
# - bind=engine: Session terhubung ke engine yang sudah dibuat
#
# DIGUNAKAN OLEH:
# - Semua file di endpoints/ melalui fungsi get_db()
# - crud.py untuk operasi database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# ============================================================================
# BASE CLASS UNTUK MODEL
# ============================================================================

# Base: Class dasar yang akan diinherit oleh semua model ORM
#
# Contoh penggunaan di models/:
#   class User(Base):
#       __tablename__ = "users"
#       id = Column(Integer, primary_key=True)
#       ...
#
# Fungsi Base:
# 1. Menyediakan metadata untuk SQLAlchemy
# 2. Memungkinkan create_all() mengetahui semua model yang ada
# 3. Menyediakan fitur ORM seperti relationship, foreign key, dll
#
# DIGUNAKAN OLEH:
# - Semua file di models/ (User, Employee, Position, Department inherit dari Base)
# - main.py (Base.metadata.create_all() untuk membuat tabel)
Base = declarative_base()
