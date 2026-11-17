# Copyright (c) 2009-2014, Luke Maurits <luke@maurits.id.au>
# All rights reserved.
# With contributions from:
#  * Chris Clark
#  * Klein Stephane
#  * John Filleau
#  * Vladimir Vrzić
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# * Redistributions of source code must retain the above copyright notice,
#   this list of conditions and the following disclaimer.
# * Redistributions in binary form must reproduce the above copyright notice,
#   this list of conditions and the following disclaimer in the documentation
#   and/or other materials provided with the distribution.
# * The name of the author may not be used to endorse or promote products
#   derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

from __future__ import annotations

from typing import Any

from ._core import PrettyTable as PrettyTable
from ._types import _DEPRECATED_ALL as _DEPRECATED_ALL
from ._types import _DEPRECATED_DEFAULT as _DEPRECATED_DEFAULT
from ._types import _DEPRECATED_DOUBLE_BORDER as _DEPRECATED_DOUBLE_BORDER
from ._types import _DEPRECATED_FRAME as _DEPRECATED_FRAME
from ._types import _DEPRECATED_HEADER as _DEPRECATED_HEADER
from ._types import _DEPRECATED_MARKDOWN as _DEPRECATED_MARKDOWN
from ._types import _DEPRECATED_MSWORD_FRIENDLY as _DEPRECATED_MSWORD_FRIENDLY
from ._types import _DEPRECATED_NONE as _DEPRECATED_NONE
from ._types import _DEPRECATED_ORGMODE as _DEPRECATED_ORGMODE
from ._types import _DEPRECATED_PLAIN_COLUMNS as _DEPRECATED_PLAIN_COLUMNS
from ._types import _DEPRECATED_RANDOM as _DEPRECATED_RANDOM
from ._types import _DEPRECATED_SINGLE_BORDER as _DEPRECATED_SINGLE_BORDER
from ._types import BASE_ALIGN_VALUE as BASE_ALIGN_VALUE
from ._types import AlignType as AlignType
from ._types import HeaderStyleType as HeaderStyleType
from ._types import HRuleStyle as HRuleStyle
from ._types import ObservableDict as ObservableDict
from ._types import RowType as RowType
from ._types import TableStyle as TableStyle
from ._types import VAlignType as VAlignType
from ._types import VRuleStyle as VRuleStyle
from ._types import _get_size as _get_size
from ._types import _str_block_width as _str_block_width

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Sequence

    from ._types import OptionsType as OptionsType


##############################
# TABLE FACTORIES            #
##############################


def from_csv(fp, field_names: Sequence[str] | None = None, **kwargs) -> PrettyTable:
    import csv

    fmtparams = {}
    for param in [
        "delimiter",
        "doublequote",
        "escapechar",
        "lineterminator",
        "quotechar",
        "quoting",
        "skipinitialspace",
        "strict",
    ]:
        if param in kwargs:
            fmtparams[param] = kwargs.pop(param)
    if fmtparams:
        reader = csv.reader(fp, **fmtparams)
    else:
        dialect = csv.Sniffer().sniff(fp.read(1024))
        fp.seek(0)
        reader = csv.reader(fp, dialect)

    table = PrettyTable(**kwargs)
    if field_names:
        table.field_names = field_names
    else:
        table.field_names = [x.strip() for x in next(reader)]

    for row in reader:
        table.add_row([x.strip() for x in row])

    return table


def from_db_cursor(cursor: Any, **kwargs) -> PrettyTable | None:
    if cursor.description:
        table = PrettyTable(**kwargs)
        table.field_names = [col[0] for col in cursor.description]
        for row in cursor.fetchall():
            table.add_row(row)
        return table
    return None


def from_json(json_string: str | bytes, **kwargs) -> PrettyTable:
    import json

    table = PrettyTable(**kwargs)
    objects = json.loads(json_string)
    table.field_names = objects[0]
    for obj in objects[1:]:
        row = [obj[key] for key in table.field_names]
        table.add_row(row)
    return table


