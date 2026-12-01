from sqlalchemy import String, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class Student(Base):
    __tablename__ = "students"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    age : Mapped[int] = mapped_column(nullable=False)
    email : Mapped[str] = mapped_column(String(150),unique=True)
    city : Mapped[str] = mapped_column(String(100))
    gpa : Mapped[float] = mapped_column(nullable=False) 