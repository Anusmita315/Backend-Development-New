# Lecture 29: Testing and Debugging Django Applications

## Objective

Test Django endpoints and database behavior, mock a third-party service, and demonstrate diagnosing an incorrect HTTP status with a focused test.

## Technologies Used

- Python
- Django 4.2.30
- SQLite
- Requests
- Django Debug Toolbar, configured for DEBUG mode

## Project Structure

~~~text
Lecture 29/
├── manage.py
├── student_system/
│   ├── settings.py
│   └── urls.py
├── students/
│   ├── models.py
│   ├── migrations/
│   ├── views.py
│   ├── utils.py
│   ├── urls.py
│   └── tests.py
├── requirements.txt
└── db.sqlite3
~~~

## Implementation

The Student model contains name and email fields. The API includes health, student list, student detail, and external post routes. The external-service utility uses Requests with a timeout and defines exception branches for timeouts, request exceptions, and ValueError. Django Debug Toolbar is installed and included only when DEBUG is true. The health endpoint returns status 200.

The tests use Django TestCase for API/database checks and SimpleTestCase for mocked external requests. Student test records are created inside each test.

## Important Code

~~~python
def health_check(request):
    return JsonResponse({"status": "ok"}, status=200)
~~~

The health test checks both the HTTP status and the JSON status field.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/health/ | Health status |
| GET | /api/students/ | Student list |
| GET | /api/students/<student_id>/ | Student record |
| GET | /api/external/<post_id>/ | External JSONPlaceholder post |

## Testing and Verification

The suite contains 6 tests: four health/list/detail/database API tests, plus mocked external-service success and timeout tests. The recorded verification includes a passing Django system check and 6 passing tests. The test suite uses Django's isolated test database.

The debugging exercise temporarily changed the health status from 200 to 201. The focused health test failed with expected 200 and actual 201. The incorrect status argument was restored to 200, after which the focused test and full suite passed.

## Screenshots / Evidence

Existing evidence includes Django automated test suite successfully passed all tests..png and Intentional defect detected: the health endpoint returned HTTP 201 instead of the expected HTTP 200..png.

## Key Learning Outcomes

- Use Django TestCase and SimpleTestCase for appropriate test needs.
- Resolve named URLs with reverse and verify response data.
- Mock network requests rather than depending on the internet.
- Read assertion output to locate a view defect and fix the application code.

## Conclusion

The project demonstrates endpoint, database, and mocked-service testing plus an observed status-code debugging exercise. The defect was corrected and the recorded six-test suite passed.
