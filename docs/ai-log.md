# AI Usage Log - Volunteer Hours Tracker

## Purpose

This log records where AI assistance was used during project planning, implementation support, testing, debugging, and documentation.

AI-generated suggestions were treated as drafts and were checked against the application, test output, GitHub repository, and Jira workspace before being relied on.

## Recorded Assistance

| Date / Period | Area | AI Assistance | Human Verification / Outcome |
|---|---|---|---|
| Project development (exact dates not recorded) | Application planning and documentation | Helped structure project explanations, development tasks, and documentation around Account Management, Activity Submission, Review Workflow, and Impact Dashboard. | The project owner reviewed the descriptions against the implemented application. The team remains responsible for final review. |
| 7-8 Dec 2026 | Testing and CI troubleshooting | Assisted with interpreting Ruff, Pytest, coverage, Git rebase, and GitHub Actions output. Suggested commands to repair import sorting and resolve the local Git rebase state. | Commands were executed by the project owner. Reported results included Ruff passing, 24 Pytest tests passing, and 96.77% coverage. |
| 8 Dec 2026 | Jira planning | Helped create four Epics and 16 User Stories, including Given-When-Then acceptance criteria, story point estimates, and four Sprints with goals. | The Jira workspace was checked after creation. All four Sprints remained in Future state. Team assignments and actual sprint dates were not yet completed. |
| 8 Dec 2026 | BDD / Gherkin testing | Helped draft five Behave scenarios and supporting `environment.py` and step definitions for registration, login, invalid activity hours, volunteer access restrictions, and admin approval. | The project owner ran `python -m behave`. The reported result was 5 scenarios and 15 steps passed. Ruff was also run after import sorting. |
| 8 Dec 2026 | CI pipeline | Helped update the GitHub Actions workflow to run Ruff, Pytest with an 80% coverage gate, and Behave. | GitHub Actions runs were shown as successful. The latest displayed successful run was for commit `6cb7330` on `main`. |
| 8 Dec 2026 | Documentation preparation | Helped prepare drafts and templates for the Definition of Done, AI Usage Log, Sprint 4 Retrospective, User Feedback, Peer Evaluation, Release Checklist, Remaining Work Checklist, and Final Demo Outline. | The project owner copied the documentation files into the repository, reviewed the file structure, and pushed the documentation commit to GitHub. Drafts and templates that require real team input remain incomplete. |
| 8 Dec 2026 | README and release documentation | Helped review and update the README with project links, MVP features, setup instructions, testing commands, CI information, documentation references, deployment notes, and project limitations. Also helped update the Release Checklist. | The project owner reviewed the updated files and pushed the README and release checklist changes to the `main` branch. |
| 8 Dec 2026 | Deployed application testing | Helped define a manual smoke-test sequence for the deployed PythonAnywhere application, including health check, registration, login, activity submission, admin approval, dashboard verification, and role-based access. | The project owner reported that the homepage and health check worked, registration and login succeeded, an activity was submitted and approved, approved hours appeared on the volunteer dashboard, and a volunteer was prevented from accessing the Admin page. |
| 8 Dec 2026 | Team collaboration planning | Suggested a workflow using individual Git branches, personal GitHub accounts, commits, and Pull Requests for team contributions. | This remains a proposed workflow. Other team members' account access, actual work, commits, and review activity still need to be completed and verified. |

## AI Use Boundaries

- AI suggestions are not a substitute for the team's understanding or review of the code.
- No team member should be credited with a task, commit, review, feedback, meeting, or retrospective contribution they did not personally complete.
- Test results in this log describe the outputs reported at the time. Tests should be re-run against the final submitted revision.
- AI-generated text included in project documentation should be reviewed and adapted by the team.
- The project owner and team remain responsible for verifying the correctness of the application and submitted work.

## Items to Complete Before Final Submission

- [ ] Add any additional AI-assisted work that the team actually used and wants to disclose.
- [ ] Confirm final dates and contributors using Git and Jira history.
- [ ] Review this log as a team and ensure it accurately reflects how AI was used.
- [ ] Update the log if further AI assistance is used before final submission.
