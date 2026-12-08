# AI Usage Log — Volunteer Hours Tracker

## Purpose

This log records where AI assistance was used during project planning, implementation support, testing, debugging, and documentation. AI-generated suggestions were treated as drafts and were checked against the application, test output, and project workspace before being relied on.

## Recorded assistance

| Date / period | Area | AI assistance | Human verification / outcome |
|---|---|---|---|
| Project development (dates not recorded in this log) | Application planning and documentation | Helped structure project explanations, user-facing documentation, and development tasks around Account Management, Activity Submission, Review Workflow, and Impact Dashboard. | The team remains responsible for confirming that descriptions match the implemented application. |
| 7–8 Dec 2026 | Testing and CI troubleshooting | Assisted with interpreting Ruff, Pytest, coverage, Git rebase, and GitHub Actions output; suggested commands to repair import sorting and resolve the local Git rebase state. | Commands were run by the project owner. The reported results included Ruff passing, 24 Pytest tests passing, and 96.77% coverage. |
| 8 Dec 2026 | Jira planning | Helped create four Epics and 16 User Stories in Jira, including Given–When–Then acceptance criteria, priorities, story point estimates, and four future Sprints with goals. | The Jira workspace was checked after creation. All four Sprints remained in Future state; team assignments and actual sprint dates were not yet set. |
| 8 Dec 2026 | BDD / Gherkin testing | Helped draft five Behave scenarios and the supporting `environment.py` and step definitions for registration, login, invalid activity hours, volunteer access restrictions, and admin approval. | The project owner ran `python -m behave`; the reported result was 5 scenarios and 15 steps passed. Ruff was also run after sorting imports. |
| 8 Dec 2026 | CI pipeline | Helped update the GitHub Actions workflow to run Ruff, Pytest with an 80% coverage gate, and Behave. | A GitHub Actions run for commit `7686a06` was shown with Success. The run displayed a Node.js 20 deprecation warning, which did not fail that run. |
| 8 Dec 2026 | Team collaboration planning | Suggested a one-laptop workflow using individual Git branches, per-person Git identity, commits, and Pull Requests. | This is a proposed workflow. The other team members' account access, actual work, commits, and review activity still need to be completed and verified. |

## AI use boundaries

- AI suggestions are not a substitute for the team's understanding or review of the code.
- No team member should be credited with a task, commit, review, feedback, meeting, or retrospective contribution they did not personally complete.
- Test results in this log describe the outputs reported at the time; tests should be re-run against the final submitted revision.
- Any AI-generated text included in project documentation should be reviewed and adapted by the team.

## Items to complete before final submission

- [ ] Add any additional AI-assisted work that the team actually used and wants to disclose.
- [ ] Confirm the final dates and contributors from Git and Jira history.
- [ ] Review this log as a team and ensure it accurately reflects how AI was used.
