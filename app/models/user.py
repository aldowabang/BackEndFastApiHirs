"""
==============================================================================
FILE: models/user.py
KEGUNAAN: Mendefinisikan struktur tabel 'users' di database
BERPENGARUH KE:
  - database.py (Base digunakan sebagai parent class)
  - schemas/user.py (struktur mirip dengan model ini)
  - crud.py (model User digunakan untuk operasi database)
  - endpoints/users.py (menggunakan model secara tidak langsung via crud)
  - models/employee.py (Employee memiliki relasi ke User)

Model ini merepresentasikan pengguna sistem HRIS.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# Column: Mendefinisikan kolom tabel
# Integer: Tipe data integer (angka bulat)
# String: Tipe data string (teks)
from sqlalchemy import Column, Integer, String

# relationship: Mendefinisikan relasi antar tabel (One-to-One, One-to-Many)
from sqlalchemy.orm import relationship

# Base: Class dasar untuk semua model ORM
# Semua model harus inherit dari Base agar dikenali SQLAlchemy
from app.database import Base


# ============================================================================
# MODEL USER
# ============================================================================

class User(Base):
    """
    Model User - Merepresentasikan tabel 'users' di database
    
    Tabel ini menyimpan data akun pengguna sistem HRIS.
    Setiap user bisa memiliki satu data Employee (One-to-One relationship).
    
    RELASI:
    - User (1) <---> (1) Employee : Satu user punya satu data employee
    """

    # __tablename__: Nama tabel di database
    # Harus unik dan biasanya menggunakan plural (users, bukan user)
    __tablename__ = "users"

    # ========================================================================
    # KOLOM-KOLOM TABEL
    # ========================================================================
    
    # id: Primary key - identifikasi unik setiap user
    # - Integer: tipe data angka bulat
    # - primary_key=True: menjadi primary key tabel
    # - index=True: membuat index untuk pencarian cepat
    id = Column(Integer, primary_key=True, index=True)
    
    # username: Nama pengguna untuk login
    # - String: tipe data teks
    # - unique=True: tidak boleh ada username yang sama
    # - index=True: membuat index untuk pencarian cepat
    # - nullable=False: wajib diisi (tidak boleh NULL)
    username = Column(String, unique=True, index=True, nullable=False)
    
    # email: Alamat email user
    # - unique=True: tidak boleh ada email yang sama
    # - nullable=False: wajib diisi
    # DIGUNAKAN UNTUK: verifikasi, notifikasi, lupa password
    email = Column(String, unique=True, index=True, nullable=False)
    
    # full_name: Nama lengkap user
    # - nullable=True: boleh kosong (opsional)
    full_name = Column(String, nullable=True)
    
    # hashed_password: Password yang sudah di-hash
    # - nullable=False: wajib diisi
    # CATATAN: Jangan simpan password plain text! Harus di-hash dulu
    hashed_password = Column(String, nullable=False)
    
    # is_active: Status aktif user
    # - 0 = tidak aktif (belum verifikasi atau dinonaktifkan)
    # - 1 = aktif (bisa login)
    # - default=0: user baru defaultnya tidak aktif
    is_active = Column(Integer, default=0)
    
    # role: Peran/jabatan user dalam sistem
    # - "Employee": karyawan biasa
    # - "Admin": administrator dengan akses penuh
    # - "HR": Human Resource dengan akses khusus
    # - default="Employee": user baru defaultnya Employee
    role = Column(String, default="Employee")

    # ========================================================================
    # RELASI DENGAN MODEL LAIN
    # ========================================================================
    
    # employee_rel: Relasi One-to-One dengan tabel Employee
    #
    # Parameter:
    # - "Employee": nama model yang direlasikan
    # - back_populates="user": nama atribut di model Employee yang menunjuk balik
    # - uselist=False: One-to-One (bukan One-to-Many), jadi hasilnya 1 object bukan list
    #
    # Cara akses:
    #   user = db.query(User).first()
    #   print(user.employee_rel.salary)  # Akses data employee dari user
    #
    # BERPENGARUH KE: models/employee.py (harus punya atribut 'user' yang back_populates)
    employee_rel = relationship("Employee", back_populates="user", uselist=False)

