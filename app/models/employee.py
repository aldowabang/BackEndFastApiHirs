"""
==============================================================================
FILE: models/employee.py
KEGUNAAN: Mendefinisikan struktur tabel 'employees' di database
BERPENGARUH KE:
  - database.py (Base digunakan sebagai parent class)
  - schemas/employee.py (struktur mirip dengan model ini)
  - crud.py (model Employee digunakan untuk operasi database)
  - endpoints/employees.py (menggunakan model secara tidak langsung via crud)
  - models/user.py (Employee memiliki relasi ke User)
  - models/position.py (Employee memiliki relasi ke Position)
  - models/department.py (Employee memiliki relasi ke Department)

Model ini merepresentasikan data karyawan dalam sistem HRIS.
Employee adalah "detail" dari User yang berisi informasi kepegawaian.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# Column: Mendefinisikan kolom tabel
# Integer: Tipe data angka bulat
# String: Tipe data teks
# ForeignKey: Membuat referensi ke tabel lain (relasi)
from sqlalchemy import Column, Integer, String, ForeignKey

# relationship: Mendefinisikan relasi antar model
from sqlalchemy.orm import relationship

# Base: Class dasar untuk semua model ORM
from app.database import Base


# ============================================================================
# MODEL EMPLOYEE
# ============================================================================

class Employee(Base):
    """
    Model Employee - Merepresentasikan tabel 'employees' di database
    
    Tabel ini menyimpan data kepegawaian seperti jabatan, departemen, 
    tanggal masuk kerja, dan gaji.
    
    RELASI:
    - Employee (Many) ---> (1) User : Banyak employee milik satu user (tapi unique)
    - Employee (Many) ---> (1) Position : Banyak employee bisa punya jabatan sama
    - Employee (Many) ---> (1) Department : Banyak employee di satu departemen
    """

    # __tablename__: Nama tabel di database
    __tablename__ = "employees"
    
    # ========================================================================
    # KOLOM-KOLOM TABEL
    # ========================================================================
    
    # id: Primary key - identifikasi unik setiap employee
    id = Column(Integer, primary_key=True, index=True)
    
    # user_id: Foreign key ke tabel users
    # - ForeignKey("users.id"): menunjuk ke kolom 'id' di tabel 'users'
    # - unique=True: satu user hanya bisa punya satu employee (One-to-One)
    # - nullable=False: wajib diisi
    # BERPENGARUH KE: models/user.py (harus ada tabel users dengan kolom id)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    
    # position_id: Foreign key ke tabel positions
    # - ForeignKey("positions.id"): menunjuk ke kolom 'id' di tabel 'positions'
    # - nullable=False: setiap employee wajib punya jabatan
    # BERPENGARUH KE: models/position.py (harus ada tabel positions dengan kolom id)
    position_id = Column(Integer, ForeignKey("positions.id"), nullable=False)
    
    # department_id: Foreign key ke tabel departments
    # - ForeignKey("departments.id"): menunjuk ke kolom 'id' di tabel 'departments'
    # - nullable=False: setiap employee wajib punya departemen
    # BERPENGARUH KE: models/department.py (harus ada tabel departments dengan kolom id)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    
    # hire_date: Tanggal mulai bekerja
    # - Format string, contoh: "2024-01-15"
    # - nullable=False: wajib diisi
    hire_date = Column(String, nullable=False)
    
    # salary: Gaji karyawan (dalam Rupiah)
    # - Integer: angka bulat, contoh: 5000000
    # - nullable=False: wajib diisi
    salary = Column(Integer, nullable=False)
    
    # status: Status kepegawaian
    # - "Active": masih aktif bekerja
    # - "Inactive": sudah tidak aktif (resign, PHK, dll)
    # - "On Leave": sedang cuti
    # - default="Active": karyawan baru defaultnya Active
    status = Column(String, default="Active")


    # ========================================================================
    # RELASI DENGAN MODEL LAIN
    # ========================================================================
    
    # user: Relasi ke model User (Many-to-One, tapi unique jadi One-to-One)
    #
    # Parameter:
    # - "User": nama model yang direlasikan
    # - back_populates="employee_rel": nama atribut di model User yang menunjuk balik
    #
    # Cara akses:
    #   employee = db.query(Employee).first()
    #   print(employee.user.username)  # Akses data user dari employee
    #
    # BERPENGARUH KE: models/user.py (harus punya atribut 'employee_rel')
    user = relationship("User", back_populates="employee_rel")
    
    # position_rel: Relasi ke model Position (Many-to-One)
    #
    # Cara akses:
    #   employee = db.query(Employee).first()
    #   print(employee.position_rel.title)  # Akses nama jabatan
    #
    # BERPENGARUH KE: models/position.py (harus punya atribut 'employees')
    position_rel = relationship("Position", back_populates="employees")
    
    # department_rel: Relasi ke model Department (Many-to-One)
    #
    # Cara akses:
    #   employee = db.query(Employee).first()
    #   print(employee.department_rel.name)  # Akses nama departemen
    #
    # BERPENGARUH KE: models/department.py (harus punya atribut 'employees')
    department_rel = relationship("Department", back_populates="employees")
