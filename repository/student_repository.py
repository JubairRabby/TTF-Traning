from database import SessionLocal
from model.student import Student

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def get_students(self):
        return self.connection.query(Student).all()



    def add_student(self, student:Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.refresh(student)
        self.connection.commit()
        return student


    def update_student(self, roll:str, data:dict):
        student = self.connection.query(Student).filter(Student.roll == roll).first()
        if student is None:
            return

        for key, value in data.items():
            setattr(student, key, value)
        self.connection.commit()
        self.connection.refresh(student)
        return student

    def delete_student(self, roll:str):
        student = self.connection.query(Student).filter(Student.roll == roll).first()
        if student is None:
            return False
        self.connection.delete(student)
        self.connection.commit()
        #self.connection.refresh(student)
        return True


    # def update_student(self,student:Student):
    #     self.connection.merge(student)
    #     self.connection.commit()
    #     return self.connection.refresh(student)

    # def get_student(self,student_roll):
    #     return self.connection.query(Student).filter(Student.roll == student_roll).first()
    #
    # def delete_student(self,student_roll):
    #     self.connection.delete(Student).filter(Student.roll == student_roll)
    #     self.connection.commit()
    #     return student_roll