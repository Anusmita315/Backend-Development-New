# Lab Experiment 12A: Express.js Backend Tasks

## Objective and problem
Practice routes and request/response handling through five independent servers: basic responses, calculator, student API, EJS timetable, and form submission.

## Concepts and tools
Node.js, Express.js, JavaScript, EJS, HTML/JSON, HTTP methods/statuses, route/query parameters, body parsing, and server-side rendering. There is no `package.json`; dependency versions are not pinned.

## Structure
- `Task-1-Basic-Server/server.js` — `/name`, `/roll`, `/branch`.
- `Task-2-Calculator-API/server.js` — arithmetic query routes.
- `Task-3-Student-Management/server.js` — in-memory student list/get/add API.
- `Task-4-EJS-Timetable/server.js`, `views/timetable.ejs` — timetable rendering.
- `Task-5-Form-Handling/server.js`, `views/form.ejs`, `views/result.ejs` — registration flow.
- `index.html`, task screenshots, `report.md` — existing support material.

## Setup and run
Install Node.js. In each task directory install Express (`npm install express`); install EJS too for Tasks 4 and 5 (`npm install ejs`). Run `node server.js` in one task directory at a time. All servers use port 3000. Setup is not pinned because the folder has no package manifest.

## Routes and expected output
Task 1: GET `/name`, `/roll`, `/branch`. Task 2: GET `/add?a=10&b=5` and corresponding `/subtract`, `/multiply`, `/divide`, `/modulus`, `/power`. Task 3: GET `/students`, GET `/students/:id`, POST `/students/add` with JSON. Task 4: GET `/timetable`. Task 5: GET/POST `/register` using form fields. Calculator responds with JSON; student lookup returns 404 when absent and add returns 201.

## Testing and result
Screenshots exist for selected outputs. No server or automated tests were run for this documentation update. Student/form data is not persisted.
