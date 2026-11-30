# Lab Experiment 15: Django To-Do Application

## 1. Aim
Create a basic task management web app using Django and SQLite.

## 2. Objective
Represent tasks as model records and provide pages to list, add, toggle, and delete them.

## 3. Problem Statement
Persist task titles and completion states and expose these operations through routed views.

## 4. Theory / Concepts
Django models represent records; migrations apply schema changes. ORM methods create, retrieve, update, and delete objects. URL patterns dispatch to views, templates render HTML, and CSRF tokens protect POST forms.

## 5. Technologies and Tools Used
Python, Django, SQLite, HTML templates, CSS. Django is available in the included local environment; a portable requirements file is absent.

## 6. System / Project Structure
`manage.py`; `todo/` app with model, views, URLs, migration, tests placeholder, templates, static CSS; `todo_project/` with settings and ASGI/WSGI/URL modules; `db.sqlite3` local database.

## 7. Implementation
`Task` has title (max 200), completion boolean default false, and automatic creation time. Views list newest-first, create from POST, toggle completion, and delete. Templates render the task list and add form.

## 8. Important Code Explanation
Routes are `/`, `/add/`, `/toggle/<task_id>/`, and `/delete/<task_id>/`. Project URLs include the app at root and admin at `/admin/`. The add form includes `{% csrf_token %}`. Settings configure SQLite.

## 9. Execution / Testing
Run `python manage.py migrate` then `python manage.py runserver`. This task executed `venv/bin/python manage.py check`, which passed with no issues, and `venv/bin/python manage.py test todo`, which exited successfully but found **0 tests**. `todo/tests.py` is only a placeholder.

## 10. Output / Results
The app renders tasks and an empty-list state and has handlers for CRUD-style actions. Automated behavior tests are absent.

## 11. Observations
Missing-task handling and server-side title validation are not explicit. The local venv is machine-specific.

## 12. Challenges and Solutions
The system check confirmed configuration. The test command confirmed no tests are defined; no implementation change was made.

## 13. Learning Outcomes
The project demonstrates Django structure, models, migrations, ORM, routing, views, templates, static files, and SQLite.

## 14. Conclusion
The Django CRUD example passes the system check in this environment; functional tests still need to be added.
