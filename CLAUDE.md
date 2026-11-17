# prettytable, sprint fork

Table rendering library. Source in `src/prettytable/`, tests in `tests/`, documentation in
`PRETTYTABLE.md`. The engineer directs: do the task you are asked for, one at a time, nothing
beyond it.

## Commands

Activate `.venv` first, or call `.venv/bin/pytest`, `.venv/bin/mypy`, `.venv/bin/ruff`.
```bash
pytest tests                      # 338 tests, must stay green
mypy src                          # strict config in pyproject.toml
ruff check --no-fix src tests     # --no-fix matters: pyproject sets fix = true
```

Never run a bare `ruff check`: it rewrites source files. `ruff format`, tox, prek,
pre-commit and black are not checks and are not installed. The commands above are the whole check.

## Git

- Work on `main`. Do not create branches unless the engineer asks for one.
- Commit only when the engineer asks, after they have read the diff. One commit per artifact
  and, in a refactor, one per move, every commit green.
- Never push.

## Invariants

- Committed files under `tests/` are read-only. New tests go in a new file under `tests/`,
  which stays editable until it is committed.
- Every name that `src/prettytable/__init__.py`, `colortable.py` and the tests import from
  `prettytable.prettytable` keeps working, private names included.
- `evaluation/`, `handouts/` and `ASSIGNMENT.md` are for the engineer. Do not read them.

## Hooks, in `.claude/settings.json`

- `deny_test_edits` refuses edits to committed tests, and shell commands that write a
  committed test file. A new test file is yours until it is committed.
- `deny_evaluation` refuses `evaluation/`, `handouts/`, `ASSIGNMENT.md` and searches over
  the whole root. Search `src/`, `tests/` or `docs/`.
- `stop_gate` refuses to end the turn while mypy, ruff or the committed tests are red.
  After five refusals it gives up so you can hand the problem back.

## Layout

`src/prettytable/prettytable.py` is one 3350-line module. Its sections, with line numbers in
`docs/explore-report.md`:

- Module head: imports, `OptionsType`, enums (`HRuleStyle`, `VRuleStyle`, `TableStyle`),
  `_DEPRECATED_*` constants, type aliases, `ObservableDict`, `_get_size`.
- `PrettyTable` class head: attribute annotations, `__init__`, dunders.
- Banner sections inside `PrettyTable`: ATTRIBUTE VALIDATORS, ATTRIBUTE MANAGEMENT (the
  properties), OPTION MIXER, PRESET STYLE LOGIC, DATA INPUT METHODS, MISC PUBLIC METHODS,
  MISC PRIVATE METHODS, and the output sections PLAIN TEXT, CSV, JSON, HTML, LATEX and
  MEDIAWIKI.
- Module level after the class: UNICODE WIDTH FUNCTION (`_str_block_width`), TABLE FACTORIES
  (`from_*`, `TableHandler`), `_warn_deprecation`, and the module `__getattr__`.

The plan to split it into files under 600 lines is in `docs/refactor-plan.md`. Until a move
of that plan lands, the module is still a single file.
