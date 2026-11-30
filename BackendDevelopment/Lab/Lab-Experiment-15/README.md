# Lab Experiment 15: Django To-Do Application

## Objective and problem
Build a server-rendered task manager that lists tasks and supports add, toggle, and delete operations.

## Concepts and tools
Python, Django, SQLite, ORM, model/migration, function views, URLs, templates, static CSS, CSRF token. The folder has a local ignored `venv/` but no portable requirements file.

## Structure
- `manage.py` — Django command entry point.
- `todo/models.py`, `views.py`, `urls.py` — model and task handlers/routes.
- `todo/migrations/0001_initial.py` — initial schema migration.
- `todo/templates/todo/` — base, navigation partial, list and add templates.
- `todo/static/todo/style.css` — styles.
- `todo_project/settings.py`, `urls.py` — project configuration.
- `db.sqlite3` — local database, ignored by `.gitignore`.
- `todo/tests.py` — placeholder; currently defines no tests.

## Setup and run
From this folder activate the included environment if available, then run `python manage.py migrate` and `python manage.py runserver`. SQLite requires no separate service. If the local environment is unavailable, install a compatible Django version; no requirements file is included.

## Features and testing
The root route lists tasks newest first. The add form posts a title; task links toggle completion/delete. The empty state says “No tasks yet.” In this documentation task, `venv/bin/python manage.py check` passed. `venv/bin/python manage.py test todo` exited successfully but found 0 tests; there is no functional automated coverage.

## Result
CRUD-style handlers are present. Actual test coverage for task behavior remains to be implemented.
