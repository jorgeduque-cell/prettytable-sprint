from __future__ import annotations

import pytest

from prettytable import PrettyTable, TableStyle
from prettytable.prettytable import VRuleStyle


def make_table(**kwargs: object) -> PrettyTable:
    table = PrettyTable(["A", "B"])
    for name, value in kwargs.items():
        setattr(table, name, value)
    table.add_row(["1", "2"])
    return table


class TestHeaderVerticalCharOption:
    def test_constructor_kwarg_and_default(self) -> None:
        # Arrange / Act
        with_char = PrettyTable(header_vertical_char="^")
        default = PrettyTable()

        # Assert
        assert with_char.header_vertical_char == "^"
        assert default.header_vertical_char is None

    @pytest.mark.parametrize("bad", ["", "ab"])
    def test_invalid_value_raises_value_error(self, bad: str) -> None:
        table = PrettyTable()

        with pytest.raises(ValueError, match="header_vertical_char"):
            table.header_vertical_char = bad
        with pytest.raises(ValueError, match="header_vertical_char"):
            PrettyTable(header_vertical_char=bad)

    def test_none_is_accepted(self) -> None:
        table = PrettyTable(header_vertical_char="^")

        table.header_vertical_char = None

        assert table.header_vertical_char is None


class TestHeaderVerticalCharOutput:
    def test_header_row_uses_char_and_data_rows_do_not(self) -> None:
        table = make_table(header_vertical_char="^")

        lines = table.get_string().splitlines()

        assert lines[1] == "^ A ^ B ^"
        assert lines[3] == "| 1 | 2 |"

    def test_unset_output_is_unchanged(self) -> None:
        table = make_table()

        assert table.get_string() == (
            "+---+---+\n| A | B |\n+---+---+\n| 1 | 2 |\n+---+---+"
        )

    def test_vrules_frame_only_outer_borders(self) -> None:
        table = make_table(header_vertical_char="^", vrules=VRuleStyle.FRAME)

        header = table.get_string().splitlines()[1]

        assert header.startswith("^")
        assert header.endswith("^")
        assert header.count("^") == 2

    def test_vrules_none_has_no_char(self) -> None:
        table = make_table(header_vertical_char="^", vrules=VRuleStyle.NONE)

        assert "^" not in table.get_string()

    def test_no_border_has_no_char(self) -> None:
        table = make_table(header_vertical_char="^", border=False)

        assert "^" not in table.get_string()

    def test_preserve_internal_border_without_border(self) -> None:
        table = make_table(
            header_vertical_char="^", border=False, preserve_internal_border=True
        )

        header = table.get_string().splitlines()[0]

        assert header.count("^") == 1
        assert header.strip() == "A ^ B"

    def test_empty_table_header_uses_char(self) -> None:
        table = PrettyTable(header_vertical_char="^")

        assert "^" in table.get_string()

    def test_title_row_keeps_vertical_char(self) -> None:
        table = make_table(header_vertical_char="^")
        table.title = "T"

        title_line = table.get_string().splitlines()[1]

        assert "T" in title_line
        assert title_line.startswith("|")
        assert title_line.endswith("|")

    def test_get_string_override_is_per_call(self) -> None:
        table = make_table()

        overridden = table.get_string(header_vertical_char="^")

        assert overridden.splitlines()[1] == "^ A ^ B ^"
        assert table.header_vertical_char is None
        assert "^" not in table.get_string()

    def test_copy_keeps_option(self) -> None:
        table = make_table(header_vertical_char="^")

        assert table.copy().header_vertical_char == "^"


class TestDokuWikiStyle:
    def test_dokuwiki_output(self) -> None:
        table = make_table()

        table.set_style(TableStyle.DOKUWIKI)

        assert table.get_string() == "^ A ^ B ^\n| 1 | 2 |"

    def test_switching_style_clears_header_vertical_char(self) -> None:
        table = make_table()
        table.set_style(TableStyle.DOKUWIKI)

        table.set_style(TableStyle.DEFAULT)

        assert table.header_vertical_char is None
