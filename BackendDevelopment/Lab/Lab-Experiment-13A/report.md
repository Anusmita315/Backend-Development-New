# Lab Experiment 13A: Mongoose User Management

## 1. Aim
Build a basic user application using Express, Mongoose, and MongoDB.

## 2. Objective
Define a Mongoose model and demonstrate creating, looking up, and listing users.

## 3. Problem Statement
Accept user details through a web form and perform basic database-backed operations.

## 4. Theory / Concepts
Mongoose schemas define document shape and validation. Models provide operations such as `save`, `findOne`, and `find`. MongoDB runs as a separate service.

## 5. Technologies and Tools Used
Node.js, Express.js, Mongoose, MongoDB, JavaScript, HTML forms. Dependencies are recorded in package files.

## 6. System / Project Structure
`server.js` contains the app, schema/model, database connection, and routes; package files define dependencies.

## 7. Implementation
The app connects to `mongodb://localhost:27017/userdb`. `User` fields are required username/email/password, with unique username/email and a default creation timestamp. Routes serve forms, save users, look up login credentials, and list records.

## 8. Important Code Explanation
Signup awaits `save()` and detects duplicate key error code 11000. Login calls `findOne`; listing calls `find()`. Express middleware parses JSON and URL-encoded form bodies.

## 9. Execution / Testing
Install dependencies, start local MongoDB, and run `node server.js`. No live app/database execution occurred and no automated test suite is present.

## 10. Output / Results
Source defines registration, login, and user-list pages/messages; successful database behavior depends on MongoDB availability.

## 11. Observations
The schema does not define email-format validation. Passwords are stored and compared as plain text; no session authentication is implemented.

## 12. Challenges and Solutions
No verified debugging work or code changes are claimed.

## 13. Learning Outcomes
The implementation demonstrates schema-backed MongoDB operations from Express handlers.

## 14. Conclusion
This is a learning CRUD/authentication example; security controls are insufficient for production use.
