from sqlalchemy import                                                                                                                    Column, Integer, String,ForeignKey, DateTime

from database import Base

class Course(Base):
    __tablename__ = 'course'
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_roll=Column(Integer)
    course_name=Column(String(60))
    #created_at = Column(DateTime, default=DateTime.now)





