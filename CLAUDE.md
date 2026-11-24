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
- Never push, except `pr-writer` for `issue-N` / `worktree-issue-N` branches to `origin`.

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

`src/prettytable/prettytable.py` is a thin facade (about 110 lines): it re-exports every
public and private name from the modules below, and holds `_warn_deprecation` and the module
`__getattr__` (they must stay in its globals, which serve the old style constants). All
files are under 600 lines.

- `_types.py`: license, enums (`HRuleStyle`, `VRuleStyle`, `TableStyle`), `_DEPRECATED_*`
  constants, type aliases, `ObservableDict`, `_get_size`, `_str_block_width`, `OptionsType`.
- `_base.py`: `_TableBase`, which only declares attributes (and, under `TYPE_CHECKING`,
  cross-file method signatures) so mypy sees them in files that never assign them.
- `PrettyTable` is built from mixins, one per file: `_validators.py`, `_properties_a.py`,
  `_properties_b.py`, `_styles.py`, `_internals.py`, `_text.py`, `_formats.py` (CSV, JSON,
  HTML, LaTeX, MediaWiki). The class itself (`__init__`, dunders, option mixer, data input,
  `copy`, `get_formatted_string`) is in `_core.py`.
- `_factories.py`: `from_*` and `TableHandler`.

Code that reads an attribute or calls a method defined in another file needs it declared in
`_base.py`, or the mixin must inherit from the mixin that defines it. `PrettyTable.__module__`
is `prettytable._core`. The plan that produced this layout is `docs/refactor-plan.md`.
