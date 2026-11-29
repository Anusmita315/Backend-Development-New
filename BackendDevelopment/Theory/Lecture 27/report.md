# Lecture 27: Django Middleware and Request Logging

## Objective

Add middleware that observes each HTTP request and response and records basic request information and processing time.

## Technologies Used

- Python
- Django 6.1.3, as identified in the project settings header
- SQLite, configured by the project
- Python logging and time.perf_counter

## Project Structure

~~~text
Lecture 27/
├── manage.py
├── student_system/
│   ├── settings.py
│   └── urls.py
└── students/
    ├── middleware.py
    ├── views.py
    ├── urls.py
    └── tests.py
~~~

## Implementation

SimpleLoggingMiddleware is enabled in MIDDLEWARE and logs the request method and full path before dispatch. After the response returns, it logs the status code and elapsed milliseconds. The students app provides simple list and detail JSON endpoints. The Student model is empty, and tests.py contains only a placeholder.

## Important Code

~~~python
start_time = time.perf_counter()
response = self.get_response(request)
duration_ms = (time.perf_counter() - start_time) * 1000
~~~

The middleware logs the measured duration with the response status.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/students/ | Return an empty student list and endpoint message |
| GET | /api/students/<student_id>/ | Return the requested ID and endpoint message |

## Testing and Verification

The project has no implemented automated test methods. No check or test execution evidence was found; a passing result is not claimed.

## Screenshots / Evidence

No screenshots were found. Recommended evidence: terminal log lines showing a request method/path and the response status/duration, plus one JSON response.

## Key Learning Outcomes

- Place middleware in Django's request/response flow.
- Measure request handling time with a monotonic performance counter.
- Configure a named logger for middleware output.
- Keep response data and request logging concerns separate.

## Conclusion

The lecture implements a configurable request/response logging middleware and two simple JSON endpoints; database-backed student records and tests are not present.
