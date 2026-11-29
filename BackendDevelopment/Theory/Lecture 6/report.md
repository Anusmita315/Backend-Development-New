# Lecture 6: Sessions, Cookies, and Query Strings

## Objective

Practice maintaining session state, setting and reading cookies, and extracting query-string values in Express.

## Technologies Used

- JavaScript and Node.js
- Express
- express-session
- cookie-parser
- HTTP cookies and URL query strings

## Project Structure

~~~text
Lecture 6/
├── Task-1-Sessions.js
├── Task-2-Cookies.js
├── Task-3-Query-Strings.js
└── Task screenshots
~~~

## Implementation

The session example assigns a username to the session, checks it on a profile route, and destroys the session on logout. The cookie example sets, reads, and clears a username cookie; the cookie is marked HttpOnly, while Secure is false in this local example. The query-string example reads user and role values from the request URL and formats a response.

## Important Code

~~~javascript
app.get('/profile', (req, res) => {
  if (req.session.username) {
    res.send('Welcome ' + req.session.username);
  } else {
    res.send('Please log in first.');
  }
});
~~~

## API Endpoints

These routes belong to three separate Express examples.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /login | Set a session username |
| GET | /profile | Read session state |
| GET | /logout | Destroy the session |
| GET | /setcookie | Set the username cookie |
| GET | /getcookie | Read the username cookie |
| GET | /deletecookie | Clear the cookie |
| GET | /welcome?user=...&role=... | Read query-string parameters |

## Testing and Verification

No automated tests or execution log were found. Existing screenshots document each session, cookie, and query-string task.

## Screenshots / Evidence

Existing evidence includes Task-1-Sessions.png, Task-2-Cookies.png, and Task-3-Query-Strings.png.

## Key Learning Outcomes

- Store state across requests with an Express session.
- Set, inspect, and clear browser cookies.
- Read query-string parameters from an Express request.
- Distinguish session-backed state from URL and cookie data.

## Conclusion

The folder contains three focused Express exercises demonstrating session state, cookie handling, and query-string processing.
