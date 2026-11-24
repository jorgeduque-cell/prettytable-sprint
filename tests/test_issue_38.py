from __future__ import annotations

import pytest

from prettytable import PrettyTable


@pytest.fixture
def table() -> PrettyTable:
    t = PrettyTable(["Field 1", "Field 2", "Field 3"])
    t.add_row(["a1", "b1", "c1"])
    t.add_row(["a2", "b2", "c2"])
    return t


class TestFirstColIsHeader:
    def test_simple_html(self, table: PrettyTable) -> None:
        # criterion 1
        result = table.get_html_string(first_col_is_header=True)
        assert result == """
<table>
    <thead>
        <tr>
            <th scope="col">Field 1</th>
            <th scope="col">Field 2</th>
            <th scope="col">Field 3</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <th scope="row">a1</th>
            <td>b1</td>
            <td>c1</td>
        </tr>
        <tr>
            <th scope="row">a2</th>
            <td>b2</td>
            <td>c2</td>
        </tr>
    </tbody>
</table>
""".strip()

    def test_formatted_html(self, table: PrettyTable) -> None:
        # criterion 2
        result = table.get_html_string(first_col_is_header=True, format=True)
        style = "padding-left: 1em; padding-right: 1em; text-align: center"
        assert f'<th scope="col" style="{style}">Field 1</th>' in result
        assert f'<th scope="row" style="{style}; vertical-align: top">a1</th>' in result
        assert f'<td style="{style}; vertical-align: top">b1</td>' in result
        assert result.count('<th scope="row"') == 2

    def test_fields_filter_uses_first_rendered_column(
        self, table: PrettyTable
    ) -> None:
        # criterion 3
        result = table.get_html_string(
            first_col_is_header=True, fields=["Field 2", "Field 3"]
        )
        assert '<th scope="row">b1</th>' in result
        assert "<td>c1</td>" in result
        assert "a1" not in result

    def test_header_false(self, table: PrettyTable) -> None:
        # criterion 4
        result = table.get_html_string(first_col_is_header=True, header=False)
        assert "<thead>" not in result
        assert "scope=\"col\"" not in result
        assert '<th scope="row">a1</th>' in result
        assert "<td>b1</td>" in result

    def test_default_off(self, table: PrettyTable) -> None:
        # criterion 5: output is identical to what it was before the option existed
        assert table.get_html_string() == """
<table>
    <thead>
        <tr>
            <th>Field 1</th>
            <th>Field 2</th>
            <th>Field 3</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>a1</td>
            <td>b1</td>
            <td>c1</td>
        </tr>
        <tr>
            <td>a2</td>
            <td>b2</td>
            <td>c2</td>
        </tr>
    </tbody>
</table>
""".strip()
        style = "padding-left: 1em; padding-right: 1em; text-align: center"
        formatted = table.get_html_string(format=True)
        assert f'<th style="{style}">Field 1</th>' in formatted
        assert f'<td style="{style}; vertical-align: top">a1</td>' in formatted
        assert "scope=" not in formatted
        assert "<th" not in formatted.split("<tbody>")[1]

    def test_kwarg_and_property(self, table: PrettyTable) -> None:
        # criterion 6
        assert table.first_col_is_header is False
        assert PrettyTable(first_col_is_header=True).first_col_is_header is True
        table.first_col_is_header = True
        assert table.first_col_is_header is True
        assert '<th scope="row">a1</th>' in table.get_html_string()

    def test_invalid_value(self, table: PrettyTable) -> None:
        # criterion 7
        with pytest.raises(ValueError):
            table.first_col_is_header = "yes"  # type: ignore[assignment]

    def test_escape_data(self) -> None:
        # criterion 8
        t = PrettyTable(["A", "B"], first_col_is_header=True)
        t.add_row(["<x> & y", "z"])
        assert '<th scope="row">&lt;x&gt; &amp; y</th>' in t.get_html_string()

    def test_copy(self, table: PrettyTable) -> None:
        # criterion 9
        table.first_col_is_header = True
        copied = table.copy()
        assert copied.first_col_is_header is True
        assert '<th scope="row">a1</th>' in copied.get_html_string()

    def test_text_output_unchanged(self, table: PrettyTable) -> None:
        # criterion 10
        before = table.get_string()
        table.first_col_is_header = True
        assert table.get_string() == before
