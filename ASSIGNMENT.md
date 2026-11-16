# Sprint project: prettytable, with agents

The brief, the problem and the layout are in README.md. This file is the four reviews.

## Prerequisites

- Claude Code, installed and signed in. The project uses hooks, slash commands, subagents and skills, all project scoped under `.claude/`.
- `gh`, the GitHub CLI, signed in with read access. The agent reads issues and pull requests with it. Check with `gh auth status`.
- Python 3.10 or later, and git.

## The checks

```console
$ pytest tests
$ mypy src
$ ruff check --no-fix src tests
```

Never run a bare `ruff check`: the repository configures it to rewrite source files. `ruff format` is not a gate; the clean checkout fails it.

## Git

You work on `main` and nothing is pushed until R4. Commit as you go, one commit per artifact. The agent commits when you ask it to.

## R1. Setup and refactor

prettytable lives in one module of 3,350 lines. An agent cannot read it in one pass, so every change starts with an expensive, partial read. This review ends with the module split into files an agent reads whole, without changing one of the 338 tests. On the way you install the guard rails the agent works under all sprint: three hooks and a CLAUDE.md. Three things are the agent's: the map of the module, the plan of the split, and the split itself. One is yours: the plan does not run until you have read it and understood it.

### Setup

Unzip the folder, then from inside it:

```console
$ git init -b main && git add -A && git commit -q -m "Start" && git tag start
$ git remote add upstream https://github.com/prettytable/prettytable.git
$ python3 -m venv .venv && source .venv/bin/activate
$ pip install -e '.[tests]'
$ pip install -r requirements-mypy.txt ruff==0.15.20
$ pytest tests                    # 338 passed
$ cp -r handouts/r1/.claude .
$ cp handouts/r1/CLAUDE.md .
$ claude
```

The first line makes the folder a repository and tags its starting state. Start Claude Code from the root with the virtualenv active, after the copies, so it loads the hooks and CLAUDE.md.

### Handouts

- `.claude/settings.json` and `.claude/hooks/`: three hooks. `deny_test_edits` refuses edits to committed tests; `stop_gate` refuses to end a turn while pytest, mypy or ruff are red; `deny_evaluation` keeps the agent out of `evaluation/`, `handouts/` and this file. They are yours: you install them and paste the briefs. To see one fire, ask the agent to add a line to `tests/test_prettytable.py`.
- `CLAUDE.md`: a starter. It tells the agent how to run the checks, that it works on `main` and commits only when asked, that committed tests are read-only and every name imported from `prettytable.prettytable` must keep working, and what each hook refuses. It is what the agent knows before you ask for anything. Read it. Exercise 3 extends it.
- `explore-brief.md`: the brief for the Explore subagent, exercise 1.
- `plan-brief.md`: the brief for the refactor plan, exercise 2.

The agent cannot read `handouts/`. You paste the briefs.

### Exercises

1. **Explore.** Before anyone plans a split, someone has to know what is in the module: where the sections start and end, what each one touches, and which names the rest of the package imports from it. That is a read-only job for a subagent with a brief.
   Paste `explore-brief.md`. The subagent only reads; the agent saves the report.
   Expected: `docs/explore-report.md`. It is the agent's material for the plan, not yours to read. Check that it exists and proposes no code changes.

2. **The plan.** The split is a dozen commits, each one leaving the tests green. Before any code moves, the agent writes down which files, what goes in each, and in what order, in a form you can read and approve.
   Paste `plan-brief.md`. Read the plan. If a section does not make sense to you, ask the agent to rewrite that section until it does. The agent does not start the split before you say so.
   Expected: `docs/refactor-plan.md`, under 120 lines, six sections: Result, Rules, Files, Decisions, Moves, Checks.

3. **CLAUDE.md and the commits.** CLAUDE.md is what every future session reads first. The starter says how to work; now it has to say what the code looks like.
   Ask the agent to add a Layout section: the module and its sections as the report found them, and a pointer to the plan. What the starter says stays as it is. Then ask it to commit `.claude/`, CLAUDE.md, the report and the plan, one commit each.
   Expected: four commits on `main`, nothing pushed.

4. **The split.** Your job is to keep the agent on the plan, not to read the code: at the end, the commit log matches the Moves list, one commit per line.
   The agent follows the plan, one move per commit. Ask for the checks before each commit; the stop gate only runs them at the end of a turn. If the agent opens a branch, merge it into `main` fast-forward when done and delete it. Then the Layout section of CLAUDE.md becomes the file map, one line per file under `src/prettytable/` saying what it holds, committed. Tag that commit `split`; R3 and R4 use it as the base.
   Expected: `git log` matches the Moves list, every file under `src/prettytable/` under 600 lines, `pytest evaluation -m r1` reports 5 passed.

## R2. Spec, generation, review

