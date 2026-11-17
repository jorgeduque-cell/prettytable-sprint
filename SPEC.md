# SPEC: header_align (issue #102)

## What to build

Add a `header_align` option to `PrettyTable` so the header row of `get_string()` can be
aligned separately from the body.

- API shaped like `align`: a property with a setter that accepts a single value (`"l"`, `"c"`
  or `"r"`), a dict per column, and item assignment `table.header_align["col"] = "l"`. It is
  also a constructor kwarg. It is not a parameter of `add_column` or `add_autoindex`.
- Header alignment of a column is `header_align[col]` if set, otherwise `align[col]`
  (per-column fallback, not a global switch). So:
  - only `align` set: it applies to header and body (the 3.3.0 behaviour);
  - only `header_align` set: it applies to the header, the body is unchanged;
  - both set: `header_align` for the header, `align` for the body.
- `table.header_align = None` clears the configuration and returns to the fallback.
- Invalid values raise `ValueError`, validated like `align`.
- `header_align` follows `align` through `field_names` renames, `copy()` and slicing.
  `del_column` and `add_autoindex` do not touch it.
- Code goes in `_properties_a.py`, `_base.py`, `_core.py` and `_text.py`; tests go in a new
  file under `tests/`.

## Non-goals

- HTML, LaTeX and MediaWiki output (`get_html_string`, `get_latex_string`,
  `get_mediawiki_string`) and CSV/JSON: they keep reading `align` only.
- A `header_align` parameter on `add_column`, and any change to its defaults.
- Documentation in `PRETTYTABLE.md`. TODO(owner): your last answer said to include all three
  deliverables and also that documentation is a non-goal; I treated documentation as the
  non-goal. Confirm.
- Changing the default alignment or any existing `align` behaviour.
- Editing committed tests under `tests/`.

## Acceptance criteria

1. With neither option set, `get_string()` output is identical to today's.
2. With only `align["a"] = "l"` set, the header of column `a` is left-aligned, as is its body.
3. With only `header_align["a"] = "l"` set, the header of `a` is left-aligned and its body
   keeps the `align` default.
4. With `align["a"] = "r"` and `header_align["a"] = "l"`, the header is left-aligned and the
   body right-aligned.
5. `header_align = "r"` applies to every column's header and leaves the body alone.
6. Setting `header_align` for one column leaves the other columns' headers on their `align`.
7. `table.header_align = None` restores the `align` fallback for all headers.
8. `PrettyTable(header_align="l")` behaves like setting the property after construction.
9. An invalid value (e.g. `"x"`) assigned through the property, the dict or the constructor
   raises `ValueError`.
10. After assigning new `field_names`, `header_align` set on a column still applies to its
    renamed column.
11. `copy()` and slicing (`table[1:3]`) keep `header_align`.
12. `del_column` and `add_autoindex` leave other columns' `header_align` unchanged, and the
    autoindex header falls back to its `align`.
13. `get_html_string`, `get_latex_string` and `get_mediawiki_string` output is unchanged by
    `header_align`.
14. All new tests live in a new file under `tests/`; no committed test file is modified.
15. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass.
