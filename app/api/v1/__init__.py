# app/api/v1/__init__.py
from fastapi import APIRouter

from app.api.v1.endpoints import users, employees, positions, departments, registration

router = APIRouter(prefix="/api/v1")

# Include all endpoint routers
router.include_router(users.router, prefix="/users", tags=["Users"])
router.include_router(employees.router, prefix="/employees", tags=["Employees"])
router.include_router(positions.router, prefix="/positions", tags=["Positions"])
router.include_router(departments.router, prefix="/departments", tags=["Departments"])
router.include_router(registration.router, prefix="/register", tags=["Registration"])

