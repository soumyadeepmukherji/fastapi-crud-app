from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    email: str
    department: str
    salary: float = Field(...,gt=0)

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[float] = None
