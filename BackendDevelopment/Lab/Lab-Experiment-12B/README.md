# Lab Experiment 12B: Cookies and Session Management

## Objective and problem
Demonstrate cookie lifecycle and session state, including a simple login/logout flow.

## Concepts and tools
Node.js, Express.js, `cookie-parser`, `express-session`, cookies, sessions, URL-encoded forms, redirects. `package.json` and lockfile declare dependencies.

## Files
- `server.js` — login/logout, session username, sample theme cookie.
- `cookie-example.js` — set/get/delete routes.
- `session-example.js` — visit count and destroy route.
- `package.json`, `package-lock.json`, `index.html`, `report.md`, `screenshots/` — support files.

## Setup and run
Run `npm install`, then `npm start` in this folder and open `http://localhost:3000`. Standalone examples run with `node cookie-example.js` or `node session-example.js`; all use port 3000, so run one at a time.

## Routes and expected output
Main app: GET `/`, POST `/login`, GET `/logout`. Cookie demo: GET `/set-cookie`, `/get-cookie`, `/delete-cookie`. Session demo: GET `/` increments visits and GET `/destroy` clears session. A browser retaining cookies can observe the state changes.

## Testing and observations
Screenshots for these flows are present, but no automated tests or fresh execution were performed for this documentation update. The main app uses a hard-coded session secret and default in-memory store; it is a teaching demo, not production authentication.
