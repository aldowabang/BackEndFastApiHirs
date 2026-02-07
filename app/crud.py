"""
==============================================================================
FILE: crud.py
KEGUNAAN: Menyediakan fungsi-fungsi CRUD (Create, Read, Update, Delete)
BERPENGARUH KE:
  - Semua file di endpoints/ (memanggil fungsi-fungsi ini)
  - models/ (menggunakan model User, Employee, Position, Department)
  - schemas/ (menggunakan schema untuk validasi input)

File ini adalah "lapisan data" yang memisahkan logika database dari endpoint.
Keuntungan: Jika ada perubahan cara query database, cukup ubah di sini.
==============================================================================
"""

# ============================================================================
# IMPORT LIBRARY
# ============================================================================

# Session: Object untuk melakukan query dan transaksi database
from sqlalchemy.orm import Session

# List: Tipe untuk daftar/array
# Optional: Tipe untuk nilai yang bisa None
from typing import List, Optional

# Import semua model database
from app.models.user import User
from app.models.employee import Employee
from app.models.position import Position
from app.models.department import Department

# Import semua schema untuk validasi
from app.schemas import (
    UserCreate, UserUpdate,
    EmployeeCreate, EmployeeUpdate,
    PositionCreate, PositionUpdate,
    DepartmentCreate, DepartmentUpdate
)


# ============================================================================
# USER CRUD OPERATIONS
# ============================================================================
# Fungsi-fungsi untuk mengelola data User
# DIGUNAKAN OLEH: endpoints/users.py, endpoints/registration.py
# ============================================================================

def get_user(db: Session, user_id: int) -> Optional[User]:
    """
    Ambil user berdasarkan ID
    
    Parameter:
        db (Session): Sesi database aktif
        user_id (int): ID user yang dicari
    
    Return:
        User atau None jika tidak ditemukan
    
    Contoh penggunaan:
        user = get_user(db, user_id=1)
        if user:
            print(user.username)
    """
    # db.query(User): Buat query untuk tabel users
    # .filter(User.id == user_id): Filter WHERE id = user_id
    # .first(): Ambil hasil pertama (atau None jika tidak ada)
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """
    Ambil user berdasarkan email
    
    Digunakan untuk:
    - Validasi email saat registrasi (pastikan belum dipakai)
    - Login dengan email
    
    Parameter:
        db (Session): Sesi database aktif
        email (str): Email yang dicari
    
    Return:
        User atau None jika tidak ditemukan
    """
    return db.query(User).filter(User.email == email).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """
    Ambil user berdasarkan username
    
    Digunakan untuk:
    - Validasi username saat registrasi (pastikan belum dipakai)
    - Login dengan username
    
    Parameter:
        db (Session): Sesi database aktif
        username (str): Username yang dicari
    
    Return:
        User atau None jika tidak ditemukan
    """
    return db.query(User).filter(User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """
    Ambil semua user dengan pagination
    
    Parameter:
        db (Session): Sesi database aktif
        skip (int): Jumlah data yang dilewati (untuk paging). Default: 0
        limit (int): Maksimal data yang diambil. Default: 100
    
    Return:
        List[User]: Daftar user
    
    Contoh penggunaan:
        # Ambil 10 user pertama
        users = get_users(db, skip=0, limit=10)
        
        # Ambil 10 user berikutnya (halaman 2)
        users = get_users(db, skip=10, limit=10)
    """
    # .offset(skip): Lewati sejumlah data (untuk pagination)
    # .limit(limit): Batasi jumlah data yang diambil
    # .all(): Kembalikan semua hasil sebagai list
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> User:
    """
    Buat user baru di database
    
    Parameter:
        db (Session): Sesi database aktif
        user (UserCreate): Data user dari request (sudah divalidasi Pydantic)
    
    Return:
        User: User yang baru dibuat (dengan id dari database)
    
    CATATAN: Password harus di-hash sebelum memanggil fungsi ini!
             Saat ini masih menyimpan plain text (untuk development saja)
    """
    # TODO: Ganti dengan password hashing yang sebenarnya!
    # Contoh: hashed_password = pwd_context.hash(user.password)
    hashed_password = user.password  # PERINGATAN: Ini tidak aman untuk production!
    
    # Buat instance model User dengan data dari schema
    db_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password,
        role=user.role
    )
    
    # db.add(): Tandai object untuk di-insert ke database
    db.add(db_user)
    
    # db.commit(): Simpan perubahan ke database (execute INSERT)
    db.commit()
    
    # db.refresh(): Reload object dari database (untuk mendapatkan id yang di-generate)
    db.refresh(db_user)
    
    return db_user


