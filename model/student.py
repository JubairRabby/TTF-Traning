from sqlalchemy import Column, Integer,String,DateTime
from datetime import datetime
from database import Base

class Student (Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key= True,autoincrement=True)
    name=Column(String(50))
    roll=Column(String(50),unique=True,nullable=False)
    session=Column(String(40))
    email=Column(String(60))
    phone=Column(String(20))
    department=Column(String(50))
    # created_at=Column(DateTime,default=datetime.now)
