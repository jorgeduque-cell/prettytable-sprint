"""Tests for the ``header_align`` option (issue #102), one per acceptance criterion in SPEC.md."""

from __future__ import annotations

import pytest

from prettytable import PrettyTable

HEADER_LINE = 1
FIRST_ROW_LINE = 3
SECOND_ROW_LINE = 4


def make_table(**kwargs: object) -> PrettyTable:
    """Two columns; the body's first row is wider than the headers so alignment is visible."""
    table = PrettyTable(**kwargs)  # type: ignore[arg-type]
    table.field_names = ["a", "b"]
    table.add_row(["xxxxx", "yyyyy"])
    table.add_row(["1", "2"])
    table.add_row(["3", "4"])
    return table


def cells(table: PrettyTable, line: int) -> list[str]:
    """Cell contents of one line of get_string(), minus the one-space padding."""
    raw = table.get_string().splitlines()[line]
    return [cell[1:-1] for cell in raw.split("|")[1:-1]]


def header(table: PrettyTable) -> list[str]:
    return cells(table, HEADER_LINE)


def body(table: PrettyTable) -> list[str]:
    return cells(table, SECOND_ROW_LINE)


CENTER_A = "  a  "
LEFT_A = "a    "
RIGHT_A = "    a"
CENTER_1 = "  1  "
LEFT_1 = "1    "
RIGHT_1 = "    1"


# 1
def test_neither_option_set_output_is_unchanged() -> None:
    expected = (
        "+-------+-------+\n"
        "|   a   |   b   |\n"
        "+-------+-------+\n"
        "| xxxxx | yyyyy |\n"
        "|   1   |   2   |\n"
        "|   3   |   4   |\n"
        "+-------+-------+"
    )
    assert make_table().get_string() == expected
    # An explicit "no header_align" must not change anything either.
    assert make_table(header_align=None).get_string() == expected
    table = make_table()
    table.header_align = None
    assert table.get_string() == expected


# 2
def test_only_align_applies_to_header_and_body() -> None:
    table = make_table()
    table.align["a"] = "l"
    assert header(table)[0] == LEFT_A
    assert body(table)[0] == LEFT_1


# 3
def test_only_header_align_applies_to_header_and_not_body() -> None:
    table = make_table()
    table.header_align["a"] = "l"
    assert header(table)[0] == LEFT_A
    assert body(table)[0] == CENTER_1


# 4
def test_header_align_overrides_align_for_header_only() -> None:
    table = make_table()
    table.align["a"] = "r"
    table.header_align["a"] = "l"
    assert header(table)[0] == LEFT_A
    assert body(table)[0] == RIGHT_1


# 5
def test_scalar_header_align_applies_to_all_headers_not_body() -> None:
    table = make_table()
    table.header_align = "r"
    assert header(table) == [RIGHT_A, "    b"]
    assert body(table) == [CENTER_1, "  2  "]


# 6
def test_header_align_on_one_column_leaves_others_on_align() -> None:
    table = make_table()
    table.align["b"] = "r"
    table.header_align["a"] = "l"
    assert header(table) == [LEFT_A, "    b"]


# 7
def test_setting_none_restores_align_fallback() -> None:
    table = make_table()
    table.align["b"] = "r"
    table.header_align = "l"
    assert header(table) == [LEFT_A, "b    "]
    table.header_align = None
    assert header(table) == [CENTER_A, "    b"]


# 8
def test_constructor_kwarg_matches_property() -> None:
    from_kwarg = make_table(header_align="l")
    from_property = make_table()
    from_property.header_align = "l"
    assert from_kwarg.get_string() == from_property.get_string()
    assert header(from_kwarg) == [LEFT_A, "b    "]
    assert body(from_kwarg) == [CENTER_1, "  2  "]


# 9
def test_invalid_value_via_property_raises() -> None:
    table = make_table()
    with pytest.raises(ValueError):
        table.header_align = "x"  # type: ignore[assignment]


def test_invalid_value_via_dict_assignment_raises() -> None:
    table = make_table()
    with pytest.raises(ValueError):
        table.header_align = {"a": "x"}  # type: ignore[dict-item]


def test_invalid_value_via_item_assignment_raises() -> None:
    table = make_table()
    with pytest.raises(ValueError):
        table.header_align["a"] = "x"  # type: ignore[assignment]


def test_invalid_value_via_constructor_raises() -> None:
    with pytest.raises(ValueError):
        PrettyTable(header_align="x")  # type: ignore[arg-type]


# 10
def test_header_align_follows_field_names_rename() -> None:
    table = make_table()
    table.header_align["a"] = "l"
    table.field_names = ["x", "b"]
    assert header(table) == ["x    ", "  b  "]


# 11
def test_copy_keeps_header_align() -> None:
    table = make_table()
    table.header_align["a"] = "l"
    assert header(table.copy())[0] == LEFT_A


def test_slicing_keeps_header_align() -> None:
    table = make_table()
    table.header_align["a"] = "l"
    sliced = table[1:3]
    assert isinstance(sliced, PrettyTable)
    assert header(sliced)[0] == "a"  # width shrinks with the body; still left of 1 char
    table.add_row(["xxxxx", "yyyyy"])
    table.align["b"] = "r"
    sliced = table[1:3]
    assert header(sliced)[0].startswith("a")
    assert not header(sliced)[0].startswith(" ")


# 12
def test_del_column_leaves_other_header_align_unchanged() -> None:
    table = make_table()
    table.add_column("c", ["zzzzz", "5", "6"])
    table.header_align["a"] = "l"
    table.header_align["b"] = "r"
    table.del_column("c")
    assert header(table) == [LEFT_A, "    b"]


def test_add_autoindex_leaves_others_and_falls_back_to_align() -> None:
    table = make_table()
    table.header_align["a"] = "l"
    table.header_align["b"] = "r"
    table.add_autoindex("I")
    table.min_width = 5
    table.align["I"] = "r"
    assert header(table) == ["    I", LEFT_A, "    b"]


# 13
@pytest.mark.parametrize(
    "method", ["get_html_string", "get_latex_string", "get_mediawiki_string"]
)
def test_other_formats_are_unchanged_by_header_align(method: str) -> None:
    plain = make_table()
    plain.align["a"] = "r"
    with_header_align = make_table()
    with_header_align.align["a"] = "r"
    with_header_align.header_align = "l"
    assert getattr(with_header_align, method)() == getattr(plain, method)()