def update_user(db: Session, user_id: int, user: UserUpdate) -> Optional[User]:
    """
    Update user yang sudah ada
    
    Parameter:
        db (Session): Sesi database aktif
        user_id (int): ID user yang akan di-update
        user (UserUpdate): Data baru (hanya field yang diisi yang akan di-update)
    
    Return:
        User atau None jika user tidak ditemukan
    """
    # Cari user yang akan di-update
    db_user = get_user(db, user_id)
    
    if db_user:
        # model_dump(exclude_unset=True): Hanya ambil field yang diisi (bukan None)
        # Ini memungkinkan partial update (hanya update field tertentu)
        update_data = user.model_dump(exclude_unset=True)
        
        # Loop semua field yang mau di-update
        for key, value in update_data.items():
            # setattr(): Set nilai atribut object secara dinamis
            # Contoh: setattr(db_user, "email", "new@email.com")
            #         sama dengan: db_user.email = "new@email.com"
            setattr(db_user, key, value)
        
        # Simpan perubahan
        db.commit()
        db.refresh(db_user)
    
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """
    Hapus user dari database
    
    Parameter:
        db (Session): Sesi database aktif
        user_id (int): ID user yang akan dihapus
    
    Return:
        bool: True jika berhasil, False jika user tidak ditemukan
    
    CATATAN: Hati-hati! Jika user punya relasi ke employee,
             mungkin perlu hapus employee dulu atau set cascade delete.
    """
    db_user = get_user(db, user_id)
    
    if db_user:
        # db.delete(): Tandai object untuk dihapus
        db.delete(db_user)
        db.commit()
        return True
    
    return False


# ============================================================================
# EMPLOYEE CRUD OPERATIONS
# ============================================================================
# Fungsi-fungsi untuk mengelola data Employee (kepegawaian)
# DIGUNAKAN OLEH: endpoints/employees.py, endpoints/registration.py
# ============================================================================

def get_employee(db: Session, employee_id: int) -> Optional[Employee]:
    """
    Ambil employee berdasarkan ID
    
    Parameter:
        db (Session): Sesi database aktif
        employee_id (int): ID employee yang dicari
    
    Return:
        Employee atau None jika tidak ditemukan
    """
    return db.query(Employee).filter(Employee.id == employee_id).first()


def get_employee_by_user_id(db: Session, user_id: int) -> Optional[Employee]:
    """
    Ambil employee berdasarkan user_id
    
    Berguna untuk:
    - Cek apakah user sudah punya data employee
    - Mendapatkan data kepegawaian dari user yang login
    
    Parameter:
        db (Session): Sesi database aktif
        user_id (int): ID user yang dicari employee-nya
    
    Return:
        Employee atau None jika tidak ditemukan
    """
    return db.query(Employee).filter(Employee.user_id == user_id).first()


def get_employees(db: Session, skip: int = 0, limit: int = 100) -> List[Employee]:
    """
    Ambil semua employee dengan pagination
    
    Parameter:
        db (Session): Sesi database aktif
        skip (int): Jumlah data yang dilewati. Default: 0
        limit (int): Maksimal data yang diambil. Default: 100
    
    Return:
        List[Employee]: Daftar employee
    """
    return db.query(Employee).offset(skip).limit(limit).all()


def create_employee(db: Session, employee: EmployeeCreate) -> Employee:
    """
    Buat employee baru di database
    
    Parameter:
        db (Session): Sesi database aktif
        employee (EmployeeCreate): Data employee dari request
    
    Return:
        Employee: Employee yang baru dibuat
    
    CATATAN: Pastikan user_id, position_id, dan department_id valid!
    """
    # model_dump(): Convert Pydantic schema ke dictionary
    # **employee.model_dump(): Unpack dictionary ke keyword arguments
    # Ini sama dengan: Employee(user_id=1, position_id=2, ...)
    db_employee = Employee(**employee.model_dump())
    
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    
    return db_employee


def update_employee(db: Session, employee_id: int, employee: EmployeeUpdate) -> Optional[Employee]:
    """
    Update employee yang sudah ada
    
    Parameter:
        db (Session): Sesi database aktif
        employee_id (int): ID employee yang akan di-update
        employee (EmployeeUpdate): Data baru (partial update)
    
    Return:
        Employee atau None jika tidak ditemukan
    """
    db_employee = get_employee(db, employee_id)
    
    if db_employee:
        update_data = employee.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_employee, key, value)
        db.commit()
        db.refresh(db_employee)
    
    return db_employee


def delete_employee(db: Session, employee_id: int) -> bool:
    """
    Hapus employee dari database
    
    Parameter:
        db (Session): Sesi database aktif
        employee_id (int): ID employee yang akan dihapus
    
    Return:
        bool: True jika berhasil, False jika tidak ditemukan
    """
    db_employee = get_employee(db, employee_id)
    
    if db_employee:
        db.delete(db_employee)
        db.commit()
        return True
    
    return False


# ============================================================================
# POSITION CRUD OPERATIONS
# ============================================================================
# Fungsi-fungsi untuk mengelola data Position (jabatan)
# DIGUNAKAN OLEH: endpoints/positions.py, endpoints/registration.py
# ============================================================================

