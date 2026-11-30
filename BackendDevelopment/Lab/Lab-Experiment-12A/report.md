# Lab Experiment 12A: Express.js Backend Tasks

## 1. Aim
Practice backend routing and request/response patterns with Express.js.

## 2. Objective
Implement five examples: basic routes, calculator API, student API, EJS timetable, and form handling.

## 3. Problem Statement
Show how a server accepts requests and returns text, HTML, JSON, or rendered views while reading query, route, JSON, and form data.

## 4. Theory / Concepts
Express maps method/path pairs to handlers. Query parameters carry operands; route parameters identify records. JSON and URL-encoded middleware parse request bodies. EJS renders server data. HTTP status codes communicate outcomes.

## 5. Technologies and Tools Used
Node.js, Express.js, JavaScript, EJS, HTML, and JSON. No package manifest is present, so versions are not pinned.

## 6. System / Project Structure
Five independent task folders each contain `server.js`. Tasks 4 and 5 also have `views/`. The parent includes `index.html`, screenshots, and an existing overall report.

## 7. Implementation
Task 1 returns text, HTML, and JSON. Task 2 performs six arithmetic operations from query values and checks division by zero. Task 3 lists, gets, and adds in-memory students. Task 4 renders a timetable using EJS. Task 5 displays and processes a student registration form.

## 8. Important Code Explanation
Task 2 converts query values using `Number`. Task 3 uses `express.json()`, returns 404 for missing IDs, and 201 after adding. Task 5 uses `express.urlencoded` for posted form data. Each task listens on port 3000.

## 9. Execution / Testing
Install Express in the task folder and EJS for Tasks 4/5; run `node server.js` and request the routes. No execution occurred in this documentation update. Existing screenshots are not automated test evidence.

## 10. Output / Results
Source defines text/HTML/JSON endpoints, calculator results, student JSON, timetable page, and form result. Records/form submissions are not persisted.

## 11. Observations
These are independent servers and cannot run together on the same port. The missing manifest means dependencies are not reproducibly pinned.

## 12. Challenges and Solutions
No code fix or verified debugging outcome is claimed.

## 13. Learning Outcomes
The tasks demonstrate routing, parsing inputs, API responses, status codes, templating, and form handling.

## 14. Conclusion
The five examples introduce Express request/response workflows with in-memory data and manual dependency setup.
