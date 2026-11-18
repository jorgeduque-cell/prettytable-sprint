"""Extra coverage for header_align (issue #102): gaps found by spec-reviewer."""

from __future__ import annotations

from prettytable import PrettyTable


def header_cells(table: PrettyTable) -> list[str]:
    raw = table.get_string().splitlines()[1]
    return [cell[1:-1] for cell in raw.split("|")[1:-1]]


def test_scalar_header_align_set_before_field_names() -> None:
    table = PrettyTable(header_align="l")
    table.add_row(["xxxxx", "yyyyy"])
    table.field_names = ["a", "b"]
    assert header_cells(table) == ["a    ", "b    "]


def test_header_align_survives_two_renames() -> None:
    table = PrettyTable(header_align="r")
    table.add_row(["xxxxx", "yyyyy"])
    table.field_names = ["a", "b"]
    table.field_names = ["c", "d"]
    assert header_cells(table) == ["    c", "    d"]


def test_copy_header_align_is_independent_of_original() -> None:
    table = PrettyTable(["a", "b"])
    table.add_row(["xxxxx", "yyyyy"])
    table.header_align["a"] = "l"
    clone = table.copy()
    clone.header_align["a"] = "r"
    assert header_cells(table)[0] == "a    "
    assert header_cells(clone)[0] == "    a"
