# Volunteer Hours Tracker

A Flask + SQLite web application that helps volunteers record their volunteering activities and allows administrators to review and approve submitted hours.

## Project Links

- **Live Application:** https://mariam42.pythonanywhere.com/
- **Health Check:** https://mariam42.pythonanywhere.com/health
- **GitHub Repository:** https://github.com/mariamdiaa42/volunteer-hours-tracker
- **Jira Board:** https://mariamdiaa42.atlassian.net/jira/software/projects/VHT/boards/1/backlog

## MVP Features

The project includes four main MVP epics:

1. **Account Management**
   - Volunteer registration.
   - User login and logout.
   - Role-based access for volunteers and administrators.

2. **Activity Submission**
   - Volunteers can submit volunteering activities.
   - Each submission includes organization, date, hours, and description.
   - Input validation for required fields and volunteering hours.

3. **Review Workflow**
   - Administrators can view pending submissions.
   - Administrators can approve or reject activities.
   - Activity statuses include Pending, Approved, and Rejected.

4. **Impact Dashboard**
   - Volunteers can view approved hours.
   - Volunteers can view pending hours.
   - Volunteers can view their activity history.

## Key Business Rule

**Only approved activity hours count toward a volunteer's approved-hours total.**

Pending and rejected hours are not included in the approved-hours total.

## Technology Stack

- Python
- Flask
- SQLite
- Pytest
- Pytest-Cov
- Ruff
- Behave (Gherkin BDD)
- Git and GitHub
- GitHub Actions

## Run Locally

Requires Python 3.10 or higher.

### 1. Clone the repository

```bash
git clone https://github.com/mariamdiaa42/volunteer-hours-tracker.git
cd volunteer-hours-tracker
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the application at:

http://127.0.0.1:5000

## Create an Administrator (Demo Setup)

For a controlled local demonstration:

1. Register a normal account.
2. Open a Python interactive session from the project directory:

   ```bash
   python
   ```

3. Run the following Python statements, replacing the email with the email address of the account you registered:

   ```python
   import sqlite3

   connection = sqlite3.connect("volunteer_tracker.db")
   connection.execute(
       "UPDATE users SET role = 'admin' WHERE email = ?",
       ("admin@example.com",),
   )
   connection.commit()
   connection.close()
   ```

4. Exit the Python session, log out of the application, and log back in.
5. The Admin link should appear for the account.

**Important:** This is a local demonstration setup, not a production admin-provisioning method. Run it only against the database actually used by the intended application. A local database and the hosted application's database may be separate.

## Testing and Quality Assurance

The project uses automated testing and code-quality tools.

### 1. Run Ruff

```bash
python -m ruff check app.py tests/ features/
```

### 2. Run Pytest with Coverage

```bash
python -m pytest -v --cov=app --cov-report=term-missing --cov-fail-under=80
```

The minimum required code coverage is 80%.

The latest local test run recorded during project preparation completed with **24 tests passed** and **96.77% coverage**. Re-run the command above after future code changes to verify the current result.

### 3. Run Gherkin BDD Scenarios

```bash
python -m behave
```

The current feature scenarios cover:

- Registering a new volunteer.
- Logging in with valid credentials.
- Rejecting an activity with invalid hours.
- Preventing volunteers from accessing the Admin page.
- Admin approval of a pending activity.

The latest local Behave run recorded **5 scenarios passed** and **15 steps passed**.

## Continuous Integration

GitHub Actions runs the project's quality checks on pushes and pull requests to the `main` branch.

The pipeline includes:

- Ruff code linting.
- Pytest automated tests.
- Coverage verification with an 80% minimum.
- Behave Gherkin scenarios.

Check the latest workflow result here: https://github.com/mariamdiaa42/volunteer-hours-tracker/actions

## Documentation

Additional project documentation is available in the `docs/` directory:

- `definition-of-done.md` - Definition of Done.
- `ai-log.md` - AI usage log.
- `sprint-4-retrospective.md` - Sprint 4 retrospective draft.
- `user-feedback-template.md` - User feedback collection template.
- `peer-evaluation-template.md` - Peer evaluation template.
- `release-checklist.md` - Release readiness checklist.
- `remaining-work-checklist.md` - Remaining work.
- `final-demo-outline.md` - Final demonstration outline.

Some documents are templates or drafts and must be completed using actual team activities and user feedback.

## Deployment Notes

- Configure a long, random Flask secret key for the hosted application; do not use a development default for a public deployment.
- The application uses SQLite for data storage.
- Ensure the hosting provider uses a persistent location for the database file.
- Confirm that database data is preserved across application restarts and redeployments.
- A managed database such as PostgreSQL may be more suitable for a production service with multiple instances or higher data durability requirements.

## Current Scope and Limitations

This is a working educational MVP, not a finished production service.

Before a public production launch, consider adding:

- CSRF protection.
- Password reset functionality.
- Email verification.
- Stronger administrator provisioning.
- Audit logs.
- Additional automated security tests.

Always configure a secure Flask secret key for deployment. The development secret must not be used in a public production environment.
