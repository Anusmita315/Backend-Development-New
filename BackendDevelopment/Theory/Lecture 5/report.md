# Lecture 5: CRUD APIs with FastAPI

## Objective

Build and explore REST-style CRUD endpoints for student and course records using FastAPI and Pydantic models.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- In-memory Python lists

## Project Structure

~~~text
Lecture 5/
├── Task-1-FastAPI-CRUD.py
├── Task-1-Swagger.png
└── Lab Exercise/
    ├── Task-1-Course-API.py
    └── API documentation and filtering screenshots
~~~

## Implementation

The student API defines Student and StudentCreate schemas and keeps sample records in memory. It supports listing and optional branch filtering, retrieving a record by ID, creating with status 201, updating, and deleting. Missing IDs raise HTTP 404. A separate lab file implements a similar course CRUD API with department filtering. Data is not persisted to a database.

## Important Code

~~~python
@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")
~~~

## API Endpoints

Student API:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /students | List students; optional branch query |
| GET | /students/{student_id} | Retrieve one student |
| POST | /students | Create a student; returns 201 |
| PUT | /students/{student_id} | Update a student |
| DELETE | /students/{student_id} | Delete a student; returns 204 |

The course lab provides equivalent operations under /courses, with department filtering and course IDs.

## Testing and Verification

No automated test module or test execution log was found. Existing Swagger, ReDoc, and department-filter screenshots document API exploration; they do not establish an automated test result.

## Screenshots / Evidence

Existing evidence includes Task-1-Swagger.png and Lab Exercise/Lab-Exercise-3-Swagger.png, Lab-Exercise-4-ReDoc.png, and Lab-Exercise-5-Department-Filter.png.

## Key Learning Outcomes

- Define request and response schemas with Pydantic.
- Implement CRUD operations and query filtering.
- Return appropriate HTTP status codes and 404 errors.
- Explore generated API documentation.

## Conclusion

The lecture includes working in-memory student and course CRUD examples with typed API schemas and HTTP error handling.
