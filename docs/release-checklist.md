\# v1.0 Release Readiness Checklist — Volunteer Hours Tracker



> Do not create the final `v1.0` release tag until the team contributions intended for the release have been reviewed and merged, the final tests are green, and the deployment has been checked.



\## Before tagging



\- \[ ] All intended team contributions are merged into `main` through reviewed Pull Requests.

\- \[x] Git working tree was confirmed clean after the previous commit (`git status`).

\- \[x] `requirements.txt` contains each dependency once.

\- \[x] Ruff passes:



&#x20; ```powershell

&#x20; python -m ruff check app.py tests/ features/

&#x20; ```



\- \[x] Pytest and coverage pass:



&#x20; ```powershell

&#x20; python -m pytest -v --cov=app --cov-report=term-missing --cov-fail-under=80

&#x20; ```



&#x20; Result: 24 tests passed, with 96.77% coverage.



\- \[x] Behave passes:



&#x20; ```powershell

&#x20; python -m behave

&#x20; ```



&#x20; Result: 5 scenarios passed, 15 steps passed.



\- \[x] GitHub Actions run for commit `39ce4a0` completed successfully.

\- \[x] Deployed application was smoke-tested for registration/login, activity submission, admin review, dashboard behavior, and volunteer access restrictions.

\- \[ ] README and required documentation are reviewed.

\- \[ ] Product Owner confirms the final release scope.



\## Create the tag after all checks pass



```powershell

git switch main

git pull origin main

git status

\# Confirm the working tree is clean before continuing.

git tag -a v1.0 -m "Volunteer Hours Tracker v1.0"

git push origin v1.0

```



Then create a GitHub Release from the `v1.0` tag and include the release notes.



\## Release notes draft



\- Volunteer account registration and login.

\- Volunteer activity submission with required-field and hours validation.

\- Admin review workflow to approve or reject activities.

\- Volunteer dashboard with activity history and approved / pending totals.

\- Automated quality checks: Ruff, Pytest with coverage threshold, and Behave BDD scenarios.



Update these notes if the final merged release scope differs.

