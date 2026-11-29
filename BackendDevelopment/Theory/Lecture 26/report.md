# Lecture 26: Django Student Management API Introduction

## Objective

Set up a Django project and return a JSON welcome/status response from a basic Student Management API view.

## Technologies Used

- Python
- Django 4.2.30, as identified in the project settings header
- SQLite, configured as the default database

## Project Structure

~~~text
Lecture 26/
└── student_system/
    ├── manage.py
    ├── student_system/
    │   ├── settings.py
    │   └── urls.py
    └── students/
        ├── models.py
        ├── views.py
        └── tests.py
~~~

## Implementation

The Django settings include the students app and the standard admin, authentication, session, and message components. The project URL configuration maps the root path to a view that returns a JSON welcome message, version, and running status. The Student model is empty, the tests file contains only the generated placeholder, and there is no students/urls.py in the current project.

## Important Code

~~~python
def index(request):
    return JsonResponse({
        "message": "Welcome to the Student Management API",
        "version": "1.0",
        "status": "running"
    })
~~~

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Return the API welcome/status JSON |

## Testing and Verification

The project includes a placeholder tests.py but no test methods. No check or test execution log was found, so no passing result is claimed.

## Screenshots / Evidence

No screenshots were found. Recommended evidence: the root JSON response and Django system check output after running the project.

## Key Learning Outcomes

- Organize a basic Django project and app.
- Connect a project URL to a view.
- Return JSON data using JsonResponse.
- Distinguish configured app scaffolding from an implemented model or test suite.

## Conclusion

The available project provides a minimal Django JSON welcome endpoint; student data models and automated tests are not implemented in the current files.
