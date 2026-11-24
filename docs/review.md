# Review: issues #102, #474 and #145 (`split..HEAD`)

Range: `split...HEAD`, 9 files changed in `src/`. Findings come from `/code-review` (6
findings, all dealt with in the "R3 fixes" commit) and from the `spec-reviewer` report of
issue #145 (0 findings). The `spec-reviewer` reports of #102 and #474 are not in this
session's record, so they could not be listed; the commit `fc0dee9` ("gaps found in
review") is the only trace of the #102 one.

## 1. Blast radius

Risk is **high** when the function is on a path every table goes through (a mistake would
change output for users who never touch the new options). It is **low** when the code is new
and only runs when the option or style is used, or is a single factory, or is declarations
only. Callers come from a name-based `ast` call graph, so they are a lower bound with some
noise (see the limits at the end).

| Function | File | Callers (direct) | Risk | Why |
| --- | --- | --- | --- | --- |
| `_stringify_header` | `_text.py` | `get_string` | **high** | Every text table with a header passes here; it now reads `header_vertical_char` and `header_align` from `options`. |
| `_validate_option` | `_validators.py` | constructor, `_get_options`, about 45 setters | **high** | Two new `elif` branches (`header_vertical_char`, `header_align`) on the path of every option. |
| `PrettyTable.__init__` | `_core.py` | `ColorTable`, `from_*` factories, user code | **high** | Two new option keys and two new assignments; a miss raises on construction. |
| `field_names` setter | `_properties_a.py` | `__init__`, `from_*`, user code | **high** | Now also remaps `_header_align` on every rename and first assignment. |
| `_set_default_style` | `_styles.py` | `set_style` | **high** | New reset line; it runs on every `set_style`. |
| `del_column` | `_core.py` | user code | low | One new `pop`; only runs when a column is deleted. |
| `set_style`, `_set_dokuwiki_style` | `_styles.py` | user code, `__main__.py` | low | New DOKUWIKI branch and function only. |
| `header_align` property, `_header_align_callback` | `_properties_a.py` | `__init__`, `field_names`, user code | low | New code, runs only when the option is used (and the empty-dict path in `__init__`). |
| `header_vertical_char` property | `_properties_b.py` | `_set_default_style`, user code | low | New property. |
| `generate_table`, `handle_endtag` | `_factories.py` | `from_html`, `from_html_one` | low | Only HTML import; padding and a counter reset. |
| `get_string` | `_text.py` | all text output | low | Docstring only. |
| declarations (`OptionsType`, `TableStyle.DOKUWIKI`, `_header_*` attributes) | `_types.py`, `_base.py` | none | low | No behavior of their own. |

## 2. Per file

Marks: `fix now` (applied in the R3 fixes commit), `note for later` (real, not applied),
`reject` (wrong, or intended).

### `src/prettytable/_base.py`
- Findings: 0.

### `src/prettytable/_core.py`
- `fix now` (code-review, `_core.py:524`): `del_column` left a stale `_header_align` entry that a re-added column inherited; it now pops it.
- `fix now` (code-review, `_core.py:185`): `get_string(header_align=...)` was accepted but ignored; `_stringify_header` now reads it from `options` (edits also in `_text.py`, `_validators.py`, `_types.py`).

### `src/prettytable/_factories.py`
- `reject` (code-review, `_factories.py:164`): padding short rows with `""` is the intended #474 fix and `tests/test_issue_474.py` pins it.

### `src/prettytable/_properties_a.py`
- `fix now` (code-review, `_properties_a.py:219`): the `header_align` setter cleared the setting on any non-str, non-dict value; it now raises `ValueError` and only clears on `None` or `{}`.
- `reject` (code-review, `_formats.py:312`): the HTML header is fixed `text-align: center` and LaTeX aligns per column, so there is nothing to change there; the option is documented as text-only instead.

### `src/prettytable/_properties_b.py`
- Findings: 0.

### `src/prettytable/_styles.py`
- Findings: 0.

### `src/prettytable/_text.py`
- `note for later` (spec-reviewer #145, minor observation): `test_vrules_frame_only_outer_borders` does not assert that the inner positions are spaces; the output was checked by hand.
- `note for later` (coverage, not a review finding): `_text.py:265` (empty table, `vrules` not ALL/FRAME) is uncovered; the line is old code.
- `reject` (spec-reviewer #145, observation): criterion 14 (documentation) has no test; a docs line does not need one.

### `src/prettytable/_types.py`
- Findings: 0. (Touched by the fix for `_core.py:185`: `header_align` may now be a string in `OptionsType`.)

### `src/prettytable/_validators.py`
- `reject` (spec-reviewer #145, observation): the plan said to add the option to the name list, the diff uses a separate `elif`; the behavior and the error message are the same.

### Outside `src/`: `PRETTYTABLE.md`
- `fix now` (code-review, `PRETTYTABLE.md:1`): `header_align` had no documentation; a paragraph after the column alignment section now describes it, including that it is text-only.

## 3. Limits

- Callers are a name-based `ast` approximation: false callers and no dynamic dispatch.
- Tests added for the fixes are in `tests/test_review_fixes.py`; the `spec-reviewer` could
  not check step 1 (red tests) or step 11 of the #145 plan from the working tree.

## Read first

Ordered by blast radius, then by findings.

1. `_core.py`: high, 2 findings (`del_column` stale entry, `get_string(header_align=...)`), both fixed; check the `__init__` option list and constructor assignments.
2. `_properties_a.py`: high, 1 fixed and 1 rejected; the `field_names` setter runs for every table.
3. `_text.py`: high, carries the fix for the per-call override and two notes; read `_stringify_header` line by line.
4. `_validators.py`: high, 0 findings, one rejected observation; two new `elif` branches on the path of every option.
5. `_styles.py`: high, 0 findings; confirm the reset in `_set_default_style` and the DOKUWIKI settings.
6. `_factories.py`: low, 1 rejected finding; only `from_html` behavior changes.
7. `_properties_b.py`: low, 0 findings; new property only.
8. `_types.py`: low, 0 findings; declarations, plus the `header_align` type widening.
9. `_base.py`: low, 0 findings; declarations only.
