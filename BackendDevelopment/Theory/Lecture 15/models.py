from sqlalchemy import (
    CheckConstraint,
    Column,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from database import Base


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(80), nullable=False, unique=True)

    students = relationship(
        "Student", back_populates="department", cascade="all, delete-orphan"
    )
    courses = relationship(
        "Course", back_populates="department", cascade="all, delete-orphan"
    )


class Student(Base):
    __tablename__ = "students"
    __table_args__ = (
        CheckConstraint(
            "branch IN ('CSE', 'ECE', 'IT', 'ME', 'CE')",
            name="check_student_branch",
        ),
        CheckConstraint("age >= 16 AND age <= 100", name="check_student_age"),
    )

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(254), nullable=False, unique=True, index=True)
    age = Column(Integer, nullable=False)
    branch = Column(String(3), nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.id", ondelete="CASCADE"),
        nullable=False,
    )

    department = relationship("Department", back_populates="students")
    enrollments = relationship(
        "Enrollment", back_populates="student", cascade="all, delete-orphan"
    )


class Course(Base):
    __tablename__ = "courses"
    __table_args__ = (
        CheckConstraint("credits >= 1 AND credits <= 6", name="check_course_credits"),
    )

    id = Column(Integer, primary_key=True)
    course_code = Column(String(12), nullable=False, unique=True)
    title = Column(String(120), nullable=False)
    credits = Column(Integer, nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.id", ondelete="CASCADE"),
        nullable=False,
    )

    department = relationship("Department", back_populates="courses")
    enrollments = relationship(
        "Enrollment", back_populates="course", cascade="all, delete-orphan"
    )


class Enrollment(Base):
    __tablename__ = "enrollments"
    __table_args__ = (
        UniqueConstraint("student_id", "course_id", name="unique_student_course"),
        CheckConstraint(
            "grade IS NULL OR grade IN ('A', 'B', 'C', 'D', 'F')",
            name="check_enrollment_grade",
        ),
    )

    id = Column(Integer, primary_key=True)
    student_id = Column(
        Integer,
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
    )
    course_id = Column(
        Integer,
        ForeignKey("courses.id", ondelete="CASCADE"),
        nullable=False,
    )
    term = Column(String(20), nullable=False)
    grade = Column(String(1), nullable=True)

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
