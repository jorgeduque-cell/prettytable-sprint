# Plan: issue #38, `first_col_is_header`

Files to touch, in order. `prettytable.py` (the facade) needs no change.

1. `src/prettytable/_types.py`: add `first_col_is_header: bool` to `OptionsType`, next to
   `break_on_hyphens` (line ~98).
2. `src/prettytable/_base.py`: declare `_first_col_is_header: bool` after
   `_break_on_hyphens` (line ~114).
3. `src/prettytable/_validators.py`: add `"first_col_is_header"` to the true/false option
   tuple (line ~91).
4. `src/prettytable/_core.py`:
   - add `"first_col_is_header"` to `self._options` (line ~192);
   - in `__init__`, set `_first_col_is_header` from the kwarg, default `False`
     (after the `break_on_hyphens` block, line ~320);
   - add the option to the constructor docstring (line ~130);
   - check `copy()` (line ~546) carries it; it loops over `_options`, so no change is
     expected.
5. `src/prettytable/_properties_b.py`: add the `first_col_is_header` property and setter
   after `break_on_hyphens`, validating through `_validate_option`.
6. `src/prettytable/_formats.py`:
   - document the option in the `get_html_string` docstring;
   - `_get_simple_html_string`: `scope="col"` on header `<th>` when on; first rendered
     cell of each data row as `<th scope="row">`;
   - `_get_formatted_html_string`: the same, with `scope` before `style`, and the row-header
     cell keeping the padding, `text-align` and `vertical-align` of a `<td>`.
   - "First rendered" means the first field that survives the `fields=` filter.
7. `PRETTYTABLE.md`: a row in the table-specific options table after `break_on_hyphens`
   (line 588), and a `#### Using the first column as a row header` subsection after
   `#### Setting HTML escaping` (line ~846), with a short HTML example.

Tests (`tests/test_issue_38.py`): one test per acceptance criterion, 1 to 10. Criterion 11
(docs) is checked by reading the diff, and 12 by the three commands.
