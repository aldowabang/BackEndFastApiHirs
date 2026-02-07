"""
==============================================================================
FILE: schemas/position.py
KEGUNAAN: Mendefinisikan schema validasi request/response untuk Position
BERPENGARUH KE:
  - crud.py (PositionCreate, PositionUpdate digunakan untuk validasi input)
  - endpoints/positions.py (PositionResponse digunakan untuk format response)
  - schemas/__init__.py (export schema untuk digunakan di file lain)

Schema memastikan data jabatan yang masuk/keluar sesuai format.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# BaseModel: Class dasar Pydantic untuk membuat schema validasi
from pydantic import BaseModel

# Optional: Menandakan field boleh None (opsional)
from typing import Optional


# ============================================================================
# SCHEMA POSITION
# ============================================================================

class PositionBase(BaseModel):
    """
    Schema dasar untuk Position - Field-field yang dipakai bersama
    """
    
    # title: Nama jabatan
    # - str: wajib string
    # Contoh: "Manager", "Staff", "Senior Developer"
    title: str
    
    # description: Deskripsi/penjelasan jabatan
    # - Optional[str]: boleh kosong
    # Contoh: "Bertanggung jawab memimpin tim"
    description: Optional[str] = None


class PositionCreate(PositionBase):
    """
    Schema untuk membuat Position baru
    
    Inherit semua field dari PositionBase tanpa perubahan.
    
    DIGUNAKAN OLEH:
    - endpoints/positions.py (POST /positions)
    - crud.py (create_position)
    
    Contoh request body:
    {
        "title": "Manager",
        "description": "Memimpin tim dan membuat keputusan strategis"
    }
    """
    pass


class PositionUpdate(BaseModel):
    """
    Schema untuk update Position yang sudah ada
    
    Semua field Optional karena mungkin hanya update sebagian.
    
    DIGUNAKAN OLEH:
    - endpoints/positions.py (PUT /positions/{id})
    - crud.py (update_position)
    
    Contoh request body (update deskripsi saja):
    {
        "description": "Deskripsi baru"
    }
    """
    
    title: Optional[str] = None
    description: Optional[str] = None


class PositionResponse(PositionBase):
    """
    Schema untuk response Position (data yang dikembalikan ke client)
    
    Inherit dari PositionBase + tambahan id.
    
    DIGUNAKAN OLEH:
    - endpoints/positions.py (semua endpoint yang return Position)
    
    Contoh response:
    {
        "id": 1,
        "title": "Manager",
        "description": "Memimpin tim dan membuat keputusan strategis"
    }
    """
    
    # id: Primary key dari database
    id: int

    class Config:
        # from_attributes=True: Mengizinkan konversi dari ORM model ke schema
        from_attributes = True
