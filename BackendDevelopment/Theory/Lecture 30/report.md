# Lecture 30: Security, Authentication, and Authorization in Django

## Objective

Protect student records with Django authentication and demonstrate staff-based and model-permission authorization.

## Technologies Used

- Python 3.9
- Django 4.2.30
- SQLite
- Django built-in authentication, sessions, and CSRF middleware

## Project Structure

~~~text
Lecture 30/
├── manage.py
├── student_system/
│   ├── settings.py
│   └── urls.py
├── students/
│   ├── models.py
│   ├── migrations/
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── templates/registration/login.html
├── requirements.txt
└── db.sqlite3
~~~

## Implementation

The Student model stores a name and unique email. The student list and detail routes require login; a separate secure-data route returns the authenticated username. The login view comes from Django's built-in authentication URLs and uses the registration/login.html template.

The staff endpoint uses staff_member_required. The separate student-records endpoint uses permission_required for the model's actual students.view_student permission. The tests demonstrate that is_staff access and model permission are separate checks. Student records and users in the tests are created in Django's isolated test database.

CSRF middleware is enabled, and no passwords are returned by API views. DEBUG remains enabled for local development; production guidance in settings calls for DEBUG=False, suitable ALLOWED_HOSTS, HTTPS, and secure cookies.

## Important Code

~~~python
@login_required
def student_list(request):
    students = Student.objects.order_by("id")
    ...
~~~

~~~python
@permission_required("students.view_student", raise_exception=True)
def student_records_view(request):
    return JsonResponse({"message": "Student record access granted."})
~~~

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/students/ | Authenticated student list |
| GET | /api/students/<student_id>/ | Authenticated student detail |
| GET | /api/secure-data/ | Authenticated username response |
| GET | /api/staff-data/ | Staff-only response |
| GET | /api/student-records/ | Requires students.view_student permission |
| GET/POST | /accounts/login/ | Django built-in login page and form |
| GET | /admin/ | Django admin; redirects anonymous users to admin login |

## Testing and Verification

The test suite contains 10 tests covering anonymous list redirects, authenticated list and detail access, secure identity output, staff access and denial, model permission denial and grant, login page rendering, and valid and invalid credentials. In the recorded verification, manage.py check, migrations, and the full test suite passed; all 10 tests passed.

Django's TestCase creates an isolated test database. The permission test uses Django's generated Student view permission rather than a hard-coded role check.

## Screenshots / Evidence

Existing evidence includes Django authentication and authorization test suite passed all 10 tests..png and Django built-in authentication login page for protecting student records..png. Recommended additional evidence: the anonymous student-list redirect and staff/model-permission responses.

## Key Learning Outcomes

- Authentication identifies the user; authorization controls permitted actions.
- Use login_required for authenticated access.
- Use staff_member_required for the Django staff flag.
- Use a model permission for Student record authorization.
- Test login sessions and permission decisions with Django's test client.

## Conclusion

The project implements a database-backed Student API protected by authentication and distinct staff and model-permission checks. The recorded complete suite passed all 10 tests.
