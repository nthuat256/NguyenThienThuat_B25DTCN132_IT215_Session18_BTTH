from pydantic import BaseModel


class StudentCreate(BaseModel):
    full_name: str
    status: str
    department_id: int