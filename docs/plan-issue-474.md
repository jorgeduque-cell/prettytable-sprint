# Plan: issue #474 (from_html ragged rows)

Source: SPEC.md. Files to touch, in order:

1. `tests/test_issue_474.py` (new): one test per acceptance criterion 1-9. Run it and
   confirm red before touching `src/`.
2. `src/prettytable/_factories.py`, inside `_make_table_handler`:
   - `generate_table`: replace the `range(1, appends)` loop with
     `row[0].extend([""] * appends)`.
   - `handle_endtag`, `tag == "table"` branch: set `self.max_row_width = 0` after
     `generate_table`.
3. Run `pytest tests`, `mypy src`, `ruff check --no-fix src tests`.
4. Spec review with the `spec-reviewer` subagent, apply what it flags, repeat the checks.

No other file in `src/` changes.
