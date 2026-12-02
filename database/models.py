from database import Base
from sqlalchemy import String, Integer, Float, Column


class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    roll_no = Column(String(20), unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=False)
    department = Column(String(50), nullable=False)
    gpa = Column(Float, default=0.0)