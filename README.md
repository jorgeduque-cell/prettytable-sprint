# AI for Coding, Sprint 1: the prettytable project

This is the sprint project for AI for Coding. You will work on a real open source library, [prettytable](https://github.com/prettytable/prettytable), with Claude Code as the agent and you as the director. The work is split in four reviews of 45 minutes. Each review sets the agenda; you carry it out on your own time before the next one. The reviews are in ASSIGNMENT.md.

## The problem

prettytable renders tables as text, HTML, LaTeX, JSON and CSV. Its whole implementation lives in one module of 3,350 lines, too large for an agent to read in a single pass, so every change starts expensive. The GitHub repository has seventeen open issues, and one of them, #102, was solved once, merged, and reverted because it broke a downstream project.

In two weeks you will:

1. Refactor the module into files small enough for an agent to read, without changing one of the 338 existing tests.
2. Solve issue #102 spec first, with hooks that keep the agent honest, and write the procedure down as a skill.
3. Solve two more issues with that skill, and review every change.
4. Ship each solved issue as a pushed branch with a pull file, under a push guard you author yourself.
5. Optional: solve two more issues in git worktrees, one session each, under a worktree guard you author yourself.

## Layout

The folder is prettytable at upstream commit 2a6cd4f, without the files the sprint does not use, with the course material next to the sources. Your first commit, in the Setup of R1, is the baseline the gates compare against.

```
assignment/
├── README.md            this file
├── ASSIGNMENT.md        the four reviews, their setup, handouts and exercises, and the gates
├── PRETTYTABLE.md       the library's own documentation
├── src/prettytable/     the library, one module of 3,350 lines
├── tests/               338 tests
├── pyproject.toml
├── evaluation/          the gates, for you; the agent is kept out of it, of handouts/ and of ASSIGNMENT.md
└── handouts/
    ├── r1/              three hooks, settings, a starter CLAUDE.md, two briefs
    ├── r2/              for R2
    └── r4/              for R4
```

The remote `upstream`, added in the Setup of R1, points at GitHub and is read only: the agent reads issues from it, nothing you do in this project pushes to GitHub. The remote `origin` is a bare repository on your disk, created in the Setup of R4.

## How the evaluation works

The gates live in `evaluation/`: one pytest file, thirteen tests, and the acceptance tests we wrote for the three issues. You run them yourself, `pytest evaluation -m r1` after each review and `pytest evaluation` before you submit; exit 0 is approved. The instructor runs the same command on your submission. ASSIGNMENT.md lists what each gate checks.

The gates are yours, not the agent's. The handouts of R1 install three hooks, and from then on the agent works under them:

- `evaluation/`, `handouts/` and `ASSIGNMENT.md` are refused to it, reads included, and so is any search over the whole folder. The agent works from what you ask for, one task at a time; you paste the briefs.
- Committed test files are read-only for it. New tests go in a new file under `tests/`, editable until it is committed.
- A turn cannot end while mypy, ruff or the committed tests are red.

The starter CLAUDE.md tells the agent the same rules, so it refuses before a hook has to.

## Submission

Submission is individual, on the Academy site. At the end of the sprint:

1. Run `pytest evaluation`. Every gate passes.
2. Zip the whole folder, with `.git/` and `origin.git/` inside.
3. Name the file as the Academy site specifies, `Sprint_01-Jane_Doe.zip`, and upload it there.
