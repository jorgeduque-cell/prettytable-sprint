Total lines in src/prettytable/prettytable.py: 3350. `docs/` does not exist, so nothing was searched there. Line counts for sections are first banner line to the line before the next banner. Method counts are `def` counts, so a property and its setter count as 2.

## 1. Banner sections and unbannered code

| Section | First | Last | Methods |
|---|---|---|---|
| (no banner) module head: license, imports, TYPE_CHECKING `OptionsType` | 1 | 99 | 0 |
| (no banner) `HRuleStyle`, `VRuleStyle`, `TableStyle` (IntEnum) | 100 | 123 | 0 |
| (no banner) `_DEPRECATED_*` constants, `BASE_ALIGN_VALUE`, aliases `RowType`/`AlignType`/`VAlignType`/`HeaderStyleType` | 125 | 146 | 0 |
| (no banner) `ObservableDict` | 148 | 181 | 4 (est.) |
| (no banner) `_get_size` (lru_cache) | 183 | 189 | function |
| (no banner) `class PrettyTable`: attribute annotations 192-243, `__init__` 245-488, `_column_specific_args` 489, `_justify` 505, `__getattr__` 515, `__getitem__` 523, `__str__` 538, `__repr__` 541, `_repr_html_` 544 | 191 | 550 | 8 |
| ATTRIBUTE VALIDATORS | 551 | 781 | 17 |
| ATTRIBUTE MANAGEMENT | 782 | 1684 | 108 |
| OPTION MIXER | 1685 | 1698 | 1 (`_get_options`) |
| PRESET STYLE LOGIC | 1699 | 1831 | 10 |
| DATA INPUT METHODS | 1832 | 1974 | 9 |
| MISC PUBLIC METHODS | 1975 | 2009 | 2 (`copy`, `get_formatted_string`) |
| MISC PRIVATE METHODS | 2010 | 2195 | 8 |
| PLAIN TEXT STRING METHODS | 2196 | 2580 | 6 (`get_string`, `_stringify_hrule`, `_stringify_title`, `_stringify_header`, `_stringify_row`, `paginate`) |
| CSV STRING METHODS | 2581 | 2621 | 1 |
| JSON STRING METHODS | 2622 | 2662 | 1 |
| HTML STRING METHODS | 2663 | 2878 | 3 |
| LATEX STRING METHODS | 2879 | 3005 | 3 |
| MEDIAWIKI STRING METHODS | 3006 | 3070 | 1 |
| UNICODE WIDTH FUNCTION (module level, banner at 3071-3073) | 3071 | 3081 | function `_str_block_width` (3076) |
| TABLE FACTORIES (module level, banner at 3083-3085) | 3083 | 3312 | functions `from_csv` 3088, `from_db_cursor` 3123, `from_json` 3133, `_make_table_handler` 3145 (nested class with 5 methods), `from_html` 3242, `from_html_one` 3252, `from_mediawiki` 3267; class `TableHandler` 3225 (`__init__` 3228) |
| (no banner) `_warn_deprecation` | 3314 | 3331 | function |
| (no banner) module `__getattr__` (lazy `OptionsType` and `_DEPRECATED_*` lookup) | 3333 | 3350 | function |

## 2. `self._` attributes and cross-section private calls

Everything below is inside `PrettyTable` (191-3070). "Cross-section calls" lists private methods defined in another section.

