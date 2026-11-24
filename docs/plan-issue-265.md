# Plan: issue #265 (divider above a row)

Source: SPEC.md. Files to touch, in order:

1. `tests/test_issue_265.py` (new): one test per acceptance criterion 1-14 (15 is the
   check commands). Run it and confirm red before touching `src/`.
2. `src/prettytable/_core.py`:
   - `add_row`: add keyword-only `divider_above: bool = False`. After the field-name and
     length checks, if `divider_above` and `self._dividers` is non-empty, set
     `self._dividers[-1] = True` before appending the new row. On an empty table it does
     nothing.
   - `add_rows`: add keyword-only `divider_above: bool = False`. Pass it to the first
     `add_row` call only. The last row keeps `divider=divider`. A one-row block gets both.
   - Update both docstrings.
3. Run `pytest tests`, `mypy src`, `ruff check --no-fix src tests`.
4. Spec review with the `spec-reviewer` subagent, apply what it flags, repeat the checks.

No other file in `src/` changes. `PRETTYTABLE.md` is not edited.
