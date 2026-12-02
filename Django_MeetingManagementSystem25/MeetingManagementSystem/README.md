# Meeting Management System

A university-friendly Python and Django project using SQLite. No custom HTML, CSS, JavaScript, or external UI frameworks. The primary interface is an interactive Python terminal menu. Optional browser interfaces are read-only JSON and Django's built-in admin (which renders its own HTML internally).

## Windows CMD setup

1. Extract the ZIP, then open CMD inside the MeetingManagementSystem folder (the folder containing manage.py).
2. Run these commands one by one (Python 3.10 or newer required; Python 3.12 recommended):

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py seed_meetings
python manage.py meeting_menu
```

The seed command is optional. SQLite creates db.sqlite3 automatically. No separate database server is needed. On subsequent runs activate the environment and run `python manage.py meeting_menu` again.

## Features

The Python menu provides dashboard totals and recent meetings, create, list, search by keyword, filter by status, details, edit, delete with confirmation, and change status. Required fields, date, time and status are validated. Participants and descriptions are optional text fields. Dates use YYYY-MM-DD; times use 24-hour HH:MM. Editing: Enter keeps a value; a dash clears optional text.

## Optional browser and admin

```cmd
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the JSON dashboard; /meetings/ for records; /meetings/?q=Python for search; /meetings/1/ for details. Open /admin/ and sign in with your superuser to create, edit, delete, search and filter records using Django's own built-in admin interface. The terminal and admin use the same database. JSON endpoints are intentionally read-only and do not require login. Do not expose this development server publicly.

## Organization

- meeting_system/settings.py: database and framework configuration
- meeting_system/urls.py: main URL routing
- meetings/models.py: database model and constraints
- meetings/forms.py: Django validation
- meetings/services.py: reusable ORM queries and save logic
- meetings/views.py and urls.py: read-only JSON views and routes
- meetings/admin.py: built-in administrative interface
- meetings/management/commands/meeting_menu.py: main terminal interface
- meetings/management/commands/seed_meetings.py: optional sample data
- meetings/migrations/: database schema migration
- meetings/tests.py: automated tests

## Tests

Run `python manage.py test` and `python manage.py makemigrations --check --dry-run` after installing Django. Python syntax was checked when the archive was prepared; Django execution was not verified because Django was unavailable in the build environment.

## Scope

Local academic prototype. One meeting table; participants stored as text rather than separate accounts. No automated invitations, reminders or conflict detection. No custom authentication beyond Django admin. Time zone defaults to Asia/Kabul; change TIME_ZONE in settings.py if needed. For strict no-HTML usage, use only the terminal menu, not the optional admin.
