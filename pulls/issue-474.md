```
The following changes since commit fc0dee939e3d506f1ec288f792f92f2b003f7b63:

  Add extra header_align tests for gaps found in review (2026-11-17 21:20:11 -0500)

are available in the Git repository at:

  C:\Users\LENOVO CORP\origin-prettytable.git issue-474

for you to fetch changes up to 0eed81151e7e78aa473dd1d031e9c62e42df30b5:

  Add tests for issue #474 (2026-11-23 13:01:18 -0500)

----------------------------------------------------------------
Jorgeduque (5):
      Add solve-issue skill
      solve-issue: commit order spec and plan, code, tests
      Add spec and plan for issue #474
      Fix off-by-one padding of short rows in from_html (issue #474)
      Add tests for issue #474

 .claude/skills/solve-issue/SKILL.md | 34 +++++++++++++
 SPEC.md                             | 80 ++++++++++++++-----------------
 docs/plan-issue-474.md              | 15 ++++++
 src/prettytable/_factories.py       |  4 +-
 tests/test_issue_474.py             | 95 +++++++++++++++++++++++++++++++++++++
 5 files changed, 182 insertions(+), 46 deletions(-)
 create mode 100644 .claude/skills/solve-issue/SKILL.md
 create mode 100644 docs/plan-issue-474.md
 create mode 100644 tests/test_issue_474.py
```

## Acceptance

1. `from_html("<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>")` returns one table with `field_names == ["a", "b"]` and `rows == [["1", ""]]`. Test: `test_one_missing_cell_is_padded`
2. A data row missing two or more cells is padded with `""` up to the table width. Test: `test_several_missing_cells_are_padded`
3. A header row shorter than the widest data row is padded with `""` names, made unique by `make_fields_unique` (e.g. `["a", "", "'"]`). Test: `test_short_header_is_padded_with_unique_names`
4. A table with no `<th>` row and ragged data rows pads every row to the widest one. Test: `test_no_header_ragged_rows`
5. An empty `<tr></tr>` in a table of width 2 yields the row `["", ""]`. Test: `test_empty_row_becomes_blank_row`
6. In an HTML string with a 3-column table followed by a 2-column table, the second table has 2 columns and no padded cells. Test: `test_width_resets_between_tables`
7. A table with rows of equal width gives the same output as before the change. Test: `test_equal_width_rows_unchanged`
8. `from_html_one` on a ragged single table returns the padded table. Test: `test_from_html_one_ragged`
9. `TableHandler` (deprecated) pads ragged rows the same way as `from_html`. Test: `test_deprecated_table_handler_ragged`
10. All new tests live in a new file `tests/test_issue_474.py`; no committed test file is modified. no test
11. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass. no test

## Verification

`git diff issue-474 --stat` printed changes (the working tree is on main, not on issue-474), so the checks were not run.

- `pytest tests`: not run: issue-474 is not checked out
- `mypy src`: not run: issue-474 is not checked out
- `ruff check --no-fix src tests`: not run: issue-474 is not checked out
