# SPEC: header_vertical_char option and DokuWiki style (issue #145)

## What to build

Add a `header_vertical_char` option and a built-in `TableStyle.DOKUWIKI`, so a table can be
printed for DokuWiki (`^` between header cells, `|` between data cells).

- `header_vertical_char` is `str | None`, default `None`. It follows `header_horizontal_char`:
  constructor kwarg, property with setter, validated option, `get_string(...)` keyword, kept
  by `copy()`.
- Validation: `None` is accepted; any other value must pass `_validate_single_char` (exactly
  one character). `""` and multi-character strings are rejected with the same error as the
  other char options. The constructor does not turn `""` into `None`.
- Behavior: when set, `header_vertical_char` replaces `vertical_char` in the header row for
  every vertical separator: the left border, the separators between cells, the right border,
  and the empty-table case. When `None`, the header row uses `vertical_char`, so existing
  output is unchanged.
- Only the character drawn changes. The existing logic that picks a vertical char or a space
  (`border`, `vrules` ALL/FRAME/NONE, `preserve_internal_border`) stays as is; a position that
  shows a space still shows a space.
- The title row, data rows and hrule junctions keep using `vertical_char` and the junction
  chars.
- `TableStyle.DOKUWIKI`: header on, border on, `hrules` NONE, padding 1 on each side,
  `vertical_char` `|`, `header_vertical_char` `^`. A two-column table prints as
  `^ A ^ B ^` then `| 1 | 2 |`, with no rule lines. `_set_default_style` resets
  `header_vertical_char` to `None`, so selecting another style clears it.
- Files: `_types.py` (enum member `DOKUWIKI = 18`, the next free value below `RANDOM = 20`,
  and `header_vertical_char` in `OptionsType`), `_base.py`, `_core.py`, `_properties_b.py`,
  `_validators.py`, `_text.py`, `_styles.py`, and `PRETTYTABLE.md`. Docstrings in `_core.py` and `_text.py` list the new option.
- `PRETTYTABLE.md` gets a section for the option and the DOKUWIKI style.
- Tests go in a new file `tests/test_issue_145.py`.

## Non-goals

- Separate left and right header chars.
- Changing the title row.
- ColorTable themes.
- CSV, JSON, HTML, LaTeX and MediaWiki output.
- `from_*` factories.
- The RANDOM style.
- A changelog entry (the repository has none).
- Editing committed tests under `tests/`.

## Acceptance criteria

1. `PrettyTable(header_vertical_char="^").header_vertical_char == "^"`, and the default is
   `None`.
2. Setting `header_vertical_char` to `""` or to a multi-character string raises the same
   error as `header_horizontal_char` does; setting it to `None` is accepted.
3. With `header_vertical_char="^"`, a bordered table header row uses `^` for the left
   border, every cell separator and the right border, and data rows still use `|`.
4. With `header_vertical_char` unset, output is identical to the output before the change.
5. With `vrules` FRAME, only the outer borders of the header row are `^` and inner positions
   stay spaces.
6. With `vrules` NONE, or `border=False`, the header row contains no `^`.
7. With `preserve_internal_border=True` and `border=False`, the header row separators are `^`
   and the outer positions stay spaces.
8. A table with no field names and `header_vertical_char="^"` draws `^` in the header row.
9. The title row still uses `vertical_char` when `header_vertical_char` is set.
10. `get_string(header_vertical_char="^")` overrides the attribute for that call only.
11. `copy()` keeps `header_vertical_char`.
12. `set_style(TableStyle.DOKUWIKI)` on a two-column, one-row table yields exactly
    `"^ A ^ B ^\n| 1 | 2 |"`.
13. After `set_style(TableStyle.DOKUWIKI)` then `set_style(TableStyle.DEFAULT)`,
    `header_vertical_char is None`.
14. `PRETTYTABLE.md` documents the option and the DOKUWIKI style.
15. All new tests live in a new file `tests/test_issue_145.py`; no committed test file is
    modified.
16. `pytest tests`, `mypy src` and `ruff check --no-fix src tests` all pass.
