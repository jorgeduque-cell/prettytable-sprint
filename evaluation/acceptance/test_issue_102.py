"""Acceptance tests for issue #102.

They cover only what the issue thread settled, in hugovk's three bullets and
Sean Mooney's confirmation, plus the constructor keyword the issue title
asks for. Everything else is the student's decision and is not tested here.
"""

from __future__ import annotations

from prettytable import PrettyTable

import pytest

pytestmark = pytest.mark.r2


def table(**kwargs: object) -> PrettyTable:
    t = PrettyTable(["x"], **kwargs)
    t.add_row(["12346.657"])
    return t


def header_and_body(t: PrettyTable) -> tuple[str, str]:
    lines = t.get_string().splitlines()
    return lines[1], lines[3]


def test_neither_set_is_unchanged() -> None:
    assert header_and_body(table()) == ("|     x     |", "| 12346.657 |")


def test_only_align_applies_to_header_and_body() -> None:
    t = table()
    t.align = "r"
    assert header_and_body(t) == ("|         x |", "| 12346.657 |")


def test_only_header_align_moves_the_header_and_not_the_body() -> None:
    t = table()
    t.header_align = "l"
    assert header_and_body(t) == ("| x         |", "| 12346.657 |")


def test_both_set_header_follows_header_align_body_follows_align() -> None:
    t = table()
    t.align = "r"
    t.header_align = "c"
    assert header_and_body(t) == ("|     x     |", "| 12346.657 |")


def test_constructor_keyword() -> None:
    t = table(header_align="l")
    assert header_and_body(t)[0] == "| x         |"