| Section | `self._` attributes read/written | Cross-section calls (name -> defining section) |
|---|---|---|
| Class head (`__init__`, dunders) | `_field_names`, `_rows`, `_dividers`, `_style`, `_options`, `_kwargs`, `_widths`, `_none_format`, `_int_format`, `_float_format`, `_custom_format`, `_align`, `_valign`, `_max_width`, `_min_width`, and every option attribute in the list below | `_validate_option` -> VALIDATORS |
| ATTRIBUTE VALIDATORS | `_field_names`, `_rows` | none |
| ATTRIBUTE MANAGEMENT | Every option attribute below, plus `_rows`, `_dividers`, `_field_names`, `_max_width`, `_min_width`, `_align`, `_valign`, `_int_format`, `_float_format`, `_custom_format`, `_none_format` | `_validate_option`, `_validate_align`, `_validate_valign`, `_validate_function`, `_validate_header_style`, `_validate_none_format` -> VALIDATORS; `_column_specific_args` -> class head |
| OPTION MIXER | `_options` (plus per-option `_<name>` through dynamic getattr) | `_validate_option` -> VALIDATORS |
| PRESET STYLE | `_style`, `_hrules`, `_vrules`, `_horizontal_align_char`, and the 8 `_*_junction_char` corner/edge attributes | none |
| DATA INPUT | `_rows`, `_dividers`, `_field_names`, `_widths`, `_align`, `_valign`, `_kwargs` | `_validate_align`, `_validate_valign` -> VALIDATORS |
| MISC PUBLIC | none directly | public `get_*_string` only |
| MISC PRIVATE | `_rows`, `_dividers`, `_field_names`, `_widths`, `_style`, `_align`, `_int_format`, `_float_format`, `_custom_format`, `_min_table_width`, `_max_table_width` | none |
| PLAIN TEXT | `_field_names`, `_widths`, `_align`, `_valign`, `_title`, `_header_style`, `_horizontal_align_char`, `_style`, `_hrule`, `__dict__` | `_get_options` -> OPTION MIXER; `_compute_widths`, `_format_rows`, `_get_dividers`, `_get_padding_widths`, `_get_rows` -> MISC PRIVATE; `_justify` -> class head |
| CSV | `_field_names` | `_get_options` -> OPTION MIXER; `_format_rows`, `_get_rows` -> MISC PRIVATE |
| JSON | `_field_names` | `_get_options` -> OPTION MIXER; `_get_rows` -> MISC PRIVATE |
| HTML | `_field_names`, `_title`, `_align`, `_valign` | `_get_options` -> OPTION MIXER; `_format_rows`, `_get_padding_widths`, `_get_rows` -> MISC PRIVATE |
| LATEX | `_field_names`, `_align` | `_get_options` -> OPTION MIXER; `_format_rows`, `_get_rows` -> MISC PRIVATE |
| MEDIAWIKI | `_field_names`, `_title` | `_get_options` -> OPTION MIXER; `_format_rows`, `_get_rows` -> MISC PRIVATE |

Option attributes used by the class head and ATTRIBUTE MANAGEMENT: `_xhtml`, `_title`, `_start`, `_end`, `_fields`, `_sortby`, `_reversesort`, `_sort_key`, `_row_filter`, `_header`, `_use_header_width`, `_header_style`, `_border`, `_preserve_internal_border`, `_hrules`, `_vrules`, `_padding_width`, `_left_padding_width`, `_right_padding_width`, `_vertical_char`, `_horizontal_char`, `_horizontal_align_char`, `_header_horizontal_char`, `_junction_char`, the 8 `_{top,bottom,left,right,top_left,top_right,bottom_left,bottom_right}_junction_char`, `_format`, `_print_empty`, `_oldsortslice`, `_attributes`, `_escape_header`, `_escape_data`, `_break_on_hyphens`, `_min_table_width`, `_max_table_width`.

Other behavior:
- `__getitem__` (523) copies every `_<option>` listed in `self._options` onto a new `PrettyTable` by setattr/getattr.
- The `get_*_string` methods call `_get_options` and then `_get_rows`/`_format_rows`.

## 3. Names imported from this file by code outside it

