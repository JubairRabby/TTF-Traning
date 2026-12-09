from typing import Optional
from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    roll: int
    session: str
    email: str
    phone: str
    department: str

class StudentResponse(StudentCreate):
    id : int

    class Config:
        from_attributes = True

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    department: Optional[str] = None






