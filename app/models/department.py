"""
==============================================================================
FILE: models/department.py
KEGUNAAN: Mendefinisikan struktur tabel 'departments' di database
BERPENGARUH KE:
  - database.py (Base digunakan sebagai parent class)
  - schemas/department.py (struktur mirip dengan model ini)
  - crud.py (model Department digunakan untuk operasi database)
  - endpoints/departments.py (menggunakan model secara tidak langsung via crud)
  - models/employee.py (Employee memiliki foreign key ke Department)

Model ini merepresentasikan departemen/divisi dalam perusahaan.
Contoh: IT, HR, Finance, Marketing, Operations, dll.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# Column, Integer, String: Komponen dasar untuk mendefinisikan kolom tabel
from sqlalchemy import Column, Integer, String

# relationship: Mendefinisikan relasi antar model
from sqlalchemy.orm import relationship

# Base: Class dasar untuk semua model ORM
from app.database import Base


# ============================================================================
# MODEL DEPARTMENT
# ============================================================================

class Department(Base):
    """
    Model Department - Merepresentasikan tabel 'departments' di database
    
    Tabel ini menyimpan daftar departemen yang ada dalam perusahaan.
    Satu departemen bisa memiliki banyak employee (One-to-Many).
    
    RELASI:
    - Department (1) ---> (Many) Employee : Satu departemen bisa punya banyak employee
    
    Contoh data:
    - id: 1, name: "IT"
    - id: 2, name: "Human Resources"
    - id: 3, name: "Finance"
    """
    
    # __tablename__: Nama tabel di database
    __tablename__ = "departments"

    # ========================================================================
    # KOLOM-KOLOM TABEL
    # ========================================================================
    
    # id: Primary key - identifikasi unik setiap department
    id = Column(Integer, primary_key=True, index=True)
    
    # name: Nama departemen
    # - unique=True: tidak boleh ada departemen dengan nama sama
    # - nullable=False: wajib diisi
    # Contoh: "IT", "Human Resources", "Finance", "Marketing"
    name = Column(String, unique=True, nullable=False)

    # ========================================================================
    # RELASI DENGAN MODEL LAIN
    # ========================================================================
    
    # employees: Relasi One-to-Many dengan model Employee
    #
    # Parameter:
    # - "Employee": nama model yang direlasikan
    # - back_populates="department_rel": nama atribut di model Employee yang menunjuk balik
    #
    # Cara akses (mendapatkan semua employee di departemen ini):
    #   department = db.query(Department).first()
    #   for emp in department.employees:
    #       print(emp.user.full_name, emp.salary)
    #
    # BERPENGARUH KE: models/employee.py (harus punya atribut 'department_rel')
    employees = relationship("Employee", back_populates="department_rel")