def get_position(db: Session, position_id: int) -> Optional[Position]:
    """
    Ambil position berdasarkan ID
    
    Digunakan untuk:
    - Validasi position_id saat create/update employee
    - Menampilkan detail jabatan
    
    Parameter:
        db (Session): Sesi database aktif
        position_id (int): ID position yang dicari
    
    Return:
        Position atau None jika tidak ditemukan
    """
    return db.query(Position).filter(Position.id == position_id).first()


def get_positions(db: Session, skip: int = 0, limit: int = 100) -> List[Position]:
    """
    Ambil semua position dengan pagination
    
    Parameter:
        db (Session): Sesi database aktif
        skip (int): Jumlah data yang dilewati. Default: 0
        limit (int): Maksimal data yang diambil. Default: 100
    
    Return:
        List[Position]: Daftar jabatan
    """
    return db.query(Position).offset(skip).limit(limit).all()


def create_position(db: Session, position: PositionCreate) -> Position:
    """
    Buat position baru di database
    
    Parameter:
        db (Session): Sesi database aktif
        position (PositionCreate): Data jabatan dari request
    
    Return:
        Position: Jabatan yang baru dibuat
    """
    db_position = Position(**position.model_dump())
    
    db.add(db_position)
    db.commit()
    db.refresh(db_position)
    
    return db_position


def update_position(db: Session, position_id: int, position: PositionUpdate) -> Optional[Position]:
    """
    Update position yang sudah ada
    
    Parameter:
        db (Session): Sesi database aktif
        position_id (int): ID position yang akan di-update
        position (PositionUpdate): Data baru (partial update)
    
    Return:
        Position atau None jika tidak ditemukan
    """
    db_position = get_position(db, position_id)
    
    if db_position:
        update_data = position.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_position, key, value)
        db.commit()
        db.refresh(db_position)
    
    return db_position


def delete_position(db: Session, position_id: int) -> bool:
    """
    Hapus position dari database
    
    Parameter:
        db (Session): Sesi database aktif
        position_id (int): ID position yang akan dihapus
    
    Return:
        bool: True jika berhasil, False jika tidak ditemukan
    
    CATATAN: Hati-hati! Jika ada employee yang menggunakan position ini,
             penghapusan mungkin gagal karena constraint foreign key.
    """
    db_position = get_position(db, position_id)
    
    if db_position:
        db.delete(db_position)
        db.commit()
        return True
    
    return False


# ============================================================================
# DEPARTMENT CRUD OPERATIONS
# ============================================================================
# Fungsi-fungsi untuk mengelola data Department (departemen)
# DIGUNAKAN OLEH: endpoints/departments.py, endpoints/registration.py
# ============================================================================

def get_department(db: Session, department_id: int) -> Optional[Department]:
    """
    Ambil department berdasarkan ID
    
    Digunakan untuk:
    - Validasi department_id saat create/update employee
    - Menampilkan detail departemen
    
    Parameter:
        db (Session): Sesi database aktif
        department_id (int): ID department yang dicari
    
    Return:
        Department atau None jika tidak ditemukan
    """
    return db.query(Department).filter(Department.id == department_id).first()


def get_departments(db: Session, skip: int = 0, limit: int = 100) -> List[Department]:
    """
    Ambil semua department dengan pagination
    
    Parameter:
        db (Session): Sesi database aktif
        skip (int): Jumlah data yang dilewati. Default: 0
        limit (int): Maksimal data yang diambil. Default: 100
    
    Return:
        List[Department]: Daftar departemen
    """
    return db.query(Department).offset(skip).limit(limit).all()


def create_department(db: Session, department: DepartmentCreate) -> Department:
    """
    Buat department baru di database
    
    Parameter:
        db (Session): Sesi database aktif
        department (DepartmentCreate): Data departemen dari request
    
    Return:
        Department: Departemen yang baru dibuat
    """
    db_department = Department(**department.model_dump())
    
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    
    return db_department


def update_department(db: Session, department_id: int, department: DepartmentUpdate) -> Optional[Department]:
    """
    Update department yang sudah ada
    
    Parameter:
        db (Session): Sesi database aktif
        department_id (int): ID department yang akan di-update
        department (DepartmentUpdate): Data baru (partial update)
    
    Return:
        Department atau None jika tidak ditemukan
    """
    db_department = get_department(db, department_id)
    
    if db_department:
        update_data = department.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_department, key, value)
        db.commit()
        db.refresh(db_department)
    
    return db_department


def delete_department(db: Session, department_id: int) -> bool:
    """
    Hapus department dari database
    
    Parameter:
        db (Session): Sesi database aktif
        department_id (int): ID department yang akan dihapus
    
    Return:
        bool: True jika berhasil, False jika tidak ditemukan
    
    CATATAN: Hati-hati! Jika ada employee di departemen ini,
             penghapusan mungkin gagal karena constraint foreign key.
    """
    db_department = get_department(db, department_id)
    
    if db_department:
        db.delete(db_department)
        db.commit()
        return True
    
    return False
