# Lab Examination: My Notes

## Objective and problem
Create a browser-based notes app that lists, creates, and deletes MongoDB notes.

## Concepts and tools
Node.js, Express.js, MongoDB Node driver, MongoDB, EJS, forms, static CSS, URL-encoded body parsing, basic input validation, ObjectId deletion.

## Files
- `server.js` — database connection and list/create/delete routes.
- `views/index.ejs` — note form/list.
- `public/style.css` — stylesheet.
- `package.json`, `package-lock.json` — dependencies.
- `report.md` — lab report.

## Setup and run
Start MongoDB at `mongodb://127.0.0.1:27017`. From this directory run `npm install`, then `node server.js`; visit `http://localhost:3000`. Database is `notes_lab`, collection `notes`, port 3000.

## Routes and expected output
GET `/` renders notes or “No notes available.” POST `/notes` rejects blank title/content (400), otherwise inserts a note and redirects. POST `/notes/:id/delete` deletes by ObjectId and redirects.

## Testing and result
No app/database execution was performed during this documentation task. The configured npm test script is a placeholder that exits with an error, not an application test suite. Runtime requires local MongoDB. Invalid ObjectIds/database failures are not explicitly handled in route code.
