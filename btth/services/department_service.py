from models.department import Department


def get_all_departments(db):
    return db.query(Department).all()


def get_department_by_id(department_id, db):
    return db.query(Department).filter(
        Department.id == department_id
    ).first()