def _make_table_handler():
    from html.parser import HTMLParser

    class _TableHandler(HTMLParser):
        def __init__(self, **kwargs) -> None:
            HTMLParser.__init__(self)
            self.kwargs = kwargs
            self.tables: list[PrettyTable] = []
            self.last_row: list[str] = []
            self.rows: list[tuple[list[str], bool]] = []
            self.max_row_width = 0
            self.active: str | None = None
            self.last_content = ""
            self.is_last_row_header = False
            self.colspan = 0

        def handle_starttag(
            self, tag: str, attrs: list[tuple[str, str | None]]
        ) -> None:
            self.active = tag
            if tag == "th":
                self.is_last_row_header = True
            for key, value in attrs:
                if key == "colspan":
                    self.colspan = int(value)  # type: ignore[arg-type]

        def handle_endtag(self, tag: str) -> None:
            if tag in ["th", "td"]:
                stripped_content = self.last_content.strip()
                self.last_row.append(stripped_content)
                if self.colspan:
                    for _ in range(1, self.colspan):
                        self.last_row.append("")
                    self.colspan = 0

            if tag == "tr":
                self.rows.append((self.last_row, self.is_last_row_header))
                self.max_row_width = max(self.max_row_width, len(self.last_row))
                self.last_row = []
                self.is_last_row_header = False
            if tag == "table":
                table = self.generate_table(self.rows)
                self.tables.append(table)
                self.rows = []
            self.last_content = " "
            self.active = None

        def handle_data(self, data: str) -> None:
            self.last_content += data

        def generate_table(self, rows: list[tuple[list[str], bool]]) -> PrettyTable:
            """
            Generates from a list of rows a PrettyTable object.
            """
            table = PrettyTable(**self.kwargs)
            for row in self.rows:
                if len(row[0]) < self.max_row_width:
                    appends = self.max_row_width - len(row[0])
                    for i in range(1, appends):
                        row[0].append("-")

                if row[1]:
                    self.make_fields_unique(row[0])
                    table.field_names = row[0]
                else:
                    table.add_row(row[0])
            return table

        def make_fields_unique(self, fields: list[str]) -> None:
            """
            iterates over the row and make each field unique
            """
            for i in range(len(fields)):
                for j in range(i + 1, len(fields)):
                    if fields[i] == fields[j]:
                        fields[j] += "'"

    return _TableHandler


class TableHandler:
    """Deprecated: use from_html or from_html_one instead."""

    def __init__(self, **kwargs) -> None:
        import warnings

        warnings.warn(
            "TableHandler is deprecated and will be removed in a future release. "
            "Use from_html() or from_html_one() instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        cls = _make_table_handler()
        self.__class__ = cls
        cls.__init__(self, **kwargs)


def from_html(html_code: str, **kwargs) -> list[PrettyTable]:
    """
    Generates a list of PrettyTables from a string of HTML code. Each <table> in
    the HTML becomes one PrettyTable object.
    """
    parser = _make_table_handler()(**kwargs)
    parser.feed(html_code)
    return parser.tables


def from_html_one(html_code: str, **kwargs) -> PrettyTable:
    """
    Generates a PrettyTable from a string of HTML code which contains only a
    single <table>
    """

    tables = from_html(html_code, **kwargs)
    try:
        assert len(tables) == 1
    except AssertionError:
        msg = "More than one <table> in provided HTML code. Use from_html instead."
        raise ValueError(msg)
    return tables[0]


def from_mediawiki(wiki_text: str, **kwargs) -> PrettyTable:
    """
    Returns a PrettyTable instance from simple MediaWiki table markup.
    Note that the table should have a header row.
    Arguments:
    wiki_text -- Multiline string containing MediaWiki table markup
    (Enter within '''   ''')
    """
    lines = wiki_text.strip().split("\n")
    table = PrettyTable(**kwargs)
    header = None
    rows = []
    inside_table = False
    for line in lines:
        line = line.strip()
        if line.startswith("{|"):
            inside_table = True
            continue
        if line.startswith("|}"):
            break
        if not inside_table:
            continue
        if line.startswith("|-"):
            continue
        if line.startswith("|+"):
            continue
        if line.startswith("!"):
            header = [cell.strip() for cell in line[1:].split("!!")]
            table.field_names = header
            continue
        if line.startswith("|"):
            row_data = [cell.strip() for cell in line[1:].split("||")]
            rows.append(row_data)
            continue

    if header:
        for row in rows:
            if len(row) != len(header):
                error_message = "Row length mismatch between header and body."
                raise ValueError(error_message)
            table.add_row(row)
    else:
        msg = "No valid header found in the MediaWiki table."
        raise ValueError(msg)
    return table


def _warn_deprecation(name: str, module_globals: dict[str, Any]) -> Any:
    if (val := module_globals.get(f"_DEPRECATED_{name}")) is None:
        msg = f"module '{__name__}' has no attribute '{name}'"
        raise AttributeError(msg)
    module_globals[name] = val
    if name in {"FRAME", "ALL", "NONE", "HEADER"}:
        msg = (
            f"the '{name}' constant is deprecated, "
            "use the 'HRuleStyle' and 'VRuleStyle' enums instead"
        )
    else:
        msg = f"the '{name}' constant is deprecated, use the 'TableStyle' enum instead"

    import warnings

    warnings.warn(msg, DeprecationWarning, stacklevel=3)
    return val


def __getattr__(name: str) -> Any:
    if name == "OptionsType":
        import warnings
        from typing import TypedDict

        warnings.warn(
            "OptionsType is deprecated and will be removed in a future release",
            DeprecationWarning,
            stacklevel=2,
        )

        class OptionsType(TypedDict):
            pass

        globals()[name] = OptionsType
        return OptionsType

    return _warn_deprecation(name, module_globals=globals())
