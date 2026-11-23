from __future__ import annotations

import pytest

from prettytable import TableHandler, from_html, from_html_one


class TestRaggedHtmlRows:
    def test_one_missing_cell_is_padded(self) -> None:
        # Arrange
        html = "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>"

        # Act
        tables = from_html(html)

        # Assert
        assert len(tables) == 1
        assert tables[0].field_names == ["a", "b"]
        assert tables[0].rows == [["1", ""]]

    def test_several_missing_cells_are_padded(self) -> None:
        html = (
            "<table><tr><th>a</th><th>b</th><th>c</th></tr>"
            "<tr><td>1</td></tr></table>"
        )

        table = from_html(html)[0]

        assert table.rows == [["1", "", ""]]

    def test_short_header_is_padded_with_unique_names(self) -> None:
        html = (
            "<table><tr><th>a</th></tr>"
            "<tr><td>1</td><td>2</td><td>3</td></tr></table>"
        )

        table = from_html(html)[0]

        assert table.field_names == ["a", "", "'"]
        assert table.rows == [["1", "2", "3"]]

    def test_no_header_ragged_rows(self) -> None:
        html = "<table><tr><td>1</td><td>2</td></tr><tr><td>3</td></tr></table>"

        table = from_html(html)[0]

        assert table.rows == [["1", "2"], ["3", ""]]

    def test_empty_row_becomes_blank_row(self) -> None:
        html = (
            "<table><tr><th>a</th><th>b</th></tr><tr></tr>"
            "<tr><td>1</td><td>2</td></tr></table>"
        )

        table = from_html(html)[0]

        assert table.rows == [["", ""], ["1", "2"]]

    def test_width_resets_between_tables(self) -> None:
        html = (
            "<table><tr><th>a</th><th>b</th><th>c</th></tr>"
            "<tr><td>1</td><td>2</td><td>3</td></tr></table>"
            "<table><tr><th>x</th><th>y</th></tr>"
            "<tr><td>4</td><td>5</td></tr></table>"
        )

        first, second = from_html(html)

        assert first.field_names == ["a", "b", "c"]
        assert second.field_names == ["x", "y"]
        assert second.rows == [["4", "5"]]

    def test_equal_width_rows_unchanged(self) -> None:
        html = "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td><td>2</td></tr></table>"

        table = from_html(html)[0]

        assert table.field_names == ["a", "b"]
        assert table.rows == [["1", "2"]]

    def test_from_html_one_ragged(self) -> None:
        html = "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>"

        table = from_html_one(html)

        assert table.rows == [["1", ""]]

    def test_deprecated_table_handler_ragged(self) -> None:
        html = "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td></tr></table>"

        with pytest.warns(DeprecationWarning):
            handler = TableHandler()
        handler.feed(html)

        assert handler.tables[0].rows == [["1", ""]]
