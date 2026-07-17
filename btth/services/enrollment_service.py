from fastapi import HTTPException
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment


def create_enrollment(data, db):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if not student:
        raise HTTPException(404, "Student not found")

    if student.status != "ACTIVE":
        raise HTTPException(400, "Student is not ACTIVE")

    course = db.query(Course).filter(
        Course.id == data.course_id
    ).first()

    if not course:
        raise HTTPException(404, "Course not found")

    if course.status != "OPEN":
        raise HTTPException(400, "Course is CLOSED")

    check = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()

    if check:
        raise HTTPException(400, "Student already enrolled")

    enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id
    )

    db.add(enrollment)
    db.commit()

    return {
        "message": "Enrollment created"
    }