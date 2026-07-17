from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(100))
    status = Column(String(20))
    department_id = Column(Integer, ForeignKey("departments.id"))