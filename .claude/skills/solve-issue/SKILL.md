---
name: solve-issue
description: Solve one issue of this repository end to end, from issue number to commits. Use only when the engineer types /solve-issue <number>.
disable-model-invocation: true
argument-hint: <issue-number>
---

# solve-issue $ARGUMENTS

1. Read the issue and every linked pull request, read only:
   `gh issue view $ARGUMENTS -R prettytable/prettytable --comments`
   `gh issue view $ARGUMENTS -R prettytable/prettytable --json closedByPullRequestsReferences`
   `gh pr view <pr> -R prettytable/prettytable --comments` and
   `gh pr diff <pr> -R prettytable/prettytable` for each linked pull request.
2. If it is a bug, reproduce it: `.venv/bin/python repro.py`, and show the wrong output.
3. Spec: run `/spec $ARGUMENTS` and interview the engineer.
   **STOP: do not draft SPEC.md until the engineer has answered the interview.**
4. Plan: write `docs/plan-issue-$ARGUMENTS.md` with the files to touch and the order of
   the changes, taken from SPEC.md.
5. Tests: one test per acceptance criterion in a new file `tests/test_issue_$ARGUMENTS.py`,
   then `.venv/bin/pytest tests/test_issue_$ARGUMENTS.py` and confirm red. Report any that pass.
6. Code: implement in `src/` following the plan, only the files SPEC.md lists:
   `.venv/bin/pytest tests`
   `.venv/bin/mypy src`
   `.venv/bin/ruff check --no-fix src tests`
7. Spec review: run the `spec-reviewer` subagent on the working tree against SPEC.md.
   Apply what it flags, then repeat the three checks of step 6.
8. Commit: show `git status --short` and `git diff`.
   **STOP: do not commit until the engineer has read the diff against SPEC.md.**
   Then, on `main`, one commit per artifact, in this order:
   `git add SPEC.md docs/plan-issue-$ARGUMENTS.md && git commit -m "Add spec and plan for issue #$ARGUMENTS"`
   `git add src && git commit -m "<summary> (issue #$ARGUMENTS)"`
   `git add tests/test_issue_$ARGUMENTS.py && git commit -m "Add tests for issue #$ARGUMENTS"`
   Do not push.
