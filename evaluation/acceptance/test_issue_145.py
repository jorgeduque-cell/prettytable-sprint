"""Acceptance tests for issue #145.

The shape is settled by symmetry with header_horizontal_char. Whether the
character also applies to the header's junctions is the student's decision
and is not tested here.
"""

from __future__ import annotations

from prettytable import PrettyTable

import pytest

pytestmark = pytest.mark.r3


def table() -> PrettyTable:
    t = PrettyTable(["a", "b"])
    t.add_row([1, 2])
    return t


def test_unset_is_unchanged() -> None:
    t = table()
    assert t.header_vertical_char is None
    assert t.get_string().splitlines()[1] == "| a | b |"


def test_header_row_uses_it_and_body_does_not() -> None:
    t = table()
    t.header_vertical_char = "!"
    lines = t.get_string().splitlines()
    assert lines[1] == "! a ! b !"
    assert lines[3] == "| 1 | 2 |"


def test_constructor_keyword() -> None:
    t = PrettyTable(["a", "b"], header_vertical_char="!")
    t.add_row([1, 2])
    assert t.get_string().splitlines()[1] == "! a ! b !"


def test_reset_to_none_follows_vertical_char() -> None:
    t = table()
    t.header_vertical_char = "!"
    t.header_vertical_char = None
    assert t.get_string().splitlines()[1] == "| a | b |"
