# Definition of Done — Volunteer Hours Tracker

## Purpose

A Jira Story is considered Done only when the agreed acceptance criteria are satisfied, the implementation is reviewed, and the change is integrated without breaking the application.

## Definition of Done checklist

- [ ] The Story's scope and acceptance criteria are clear and linked to the relevant Jira issue.
- [ ] All applicable Given–When–Then acceptance criteria have been implemented and verified.
- [ ] The change works with the existing Flask application and SQLite data model.
- [ ] Input validation and role-based access rules are covered where relevant.
- [ ] Automated tests have been added or updated for the changed behavior.
- [ ] The full Pytest suite passes:

  ```powershell
  python -m pytest -v --cov=app --cov-report=term-missing --cov-fail-under=80
  ```

- [ ] The Gherkin/Behave scenarios pass:

  ```powershell
  python -m behave
  ```

- [ ] Ruff passes for application, tests, and BDD steps:

  ```powershell
  python -m ruff check app.py tests/ features/
  ```

- [ ] The overall app coverage is at least 80% (the most recently reported local result was 96.77%; re-run tests for the current revision).
- [ ] A teammate has reviewed the change through a Pull Request, or the team has documented why a review was not applicable.
- [ ] The change is merged into `main`; no unfinished work or unresolved merge conflict remains.
- [ ] Relevant setup, user, or developer documentation has been updated.
- [ ] No passwords, access tokens, private keys, personal data, or local database files have been committed.
- [ ] The GitHub Actions workflow is green for the merged commit.
- [ ] The deployed application is smoke-tested when the change affects deployed behavior.

## Story closure

Before moving a Story to Done in Jira, the assignee should add a short completion note containing:

1. What changed.
2. Which tests were run and their result.
3. The Pull Request or commit link.
4. Any known limitation or follow-up issue.

## Team agreement

This is a proposed project DoD. The Product Owner, Scrum Master, and Developers should review and agree to it before treating it as the team's formally adopted Definition of Done.
