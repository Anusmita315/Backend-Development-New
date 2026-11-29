# Lecture 4: HTTP Requests and API Inspection

## Objective

Use browser and command-line tools to inspect API requests and responses, and consume a student endpoint from JavaScript.

## Technologies Used

- JavaScript Fetch API
- HTTP
- Browser Developer Tools
- cURL
- Postman

## Project Structure

~~~text
Lecture 4/
├── index.html
├── Lab Exercise 4/
│   └── fetch-students.js
└── Task and lab screenshots
~~~

## Implementation

The JavaScript exercise requests JSON from http://localhost:3000/students, filters the returned records to students in the CSE branch, and logs the filtered list. The remaining files are named screenshots documenting browser, cURL, and Postman exercises; no backend server source is included in this folder.

## Important Code

~~~javascript
fetch("http://localhost:3000/students")
    .then(response => response.json())
    .then(students => {
        const cseStudents = students.filter(
            student => student.branch === "CSE"
        );
        console.log("CSE Students:", cseStudents);
    })
    .catch(error => console.error("Error:", error));
~~~

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | http://localhost:3000/students | Fetch student JSON for the client-side filter exercise |

The service itself is external to the files in this lecture folder.

## Testing and Verification

There are no automated tests in the folder. Existing screenshots provide evidence for the DevTools, cURL, and Postman tasks. The Fetch example includes a catch handler for request errors.

## Screenshots / Evidence

Existing screenshots include Task-1-DevTools.png, Task-2-curl.png, Task-3-Postman.png, Task-4-Browser-DevTools.png, Task-4-Postman.png, Task-5-Postman.png, Task-5-curl.png, Lab-Exercise-1-DevTools.png, Lab-Exercise-2-curl.png, Lab-Exercise-3-Postman.png, Lab-Exercise-5-curl-v.png, and Lab Exercise 4/Lab-Exercise-4-fetch.png.

## Key Learning Outcomes

- Inspect HTTP requests and responses using development tools.
- Make a browser-side Fetch request and parse JSON.
- Filter API data in JavaScript.
- Handle a failed request with a catch handler.

## Conclusion

The lecture materials demonstrate API inspection workflows and a small Fetch client that reads and filters student data.