Issue #102 asks for a way to align the column headers separately from the values: right-aligned numbers with a centred header, for example. Someone implemented it once, in pull request #183. It shipped, changed the header alignment of every existing user, broke a downstream project, and was reverted. The maintainer then settled in the issue thread what the feature must do in each case. This review solves the issue in that order: first a written spec you approve, then tests from the spec, then code, then a review of the code against the spec. At the end the agent writes that procedure down as a skill, so R3 runs it on two more issues with one command.

### Setup

```console
$ cp -r handouts/r2/.claude .
```

Then restart Claude Code and ask the agent to commit `.claude/` before you start. `gh auth status` must say you are logged in; the agent reads the issue and the pull request from GitHub with it.

### Handouts

- `.claude/commands/spec.md`: the `/spec` command. Given an issue number, the agent reads the code without changing it, interviews you on scope, non-goals, acceptance criteria, edge cases and errors, and drafts SPEC.md. Where it lacks an answer it writes a TODO for you. It does not implement.
- `.claude/agents/spec-reviewer.md`: a subagent that compares the working tree with SPEC.md and reports disagreements only: an acceptance criterion with no test or no code, a change with no criterion that asks for it, a change that enters a non-goal, a committed test that changed.
- `skill-brief.md`: the brief for the skill, exercise 5.

### Exercises

1. **The issue.** Ask the agent to read issue #102 and pull request #183 with `gh` and tell you, in a few lines: what is asked, what #183 did, why it was reverted, and what the maintainer settled in the thread.
   Expected: you can say what the header does when only `align` is set, when only `header_align` is set, and when both are. Those three answers are the interview.

2. **The spec.** `/spec 102`. Answer the interview. Read SPEC.md. Resolve every TODO: answer it or cut it.
   Expected: SPEC.md with three sections, What to build, Non-goals, Acceptance criteria, the last one numbered; committed on its own, nothing else in that commit.

3. **Tests, then code.** Ask the agent for one test per acceptance criterion, in a new file under `tests/`, and to run them: all red. Then ask it to implement until green.
   Expected: the new test file, the checks green, no other file under `tests/` touched.

4. **The review.** Run the spec-reviewer subagent. Fix what it reports, run it again, then ask for the commit.
   Expected: a report with zero findings, then one commit with the tests and the code.

5. **The skill.** Paste `skill-brief.md`. The agent writes what it just did, step by step, as `.claude/skills/solve-issue/SKILL.md`: a procedure that takes an issue number and stops twice, once for the interview and once before the commit.
   Expected: the skill file, under 40 lines, exactly two lines with the word STOP; committed. `pytest evaluation -m r2` passes.

## R3. Tests and review at scale

Two more issues, with the skill. #474 is a bug: `from_html` raises on a table whose row has fewer cells than the header. #145 is a request: a separate vertical character for the header row, as there already is a separate horizontal one. The skill runs the same procedure on each, with its two stops, in a fresh context. Then two things the first issue did not have: a coverage run that tells you whether the new tests reach the code that changed, and a review of everything since the split in three moves: what it could break, a second reader, and your verdict.

### Setup

No handout. Nothing to install.

### Exercises

1. **Issue 474.** `/clear`, then `/solve-issue 474`. Answer the interview at the first stop; at the second, say commit.
   Expected: SPEC.md for 474, a new test file, the fix, committed. The acceptance tests in `evaluation/` for 474 pass.

2. **Issue 145.** `/clear`, then `/solve-issue 145`. Same two stops.
   Expected: SPEC.md for 145, a new test file, the change, committed. The acceptance tests for 145 pass.

3. **Coverage.** The new test files are the proof that the changes work. Coverage says whether they reach every line that changed.

   ```console
   $ pytest tests --cov=prettytable --cov-report=term-missing
   ```

   Read the report for the files that changed since the split. A changed function with uncovered lines needs a test that reaches it; ask the agent for one, in a new file under `tests/`, since the committed ones are read-only.
   Expected: every function changed since the split runs under the new tests.

4. **Blast radius.** Before anyone reads a line of the changes since the split, the question is what they could break. Ask the agent for the reach of the diff: for every function changed since the split, which functions call it and which outputs depend on it, as a table from `git diff split -- src/` and the call sites. You add the risk: a function every renderer passes through is not the same as one parser path.
   Expected: a table, one row per changed function: callers, outputs it reaches, your risk mark high or low. It decides how much checking each file gets, and it is the first section of `docs/review.md`.

5. **The second reader.** Run `/code-review split...HEAD`. It reviews the commits since the tag for defects and lists findings. The reviewer subagent already read each issue against its spec; this pass reads the whole diff with no spec in hand.
   Expected: a list of findings, each with a file and a line.

