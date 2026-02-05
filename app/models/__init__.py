# app/models/__init__.py

from app.database import Base  # Import Base yang sama dengan yang digunakan model
from app.models.user import User
from app.models.employee import Employee
from app.models.position import Position
from app.models.department import Department

# Dengan melakukan import di sini, secara otomatis User dan Employee
# sudah terdaftar ke dalam Base.metadata