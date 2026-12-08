# v1.0 Release Readiness Checklist — Volunteer Hours Tracker

> Do not create the final `v1.0` release tag until the team contributions intended for the release have been reviewed and merged, the final tests are green, and the deployment has been checked.

## Before tagging

- [ ] All intended team contributions are merged into `main` through reviewed Pull Requests.
- [ ] Git working tree is clean (`git status`).
- [ ] `requirements.txt` contains each dependency once (remove the duplicate `behave` entry).
- [ ] Ruff passes:

  ```powershell
  python -m ruff check app.py tests/ features/
  ```

- [ ] Pytest and coverage pass:

  ```powershell
  python -m pytest -v --cov=app --cov-report=term-missing --cov-fail-under=80
  ```

- [ ] Behave passes:

  ```powershell
  python -m behave
  ```

- [ ] Latest GitHub Actions run on the final `main` commit is green.
- [ ] Deployed application is smoke-tested for registration/login, activity submission, admin review, and dashboard behavior.
- [ ] README and required documentation are reviewed.
- [ ] Product Owner confirms the release scope.

## Create the tag after all checks pass

```powershell
git switch main
git pull origin main
git status
# Confirm the working tree is clean before continuing.
git tag -a v1.0 -m "Volunteer Hours Tracker v1.0"
git push origin v1.0
```

Then create a GitHub Release from the `v1.0` tag and include the release notes.

## Release notes draft

- Volunteer account registration and login.
- Volunteer activity submission with required-field and hours validation.
- Admin review workflow to approve or reject activities.
- Volunteer dashboard with activity history and approved / pending totals.
- Automated quality checks: Ruff, Pytest with coverage threshold, and Behave BDD scenarios.

Update these notes if the final merged release scope differs.
