# Definition of Done - Volunteer Hours Tracker

## Purpose

A Jira Story is considered **Done** only when its agreed acceptance criteria are satisfied, the implementation has been reviewed, and the change has been integrated without breaking the application.

This checklist applies to each Story. The team should verify the relevant items before moving that Story to **Done** in Jira.

## Definition of Done Checklist

- [ ] The Story scope and acceptance criteria are clear and linked to the relevant Jira issue.
- [ ] All applicable Given-When-Then acceptance criteria have been implemented and verified.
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

- [ ] Ruff passes for the application, tests, and BDD steps:

  ```powershell
  python -m ruff check app.py tests/ features/
  ```

- [ ] Overall application test coverage is at least 80%. The most recently reported local result was 96.77%; rerun the tests for the revision being reviewed.
- [ ] A teammate has reviewed the change through a Pull Request, or the team has documented why a review was not applicable.
- [ ] The change is merged into `main`, with no unfinished work or unresolved merge conflicts remaining for this Story.
- [ ] Relevant setup, user, or developer documentation has been updated when needed.
- [ ] No passwords, access tokens, private keys, sensitive personal data, or local database files have been committed.
- [ ] GitHub Actions is green for the merged commit.
- [ ] The deployed application has been smoke-tested when the change affects deployed behavior.

## Evidence Required Before Closing a Story

Before moving a Story to **Done** in Jira, the assignee should add a short completion note containing:

1. What changed.
2. Which tests were run and their results.
3. The Pull Request or commit link.
4. Any known limitation or follow-up issue.

## Team Agreement

This is a proposed project Definition of Done. The Product Owner, Scrum Master, and Developers should review and agree to it before treating it as the team's formally adopted Definition of Done.

The checklist is not evidence that every Story or team activity has already been completed. Each item should be checked only when it has actually been verified for the relevant Story.
