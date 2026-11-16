Write a PreToolUse hook on Bash, .claude/hooks/guard_push.py, that governs git push, and
declare it in .claude/settings.json next to the existing hooks.

1. It reads the hook event from stdin as JSON, like the hooks already in .claude/hooks/, and
   looks at every git push in the command, including ones chained with && or ;.
2. Allowed: a plain push to origin of a branch named issue-N or worktree-issue-N, where N is
   a number. Nothing else.
3. Refused, with a one-line message on stderr and exit code 2: a push to any other remote;
   a push of any other branch, main included; any force push, --force, -f,
   --force-with-lease; --mirror and --delete.
4. A push that does not name both the remote and the branch is refused too, with a message
   that says the expected form: git push origin issue-N.
5. Commands that are not git push pass through with exit 0. Standard library only.

Keep it under 50 lines. Do not run any push yourself.
