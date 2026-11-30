from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from models import Enrollment, Student
from schemas import StudentCreate


class DuplicateRecordError(Exception):
    pass


def create_student(db: Session, student_data: StudentCreate) -> Student:
    existing = db.scalar(select(Student).where(Student.email == str(student_data.email)))
    if existing:
        raise DuplicateRecordError("A student with this email already exists")

    student = Student(**student_data.model_dump())
    db.add(student)
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise DuplicateRecordError("Student data violates a database constraint") from error
    db.refresh(student)
    return student


def get_students(db: Session):
    statement = select(Student).options(
        joinedload(Student.department),
        joinedload(Student.enrollments).joinedload(Enrollment.course),
    ).order_by(Student.id)
    return db.scalars(statement).unique().all()


def get_student(db: Session, student_id: int):
    statement = (
        select(Student)
        .options(
            joinedload(Student.department),
            joinedload(Student.enrollments).joinedload(Enrollment.course),
        )
        .where(Student.id == student_id)
    )
    return db.scalars(statement).unique().first()


def update_student_branch(db: Session, student_id: int, branch: str):
    student = db.get(Student, student_id)
    if student is None:
        return None

    student.branch = branch
    db.commit()
    db.refresh(student)
    return student


def delete_student(db: Session, student_id: int) -> bool:
    student = db.get(Student, student_id)
    if student is None:
        return False

    db.delete(student)
    db.commit()
    return True


def create_enrollment(db: Session, student_id: int, course_id: int, term: str, grade=None):
    enrollment = Enrollment(
        student_id=student_id,
        course_id=course_id,
        term=term,
        grade=grade,
    )
    db.add(enrollment)
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise DuplicateRecordError("Enrollment violates a database constraint") from error
    db.refresh(enrollment)
    return enrollment
