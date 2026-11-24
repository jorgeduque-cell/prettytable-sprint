from __future__ import annotations

import pytest

from prettytable import PrettyTable, TableStyle

ROWS = [
    ["value 1", "value 2", "value 3"],
    ["value 4", "value 5", "value 6"],
    ["value 7", "value 8", "value 9"],
]

DIVIDER_LINE = "├──────────┼──────────┼──────────┤"


def make_table() -> PrettyTable:
    table = PrettyTable()
    table.set_style(TableStyle.SINGLE_BORDER)
    return table


def inner_dividers(table: PrettyTable, **kwargs: int) -> int:
    """Count divider rules between rows, excluding the header rule."""
    lines = table.get_string(**kwargs).splitlines()
    return sum(1 for line in lines[3:] if line.startswith("├"))


class TestDividerAbove:
    def test_add_row_divider_above_draws_rule_between_rows(self) -> None:
        # criterion 1
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider_above=True)
        table.add_row(ROWS[2])
        expected = make_table()
        expected.add_row(ROWS[0], divider=True)
        expected.add_row(ROWS[1])
        expected.add_row(ROWS[2])
        assert table.get_string() == expected.get_string()
        assert inner_dividers(table) == 1

    @pytest.mark.parametrize("header", [True, False])
    def test_first_row_is_ignored(self, header: bool) -> None:
        # criterion 2
        table = make_table()
        table.add_row(ROWS[0], divider_above=True)
        table.add_row(ROWS[1])
        plain = make_table()
        plain.add_row(ROWS[0])
        plain.add_row(ROWS[1])
        assert table.get_string(header=header) == plain.get_string(header=header)

    def test_add_rows_one_rule_above_first_row_of_block(self) -> None:
        # criterion 3
        table = make_table()
        table.add_row(ROWS[0])
        table.add_rows(ROWS[1:], divider_above=True)
        expected = make_table()
        expected.add_row(ROWS[0], divider=True)
        expected.add_rows(ROWS[1:])
        assert table.get_string() == expected.get_string()
        assert inner_dividers(table) == 1

    def test_add_rows_single_row_block(self) -> None:
        # criterion 3
        table = make_table()
        table.add_row(ROWS[0])
        table.add_rows(ROWS[1:2], divider_above=True)
        table.add_row(ROWS[2])
        assert table.dividers == [True, False, False]

    def test_add_rows_divider_and_divider_above(self) -> None:
        # criteria 3 and 6
        table = make_table()
        table.add_row(ROWS[0])
        table.add_rows(ROWS[1:], divider=True, divider_above=True)
        assert table.dividers == [True, False, True]

    def test_add_rows_first_call_is_ignored(self) -> None:
        # criterion 2
        table = make_table()
        table.add_rows(ROWS, divider_above=True)
        assert table.dividers == [False, False, False]

    def test_add_rows_empty_block(self) -> None:
        # criterion 4
        table = make_table()
        table.add_row(ROWS[0])
        table.add_rows([], divider_above=True)
        assert table.rows == [ROWS[0]]
        assert table.dividers == [False]

    def test_previous_divider_and_divider_above_draw_one_rule(self) -> None:
        # criterion 5
        table = make_table()
        table.add_row(ROWS[0], divider=True)
        table.add_row(ROWS[1], divider_above=True)
        assert inner_dividers(table) == 1

    def test_divider_and_divider_above_on_same_row(self) -> None:
        # criterion 6
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider=True, divider_above=True)
        table.add_row(ROWS[2])
        assert table.dividers == [True, True, False]
        assert inner_dividers(table) == 2

    def test_add_divider_after_divider_above_row(self) -> None:
        # criterion 7
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider_above=True)
        table.add_divider()
        table.add_row(ROWS[2])
        assert table.dividers == [True, True, False]

    def test_dividers_property(self) -> None:
        # criterion 8
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider_above=True)
        assert table.dividers == [True, False]

    @pytest.mark.parametrize("oldsortslice", [False, True])
    @pytest.mark.parametrize("start", [0, 1, 2])
    def test_slicing_matches_divider(self, start: int, oldsortslice: bool) -> None:
        # criterion 9
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider_above=True)
        table.add_row(ROWS[2])
        reference = make_table()
        reference.add_row(ROWS[0], divider=True)
        reference.add_row(ROWS[1])
        reference.add_row(ROWS[2])
        kwargs = {"start": start, "oldsortslice": oldsortslice}
        assert table.get_string(**kwargs) == reference.get_string(**kwargs)

    def test_del_row_removes_requested_rule(self) -> None:
        # criterion 10
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1])
        table.add_row(ROWS[2], divider_above=True)
        table.del_row(1)
        assert table.dividers == [False, False]
        assert inner_dividers(table) == 0

    def test_default_output_unchanged(self) -> None:
        # criterion 11
        table = make_table()
        table.add_row(ROWS[0])
        table.add_row(ROWS[1], divider=True)
        table.add_row(ROWS[2])
        assert table.dividers == [False, True, False]
        assert table.get_string() == (
            "┌─────────┬─────────┬─────────┐\n"
            "│ Field 1 │ Field 2 │ Field 3 │\n"
            "├─────────┼─────────┼─────────┤\n"
            "│ value 1 │ value 2 │ value 3 │\n"
            "│ value 4 │ value 5 │ value 6 │\n"
            "├─────────┼─────────┼─────────┤\n"
            "│ value 7 │ value 8 │ value 9 │\n"
            "└─────────┴─────────┴─────────┘"
        )

    def test_divider_above_is_keyword_only(self) -> None:
        # criterion 12
        table = make_table()
        with pytest.raises(TypeError):
            table.add_row(ROWS[0], False, True)  # type: ignore[misc]
        with pytest.raises(TypeError):
            table.add_rows(ROWS, False, True)  # type: ignore[misc]

    @pytest.mark.parametrize(
        "method",
        [
            "get_html_string",
            "get_csv_string",
            "get_json_string",
            "get_latex_string",
            "get_mediawiki_string",
        ],
    )
    def test_other_formats_ignore_divider_above(self, method: str) -> None:
        # criterion 13
        with_flag = PrettyTable()
        with_flag.add_row(ROWS[0])
        with_flag.add_row(ROWS[1], divider_above=True)
        without = PrettyTable()
        without.add_row(ROWS[0])
        without.add_row(ROWS[1])
        assert getattr(with_flag, method)() == getattr(without, method)()

    def test_sortby_matches_divider(self) -> None:
        # criterion 14
        table = make_table()
        table.field_names = ["a", "b", "c"]
        table.add_row(["3", "x", "x"])
        table.add_row(["1", "x", "x"], divider_above=True)
        table.add_row(["2", "x", "x"])
        reference = make_table()
        reference.field_names = ["a", "b", "c"]
        reference.add_row(["3", "x", "x"], divider=True)
        reference.add_row(["1", "x", "x"])
        reference.add_row(["2", "x", "x"])
        assert table.dividers == reference.dividers
        assert table.get_string(sortby="a") == reference.get_string(sortby="a")
