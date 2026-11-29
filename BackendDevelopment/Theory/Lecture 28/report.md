# Lecture 28: Integrating Third-Party APIs and Services

## Objective

Call an external JSON service from Django through a separate utility, handle common failures, and test the integration without a live request.

## Technologies Used

- Python
- Django 6.1.3, as identified in the project settings header
- Requests
- SQLite, configured in Django

## Project Structure

~~~text
Lecture 28/
├── manage.py
├── student_system/
│   ├── settings.py
│   └── urls.py
└── students/
    ├── utils.py
    ├── views.py
    ├── urls.py
    └── tests.py
~~~

## Implementation

The utility requests a JSONPlaceholder post with a two-second timeout, checks the HTTP status, and parses JSON. Its exception branches cover timeouts, request exceptions, and ValueError. Requests JSONDecodeError is also a RequestException, so with the current exception order it reaches the request-exception branch before the ValueError branch. The view returns successful JSON or an HTTP 503 JSON error. The project URL configuration includes the students URLs under /api/students/. The students app is included in INSTALLED_APPS.

## Important Code

~~~python
response = requests.get(url, timeout=2)
response.raise_for_status()
return {"data": response.json(), "error": None}
~~~

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/students/external/<post_id>/ | Fetch a post from the configured external service |

## Testing and Verification

students/tests.py contains three tests: a mocked successful service response, a mocked timeout, and a view response test verifying HTTP 503 and its JSON error. The mocked tests patch students.utils.requests.get and do not make a real internet request. In the recorded project verification, manage.py check passed and manage.py test students passed all 3 tests.

## Screenshots / Evidence

The folder includes Browser API response.png. Recommended additional evidence: the mocked test run showing all three tests pass.

## Key Learning Outcomes

- Make HTTP requests with Requests and an explicit timeout.
- Keep external-service code out of the view.
- Convert network and parsing failures into stable application errors.
- Mock external calls for deterministic tests.

## Conclusion

The project implements a small third-party API integration with failure handling and mocked tests; the recorded system check and all three student tests passed.
