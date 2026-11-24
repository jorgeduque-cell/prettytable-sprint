```
The following changes since commit 200b0c9f7cf7be00b7cfce50b8e6dc1a919f54e5:

  Allow git push origin issue-* in permissions (2026-11-23 23:31:30 -0500)

are available in the Git repository at:

  C:\Users\LENOVO CORP\origin-prettytable.git worktree-issue-38

for you to fetch changes up to 75abe4602f2e75c3fd8377df80456665f2da1697:

  Add tests for issue #38 (2026-11-24 00:24:57 -0500)

----------------------------------------------------------------
Jorgeduque (3):
      Add spec and plan for issue #38
      Add first_col_is_header option for HTML row headers (issue #38)
      Add tests for issue #38

 PRETTYTABLE.md                   |  36 +++++++++++
 SPEC.md                          | 109 +++++++++++++++----------------
 docs/plan-issue-38.md            |  32 ++++++++++
 src/prettytable/_base.py         |   1 +
 src/prettytable/_core.py         |   7 ++
 src/prettytable/_formats.py      |  33 ++++++++--
 src/prettytable/_properties_b.py |  11 ++++
 src/prettytable/_types.py        |   1 +
 src/prettytable/_validators.py   |   1 +
 tests/test_issue_38.py           | 134 +++++++++++++++++++++++++++++++++++++++
 10 files changed, 299 insertions(+), 66 deletions(-)
 create mode 100644 docs/plan-issue-38.md
 create mode 100644 tests/test_issue_38.py
```

## Acceptance

1. `get_html_string(first_col_is_header=True)` on a table with a header emits `<th scope="col">` for every column header and `<th scope="row">` for the first cell of every data row; all other data cells stay `<td>`. Test: `TestFirstColIsHeader::test_simple_html`
2. `get_html_string(first_col_is_header=True, format=True)` emits the same tags, with `scope` before `style`, and the row-header cell carries `padding-left`, `padding-right`, `text-align` and `vertical-align` from its column. Test: `TestFirstColIsHeader::test_formatted_html`
3. With `fields=["Field 1", "Field 3"]` the `Field 1` cells are the `<th scope="row">` cells and `Field 3` cells are `<td>`. Test: `TestFirstColIsHeader::test_fields_filter_uses_first_rendered_column`
4. With `header=False` the output has no `<thead>` and no `scope="col"`, and the first data cell of each row is `<th scope="row">`. Test: `TestFirstColIsHeader::test_header_false`
5. With the option off (default), the output contains no `scope=`, and the output equals the output before this change. Test: `TestFirstColIsHeader::test_default_off`
6. `PrettyTable(first_col_is_header=True)` and the `first_col_is_header` property both enable the option; the property default is `False`. Test: `TestFirstColIsHeader::test_kwarg_and_property`
7. Setting the property to a non-Boolean value (for example `"yes"`) raises `ValueError`. Test: `TestFirstColIsHeader::test_invalid_value`
8. With `escape_data=True`, `<` and `&` in a first-column value are escaped inside the `<th scope="row">` cell. Test: `TestFirstColIsHeader::test_escape_data`
9. `table.copy().first_col_is_header` equals the original's value. Test: `TestFirstColIsHeader::test_copy`
10. `get_string()` output is unchanged by the option. Test: `TestFirstColIsHeader::test_text_output_unchanged`
11. `PRETTYTABLE.md` lists `first_col_is_header` in the table-specific options and has an HTML example, in a new `#### Using the first column as a row header` subsection after `#### Setting HTML escaping`. no test
12. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` pass. no test

## Verification

`git diff worktree-issue-38 --stat` printed nothing, so the working tree is the branch. The push was not run (no push was requested for this run), so `git request-pull` printed two warnings, "No match for commit 75abe4602f2e75c3fd8377df80456665f2da1697 found at origin" and "Are you sure you pushed 'worktree-issue-38' there?". Its output above is otherwise complete.

- `.venv/Scripts/pytest.exe tests`: `============================= 403 passed in 2.63s =============================`
- `.venv/Scripts/mypy.exe src`: `Found 1 error in 1 file (checked 16 source files)` (the colorama stub error that predates this branch)
- `.venv/Scripts/ruff.exe check --no-fix src tests`: `[*] 1 fixable with `--fix` (40 unsafe fixes available with `--fix --unsafe-fixes`).` (summary line `Found 46 errors.`, the same 46 that predate this branch and lie outside its diff)
