```
The following changes since commit 0eed81151e7e78aa473dd1d031e9c62e42df30b5:

  Add tests for issue #474 (2026-11-23 13:01:18 -0500)

are available in the Git repository at:

  C:\Users\LENOVO CORP\origin-prettytable.git issue-145

for you to fetch changes up to 3c6d06df2616acd92c659e3b324c76196709ed4b:

  Add tests for issue #145 (2026-11-23 14:00:24 -0500)

----------------------------------------------------------------
Jorgeduque (3):
      Add spec and plan for issue #145
      Add header_vertical_char option and DokuWiki style (issue #145)
      Add tests for issue #145

 PRETTYTABLE.md                   |   3 +
 SPEC.md                          |  92 ++++++++++++++++-----------
 docs/plan-issue-145.md           |  27 ++++++++
 src/prettytable/_base.py         |   1 +
 src/prettytable/_core.py         |   4 ++
 src/prettytable/_properties_b.py |  17 +++++
 src/prettytable/_styles.py       |  13 ++++
 src/prettytable/_text.py         |  11 ++--
 src/prettytable/_types.py        |   2 +
 src/prettytable/_validators.py   |   3 +
 tests/test_issue_145.py          | 133 +++++++++++++++++++++++++++++++++++++++
 11 files changed, 267 insertions(+), 39 deletions(-)
 create mode 100644 docs/plan-issue-145.md
 create mode 100644 tests/test_issue_145.py
```

## Acceptance

1. `PrettyTable(header_vertical_char="^").header_vertical_char == "^"`, and the default is `None`. Test: `TestHeaderVerticalCharOption::test_constructor_kwarg_and_default`
2. Setting `header_vertical_char` to `""` or to a multi-character string raises the same error as `header_horizontal_char` does; setting it to `None` is accepted. Test: `TestHeaderVerticalCharOption::test_invalid_value_raises_value_error`, `TestHeaderVerticalCharOption::test_none_is_accepted`
3. With `header_vertical_char="^"`, a bordered table header row uses `^` for the left border, every cell separator and the right border, and data rows still use `|`. Test: `TestHeaderVerticalCharOutput::test_header_row_uses_char_and_data_rows_do_not`
4. With `header_vertical_char` unset, output is identical to the output before the change. Test: `TestHeaderVerticalCharOutput::test_unset_output_is_unchanged`
5. With `vrules` FRAME, only the outer borders of the header row are `^` and inner positions stay spaces. Test: `TestHeaderVerticalCharOutput::test_vrules_frame_only_outer_borders`
6. With `vrules` NONE, or `border=False`, the header row contains no `^`. Test: `TestHeaderVerticalCharOutput::test_vrules_none_has_no_char`, `TestHeaderVerticalCharOutput::test_no_border_has_no_char`
7. With `preserve_internal_border=True` and `border=False`, the header row separators are `^` and the outer positions stay spaces. Test: `TestHeaderVerticalCharOutput::test_preserve_internal_border_without_border`
8. A table with no field names and `header_vertical_char="^"` draws `^` in the header row. Test: `TestHeaderVerticalCharOutput::test_empty_table_header_uses_char`
9. The title row still uses `vertical_char` when `header_vertical_char` is set. Test: `TestHeaderVerticalCharOutput::test_title_row_keeps_vertical_char`
10. `get_string(header_vertical_char="^")` overrides the attribute for that call only. Test: `TestHeaderVerticalCharOutput::test_get_string_override_is_per_call`
11. `copy()` keeps `header_vertical_char`. Test: `TestHeaderVerticalCharOutput::test_copy_keeps_option`
12. `set_style(TableStyle.DOKUWIKI)` on a two-column, one-row table yields exactly `"^ A ^ B ^\n| 1 | 2 |"`. Test: `TestDokuWikiStyle::test_dokuwiki_output`
13. After `set_style(TableStyle.DOKUWIKI)` then `set_style(TableStyle.DEFAULT)`, `header_vertical_char is None`. Test: `TestDokuWikiStyle::test_switching_style_clears_header_vertical_char`
14. `PRETTYTABLE.md` documents the option and the DOKUWIKI style. no test
15. All new tests live in a new file `tests/test_issue_145.py`; no committed test file is modified. no test
16. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass. no test

## Verification

`git diff issue-145 --stat` printed changes (12 files, the working tree is on main), so the checks were not run.

- `pytest tests`: not run: issue-145 is not checked out
- `mypy src`: not run: issue-145 is not checked out
- `ruff check --no-fix src tests`: not run: issue-145 is not checked out
