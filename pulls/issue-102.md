```
The following changes since commit e290dbda8a4c2e472910e843b6d7fe1e5ee6e613:

  Update CLAUDE.md Layout for the split of prettytable.py (2026-11-17 13:42:05 -0500)

are available in the Git repository at:

  C:\Users\LENOVO CORP\origin-prettytable.git issue-102

for you to fetch changes up to fc0dee939e3d506f1ec288f792f92f2b003f7b63:

  Add extra header_align tests for gaps found in review (2026-11-17 21:20:11 -0500)

----------------------------------------------------------------
Jorgeduque (7):
      Add spec-reviewer agent
      Add spec command
      Add SPEC.md for header_align (issue #102)
      Add header_align option (issue #102)
      Add tests for header_align (issue #102)
      Update SPEC.md: documentation non-goal, list _types.py
      Add extra header_align tests for gaps found in review

 .claude/agents/spec-reviewer.md  |  23 +++++
 .claude/commands/spec.md         |   8 ++
 SPEC.md                          |  55 +++++++++++
 src/prettytable/_base.py         |   1 +
 src/prettytable/_core.py         |   5 +
 src/prettytable/_properties_a.py |  41 ++++++++
 src/prettytable/_text.py         |   6 +-
 src/prettytable/_types.py        |   1 +
 tests/test_header_align.py       | 208 +++++++++++++++++++++++++++++++++++++++
 tests/test_header_align_extra.py |  35 +++++++
 10 files changed, 382 insertions(+), 1 deletion(-)
 create mode 100644 .claude/agents/spec-reviewer.md
 create mode 100644 .claude/commands/spec.md
 create mode 100644 SPEC.md
 create mode 100644 tests/test_header_align.py
 create mode 100644 tests/test_header_align_extra.py
```

## Acceptance

Tests are in `tests/test_header_align.py` unless noted.

1. With neither option set, `get_string()` output is identical to today's. `test_neither_option_set_output_is_unchanged`
2. With only `align["a"] = "l"` set, the header of column `a` is left-aligned, as is its body. `test_only_align_applies_to_header_and_body`
3. With only `header_align["a"] = "l"` set, the header of `a` is left-aligned and its body keeps the `align` default. `test_only_header_align_applies_to_header_and_not_body`
4. With `align["a"] = "r"` and `header_align["a"] = "l"`, the header is left-aligned and the body right-aligned. `test_header_align_overrides_align_for_header_only`
5. `header_align = "r"` applies to every column's header and leaves the body alone. `test_scalar_header_align_applies_to_all_headers_not_body`
6. Setting `header_align` for one column leaves the other columns' headers on their `align`. `test_header_align_on_one_column_leaves_others_on_align`
7. `table.header_align = None` restores the `align` fallback for all headers. `test_setting_none_restores_align_fallback`
8. `PrettyTable(header_align="l")` behaves like setting the property after construction. `test_constructor_kwarg_matches_property`
9. An invalid value (e.g. `"x"`) assigned through the property, the dict or the constructor raises `ValueError`. `test_invalid_value_via_property_raises`, `test_invalid_value_via_dict_assignment_raises`, `test_invalid_value_via_item_assignment_raises`, `test_invalid_value_via_constructor_raises`
10. After assigning new `field_names`, `header_align` set on a column still applies to its renamed column. `test_header_align_follows_field_names_rename`
11. `copy()` and slicing (`table[1:3]`) keep `header_align`. `test_copy_keeps_header_align`, `test_slicing_keeps_header_align`
12. `del_column` and `add_autoindex` leave other columns' `header_align` unchanged, and the autoindex header falls back to its `align`. `test_del_column_leaves_other_header_align_unchanged`, `test_add_autoindex_leaves_others_and_falls_back_to_align`
13. `get_html_string`, `get_latex_string` and `get_mediawiki_string` output is unchanged by `header_align`. `test_other_formats_are_unchanged_by_header_align`
14. All new tests live in a new file under `tests/`; no committed test file is modified. no test
15. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass. no test

## Verification

- `pytest tests`: not run: issue-102 is not checked out
- `mypy src`: not run: issue-102 is not checked out
- `ruff check --no-fix src tests`: not run: issue-102 is not checked out
