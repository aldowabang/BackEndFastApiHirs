"""
FILE: endpoints/registration.py
KEGUNAAN: Endpoint untuk registrasi User + Employee sekaligus
BERPENGARUH KE: api/v1/__init__.py, crud.py, schemas/registration.py

Endpoint ini memungkinkan pendaftaran karyawan baru dalam satu request.
Ini membuat akun user DAN data kepegawaian sekaligus, lebih praktis
daripada harus membuat user dulu baru employee.

Endpoints:
  POST /api/v1/register/employee → Registrasi user + employee
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.registration import EmployeeRegistration, EmployeeRegistrationResponse
from app.models.user import User
from app.models.employee import Employee
from app import crud

# Router untuk endpoint registration
router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/employee", response_model=EmployeeRegistrationResponse, status_code=status.HTTP_201_CREATED)
def register_employee(data: EmployeeRegistration, db: Session = Depends(get_db)):
    """
    Registrasi Employee baru - Membuat User dan Employee sekaligus dalam satu request.
    
    Flow:
    1. Validasi email & username belum digunakan
    2. Validasi position_id dan department_id valid
    3. Buat User baru
    4. Buat Employee baru yang terhubung ke User
    """
    
    # Cek apakah email sudah digunakan
    existing_email = crud.get_user_by_email(db, email=data.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email sudah terdaftar"
        )
    
    # Cek apakah username sudah digunakan
    existing_username = crud.get_user_by_username(db, username=data.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username sudah terdaftar"
        )
    
    # Cek apakah position_id valid
    position = crud.get_position(db, position_id=data.position_id)
    if not position:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Position dengan ID {data.position_id} tidak ditemukan"
        )
    
    # Cek apakah department_id valid
    department = crud.get_department(db, department_id=data.department_id)
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Department dengan ID {data.department_id} tidak ditemukan"
        )
    
    try:
        # Buat User baru
        # Catatan: Di production, password harus di-hash!
        new_user = User(
            username=data.username,
            email=data.email,
            full_name=data.full_name,
            hashed_password=data.password,  # TODO: Hash password
            role="Employee",
            is_active=1
        )
        db.add(new_user)
        db.flush()  # Flush untuk mendapatkan user.id
        
        # Buat Employee baru
        new_employee = Employee(
            user_id=new_user.id,
            position_id=data.position_id,
            department_id=data.department_id,
            hire_date=data.hire_date,
            salary=data.salary,
            status=data.status
        )
        db.add(new_employee)
        db.commit()
        db.refresh(new_user)
        db.refresh(new_employee)
        
        return EmployeeRegistrationResponse(
            message="Employee berhasil didaftarkan!",
            user_id=new_user.id,
            employee_id=new_employee.id,
            username=new_user.username,
            email=new_user.email,
            full_name=new_user.full_name,
            position_id=new_employee.position_id,
            department_id=new_employee.department_id,
            hire_date=new_employee.hire_date,
            salary=new_employee.salary,
            status=new_employee.status
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Gagal mendaftarkan employee: {str(e)}"
        )
