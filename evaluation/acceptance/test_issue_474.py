"""Acceptance tests for issue #474.

A ragged HTML table builds. What the missing cell is padded with is the
student's decision and is not tested here.
"""

from __future__ import annotations

from prettytable import from_html, from_html_one

import pytest

pytestmark = pytest.mark.r3


def test_one_missing_cell_builds() -> None:
    t = from_html("<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>")[0]
    assert t.field_names == ["a", "b"]
    assert len(t.rows) == 1 and len(t.rows[0]) == 2
    assert t.rows[0][0] == "1"


def test_two_missing_cells_build() -> None:
    t = from_html_one(
        "<table><tr><th>a</th><th>b</th><th>c</th></tr><tr><td>1</td></tr></table>"
    )
    assert len(t.rows[0]) == 3
    assert t.rows[0][0] == "1"


def test_well_formed_input_is_unchanged() -> None:
    t = from_html_one(
        "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td><td>2</td></tr></table>"
    )
    assert t.rows == [["1", "2"]]


def test_mixed_rows_build() -> None:
    t = from_html_one(
        "<table><tr><th>a</th><th>b</th></tr>"
        "<tr><td>1</td><td>2</td></tr><tr><td>3</td></tr></table>"
    )
    assert [len(r) for r in t.rows] == [2, 2]
