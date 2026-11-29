# Lecture 13: Relational and NoSQL Database Basics

## Objective

Practice basic student data operations in PostgreSQL and MongoDB and compare relational tables with document collections.

## Technologies Used

- PostgreSQL SQL
- MongoDB shell JavaScript
- Relational tables and document collections

## Project Structure

~~~text
Lecture 13/
├── student_management.sql
├── mongodb_students.js
├── sql-vs-mongodb.md
└── postgresql-quick-reference.md
~~~

## Implementation

The PostgreSQL script creates a student_management database and a students table with an identity primary key, required name and branch fields, a unique email, and an enrollment date. It inserts sample rows and demonstrates selection, filtering, update, and delete statements. The MongoDB script inserts student documents and queries by branch and enrollment date. The comparison Markdown file is empty, and the PostgreSQL quick reference currently contains only the psql entry command.

## Important Code

~~~sql
SELECT * FROM students
WHERE branch = 'CSE';

UPDATE students
SET branch = 'CSE'
WHERE id = 2;
~~~

## Testing and Verification

The folder contains SQL and MongoDB scripts, but no database execution log, automated test suite, or screenshots were found. The scripts have not been verified against a live database as part of this report.

## Screenshots / Evidence

No screenshots were found. Recommended evidence: PostgreSQL query output for the student filters and MongoDB output for the branch query.

## Key Learning Outcomes

- Define relational tables with primary-key, uniqueness, and required-field constraints.
- Insert, select, update, and delete student records in SQL.
- Store student records as MongoDB documents and query document fields.
- Compare table rows with document records.

## Conclusion

The available materials demonstrate introductory PostgreSQL and MongoDB student-data operations. The planned written comparison is not present in the current Markdown file.
