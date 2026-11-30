# Lab Examination: My Notes Application

## 1. Aim
Build a basic server-rendered notes manager backed by MongoDB.

## 2. Objective
Display, create, and delete notes through an Express application.

## 3. Problem Statement
Store note title, content, optional category, and creation time in MongoDB and present records in a browser.

## 4. Theory / Concepts
Express routes handle requests; EJS renders server data; URL-encoded middleware parses forms; the MongoDB driver provides collection operations such as `find`, `insertOne`, and `deleteOne`. ObjectIds identify documents.

## 5. Technologies and Tools Used
Node.js, Express.js, EJS, MongoDB Node.js driver, MongoDB, HTML, CSS. Dependencies are declared in package files.

## 6. System / Project Structure
`server.js`; `views/index.ejs`; `public/style.css`; `package.json`/lockfile; existing `README.md`.

## 7. Implementation
Startup connects to local MongoDB, database `notes_lab`, collection `notes`. GET `/` retrieves and renders documents. POST `/notes` trims required title/content, returns 400 if blank, inserts optional category and timestamp, then redirects. POST `/notes/:id/delete` removes the ObjectId match and redirects.

## 8. Important Code Explanation
`express.urlencoded` provides `req.body`; static middleware serves `public`. The EJS template iterates over notes and renders an empty state when none exist.

## 9. Execution / Testing
Start local MongoDB, run `npm install`, then `node server.js` and open port 3000. No live app/database testing occurred in this documentation task. The package test command is a placeholder that exits with failure.

## 10. Output / Results
Expected page includes a note form and stored notes, or an empty-state message. Create/delete redirect to the list.

## 11. Observations
Title/content are checked and trimmed. MongoDB is required at startup; invalid ObjectIds and database errors are not locally handled.

## 12. Challenges and Solutions
No fixes or verified debugging outcomes are claimed.

## 13. Learning Outcomes
The app demonstrates persistence, form processing, validation, EJS rendering, and static assets.

## 14. Conclusion
The source implements basic create/read/delete operations using MongoDB and server-rendered EJS.