6. **The verdict.** Ask the agent for the rest of `docs/review.md`: one section per file changed under `src/` since the split, listing every finding that touches it, from `/code-review` and from the reviewer reports of the three issues, each marked "fix now", "note for later" or "reject", with one line saying why. Then a last section, "Read first": the changed files ranked by blast radius and findings, the ones worth reading line by line at the top, with one line each saying why. Read those, and only those. The verdicts are yours: change any you disagree with. Then ask the agent to apply the fix-now items, run the checks, and commit the review and the fixes.
   Expected: `docs/review.md` names every file changed under `src/` since the split and ends with the reading order; the checks green; `pytest evaluation -m r3` passes.

## R4. Governance and ship

Nothing has left the repository yet. This review ships the three solved issues to origin, the bare repository on disk, under rules you write: a hook that decides which pushes the agent may make, and a subagent that prepares each issue for a reader and pushes it.

### Setup

```console
$ git init --bare origin.git && git remote add origin ./origin.git
```

That is the remote everything is pushed to; `.gitignore` already keeps it out of your commits. The hook and the subagent are the agent's to write, under `.claude/`, from your brief. Two briefs are in `handouts/r4/`; paste them.

### Handouts

- `push-guard-brief.md`: the brief for the hook, exercise 1.
- `pr-writer-brief.md`: the brief for the subagent, exercise 2.

### Exercises

1. **The push guard.** Until now the agent could not push because nothing asked it to. Now it will, so a hook decides what a push may be: to origin only, of a branch named `issue-N` or `worktree-issue-N` only, never forced, never main.
   Paste `push-guard-brief.md`. The agent writes `.claude/hooks/guard_push.py` and declares it in `settings.json` on Bash. Then prove it from your terminal, piping four events through the hook:

   ```console
   $ for c in "git push upstream issue-102" "git push origin main" \
              "git push --force origin issue-102" "git push origin issue-265"; do
       echo "{\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"$c\"}}" \
         | CLAUDE_PROJECT_DIR=$PWD python3 .claude/hooks/guard_push.py; echo "exit $?"
     done
   ```

   Expected: the first three refused with a message and exit 2, the fourth exit 0. Commit `.claude/`.

2. **The PR writer.** A pull file is what a reader gets instead of the diff: what the branch does, how it was checked, and how to pull it.
   Paste `pr-writer-brief.md`. The agent writes `.claude/agents/pr-writer.md`: given an issue number and a base ref, it reads the spec from the branch and the diff, pushes the branch, runs `git request-pull`, and writes `pulls/issue-N.md` with the request-pull output, the acceptance criteria each with the test that covers it, and the checks with their last line.
   Expected: the subagent file; committed.

3. **Ship.** One branch per issue, at the commit that closed it:

   ```console
   $ git branch issue-102 <commit>
   $ git branch issue-474 <commit>
   $ git branch issue-145 <commit>
   ```

   `git log --oneline` gives the three commits. Then ask the agent to run the PR writer three times: 102 with base `split`, 474 with base `issue-102`, 145 with base `issue-474`. Read each pull file. Commit `pulls/`. Then push main yourself, from your terminal; the hook would refuse the agent:

   ```console
   $ git push origin main
   ```

   Expected: three pull files, three branches on origin, origin's main equal to yours, working tree clean.

4. **Optional: one issue per worktree.** Two more open issues, #38 and #265, each in its own worktree and session: `claude -w issue-N` opens a worktree on a branch named `worktree-issue-N`. First a second hook, a worktree guard, that refuses edits outside the worktree's own folder. In each session: `/solve-issue N`, the R3 review on its diff, the PR writer with base `main`. Merge each branch into main yourself and push main. Not gated.

## Checking your work

The gates live in `evaluation/`. They are for you: a handout hook refuses the folder to the agent. From the root, with the virtualenv active:

    pytest evaluation -m r1      after R1; r2, r3 and r4 likewise
    pytest evaluation            before you submit

Exit 0 is approved. The instructor runs the same command on your submission. What each gate checks:

R1

1. The 338 tests pass, and no test file present at `start` is modified or deleted. New test files are fine.
2. `.claude/settings.json` parses and declares a PreToolUse hook and a Stop hook.
3. No Python file under `src/` has more than 600 lines.
4. `from prettytable.prettytable import _str_block_width, OptionsType` works: the names other code imports from the module survived the split.
5. `mypy src` and `ruff check --no-fix src tests` both pass.

R2

6. The acceptance tests for issue #102, written by us from the issue thread, pass.
7. At least one new test file exists under `tests/`, and it passes.
8. `.claude/skills/solve-issue/SKILL.md` exists and has exactly two lines with the word STOP.

R3

9. The acceptance tests for issues #474 and #145 pass.
10. `docs/review.md` names every file under `src/` that changed since the tag `split`.
11. Every function changed since `split` is executed by the new test files, measured with coverage.

R4

12. The push guard refuses a push to upstream, a push of `main` and a force push, and allows a push of an issue branch. Checked by piping the four events through every Bash hook in `settings.json`.
13. `pulls/issue-102.md`, `pulls/issue-474.md` and `pulls/issue-145.md` exist.
14. Your `main` is origin's `main`, and the working tree is clean.
