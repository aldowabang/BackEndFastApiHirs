"""
==============================================================================
FILE: api/v1/__init__.py
KEGUNAAN: Menggabungkan semua endpoint dan membuat router utama API v1
BERPENGARUH KE:
  - main.py (router ini di-include ke aplikasi utama)
  - Semua file di endpoints/ (router mereka di-include di sini)

File ini adalah "pusat" routing yang mengumpulkan semua endpoint.
Semua endpoint akan memiliki prefix /api/v1 sebelum path mereka.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# APIRouter: Class untuk membuat router (kumpulan endpoint)
from fastapi import APIRouter

# Import semua router dari masing-masing endpoint
# Setiap file endpoint memiliki router sendiri dengan endpoint terkait
from app.api.v1.endpoints import users, employees, positions, departments, registration


# ============================================================================
# ROUTER UTAMA API V1
# ============================================================================

# router: Router utama untuk API versi 1
# prefix="/api/v1": Semua endpoint akan dimulai dengan /api/v1
# Contoh: endpoint /users akan menjadi /api/v1/users
router = APIRouter(prefix="/api/v1")


# ============================================================================
# MENDAFTARKAN SEMUA ENDPOINT
# ============================================================================

# include_router(): Menambahkan router dari modul lain ke router utama
#
# Parameter:
# - router: Router yang akan ditambahkan
# - prefix: Prefix tambahan untuk endpoint di router tersebut
# - tags: Kategori untuk dokumentasi Swagger (mengelompokkan endpoint)

# ============================================================================
# USERS ENDPOINTS
# ============================================================================
# Base URL: /api/v1/users
# Endpoints:
#   - GET    /api/v1/users           → Ambil semua users
#   - GET    /api/v1/users/{id}      → Ambil user by ID
#   - POST   /api/v1/users           → Buat user baru
#   - PUT    /api/v1/users/{id}      → Update user
#   - DELETE /api/v1/users/{id}      → Hapus user
# BERPENGARUH KE: endpoints/users.py
router.include_router(users.router, prefix="/users", tags=["Users"])

# ============================================================================
# EMPLOYEES ENDPOINTS
# ============================================================================
# Base URL: /api/v1/employees
# Endpoints:
#   - GET    /api/v1/employees           → Ambil semua employees
#   - GET    /api/v1/employees/{id}      → Ambil employee by ID
#   - POST   /api/v1/employees           → Buat employee baru
#   - PUT    /api/v1/employees/{id}      → Update employee
#   - DELETE /api/v1/employees/{id}      → Hapus employee
# BERPENGARUH KE: endpoints/employees.py
router.include_router(employees.router, prefix="/employees", tags=["Employees"])

# ============================================================================
# POSITIONS ENDPOINTS
# ============================================================================
# Base URL: /api/v1/positions
# Endpoints:
#   - GET    /api/v1/positions           → Ambil semua positions
#   - GET    /api/v1/positions/{id}      → Ambil position by ID
#   - POST   /api/v1/positions           → Buat position baru
#   - PUT    /api/v1/positions/{id}      → Update position
#   - DELETE /api/v1/positions/{id}      → Hapus position
# BERPENGARUH KE: endpoints/positions.py
router.include_router(positions.router, prefix="/positions", tags=["Positions"])

# ============================================================================
# DEPARTMENTS ENDPOINTS
# ============================================================================
# Base URL: /api/v1/departments
# Endpoints:
#   - GET    /api/v1/departments           → Ambil semua departments
#   - GET    /api/v1/departments/{id}      → Ambil department by ID
#   - POST   /api/v1/departments           → Buat department baru
#   - PUT    /api/v1/departments/{id}      → Update department
#   - DELETE /api/v1/departments/{id}      → Hapus department
# BERPENGARUH KE: endpoints/departments.py
router.include_router(departments.router, prefix="/departments", tags=["Departments"])

# ============================================================================
# REGISTRATION ENDPOINTS
# ============================================================================
# Base URL: /api/v1/register
# Endpoints:
#   - POST   /api/v1/register/employee   → Registrasi user + employee sekaligus
# BERPENGARUH KE: endpoints/registration.py
router.include_router(registration.router, prefix="/register", tags=["Registration"])

