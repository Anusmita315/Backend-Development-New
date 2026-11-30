# Lecture 15: Data Modeling: Designing Models for Applications

## 1. Introduction

This practical models a Student Management System with SQLAlchemy and SQLite, exposes CRUD operations through FastAPI, validates request data with Pydantic, and demonstrates Mongoose schema validation for Student and Blog/Post/Comment documents.

## 2. Objectives

- Translate student and course requirements into entities, fields, keys, and relationships.
- Use an ORM to map Python classes to relational tables.
- Create, read, update, and delete student records.
- Validate data before it reaches the database.
- Compare relational modeling with an ODM document schema.

## 3. Lecture 15 Concepts

The implementation distinguishes entity models from API validation schemas. SQLAlchemy maps Python model classes to tables and manages database sessions. Pydantic validates incoming API data and serializes model responses. Mongoose schemas define document fields and validation rules for MongoDB. A schema describes structure and constraints; it does not itself demonstrate a live database deployment.

## 4. Data Modeling Levels

- **Conceptual:** identify business entities and relationships without choosing database types. For this system, departments have students and courses; students take courses.
- **Logical:** define attributes, primary keys, foreign keys, and relationship cardinality. Enrollment resolves the many-to-many Student/Course relationship.
- **Physical:** select database columns, SQL types, indexes, unique constraints, check constraints, and foreign-key behavior. models.py applies these choices to SQLite through SQLAlchemy.

## 5. Business Requirements to Data Model

The student-management requirements become Department, Student, Course, and Enrollment entities. The mapping and an e-commerce example are documented in data_modeling.md. The e-commerce conceptual entities are Customer, Order, Product, Category, and OrderItem. OrderItem stores quantity and purchase-time price and resolves the many-to-many Order/Product relationship.

## 6. SQLAlchemy ORM

database.py defines the SQLAlchemy declarative base, SQLite engine, session factory, and foreign-key enforcement. models.py declares relational tables as Python classes. crud.py contains database operations; main.py connects them to FastAPI routes. The default database is student_management.db, configurable through DATABASE_URL.

## 7. Student Management System Data Model

| Model | Main fields | Constraints |
|---|---|---|
| Department | id, name | Primary key; unique, required name |
| Student | id, name, email, age, branch, department_id | Primary key; unique required email; department foreign key; age and branch checks |
| Course | id, course_code, title, credits, department_id | Primary key; unique course code; department foreign key; credits check |
| Enrollment | id, student_id, course_id, term, grade | Student/course foreign keys; unique student-course pair; grade check |

A student email must be unique. Branch is limited to CSE, ECE, IT, ME, or CE. Age must be 16–100. Course credits must be 1–6. A grade, when present, must be A, B, C, D, or F.

## 8. Database Relationships

- Department to Student is one-to-many.
- Department to Course is one-to-many.
- Student to Course is many-to-many through Enrollment.
- Enrollment stores term and optional grade.
- Deleting a Student cascades to that student's Enrollment rows.

The API response schemas include related department and course information to make ORM relationships visible in returned JSON.

## 9. CRUD Implementation

crud.py implements student creation, list/retrieve, branch update, and deletion. It also creates an enrollment.

~~~python
student = Student(**student_data.model_dump())
db.add(student)
db.commit()
db.refresh(student)
~~~

The demo_crud.py command shows database changes in sequence: create a student and enrollment, read the student, change the branch from CSE to IT, delete the student, and confirm the enrollment is removed.

## 10. Mongoose ODM

mongoose/models/student.js defines a Student document schema. mongoose/models/post.js defines a Post with a Student author reference and embedded Comment subdocuments. validate_schemas.js constructs valid and invalid documents and runs Mongoose validation without connecting to MongoDB.

## 11. Data Validation

Validation is applied at two layers:

- Pydantic checks incoming API payloads before CRUD operations.
- SQLAlchemy/database constraints enforce unique values, valid branch/age/credit/grade values, and foreign-key relationships.

Mongoose schema validation provides analogous checks for documents. Its unique email setting declares a MongoDB index; duplicate-key enforcement requires an actual MongoDB database and index creation.

## 12. Pydantic Validation

StudentCreate validates name length, EmailStr format, age from 16 to 100, branch membership, and a positive department ID. Invalid request data returns HTTP 422. A missing department returns 404, and a duplicate email returns 409.

## 13. Mongoose Validation

The Student schema checks required and trimmed name, email, branch, and age values. Email is lowercased, checked against a simple email pattern, and declared unique. Branch uses the same five-value enum; age has minimum 16 and maximum 100.

The Post schema checks title/body and required author reference. Embedded Comment documents require an author name and comment text. The Node validation script exercises valid and invalid Student/Post/Comment documents and verifies that a unique email index is declared.

## 14. Testing Performed

- Python/FastAPI suite: .venv/bin/pytest -q — 10 passed.
- Mongoose schemas: npm test — validation checks passed.
- Dependency audit: npm audit --omit=dev — zero vulnerabilities.
- CRUD demonstration: .venv/bin/python demo_crud.py — completed and printed created, updated, and deleted record states.
- Live API smoke check: 9 checks passed for department/course reads, student create/read/update/delete, enrollment relationship, 404 after deletion, and /docs.
- Initial test-tool issues were corrected: pytest.ini now sets the project import path, FastAPI uses a lifespan handler, and the Mongoose test uses asynchronous validate() rather than deprecated validateSync().

The Mongoose checks validate schema behavior locally; no live MongoDB connection or database CRUD was tested.

## 15. Results / Observations

The Python API tests use an isolated in-memory SQLite database. All 10 passed. The live CRUD demonstration printed one student after creation, showed the updated IT branch, and showed enrollment rows changing from 1 before student deletion to 0 afterward. The student list was empty after deletion.

The live API returned expected statuses: create 201, reads and update 200, delete 204, and read-after-delete 404. The Mongoose validation script passed and npm reported zero vulnerabilities in production dependencies.

## 16. Best Practices

- Separate SQLAlchemy models, Pydantic schemas, CRUD operations, and API routes.
- Use primary/foreign keys and database constraints in addition to request validation.
- Keep email unique and validate ranges/enums at input and storage layers.
- Use a session per request and close it with a dependency.
- Use isolated test databases and create test records within tests.
- Keep dependencies pinned in requirements.txt and package-lock.json.
- Treat Mongoose unique as an index constraint; validate database uniqueness against a running MongoDB instance.
- Keep generated environments and local SQLite files out of Git with .gitignore.

## 17. Learning Outcomes

The practical demonstrates conceptual-to-physical modeling, ORM classes and relationships, SQL CRUD, API validation with Pydantic, document schema validation with Mongoose, and the role of constraints in protecting data integrity.

## 18. Conclusion

Lecture 15 now contains a runnable SQLAlchemy/FastAPI Student Management implementation, an isolated 10-test API suite, a repeatable CRUD database demonstration, an e-commerce model-design note, and Mongoose Student and Blog/Post/Comment validation examples. The Python and Mongoose tests passed; live MongoDB integration was not part of this implementation.
