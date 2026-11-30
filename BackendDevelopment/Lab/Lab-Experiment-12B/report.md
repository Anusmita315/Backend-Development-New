# Lab Experiment 12B: Cookies and Session Management

## 1. Aim
Demonstrate cookies and server-side session state with Express.

## 2. Objective
Set/read/delete cookies, count visits in a session, and show a basic login/logout state flow.

## 3. Problem Statement
Maintain and retrieve state across HTTP requests and demonstrate how it is created and cleared.

## 4. Theory / Concepts
Cookies are returned by clients with requests. `cookie-parser` exposes cookie values. `express-session` maintains server-side data associated with a session identifier; destroying a session clears that state.

## 5. Technologies and Tools Used
Node.js, Express.js, `cookie-parser`, `express-session`, JavaScript, HTML forms, HTTP cookies. Dependencies are declared in package files.

## 6. System / Project Structure
`server.js` is the login demo; `cookie-example.js` and `session-example.js` are standalone apps. `screenshots/` contains existing images; `index.html` and package files also exist.

## 7. Implementation
Cookie routes set/get/clear `username`. Session routes increment `req.session.views` and destroy the session. The main app displays a login form, stores username on POST, sets a sample theme cookie, welcomes logged-in users, then destroys the session on logout.

## 8. Important Code Explanation
URL-encoded middleware parses login form values. The main app configures `express-session`; logout destroys session data and clears `connect.sid`.

## 9. Execution / Testing
Run `npm install` and `npm start`; run standalone examples separately with Node. No automated suite or fresh execution was performed in this documentation task. Screenshots are not test logs.

## 10. Output / Results
The source produces cookie messages, visit counts, login/welcome output, and logout redirect.

## 11. Observations
All examples use port 3000. The main app uses a hard-coded secret and in-memory session store and does not verify credentials.

## 12. Challenges and Solutions
No code changes or verified debugging outcomes are claimed.

## 13. Learning Outcomes
The lab illustrates cookie/session lifecycle and state across requests.

## 14. Conclusion
These examples demonstrate state management basics, not production authentication.
