# Lecture 8: Server-Side Rendering and Static Content

## Objective

Compare server-rendered pages using Express/EJS and FastAPI/Jinja2, and serve static assets from an Express application.

## Technologies Used

- Node.js and Express
- EJS
- Python and FastAPI
- Jinja2
- HTML and CSS
- Uvicorn

## Project Structure

~~~text
Lecture 8/
├── Part-B-Node-Express-EJS/ssr-demo/
│   ├── app.js
│   ├── views/
│   └── public/
├── Part-C-FastAPI-Jinja2/ssr-python/
│   ├── main.py
│   └── templates/
└── Part-D-Static-Content/express-static-demo/
    ├── app.js
    ├── views/
    └── public/
~~~

## Implementation

The Express/EJS example renders a home page and a student list from in-memory data. The FastAPI example uses Jinja2Templates to render a student page at the root route. The static-content example serves files from a public directory and renders a student list. These are separate sample applications.

## Important Code

~~~python
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="students.html",
        context={"students": students}
    )
~~~

## API Endpoints

These routes return HTML pages rather than a JSON API.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Render a home or student page, depending on the sample |
| GET | /students | Render the student list in the Express examples |

## Testing and Verification

No automated tests, screenshots, or execution logs were found. The examples can be started independently using their application entry points and package files.

## Screenshots / Evidence

No screenshots were found in this lecture folder. Recommended evidence: one rendered page from the EJS app, one from the Jinja2 app, and one page showing a served static asset.

## Key Learning Outcomes

- Render dynamic HTML on the server with EJS and Jinja2.
- Pass data from a route handler into a template.
- Serve static files from a public directory.
- Recognize the difference between rendered HTML and JSON API responses.

## Conclusion

The lecture folder contains separate Express and FastAPI examples for server-rendered student pages, plus an Express static-content example.