| Importer (file:line) | Names | Private? |
|---|---|---|
| `src/prettytable/__init__.py:6-31` | `_DEPRECATED_ALL`, `_DEPRECATED_DEFAULT`, `_DEPRECATED_DOUBLE_BORDER`, `_DEPRECATED_FRAME`, `_DEPRECATED_HEADER`, `_DEPRECATED_MARKDOWN`, `_DEPRECATED_MSWORD_FRIENDLY`, `_DEPRECATED_NONE`, `_DEPRECATED_ORGMODE`, `_DEPRECATED_PLAIN_COLUMNS`, `_DEPRECATED_RANDOM`, `_DEPRECATED_SINGLE_BORDER`, `_warn_deprecation` | private |
| `src/prettytable/__init__.py:6-31` | `HRuleStyle`, `PrettyTable`, `RowType`, `TableHandler`, `TableStyle`, `VRuleStyle`, `from_csv`, `from_db_cursor`, `from_html`, `from_html_one`, `from_json`, `from_mediawiki` | public |
| `src/prettytable/__init__.py:3` | `__lazy_modules__ = {"prettytable._version", "prettytable.prettytable"}` (lazy import of this module) | n/a |
| `src/prettytable/colortable.py:3` | `PrettyTable` (relative import from `.prettytable`) | public |
| `src/prettytable/__main__.py:3-4` | `PrettyTable`, `TableStyle` (from the package top level, not this module) | public |
| `tests/test_style.py:11` | `_str_block_width` (from `prettytable.prettytable`) | private |
| `tests/test_prettytable.py:2113` | `OptionsType` (from `prettytable.prettytable`, resolved by module `__getattr__`) | public |
| `tests/test_prettytable.py:2069`, `2089` | exec of `from prettytable.prettytable import X` for `FRAME`, `ALL`, `NONE`, `HEADER`, `DEFAULT`, `MSWORD_FRIENDLY`, `PLAIN_COLUMNS`, `MARKDOWN`, `ORGMODE`, `DOUBLE_BORDER`, `SINGLE_BORDER`, `RANDOM`; these resolve through module `__getattr__`, `_warn_deprecation` and the `_DEPRECATED_*` constants | public names, backed by private constants |
| `tests/test_prettytable.py:2119` | `TableHandler`, imported from the top-level `prettytable` (test checks the "TableHandler is deprecated" warning) | public |
| other tests (`conftest.py`, `test_html.py`, `test_json.py`, `test_latex.py`, `test_mediawiki.py`, `test_rst.py`, `test_sections.py`, `test_sorting.py`, `test_style.py`, `test_colortable.py`, `test_prettytable.py`) | `PrettyTable`, `HRuleStyle`, `VRuleStyle`, `TableStyle`, `RowType`, `from_csv`, `from_db_cursor`, `from_html`, `from_html_one`, `from_json`, `from_mediawiki`, all from top-level `prettytable` | public |

No `monkeypatch` or `patch(` strings were found in `tests/`. There are no `prettytable.prettytable.<attr>` attribute uses beyond the import strings above. `colortable.py` also touches private instance attributes of `PrettyTable` at lines 120-144 (`_theme`, `_vertical_char`, `_horizontal_char`, `_junction_char`) and calls `super().get_string`. Those are inherited attribute names, not module imports.

## 4. `__init__` attribute assignments (245-488)

| Attribute | Type held | Line |
|---|---|---|
| `encoding` (public) | `str` (default "UTF-8") | 306 |
| `_field_names` | `list[str]` | 309 |
| `_rows` | `list[RowType]` (`list[list[Any]]`) | 310 |
| `_dividers` | `list[bool]` | 311 |
| `_style` | `TableStyle \| None` | 312 |
| `_options` | `list[str]` of option names | 315 |
| `_none_format` | `ObservableDict` (`dict[str, str \| None]`) | 367 |
| `_int_format` | `ObservableDict` (`dict[str, str]`) | 370 |
| `_float_format` | `ObservableDict` (`dict[str, str]`) | 373 |
| `_custom_format` | `ObservableDict` (`dict[str, Callable[[str, Any], str]]`) | 376 |
| `_align` | `ObservableDict` (`dict[str, AlignType]`) | 379 |
| `_valign` | `ObservableDict` (`dict[str, VAlignType]`) | 383 |
| `_max_width` | `ObservableDict` (`dict[str, int]`) | 386 |
| `_min_width` | `ObservableDict` (`dict[str, int]`) | 389 |
| `_kwargs` | `dict` (options passed in) | 392 |
| `field_names` (via property setter) | `Sequence[str] \| None` | 394 |
| `_widths` | `list[int]` | 396 |
| `_title` | `str \| None` | 406 |
| `_start` | `int` | 407 |
| `_end` | `int \| None` | 408 |
| `_fields` | `Sequence[str \| None] \| None` | 409 |
| `_header`, `_use_header_width`, `_border`, `_preserve_internal_border`, `_reversesort`, `_escape_data`, `_escape_header`, `_print_empty`, `_oldsortslice`, `_format`, `_xhtml`, `_break_on_hyphens` | `bool` | 412-487 |
| `_header_style` | `HeaderStyleType` (str literal or None) | 419 |
| `_hrules` | `HRuleStyle` | 428 |
| `_vrules` | `VRuleStyle` | 429 |
| `_sortby` | `str \| None` | 431 |
| `_sort_key` | `Callable` (default identity lambda) | 436 |
| `_row_filter` | `Callable` (default always-True lambda) | 437 |
| `_min_table_width`, `_max_table_width` | `int \| None` | 450-451 |
| `_padding_width` | `int` | 453-455 |
| `_left_padding_width`, `_right_padding_width` | `int \| None` | 456-457 |
| `_vertical_char`, `_horizontal_char`, `_junction_char` | `str` | 459-463 |
| `_horizontal_align_char`, `_header_horizontal_char` | `str \| None` | 461-462 |
| `_top_junction_char`, `_bottom_junction_char`, `_right_junction_char`, `_left_junction_char`, `_top_right_junction_char`, `_top_left_junction_char`, `_bottom_right_junction_char`, `_bottom_left_junction_char` | `str \| None` | 464-471 |
| `_attributes` | `dict[str, str]` | 483 |

