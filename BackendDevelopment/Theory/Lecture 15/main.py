from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

import crud
from database import Base, SessionLocal, engine
from models import Course, Department, Student
from schemas import (
    CourseRead,
    DepartmentRead,
    EnrollmentCreate,
    EnrollmentRead,
    StudentBranchUpdate,
    StudentCreate,
    StudentRead,
)


def create_app(db_engine=engine, session_factory=SessionLocal):
    @asynccontextmanager
    async def lifespan(_api):
        Base.metadata.create_all(bind=db_engine)
        yield

    api = FastAPI(title="Lecture 15 Student Management API", lifespan=lifespan)

    def get_db():
        db = session_factory()
        try:
            yield db
        finally:
            db.close()

    @api.get("/departments", response_model=list[DepartmentRead])
    def list_departments(db: Session = Depends(get_db)):
        return db.scalars(select(Department).order_by(Department.id)).all()

    @api.get("/courses", response_model=list[CourseRead])
    def list_courses(db: Session = Depends(get_db)):
        return db.scalars(select(Course).order_by(Course.id)).all()

    @api.post("/students", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
    def create_student(student_data: StudentCreate, db: Session = Depends(get_db)):
        if db.get(Department, student_data.department_id) is None:
            raise HTTPException(status_code=404, detail="Department not found")
        try:
            return crud.create_student(db, student_data)
        except crud.DuplicateRecordError as error:
            raise HTTPException(status_code=409, detail=str(error)) from error

    @api.get("/students", response_model=list[StudentRead])
    def list_students(db: Session = Depends(get_db)):
        return crud.get_students(db)

    @api.get("/students/{student_id}", response_model=StudentRead)
    def read_student(student_id: int, db: Session = Depends(get_db)):
        student = crud.get_student(db, student_id)
        if student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return student

    @api.patch("/students/{student_id}/branch", response_model=StudentRead)
    def update_branch(
        student_id: int,
        branch_data: StudentBranchUpdate,
        db: Session = Depends(get_db),
    ):
        student = crud.update_student_branch(db, student_id, branch_data.branch)
        if student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return crud.get_student(db, student_id)

    @api.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
    def remove_student(student_id: int, db: Session = Depends(get_db)):
        if not crud.delete_student(db, student_id):
            raise HTTPException(status_code=404, detail="Student not found")
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    @api.post("/enrollments", response_model=EnrollmentRead, status_code=status.HTTP_201_CREATED)
    def enroll_student(enrollment_data: EnrollmentCreate, db: Session = Depends(get_db)):
        if db.get(Student, enrollment_data.student_id) is None:
            raise HTTPException(status_code=404, detail="Student not found")
        if db.get(Course, enrollment_data.course_id) is None:
            raise HTTPException(status_code=404, detail="Course not found")
        try:
            return crud.create_enrollment(
                db,
                student_id=enrollment_data.student_id,
                course_id=enrollment_data.course_id,
                term=enrollment_data.term,
                grade=enrollment_data.grade,
            )
        except crud.DuplicateRecordError as error:
            raise HTTPException(status_code=409, detail=str(error)) from error

    return api


app = create_app()
