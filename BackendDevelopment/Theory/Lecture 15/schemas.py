from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


BranchName = Literal["CSE", "ECE", "IT", "ME", "CE"]


class DepartmentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class CourseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    course_code: str
    title: str
    credits: int
    department_id: int


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=16, le=100)
    branch: BranchName
    department_id: int = Field(gt=0)


class StudentBranchUpdate(BaseModel):
    branch: BranchName


class EnrollmentCreate(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)
    term: str = Field(min_length=3, max_length=20)
    grade: Optional[Literal["A", "B", "C", "D", "F"]] = None


class EnrollmentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    course_id: int
    term: str
    grade: Optional[str]
    course: CourseRead


class StudentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    age: int
    branch: BranchName
    department_id: int
    department: DepartmentRead
    enrollments: List[EnrollmentRead]
