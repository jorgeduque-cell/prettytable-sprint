Write a subagent, .claude/agents/pr-writer.md, that prepares one finished issue branch for
a reader and pushes it. It does not change code and does not touch main.

1. Frontmatter: name pr-writer; a description that says when it applies: after the diff for
   issue N has been reviewed and committed; tools Read, Grep, Glob, Bash, Write.
2. Input: the issue number N and the base B. The branch is issue-N, or worktree-issue-N when
   the work ran in a worktree session. It exists locally; it need not be checked out.
3. Steps, in order: read the spec with git show BRANCH:SPEC.md; git log B..BRANCH --oneline
   and git diff B...BRANCH --stat; git push origin BRANCH, and if the push is refused, stop
   and report the refusal; git request-pull B origin BRANCH, output kept in full.
4. It writes pulls/issue-N.md with, in this order: the request-pull output verbatim in a
   code block; "Acceptance", the numbered list copied from SPEC.md, each line followed by
   the name of the test that covers it; "Verification", the exact commands run and their
   last line: pytest tests, mypy src, ruff check --no-fix src tests.
5. It reports the path of the pull file. It may run only: git show, git log, git diff,
   git push origin BRANCH, git request-pull, pytest, mypy, ruff.

Keep it under 40 lines.
