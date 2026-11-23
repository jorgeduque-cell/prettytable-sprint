# Plan: issue #145 (header_vertical_char, DokuWiki style)

Source: SPEC.md. Files to touch, in order:

1. `tests/test_issue_145.py` (new): one test per acceptance criterion 1-13. Run it and
   confirm red before touching `src/`.
2. `src/prettytable/_types.py`: add `TableStyle.DOKUWIKI = 18` and
   `header_vertical_char: str | None` in `OptionsType`.
3. `src/prettytable/_base.py`: declare `_header_vertical_char: str | None`.
4. `src/prettytable/_validators.py`: add `header_vertical_char` to the option-name list and
   validate it like `header_horizontal_char` (`None` ok, else `_validate_single_char`).
5. `src/prettytable/_properties_b.py`: property and setter, modelled on
   `header_horizontal_char`.
6. `src/prettytable/_core.py`: add to the option-name tuple, init from
   `kwargs["header_vertical_char"]` (no `or` fallback), and the docstring entry.
7. `src/prettytable/_text.py`: in `_stringify_header`, use
   `options["header_vertical_char"] or options["vertical_char"]` for the five places the
   header row draws a vertical char; docstring entry. Title and data rows unchanged.
8. `src/prettytable/_styles.py`: `_set_default_style` sets `header_vertical_char = None`;
   add `_set_dokuwiki_style` and dispatch it in `set_style`.
9. `PRETTYTABLE.md`: add `DOKUWIKI` to the style list and `header_vertical_char` to the
   style options table.
10. Run `pytest tests`, `mypy src`, `ruff check --no-fix src tests`.
11. Spec review with the `spec-reviewer` subagent, apply what it flags, repeat the checks.

`copy()` and `get_string` keyword support should come from the option-name tuple; verify in
the tests rather than adding code.
