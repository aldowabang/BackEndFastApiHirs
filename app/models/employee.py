from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Employee(Base):

    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    position_id = Column(Integer, ForeignKey("positions.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    hire_date = Column(String, nullable=False)
    salary = Column(Integer, nullable=False)
    status = Column(String, default="Active")


    # Relationship dengan User
    user = relationship("User", back_populates="employee_rel")
    # Relationship dengan Position
    position_rel = relationship("Position", back_populates="employees")
    # Relationship dengan Department
    department_rel = relationship("Department", back_populates="employees")
