from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student-management-system"
#DATABASE_URL= "postgresql+psycopg2://student_management_m5n9_user:SxxSdin5bhg4cprDh4KG6w9nROLcxbOd@dpg-dcce248ae00c739du3k0-a.oregon-postgres.render.com/student_management_m5n9"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush = False, bind=engine)
Base = declarative_base()