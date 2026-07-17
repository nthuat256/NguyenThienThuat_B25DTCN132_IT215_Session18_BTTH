from models.course import Course


def get_all_courses(db):
    return db.query(Course).all()


def get_course_by_id(course_id, db):
    return db.query(Course).filter(
        Course.id == course_id
    ).first()