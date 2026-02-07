"""
==============================================================================
FILE: models/position.py
KEGUNAAN: Mendefinisikan struktur tabel 'positions' di database
BERPENGARUH KE:
  - database.py (Base digunakan sebagai parent class)
  - schemas/position.py (struktur mirip dengan model ini)
  - crud.py (model Position digunakan untuk operasi database)
  - endpoints/positions.py (menggunakan model secara tidak langsung via crud)
  - models/employee.py (Employee memiliki foreign key ke Position)

Model ini merepresentasikan jabatan/posisi dalam perusahaan.
Contoh: Manager, Staff, Senior Developer, HR Specialist, dll.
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
# MODEL POSITION
# ============================================================================

class Position(Base):
    """
    Model Position - Merepresentasikan tabel 'positions' di database
    
    Tabel ini menyimpan daftar jabatan yang tersedia dalam perusahaan.
    Satu jabatan bisa dimiliki oleh banyak employee (One-to-Many).
    
    RELASI:
    - Position (1) ---> (Many) Employee : Satu jabatan bisa punya banyak employee
    
    Contoh data:
    - id: 1, title: "Manager", description: "Memimpin tim"
    - id: 2, title: "Staff", description: "Staf operasional"
    """

    # __tablename__: Nama tabel di database
    __tablename__ = "positions"

    # ========================================================================
    # KOLOM-KOLOM TABEL
    # ========================================================================
    
    # id: Primary key - identifikasi unik setiap position
    id = Column(Integer, primary_key=True, index=True)
    
    # title: Nama jabatan
    # - unique=True: tidak boleh ada jabatan dengan nama sama
    # - nullable=False: wajib diisi
    # Contoh: "Manager", "Staff", "Senior Developer"
    title = Column(String, unique=True, nullable=False)
    
    # description: Deskripsi/penjelasan jabatan
    # - nullable=True: boleh kosong (opsional)
    # Contoh: "Bertanggung jawab memimpin tim dan membuat keputusan strategis"
    description = Column(String, nullable=True)

    # ========================================================================
    # RELASI DENGAN MODEL LAIN
    # ========================================================================
    
    # employees: Relasi One-to-Many dengan model Employee
    #
    # Parameter:
    # - "Employee": nama model yang direlasikan
    # - back_populates="position_rel": nama atribut di model Employee yang menunjuk balik
    #
    # Cara akses (mendapatkan semua employee dengan jabatan ini):
    #   position = db.query(Position).first()
    #   for emp in position.employees:
    #       print(emp.user.full_name)
    #
    # BERPENGARUH KE: models/employee.py (harus punya atribut 'position_rel')
    employees = relationship("Employee", back_populates="position_rel")