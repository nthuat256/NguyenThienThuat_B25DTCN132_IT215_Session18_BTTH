from fastapi import HTTPException
from models.student import Student
from models.department import Department
from models.course import Course
from models.enrollment import Enrollment


def get_student_detail(student_id, db):

    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(404, "Student not found")

    department = db.query(Department).filter(
        Department.id == student.department_id
    ).first()

    enrollments = db.query(Enrollment).filter(
        Enrollment.student_id == student.id
    ).all()

    course_list = []

    for item in enrollments:
        course = db.query(Course).filter(
            Course.id == item.course_id
        ).first()

        if course:
            course_list.append({
                "id": course.id,
                "name": course.name,
                "status": course.status
            })

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": department.name,
        "courses": course_list
    }