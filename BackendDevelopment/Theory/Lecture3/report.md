# Lecture 3: Backend Routes and Responses with Express and Flask

## Objective

Practice building small backend servers, defining routes, and returning text, HTML, and JSON responses using Express and Flask.

## Technologies Used

- JavaScript and Node.js with Express
- Python with Flask
- EJS templates
- JSON and HTTP

## Project Structure

~~~text
Lecture3/
├── Task-1-Hello-World/
├── Task-2-Multiple-Routes/
├── Task-3-JSON-Data/
├── Task-4-HTML-Responses/
├── Task-5-EJS-Templating/
├── Task-6-Flask-Hello-World/
├── Task-7-Flask-Routes-JSON-POST/
└── Task-8-DevTools/
~~~

## Implementation

The separate Express exercises return a plain-text welcome, student data as JSON, generated HTML, and an EJS-rendered page. One Express exercise uses an in-memory student list with branch filtering and ID lookup. The Flask exercises provide a hello response and a small JSON API with list, create, and detail behavior. Missing student IDs return a 404 JSON error.

## Important Code

~~~javascript
app.get("/students/:id", (req, res) => {
    const student = students.find(
        s => s.id === parseInt(req.params.id)
    );

    if (student) {
        res.json(student);
    } else {
        res.status(404).json({ error: "Student not found" });
    }
});
~~~

The Flask POST route reads JSON from the request and adds it to the in-memory list.

## API Endpoints

The examples are separate applications; these routes do not belong to one combined server.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Return a welcome response |
| GET | /students | Return the student list |
| GET | /students/branch/:branch | Filter students by branch |
| GET | /students/:id | Return one student or a 404 |
| POST | /students | Add a JSON student in the Flask example |

## Testing and Verification

The folder contains exercise code and a DevTools screenshot, but no automated test suite or execution log was found. The code uses in-memory example data; persistence is not implemented.

## Screenshots / Evidence

Existing evidence includes Task-8-DevTools/Devtools.png. Other task evidence can be captured by running the individual Express or Flask examples and requesting their routes.

## Key Learning Outcomes

- Define routes in Express and Flask.
- Return text, HTML, and JSON.
- Read route parameters and filter a list.
- Handle a missing record with a 404 response.
- Accept a JSON POST request.

## Conclusion

The lecture folder contains beginner route and response examples in both Express and Flask, including a small in-memory student API.
