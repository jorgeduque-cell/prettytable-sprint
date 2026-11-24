# SPEC: issue #265, option to add a divider above a row instead of below

## What to build

Add a keyword-only argument `divider_above: bool = False` to `PrettyTable.add_row` and
`PrettyTable.add_rows` (`src/prettytable/_core.py`).

- `add_row(row, divider_above=True)` draws a horizontal rule between the previous row and
  this row. It is stored by setting the existing "rule below" flag of row N-1 in
  `_dividers`. No new state is added.
- `add_rows(rows, divider_above=True)` draws one rule above the first row of the block.
  The rows between are unchanged.
- On the first row of the table the argument is ignored silently, with or without a
  header. This matches how `divider=True` on the last row is ignored.
- If row N-1 already has a rule below it (`divider=True` or `add_divider()`) and row N has
  `divider_above=True`, one rule is drawn, not two.
- `divider_above` and `divider` can be combined on the same call.
- Slicing (`start`/`end`) and `sortby` treat the flag exactly as they treat `divider=True`
  today. The flag lives in `_dividers`, so `get_string` output for a table built with
  `divider_above` equals the output for the same `_dividers` built with `divider`. Known
  existing quirks, not changed here: unless `oldsortslice` is set, `_dividers` is not
  sliced, so a `start` greater than 0 shifts the rules; and with `sortby` no dividers are
  drawn.
- Text output only, through `get_string()`.
- Update the `add_row` and `add_rows` docstrings.

## Non-goals

- No change to, or deprecation of, `divider`. No `dividers="above"|"below"|"both"` argument
  or enum.
- No `divider_above` argument on `add_divider()` or on the `from_*` factories.
- No effect on HTML, CSV, JSON, LaTeX or MediaWiki output. They ignore dividers today and
  keep doing so.
- The public `dividers` property keeps its meaning, a `list[bool]` where entry i means
  "rule below row i".
- No separate `_dividers_above` state. Consequence: `del_row` on row N-1 also removes the
  rule that was requested above row N.
- No edit to `PRETTYTABLE.md`.
- No change to how dividers behave under `sortby`.
- No new exceptions. `divider_above` is never an error.

## Acceptance criteria

1. `add_row(r, divider_above=True)` on a table with at least one earlier row renders a
   rule between the previous row and `r`.
2. `add_row(r, divider_above=True)` as the first row renders the same output as
   `add_row(r)`, with and without `header=False`.
3. `add_rows(rows, divider_above=True)` renders exactly one rule, above the first row of
   the block, and none between the block's rows.
4. `add_rows([], divider_above=True)` adds nothing and raises nothing.
5. A previous row with `divider=True` followed by a row with `divider_above=True`
   renders one rule between them, not two.
6. A previous row without a divider followed by `add_row(r, divider=True, divider_above=True)`
   renders a rule above `r` and a rule below `r`.
7. `add_divider()` after a `divider_above` row still sets the rule below the last row,
   and `table.dividers` reports `True` for row N-1.
8. `table.dividers` after `add_row(r2, divider_above=True)` on a two-row table is
   `[True, False]`.
9. For `start`/`end` slicing, with and without `oldsortslice`, a table built with
   `divider_above` renders the same as one with the equivalent `divider=True` flags.
10. `del_row(N-1)` removes the rule that `divider_above` requested above row N.
11. Calls that do not pass `divider_above` render byte-identical output to before the
    change, and `divider=True` behaves as before.
12. `divider_above` is keyword-only. Passing it positionally raises `TypeError`.
13. `get_html_string`, `get_csv_string`, `get_json_string`, `get_latex_string` and
    `get_mediawiki_string` output is identical with and without `divider_above`.
14. With `sortby`, `divider_above` behaves like `divider`: the output equals that of the
    equivalent `divider=True` table (no dividers are drawn).
15. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` stay green.
