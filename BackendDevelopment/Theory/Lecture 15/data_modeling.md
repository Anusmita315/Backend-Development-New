# Data Modeling Notes

## From Business Requirements to Models

For a student management system, the requirements are to store student identity and contact details, group students by department, define courses, and record which students take which courses in a term. These rules lead to four entities: Department, Student, Course, and Enrollment.

## Modeling Levels

### Conceptual model

The conceptual model identifies the business entities and relationships without choosing a database:

- A department has many students and courses.
- A student belongs to one department.
- A student can take many courses, and a course can have many students.
- Enrollment resolves the many-to-many student/course relationship and holds term and grade information.

### Logical model

The logical model defines attributes and keys:

- Department: department_id, name.
- Student: student_id, name, email, age, branch, department_id.
- Course: course_id, course_code, title, credits, department_id.
- Enrollment: enrollment_id, student_id, course_id, term, grade.

Student email and department name are unique. Course code is unique. A student/course pair can occur only once in this model.

### Physical model

The physical model chooses SQL types and constraints. models.py implements integer primary keys, bounded string columns, foreign keys, unique constraints, check constraints for branch/age/credits/grade, and SQLite storage through SQLAlchemy.

## E-Commerce Conceptual Model

The conceptual e-commerce model consists of Customer, Order, Product, Category, and OrderItem. A customer places many orders. An order contains one or more order items. Each order item refers to one product and stores the quantity and purchase-time price. A product can belong to a category, and a category can contain many products. OrderItem resolves the many-to-many relationship between orders and products.

## Blog, Post, and Comment ODM Exercise

mongoose/models/post.js defines a Post document with a required title and body, a Student reference for its author, and embedded Comment subdocuments. Embedded comments have required author names and text. mongoose/validate_schemas.js checks valid and invalid Student and Post documents without requiring a running MongoDB server.
