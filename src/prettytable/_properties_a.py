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

from typing import Any, cast

from ._types import (
    BASE_ALIGN_VALUE,
    AlignType,
    HeaderStyleType,
    HRuleStyle,
    RowType,
    VAlignType,
    VRuleStyle,
)
from ._validators import _ValidatorsMixin

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

    from _typeshed import SupportsRichComparison


class _PropertiesAMixin(_ValidatorsMixin):
    ##############################
    # ATTRIBUTE MANAGEMENT       #
    ##############################
    @property
    def rows(self) -> list[RowType]:
        return self._rows[:]

    @property
    def dividers(self) -> list[bool]:
        return self._dividers[:]

    @property
    def xhtml(self) -> bool:
        """Print <br/> tags if True, <br> tags if False"""
        return self._xhtml

    @xhtml.setter
    def xhtml(self, val: bool) -> None:
        self._validate_option("xhtml", val)
        self._xhtml = val

    @property
    def none_format(self) -> dict[str, str | None]:
        return self._none_format

    @none_format.setter
    def none_format(self, val: str | dict[str, str | None] | None):
        """Representation of None values:

        Arguments:

        val - The alternative representation to be used for None values
        """
        if isinstance(val, str):
            for field in self._field_names:
                self._none_format[field] = None
            self._validate_none_format(val)
            for field in self._field_names:
                self._none_format[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._validate_none_format(fval)
                self._none_format[field] = fval
        else:
            self._none_format.clear()

    @property
    def field_names(self) -> list[str]:
        """List or tuple of field names

        When setting field_names, if there are already field names the new list
        of field names must be the same length. Columns are renamed and row data
        remains unchanged."""
        return self._field_names

    @field_names.setter
    def field_names(self, val: Sequence[Any]) -> None:
        val = cast("list[str]", [str(x) for x in val])
        self._validate_option("field_names", val)
        old_names = None
        if self._field_names:
            old_names = self._field_names[:]
        self._field_names = val

        self._column_specific_args()

        if self._align and old_names:
            for old_name, new_name in zip(old_names, val):
                self._align[new_name] = self._align[old_name]
            for old_name in old_names:
                if old_name not in val:
                    self._align.pop(old_name, None)
        elif self._align:
            for field_name in self._field_names:
                self._align[field_name] = self._align[BASE_ALIGN_VALUE]
        else:
            self.align = "c"
        if old_names:
            old_header_align = dict(self._header_align)
            self._header_align.clear()
            for key, value in old_header_align.items():
                if key not in old_names:
                    self._header_align[key] = value
            for old_name, new_name in zip(old_names, val):
                if old_name in old_header_align:
                    self._header_align[new_name] = old_header_align[old_name]
        elif BASE_ALIGN_VALUE in self._header_align:
            base = self._header_align.pop(BASE_ALIGN_VALUE)
            for field_name in self._field_names:
                self._header_align[field_name] = base
        if self._valign and old_names:
            for old_name, new_name in zip(old_names, val):
                self._valign[new_name] = self._valign[old_name]
            for old_name in old_names:
                if old_name not in val:
                    self._valign.pop(old_name, None)
        else:
            self.valign = "t"

    def _align_callback(self, field_name, old_value, new_value):
        """Callback to call validators if dict attrs are modified.

        This callback is triggered when a field is modified from align dict and
        calls the validator for the new value.

        Arguments:
            field_name: Name of the field being modified
            old_value: Previous value (unused)
            new_value: New value (unused)

        """
        self._validate_align(new_value)

    @property
    def align(self) -> dict[str, AlignType]:
        """Controls alignment of fields
        Arguments:

        align - alignment, one of "l", "c", or "r" """
        return self._align

    @align.setter
    def align(self, val: AlignType | dict[str, AlignType] | None) -> None:
        if isinstance(val, str):
            if not self._field_names:
                self._align = {BASE_ALIGN_VALUE: val}
            else:
                for field in self._field_names:
                    self._align[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._align[field] = fval
        elif self._field_names:
            for field in self._field_names:
                self._align[field] = "c"
        else:
            self._align = {BASE_ALIGN_VALUE: "c"}

    def _header_align_callback(self, field_name, old_value, new_value):
        """Callback to validate values set through the header_align dict."""
        self._validate_align(new_value)

    @property
    def header_align(self) -> dict[str, AlignType]:
        """Controls alignment of the header row, per field
        Arguments:

        header_align - alignment, one of "l", "c", or "r". Fields without a
        header_align fall back to their align. None clears the setting."""
        return self._header_align

    @header_align.setter
    def header_align(self, val: AlignType | dict[str, AlignType] | None) -> None:
        if isinstance(val, str):
            self._validate_align(val)
            if not self._field_names:
                self._header_align[BASE_ALIGN_VALUE] = val
            else:
                for field in self._field_names:
                    self._header_align[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._header_align[field] = fval
        elif val is None or val == {}:
            self._header_align.clear()
        else:
            msg = f"header_align must be a string, a dict or None, got {val!r}"
            raise ValueError(msg)

    def _valign_callback(self, field_name, old_value, new_value):
        """Callback to call validators if dict attrs are modified.

        This callback is triggered when a field is modified from valign dict
        and calls the validator for the new value.

        Arguments:
            field_name: Name of the field being modified
            old_value: Previous value (unused)
            new_value: New value (unused)

        """
        self._validate_valign(new_value)

    @property
    def valign(self) -> dict[str, VAlignType]:
        """Controls vertical alignment of fields
        Arguments:

        valign - vertical alignment, one of "t", "m", or "b" """
        return self._valign

    @valign.setter
    def valign(self, val: VAlignType | dict[str, VAlignType] | None) -> None:
        if not self._field_names:
            self._valign.clear()
        if isinstance(val, str):
            for field in self._field_names:
                self._valign[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._valign[field] = fval
        else:
            for field in self._field_names:
                self._valign[field] = "t"

    def _max_width_callback(self, field_name, old_value, new_value):
        """Callback to call validators if dict attrs are modified.

        This callback is triggered when a field is modified from max_width dict
        and calls the validator for the new value.

        Arguments:
            field_name: Name of the field being modified
            old_value: Previous value (unused)
            new_value: New value (unused)

        """
        self._validate_option("max_width", new_value)

    @property
    def max_width(self) -> dict[str, int]:
        """Controls maximum width of fields
        Arguments:

        max_width - maximum width integer"""
        return self._max_width

    @max_width.setter
    def max_width(self, val: int | dict[str, int] | None) -> None:
        if isinstance(val, int):
            for field in self._field_names:
                self._max_width[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._max_width[field] = fval
        else:
            self._max_width.clear()

    def _min_width_callback(self, field_name, old_value, new_value):
        """Callback to call validators if dict attrs are modified.

        This callback is triggered when a field is modified from min_width dict
        and calls the validator for the new value.

        Arguments:
            field_name: Name of the field being modified
            old_value: Previous value (unused)
            new_value: New value (unused)

        """
        self._validate_option("min_width", new_value)

    @property
    def min_width(self) -> dict[str, int]:
        """Controls minimum width of fields
        Arguments:

        min_width - minimum width integer"""
        return self._min_width

    @min_width.setter
    def min_width(self, val: int | dict[str, int] | None) -> None:
        if isinstance(val, int):
            for field in self._field_names:
                self._min_width[field] = val
        elif isinstance(val, dict) and val:
            for field, fval in val.items():
                self._min_width[field] = fval
        else:
            self._min_width.clear()

    @property
    def min_table_width(self) -> int | None:
        return self._min_table_width

    @min_table_width.setter
    def min_table_width(self, val: int) -> None:
        self._validate_option("min_table_width", val)
        self._min_table_width = val

    @property
    def max_table_width(self) -> int | None:
        return self._max_table_width

    @max_table_width.setter
    def max_table_width(self, val: int) -> None:
        self._validate_option("max_table_width", val)
        self._max_table_width = val

    @property
    def fields(self) -> Sequence[str | None] | None:
        """List or tuple of field names to include in displays"""
        return self._fields

    @fields.setter
    def fields(self, val: Sequence[str | None]) -> None:
        self._validate_option("fields", val)
        self._fields = val

    @property
    def title(self) -> str | None:
        """Optional table title

        Arguments:

        title - table title"""
        return self._title

    @title.setter
    def title(self, val: str) -> None:
        self._title = str(val)

    @property
    def start(self) -> int:
        """Start index of the range of rows to print

        Arguments:

        start - index of first data row to include in output"""
        return self._start

    @start.setter
    def start(self, val: int) -> None:
        self._validate_option("start", val)
        self._start = val

    @property
    def end(self) -> int | None:
        """End index of the range of rows to print

        Arguments:

        end - index of last data row to include in output PLUS ONE (list slice style)"""
        return self._end

    @end.setter
    def end(self, val: int) -> None:
        self._validate_option("end", val)
        self._end = val

    @property
    def sortby(self) -> str | None:
        """Name of field by which to sort rows

        Arguments:

        sortby - field name to sort by"""
        return self._sortby

    @sortby.setter
    def sortby(self, val: str | None) -> None:
        self._validate_option("sortby", val)
        self._sortby = val

    @property
    def reversesort(self) -> bool:
        """Controls direction of sorting (ascending vs descending)

        Arguments:

        reveresort - set to True to sort by descending order, or False to sort by
            ascending order"""
        return self._reversesort

    @reversesort.setter
    def reversesort(self, val: bool) -> None:
        self._validate_option("reversesort", val)
        self._reversesort = val

    @property
    def sort_key(self) -> Callable[[RowType], SupportsRichComparison]:
        """Sorting key function, applied to data points before sorting

        Arguments:

        sort_key - a function which takes one argument and returns something to be
        sorted"""
        return self._sort_key

    @sort_key.setter
    def sort_key(self, val: Callable[[RowType], SupportsRichComparison]) -> None:
        self._validate_option("sort_key", val)
        self._sort_key = val

    @property
    def row_filter(self) -> Callable[[RowType], bool]:
        """Filter function, applied to data points

        Arguments:

        row_filter - a function which takes one argument and returns a Boolean"""
        return self._row_filter

    @row_filter.setter
    def row_filter(self, val: Callable[[RowType], bool]) -> None:
        self._validate_option("row_filter", val)
        self._row_filter = val

    @property
    def header(self) -> bool:
        """Controls printing of table header with field names

        Arguments:

        header - print a header showing field names (True or False)"""
        return self._header

    @header.setter
    def header(self, val: bool) -> None:
        self._validate_option("header", val)
        self._header = val

    @property
    def use_header_width(self) -> bool:
        """Controls whether header is included in computing width

        Arguments:

        use_header_width - respect width of fieldname in header to calculate column
            width (True or False)
        """
        return self._use_header_width

    @use_header_width.setter
    def use_header_width(self, val: bool) -> None:
        self._validate_option("use_header_width", val)
        self._use_header_width = val

    @property
    def header_style(self) -> HeaderStyleType:
        """Controls stylisation applied to field names in header

        Arguments:

        header_style - stylisation to apply to field names in header
            ("cap", "title", "upper", "lower" or None)"""
        return self._header_style

    @header_style.setter
    def header_style(self, val: HeaderStyleType) -> None:
        self._validate_header_style(val)
        self._header_style = val

    @property
    def border(self) -> bool:
        """Controls printing of border around table

        Arguments:

        border - print a border around the table (True or False)"""
        return self._border

    @border.setter
    def border(self, val: bool) -> None:
        self._validate_option("border", val)
        self._border = val

    @property
    def preserve_internal_border(self) -> bool:
        """Controls printing of border inside table

        Arguments:

        preserve_internal_border - print a border inside the table even if
            border is disabled (True or False)"""
        return self._preserve_internal_border

    @preserve_internal_border.setter
    def preserve_internal_border(self, val: bool) -> None:
        self._validate_option("preserve_internal_border", val)
        self._preserve_internal_border = val

    @property
    def hrules(self) -> HRuleStyle:
        """Controls printing of horizontal rules after rows

        Arguments:

        hrules - horizontal rules style.  Allowed values: HRuleStyle"""
        return self._hrules

    @hrules.setter
    def hrules(self, val: HRuleStyle) -> None:
        self._validate_option("hrules", val)
        self._hrules = val

    @property
    def vrules(self) -> VRuleStyle:
        """Controls printing of vertical rules between columns

        Arguments:

        vrules - vertical rules style.  Allowed values: VRuleStyle"""
        return self._vrules

    @vrules.setter
    def vrules(self, val: VRuleStyle) -> None:
        self._validate_option("vrules", val)
        self._vrules = val
