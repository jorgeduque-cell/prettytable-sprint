Write the procedure you just followed on issue #102 as a skill: .claude/skills/solve-issue/SKILL.md. It takes an issue number and runs the same procedure on any issue of this repository.

1. Frontmatter: name solve-issue; a description that says when it applies; disable-model-invocation: true, so it runs only when its name is typed.
2. The steps, numbered, in the order they ran: read the issue and every linked pull request with gh, read only; reproduce, if it is a bug; characterize what the code does today in a new file under tests/; the /spec interview; one test per acceptance criterion, red; implement until green; the spec-reviewer subagent; commit.
3. Two STOP lines, and only two: before SPEC.md is drafted, where I answer the interview; and before the commit, where I read the diff against SPEC.md.
4. Every command in full, with -R prettytable/prettytable on the gh commands, and the checks by name: pytest tests, mypy src, ruff check --no-fix src tests.
5. What the hooks already enforce is not repeated as an instruction: existing tests are not edited, the turn cannot end while a check is red.

Keep it under 40 lines. Steps only, no prose about why. Do not push.
