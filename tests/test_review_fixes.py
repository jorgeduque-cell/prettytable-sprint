from __future__ import annotations

import pytest

from prettytable import PrettyTable


def make_table() -> PrettyTable:
    table = PrettyTable(["A", "B"])
    table.add_row(["1", "2"])
    return table


class TestDelColumnHeaderAlign:
    def test_deleted_column_does_not_leak_header_align(self) -> None:
        table = make_table()
        table.header_align = "r"

        table.del_column("A")
        table.add_column("A", ["3"])

        assert "A" not in table.header_align
        assert table.header_align["B"] == "r"


class TestHeaderAlignValidation:
    @pytest.mark.parametrize("bad", [5, ["r", "c"]])
    def test_invalid_type_raises_and_keeps_setting(self, bad: object) -> None:
        table = make_table()
        table.header_align = "l"

        with pytest.raises(ValueError, match="header_align"):
            table.header_align = bad  # type: ignore[assignment]

        assert table.header_align["A"] == "l"

    @pytest.mark.parametrize("empty", [None, {}])
    def test_none_and_empty_dict_clear(self, empty: object) -> None:
        table = make_table()
        table.header_align = "l"

        table.header_align = empty  # type: ignore[assignment]

        assert dict(table.header_align) == {}


class TestGetStringHeaderAlign:
    def test_override_is_applied_per_call(self) -> None:
        table = PrettyTable(["A", "B"])
        table.add_row(["xxxx", "y"])
        table.header_align = "r"

        overridden = table.get_string(header_align="l").splitlines()[1]

        assert overridden == "| A    | B |"
        assert table.get_string().splitlines()[1] == "|    A | B |"
        assert table.header_align["A"] == "r"

    def test_invalid_override_raises(self) -> None:
        table = make_table()

        with pytest.raises(ValueError):
            table.get_string(header_align="x")