Related items:
- `orgmode: bool` is annotated at line 240 but not assigned in `__init__`.
- `_hrule: str` is annotated at line 242 but not assigned in `__init__`.
- `_column_specific_args` (489) sets the `align`, `valign`, `max_width`, `min_width`, `int_format`, `float_format`, `custom_format` and `none_format` properties from `_kwargs`.
- The class-level annotations at 192-243 declare the types the checker expects for these attributes.

## 5. Proposed file layout (all under 600 lines)

Sizes are estimates and include about 10-20 lines of imports and class header per file. Split `PrettyTable` into mixin classes, one per file. Keep `prettytable.py` as a thin facade that re-exports everything.

| File | Contents (source lines) | Est. lines |
|---|---|---|
| `_types.py` | License, `OptionsType`, enums `HRuleStyle`/`VRuleStyle`/`TableStyle`, `_DEPRECATED_*`, `BASE_ALIGN_VALUE`, aliases, `ObservableDict`, `_get_size`, `_str_block_width` (1-190, 3071-3081) | ~200 |
| `_validators.py` | VALIDATORS mixin (551-781) | ~245 |
| `_properties_a.py` | MANAGEMENT first half: `rows` through `vrules` (782-1236) | ~465 |
| `_properties_b.py` | MANAGEMENT second half: `int_format` through `break_on_hyphens` (1238-1684) | ~460 |
| `_styles.py` | PRESET STYLE mixin (1699-1831) | ~150 |
| `_core.py` | `PrettyTable` class: annotations, `__init__`, `_column_specific_args`, `_justify`, dunders (191-550), OPTION MIXER (1685-1698), DATA INPUT (1832-1974), MISC PUBLIC (1975-2009) | ~560 |
| `_internals.py` | MISC PRIVATE mixin (2010-2195) | ~200 |
| `_text.py` | PLAIN TEXT mixin (2196-2580) | ~400 |
| `_formats.py` | CSV, JSON, HTML, LATEX, MEDIAWIKI mixins (2581-3070) | ~500 |
| `_factories.py` | TABLE FACTORIES: `from_*`, `_make_table_handler`, `TableHandler` (3083-3312) | ~245 |
| `prettytable.py` (facade) | Imports and mixin composition of `PrettyTable`, re-exports, `_warn_deprecation`, module `__getattr__`, `_str_block_width` re-export (3314-3350) | ~90 |

Constraints a split has to keep:
- `tests/test_style.py` imports `_str_block_width` from `prettytable.prettytable`.
- `tests/test_prettytable.py` imports `OptionsType` from `prettytable.prettytable`.
- The deprecated constants are resolved by `prettytable.prettytable.__getattr__`.
- `__init__.py` imports 13 private names (`_DEPRECATED_*` and `_warn_deprecation`) from `prettytable.prettytable`.
- `_warn_deprecation` takes `module_globals` and writes the resolved constants into that dict. That dict has to stay the one in the facade module.
