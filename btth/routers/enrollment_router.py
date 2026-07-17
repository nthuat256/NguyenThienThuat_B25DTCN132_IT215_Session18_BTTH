from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.enrollment_schema import EnrollmentCreate
from services.enrollment_service import create_enrollment

router = APIRouter()


@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def add(data: EnrollmentCreate, db: Session = Depends(get_db)):
    return create_enrollment(data, db)