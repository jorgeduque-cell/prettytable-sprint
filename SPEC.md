# SPEC: issue #38, option to make the first column the row header

## What to build

A Boolean option `first_col_is_header`, default `False`, that changes HTML output only
(modeled on upstream PR #493).

- When `True`, `get_html_string` renders the first cell of every data row as
  `<th scope="row">` instead of `<td>`, and adds `scope="col"` to every column header `<th>`.
- It works in both HTML renderers: the simple one and the `format=True` one.
- The row header is the first *rendered* column. If `fields=` hides the first column, the
  first remaining column becomes the row header. `start`, `end`, `sortby` and `row_filter`
  do not change which column that is.
- With `header=False` there is no `<thead>`, so no `scope="col"` is emitted. The body
  still gets `<th scope="row">` cells.
- In `format=True` output the row-header cell keeps the same inline style as a `<td>` in
  that column (`padding-left`, `padding-right`, `text-align`, `vertical-align`). The
  attribute order is `scope` and then `style`, on column headers and row headers alike.
- `escape_data` applies to row-header cells exactly as it does to `<td>` cells.
- The option is accepted as a `PrettyTable(...)` kwarg, as a `get_html_string(...)` kwarg,
  and as a read/write property `first_col_is_header`. A non-Boolean value raises
  `ValueError` through the existing true/false validation.
- `copy()` carries the option over.
- Document the option in `PRETTYTABLE.md`: a row in the table-specific options table and a
  short HTML example.

## Non-goals

- No changes to JSON output or `from_json`.
- No pivot or orientation flag.
- No effect on non-HTML output (text, LaTeX, MediaWiki, CSV, JSON).
- Default HTML output (option off) is byte-identical to today's.
- No change to `README.md` or any file other than the source modules, `PRETTYTABLE.md`,
  the new test file, and the workflow artifacts `SPEC.md` and `docs/plan-issue-38.md`.

## Acceptance criteria

1. `get_html_string(first_col_is_header=True)` on a table with a header emits
   `<th scope="col">` for every column header and `<th scope="row">` for the first cell of
   every data row; all other data cells stay `<td>`.
2. `get_html_string(first_col_is_header=True, format=True)` emits the same tags, with
   `scope` before `style`, and the row-header cell carries `padding-left`, `padding-right`,
   `text-align` and `vertical-align` from its column.
3. With `fields=["Field 1", "Field 3"]` the `Field 1` cells are the `<th scope="row">`
   cells and `Field 3` cells are `<td>`.
4. With `header=False` the output has no `<thead>` and no `scope="col"`, and the first data
   cell of each row is `<th scope="row">`.
5. With the option off (default), the output contains no `scope=`, and the output equals
   the output before this change.
6. `PrettyTable(first_col_is_header=True)` and the `first_col_is_header` property both
   enable the option; the property default is `False`.
7. Setting the property to a non-Boolean value (for example `"yes"`) raises `ValueError`.
8. With `escape_data=True`, `<` and `&` in a first-column value are escaped inside the
   `<th scope="row">` cell.
9. `table.copy().first_col_is_header` equals the original's value.
10. `get_string()` output is unchanged by the option.
11. `PRETTYTABLE.md` lists `first_col_is_header` in the table-specific options and has an
    HTML example, in a new `#### Using the first column as a row header` subsection
    after `#### Setting HTML escaping`.
12. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` pass.
