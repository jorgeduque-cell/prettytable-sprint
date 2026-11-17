# Plan: split `prettytable.py` into files under 600 lines

Source: `docs/explore-report.md`. Nothing in this plan has been started.

## Result

`prettytable.py` (about 3350 lines) becomes 12 files: 11 new private modules plus
`prettytable.py` itself, which shrinks to a thin facade of about 90 lines. `PrettyTable` is
built from small mixin classes, one per file. For anyone importing prettytable, every public
and private name, the module path `prettytable.prettytable`, the deprecation warnings and
all behaviour stay exactly the same.

## Rules

- No behaviour change. Code moves; it is not rewritten, renamed or tidied.
- No edit to anything under `tests/`. No new test file is needed, since the existing 338 are
  the proof.
- Every name that `__init__.py`, `colortable.py` and the tests import from
  `prettytable.prettytable` keeps working, private names included (the `_DEPRECATED_*`
  constants, `_warn_deprecation`, `_str_block_width`, `OptionsType`, the old style constants
  that resolve lazily).
- Every file stays under 600 lines.
- Work on `main`, no branches, no push, and no commit before you have read its diff.

## Files

| File | Holds | Est. lines |
|---|---|---|
| `_types.py` | License, enums (`HRuleStyle`, `VRuleStyle`, `TableStyle`), deprecated-style constants, type aliases, `ObservableDict`, the size cache helper, `_str_block_width`, `OptionsType` | ~200 |
| `_base.py` | Base class that only declares the attributes and cross-file method signatures, for mypy (see Decisions) | ~90 |
| `_validators.py` | The `_validate_*` checks for options | ~245 |
| `_properties_a.py` | First half of the property getters/setters (rows through vrules) | ~465 |
| `_properties_b.py` | Second half of the property getters/setters (int_format through break_on_hyphens) | ~460 |
| `_styles.py` | Preset styles (`set_style` and the style helpers) | ~150 |
| `_internals.py` | Private helpers: width computation, row formatting, padding, row selection | ~200 |
| `_text.py` | Plain text output: `get_string`, hrule/title/header/row drawing, `paginate` | ~400 |
| `_formats.py` | CSV, JSON, HTML, LaTeX and MediaWiki output | ~500 |
| `_core.py` | The `PrettyTable` class: `__init__`, dunders, option mixer, data input, `copy`, `get_formatted_string` | ~510 |
| `_factories.py` | `from_csv`, `from_db_cursor`, `from_json`, `from_html`, `from_html_one`, `from_mediawiki`, `TableHandler` | ~245 |
| `prettytable.py` | Facade: re-exports, `_warn_deprecation`, module `__getattr__` | ~90 |

Sizes are estimates from the explore report. The two largest risks are `_formats.py` and
`_core.py`; if either lands above 580, the fix is to move one more section into its own file.

## Decisions

- **Mixins or free functions?** Mixins. The methods all read `self` state, so turning them
  into functions would change every call site. `PrettyTable` simply inherits from the
  mixins, and users see the same class with the same methods.
- **How does a method that reads `self._align` from a file that never declares it pass
  mypy strict?** Through `_base.py`. It holds the attribute annotations that now sit at the
  top of `PrettyTable` (including `_align`, `_valign`, `_rows`, `_widths` and so on), plus,
  under `TYPE_CHECKING` only, the signatures of methods and properties that one mixin calls
  but another defines (`_get_options`, `_get_rows`, `_validate_option`, `_justify` and
  similar). Every mixin inherits from it, so mypy sees the names. The stubs exist only for
  the checker, so nothing changes at run time, and mypy flags any stub that drifts from the
  real signature. The cost is one list to keep in sync.
- **Why not make the mixins inherit from each other?** The pieces call each other in a
  circle (`__init__` uses the property setters, which use `_column_specific_args`, which
  lives in the core class), so no inheritance order works. A shared base avoids it.
- **Where do properties go?** A property and its setter always stay in the same file. The
  split of the property block falls between two properties, never inside one.
- **How are re-exports kept lint-clean?** The facade re-exports with the `import x as x`
  form, so `ruff` does not flag them as unused and no `__all__` is added. Adding `__all__`
  would change what `from prettytable.prettytable import *` returns.
- **Where does `_warn_deprecation` live?** In the facade. It writes the resolved constants
  into the module globals it is given, and those must stay the globals of
  `prettytable.prettytable`, because the module `__getattr__` there serves the old style
  names. The constants themselves live in `_types.py`.
- **Import cycles?** None, by layering: `_types` imports nothing from the package, `_base`
  imports `_types`, the mixins import `_base` and `_types`, `_core` imports the mixins,
  `_factories` imports `_core`, and the facade imports everything.
- **`PrettyTable.__module__` changes** to the file where the class is defined. The explore
  report found no test or code that reads it, so I treat that as acceptable, but it is the
  one visible difference (reprs of the class, pickles made before the split). Say so if you
  want it pinned back to `prettytable.prettytable`.
- **Is anything in `colortable.py` affected?** No. It imports `PrettyTable` from the facade
  and keeps working.

## Moves

Each move is one commit, and each is green before the next starts.

1. Move enums, constants, aliases, `ObservableDict`, helpers and `OptionsType` to `_types.py`; `prettytable.py` imports them back.
2. Create `_base.py` with the attribute annotations and `TYPE_CHECKING` signatures; `PrettyTable` inherits from it.
3. Move the validators into `_validators.py` as a mixin.
4. Move the first half of the properties into `_properties_a.py` as a mixin.
5. Move the second half of the properties into `_properties_b.py` as a mixin.
6. Move the preset styles into `_styles.py` as a mixin.
7. Move the private helpers into `_internals.py` as a mixin.
8. Move plain text output into `_text.py` as a mixin.
9. Move CSV, JSON, HTML, LaTeX and MediaWiki output into `_formats.py` as a mixin.
10. Move `PrettyTable` itself into `_core.py`; `prettytable.py` re-exports it.
11. Move the table factories and `TableHandler` into `_factories.py`; `prettytable.py` re-exports them and is now the facade.

## Checks

After every commit, with `.venv` active, these three and nothing else:

```bash
pytest tests
mypy src
ruff check --no-fix src tests
```

Never a bare `ruff check`: it rewrites source files.
