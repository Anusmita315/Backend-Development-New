from sqlalchemy import select

import crud
from database import Base, SessionLocal, engine
from models import Course, Department, Enrollment, Student
from schemas import StudentCreate


def show_students(db, heading):
    print(heading)
    for student in crud.get_students(db):
        print(
            f"  id={student.id}, name={student.name}, branch={student.branch}, "
            f"department={student.department.name}"
        )


def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        department = db.scalar(
            select(Department).where(Department.name == "Computer Science")
        )
        if department is None:
            department = Department(name="Computer Science")
            db.add(department)
            db.commit()
            db.refresh(department)

        course = db.scalar(select(Course).where(Course.course_code == "CS101"))
        if course is None:
            course = Course(
                course_code="CS101",
                title="Introduction to Programming",
                credits=4,
                department_id=department.id,
            )
            db.add(course)
            db.commit()
            db.refresh(course)

        previous_demo_student = db.scalar(
            select(Student).where(Student.email == "lecture15.demo@example.com")
        )
        if previous_demo_student:
            db.delete(previous_demo_student)
            db.commit()

        student = crud.create_student(
            db,
            StudentCreate(
                name="Aarav Sharma",
                email="lecture15.demo@example.com",
                age=20,
                branch="CSE",
                department_id=department.id,
            ),
        )
        crud.create_enrollment(db, student.id, course.id, "2026 Fall")
        show_students(db, "After creating a student and enrollment:")

        student = crud.update_student_branch(db, student.id, "IT")
        print(f"Updated student branch: {student.branch}")

        enrollment_count = db.query(Enrollment).filter_by(student_id=student.id).count()
        crud.delete_student(db, student.id)
        remaining_enrollments = (
            db.query(Enrollment).filter_by(student_id=student.id).count()
        )
        print(
            "Enrollment rows before/after student deletion: "
            f"{enrollment_count}/{remaining_enrollments}"
        )
        show_students(db, "After deleting the demonstration student:")
    finally:
        db.close()


if __name__ == "__main__":
    main()
