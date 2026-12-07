# Volunteer Hours Tracker

A Flask + SQLite MVP for recording and reviewing volunteer activities.

## MVP epics included
1. **Account management:** register, log in and log out.
2. **Activity submission:** volunteers submit an activity with organization, date, hours and description.
3. **Review workflow:** an administrator approves or rejects pending submissions.
4. **Impact dashboard:** volunteers see approved hours, pending hours and their activity history.

## Key business rule
**Only approved activity hours count toward a volunteer's approved-hours total.** Pending and rejected hours are not counted.

## Run locally
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Create an administrator
Register a normal account first. Then run this command from the project directory, replacing the email:

```bash
python -c "import sqlite3; c=sqlite3.connect('volunteer_tracker.db'); c.execute(\"UPDATE users SET role='admin' WHERE email='admin@example.com'\"); c.commit(); c.close()"
```

Log out and log back in. The Admin link will appear.

## Deployment notes
- Set `SECRET_KEY` to a long random secret in the hosting provider's environment variables.
- Start command: `gunicorn app:app`
- The app creates its SQLite tables on first run. For a hosted deployment, confirm the host provides a persistent disk/volume and place the database there; an ephemeral filesystem can lose SQLite data on redeploy/restart.
- For a production class project with multiple instances or durable data needs, migrate to a managed database such as PostgreSQL.

## Current scope / limitations
This is a working educational MVP, not a finished production service. Before public launch, add CSRF protection, password reset, email verification, stronger admin provisioning, audit logs, and automated tests. The default Flask secret is for local development only.
