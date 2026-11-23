# SPEC: from_html ragged rows (issue #474)

## What to build

Fix the short-row padding in the HTML table handler (`_make_table_handler` in
`_factories.py`) so that `from_html()`, `from_html_one()` and the deprecated `TableHandler`
no longer raise `ValueError` on a row with fewer cells than the widest row.

- The padding loop is off by one: `range(1, appends)` pads one cell too few, and none when
  exactly one is missing. It must append exactly `appends` cells.
- The padding value is `""` (empty string), not the current `"-"`.
- The header row is padded like any other row. Padded header names go through the existing
  `make_fields_unique`, so two missing header cells become `""` and `"'"`.
- An empty `<tr></tr>` is padded like any other short row and yields a blank row of `""`
  cells.
- `max_row_width` is reset to 0 when a `</table>` is processed, so each table is padded only
  to its own widest row. Without the reset the fix would add a spurious column to a later,
  narrower table in the same HTML string.
- Code goes in `src/prettytable/_factories.py` only; tests go in a new file under `tests/`.

## Non-goals

- Changes to `PRETTYTABLE.md` or any changelog.
- Changing `colspan` handling.
- Changing nested-table handling.
- Changing the error `from_html_one` raises when the HTML has several tables.
- Any file other than `_factories.py` in `src/`. The deprecated `TableHandler` shares the
  same code and is fixed without being touched.
- Editing committed tests under `tests/`.

## Acceptance criteria

1. `from_html("<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>")` returns one
   table with `field_names == ["a", "b"]` and `rows == [["1", ""]]`.
2. A data row missing two or more cells is padded with `""` up to the table width.
3. A header row shorter than the widest data row is padded with `""` names, made unique by
   `make_fields_unique` (e.g. `["a", "", "'"]`).
4. A table with no `<th>` row and ragged data rows pads every row to the widest one.
5. An empty `<tr></tr>` in a table of width 2 yields the row `["", ""]`.
6. In an HTML string with a 3-column table followed by a 2-column table, the second table
   has 2 columns and no padded cells.
7. A table with rows of equal width gives the same output as before the change.
8. `from_html_one` on a ragged single table returns the padded table.
9. `TableHandler` (deprecated) pads ragged rows the same way as `from_html`.
10. All new tests live in a new file `tests/test_issue_474.py`; no committed test file is
    modified.
11. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass.
