from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from services.student_service import get_student_detail

router = APIRouter()


@router.get("/students/{student_id}")
def detail(student_id: int, db: Session = Depends(get_db)):
    return get_student_detail(student_id, db)