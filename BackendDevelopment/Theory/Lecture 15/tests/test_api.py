import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base
from main import create_app
from models import Course, Department, Enrollment, Student


@pytest.fixture
def api_client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )
    test_app = create_app(test_engine, TestSessionLocal)

    with TestClient(test_app) as client:
        db = TestSessionLocal()
        department = Department(name="Computing")
        db.add(department)
        db.flush()
        course = Course(
            course_code="CS101",
            title="Programming Fundamentals",
            credits=4,
            department_id=department.id,
        )
        db.add(course)
        db.commit()
        department_id = department.id
        course_id = course.id
        db.close()

        yield client, department_id, course_id

    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def create_student(client, department_id, email="aarav@example.com"):
    return client.post(
        "/students",
        json={
            "name": "Aarav Sharma",
            "email": email,
            "age": 20,
            "branch": "CSE",
            "department_id": department_id,
        },
    )


def test_create_and_read_student_with_department_relationship(api_client):
    client, department_id, _course_id = api_client

    response = create_student(client, department_id)

    assert response.status_code == 201
    created = response.json()
    assert created["name"] == "Aarav Sharma"
    assert created["department"]["name"] == "Computing"
    assert created["enrollments"] == []

    read_response = client.get(f"/students/{created['id']}")
    assert read_response.status_code == 200
    assert read_response.json()["email"] == "aarav@example.com"


def test_list_students_returns_created_records(api_client):
    client, department_id, _course_id = api_client
    create_student(client, department_id)

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["branch"] == "CSE"


def test_update_student_branch(api_client):
    client, department_id, _course_id = api_client
    student_id = create_student(client, department_id).json()["id"]

    response = client.patch(
        f"/students/{student_id}/branch",
        json={"branch": "IT"},
    )

    assert response.status_code == 200
    assert response.json()["branch"] == "IT"


def test_delete_student_removes_student(api_client):
    client, department_id, _course_id = api_client
    student_id = create_student(client, department_id).json()["id"]

    delete_response = client.delete(f"/students/{student_id}")

    assert delete_response.status_code == 204
    assert client.get(f"/students/{student_id}").status_code == 404
    assert client.get("/students").json() == []


def test_pydantic_rejects_invalid_email_age_and_branch(api_client):
    client, department_id, _course_id = api_client

    response = client.post(
        "/students",
        json={
            "name": "A",
            "email": "not-an-email",
            "age": 12,
            "branch": "ARTS",
            "department_id": department_id,
        },
    )

    assert response.status_code == 422
    assert len(response.json()["detail"]) >= 4


def test_duplicate_email_is_rejected(api_client):
    client, department_id, _course_id = api_client
    create_student(client, department_id)

    response = create_student(client, department_id)

    assert response.status_code == 409
    assert "email" in response.json()["detail"].lower()


def test_enrollment_links_student_and_course(api_client):
    client, department_id, course_id = api_client
    student_id = create_student(client, department_id).json()["id"]

    response = client.post(
        "/enrollments",
        json={
            "student_id": student_id,
            "course_id": course_id,
            "term": "2026 Fall",
        },
    )

    assert response.status_code == 201
    assert response.json()["course"]["course_code"] == "CS101"
    student_response = client.get(f"/students/{student_id}")
    assert len(student_response.json()["enrollments"]) == 1


def test_duplicate_enrollment_is_rejected(api_client):
    client, department_id, course_id = api_client
    student_id = create_student(client, department_id).json()["id"]
    enrollment = {
        "student_id": student_id,
        "course_id": course_id,
        "term": "2026 Fall",
    }
    assert client.post("/enrollments", json=enrollment).status_code == 201

    response = client.post("/enrollments", json=enrollment)

    assert response.status_code == 409


def test_department_and_course_lists(api_client):
    client, _department_id, _course_id = api_client

    assert client.get("/departments").json()[0]["name"] == "Computing"
    assert client.get("/courses").json()[0]["course_code"] == "CS101"


def test_unknown_department_is_rejected(api_client):
    client, _department_id, _course_id = api_client

    response = create_student(client, department_id=999)

    assert response.status_code == 404
