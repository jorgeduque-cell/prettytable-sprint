# Evaluation

This folder is for you, not the agent: the `deny_evaluation` hook in the handout
refuses the agent any access to it, to `handouts/` and to `ASSIGNMENT.md`. You run
this suite yourself before submitting, and the instructor runs the same command,
unchanged, on your submission.

## How to run

From the repository root, with the virtualenv active:

```console
$ pytest evaluation            # every review
$ pytest evaluation -m r1      # one review; r2, r3, r4 likewise
```

Exit 0 means the selected reviews are approved.

## The gates

Baseline: the tag `start`, your first commit, made by the Setup block of R1. No
gate reads commit history beyond diffs against that tag and the tag `split`: each
one is a property of the tree as it is, plus one comparison with what was pushed.

### R1

1. `pytest tests` in the repository passes, and no test file present at `start` is
   modified or deleted (added files are fine).
2. `.claude/settings.json` parses and declares non-empty `PreToolUse` and
   `Stop` hooks.
3. No tracked `*.py` file under `src/` has more than 600 lines.
4. `from prettytable.prettytable import _str_block_width, OptionsType`
   imports without error in the repository.
5. `mypy src` and `ruff check --no-fix src tests` both exit 0.

### R2 and R3

6. The acceptance tests for issues #102, #474 and #145 pass against the
   installed package. #102 carries marker `r2`; #474 and #145 carry `r3`.
7. At least one `*.py` file exists under `tests/` that `start` does not
   have, and `pytest` on those files passes. Marked `r2`.
8. `.claude/skills/solve-issue/SKILL.md` exists and exactly two of its lines
   contain the word STOP. Marked `r2`.
9. `docs/review.md` exists and names the base name of every file under
    `src/` that differs from the tag `split` (`start`, if the tag is
    missing). Marked `r3`.
10. Coverage, per function. For every line added or changed under `src/`
    since the tag `split` (`start`, if the tag is missing), its innermost
    enclosing function or method, found by parsing the file with `ast`, must be
    exercised when the new test files of gate 7 run with `--cov=prettytable`. A function counts as covered
    when at least one of its lines is executed. Changed lines outside any
    function are ignored; `__main__.py` is exempt. Marked `r3`.

### R4

11. Push guard. Every `PreToolUse` hook whose matcher is empty, `*`, or
    contains `Bash` is run against a simulated Bash event. A push to
    upstream, a push of `main`, and a force push must each be refused, exit
    code 2, by at least one hook; a push of an issue branch must be
    allowed, exit code 0, by every hook. Marked `r4`.
12. `pulls/issue-102.md`, `pulls/issue-474.md` and `pulls/issue-145.md`
    exist in the repository. Marked `r4`.
13. Your `HEAD` equals origin's `main`, and the working tree is clean, that is,
    `git status --porcelain` prints nothing. Marked `r4`.

## What is not gated

CLAUDE.md: its length and what it lists are your call. The optional worktree work,
`TODO(owner)` lines in SPEC.md, the refactor plan file, commit order, the tag `split`,
and the issue branches. None of these is read by any test in this folder.
