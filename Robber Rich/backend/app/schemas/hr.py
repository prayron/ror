from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional
from decimal import Decimal

class DepartmentBase(BaseModel):
    name: str
    description: Optional[str] = None
    manager_id: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentResponse(DepartmentBase):
    id: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class EmployeeBase(BaseModel):
    employee_id: str
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None
    department_id: Optional[str] = None
    position: Optional[str] = None
    hire_date: date
    salary: Decimal = Decimal('0')
    is_active: bool = True

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    department_id: Optional[str] = None
    position: Optional[str] = None
    salary: Optional[Decimal] = None
    is_active: Optional[bool] = None

class EmployeeResponse(EmployeeBase):
    id: str
    created_at: datetime
    updated_at: datetime
    department: Optional[DepartmentResponse] = None
    
    class Config:
        from_attributes = True

class AttendanceBase(BaseModel):
    employee_id: str
    date: date
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    hours_worked: Decimal = Decimal('0')
    overtime_hours: Decimal = Decimal('0')
    notes: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceResponse(AttendanceBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class PayrollBase(BaseModel):
    employee_id: str
    pay_period_start: date
    pay_period_end: date
    basic_salary: Decimal
    overtime_pay: Decimal = Decimal('0')
    bonus: Decimal = Decimal('0')
    deductions: Decimal = Decimal('0')
    net_pay: Decimal
    status: str = "pending"

class PayrollCreate(PayrollBase):
    pass

class PayrollResponse(PayrollBase):
    id: str
    gross_pay: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True