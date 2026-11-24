```
The following changes since commit 200b0c9f7cf7be00b7cfce50b8e6dc1a919f54e5:

  Allow git push origin issue-* in permissions (2026-11-23 23:31:30 -0500)

are available in the Git repository at:

  C:\Users\LENOVO CORP\origin-prettytable.git worktree-issue-265

for you to fetch changes up to 5aa19967a175665be9e753591810b7e52be2ac21:

  Reuse add_divider in add_row and document empty-table case (issue #265) (2026-11-24 00:46:17 -0500)

----------------------------------------------------------------
Jorgeduque (4):
      Add spec and plan for issue #265
      Add divider_above to add_row and add_rows (issue #265)
      Add tests for issue #265
      Reuse add_divider in add_row and document empty-table case (issue #265)

 SPEC.md                  | 118 +++++++++++++-------------
 docs/plan-issue-265.md   |  18 ++++
 src/prettytable/_core.py |  33 ++++++--
 tests/test_issue_265.py  | 209 +++++++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 313 insertions(+), 65 deletions(-)
 create mode 100644 docs/plan-issue-265.md
 create mode 100644 tests/test_issue_265.py
```

## Acceptance

All tests are in `tests/test_issue_265.py`, class `TestDividerAbove`.

1. `add_row(r, divider_above=True)` on a table with at least one earlier row renders a rule between the previous row and `r`. test_add_row_divider_above_draws_rule_between_rows
2. `add_row(r, divider_above=True)` as the first row renders the same output as `add_row(r)`, with and without `header=False`. test_first_row_is_ignored
3. `add_rows(rows, divider_above=True)` renders exactly one rule, above the first row of the block, and none between the block's rows. test_add_rows_one_rule_above_first_row_of_block
4. `add_rows([], divider_above=True)` adds nothing and raises nothing. test_add_rows_empty_block
5. A previous row with `divider=True` followed by a row with `divider_above=True` renders one rule between them, not two. test_previous_divider_and_divider_above_draw_one_rule
6. A previous row without a divider followed by `add_row(r, divider=True, divider_above=True)` renders a rule above `r` and a rule below `r`. test_divider_and_divider_above_on_same_row
7. `add_divider()` after a `divider_above` row still sets the rule below the last row, and `table.dividers` reports `True` for row N-1. test_add_divider_after_divider_above_row
8. `table.dividers` after `add_row(r2, divider_above=True)` on a two-row table is `[True, False]`. test_dividers_property
9. For `start`/`end` slicing, with and without `oldsortslice`, a table built with `divider_above` renders the same as one with the equivalent `divider=True` flags. test_slicing_matches_divider
10. `del_row(N-1)` removes the rule that `divider_above` requested above row N. test_del_row_removes_requested_rule
11. Calls that do not pass `divider_above` render byte-identical output to before the change, and `divider=True` behaves as before. test_default_output_unchanged (plus the existing suite)
12. `divider_above` is keyword-only. Passing it positionally raises `TypeError`. test_divider_above_is_keyword_only
13. `get_html_string`, `get_csv_string`, `get_json_string`, `get_latex_string` and `get_mediawiki_string` output is identical with and without `divider_above`. test_other_formats_ignore_divider_above
14. With `sortby`, `divider_above` behaves like `divider`: the output equals that of the equivalent `divider=True` table (no dividers are drawn). test_sortby_matches_divider
15. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` stay green. no test (see Verification: mypy and ruff are not green)

## Verification

`git diff worktree-issue-265 --stat` printed nothing, so the working tree is the branch. The tools were run as `.venv/Scripts/<tool>` because they are not on PATH.

- `.venv/Scripts/pytest tests`: `============================= 420 passed in 2.48s =============================`
- `.venv/Scripts/mypy src`: `Found 1 error in 1 file (checked 16 source files)`. The error is a missing stub for colorama in `src\prettytable\colortable.py:11` (`pip install types-colorama`). That file is not changed by this branch.
- `.venv/Scripts/ruff check --no-fix src tests`: `[*] 1 fixable with `--fix` (40 unsafe fixes available with `--fix --unsafe-fixes`).` The run reports `Found 46 errors.` None are in `_core.py` or `tests/test_issue_265.py`. They are in `src\prettytable\prettytable.py` (33), `src\prettytable\_formats.py` (1), `tests\test_prettytable.py` (7), `tests\test_style.py` (3), `tests\test_colortable.py` (1) and `tests\test_sections.py` (1).
