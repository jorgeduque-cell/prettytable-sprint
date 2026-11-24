# Review: issue #145 (header_vertical_char, DokuWiki style)

Range: `0eed811..HEAD` (commits `cc73ebe`, `ba7e5c4`, `3c6d06d`).

## 1. Blast radius

One row per changed function in `src/`. Risk is **high** when the function sits on a path
that every table goes through, so a mistake would change output for users who never set the
new option. It is **low** when the change is new code that only runs when the option or the
DOKUWIKI style is used, or when only a docstring changed.

| Function | Callers (direct) | Outputs it reaches | Risk | Why |
| --- | --- | --- | --- | --- |
| `_text.py: _stringify_header` | `get_string` | `get_string`, `__str__`, `__repr__`; every text table with a header | **high** | Four vertical chars in the header row now come from a local `vertical_char`. With the option unset it must equal the old value, and every text table passes here. |
| `_validators.py: _validate_option` | the constructor, `_get_options`, and every option setter (about 45) | all outputs (`get_string`, HTML, JSON, CSV, LaTeX, MediaWiki), since every option goes through it | **high** | New `elif` for `header_vertical_char`. Small change, but the widest reach in the diff; a wrong branch would reject or skip validation of other options. |
| `_core.py: PrettyTable.__init__` | `ColorTable.__init__`, `TableHandler` and `_make_table_handler` (from_html), `from_*` factories, user code | all outputs, since every table is built here | **high** | One new key in the options list and one new `_header_vertical_char` assignment. A miss would raise `KeyError` on construction. |
| `_styles.py: _set_default_style` | `set_style` | every style change, therefore every style's output | **high** | One new line resetting `header_vertical_char` to `None`. It is what clears `^` when leaving DOKUWIKI, and it runs on every `set_style`. |
| `_styles.py: set_style` | user code and `__main__.py` | `get_string` for styled tables | low | New `DOKUWIKI` branch only; the other branches are untouched. |
| `_styles.py: _set_dokuwiki_style` | `set_style` | `get_string` for DOKUWIKI tables only | low | New function, reached only through `TableStyle.DOKUWIKI`. |
| `_properties_b.py: header_vertical_char` (getter and setter) | `_set_default_style`, `_set_dokuwiki_style`, user code | `get_string` through `_get_options` | low | New property; nothing existing calls it unless the option is used. |
| `_text.py: get_string` | `ColorTable.get_string`, `__str__`, `__repr__`, `get_formatted_string`, `paginate` | all text output | low | Docstring lines only (lines 75-76). |

Not functions, so not in the table: the new `TableStyle.DOKUWIKI = 18` member, the
`header_vertical_char` key in `OptionsType` (`_types.py`) and the `_header_vertical_char`
declaration (`_base.py`). All three are low risk and have no behavior of their own.

## Checking by file

| File | Level | Reason |
| --- | --- | --- |
| `_text.py` | line by line | holds the one high-risk output path; compare the old and new header line for default, FRAME, NONE, `border=False` and empty tables |
| `_validators.py` | read the hunk | one `elif`; confirm the old char options still reach `_validate_single_char` |
| `_core.py` | read the hunk | confirm the option list and the constructor assignment agree |
| `_styles.py` | read the hunk | confirm the reset in `_set_default_style` and the DOKUWIKI settings |
| `_properties_b.py`, `_types.py`, `_base.py` | quick look | new declarations only |

## How this was measured, and its limits

- Changed functions come from `git diff -U0 0eed811...HEAD -- src/`, with each changed line
  mapped to the `def` that contains it.
- Callers come from a name-based `ast` call graph, not a resolved one. It matches by method
  name, so it adds false callers (the script listed `ObservableDict.__init__` as a caller of
  `PrettyTable.__init__`, and I removed it) and it misses dynamic dispatch, decorators and
  callbacks. Treat the callers as a lower bound with some noise.
- Setting an option is not a call, so reads of `header_vertical_char` through
  `_get_options` do not show up as edges; I added that path by hand.
- Coverage was seen only as the totals from the earlier `pytest --cov=prettytable` run:
  386 passed, and the changed lines were covered except the empty-table, `vrules`-not-ALL
  branch at `_text.py:265`, which this change did not edit. Per-line diff coverage and churn
  were not measured. No score was computed; high and low are a judgement from the reach.
- `networkx` and `radon` were not used (not installed, nothing was installed).
