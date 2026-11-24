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

from enum import IntEnum
from functools import lru_cache
from typing import Any, Literal

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Callable, Sequence
    from typing import Final, TypeAlias, TypedDict

    from _typeshed import SupportsRichComparison

    class OptionsType(TypedDict):
        title: str | None
        start: int
        end: int | None
        fields: Sequence[str | None] | None
        header: bool
        use_header_width: bool
        border: bool
        preserve_internal_border: bool
        sortby: str | None
        reversesort: bool
        sort_key: Callable[[RowType], SupportsRichComparison]
        row_filter: Callable[[RowType], bool]
        attributes: dict[str, str]
        format: bool
        hrules: HRuleStyle
        vrules: VRuleStyle
        int_format: str | dict[str, str] | None
        float_format: str | dict[str, str] | None
        custom_format: (
            Callable[[str, Any], str] | dict[str, Callable[[str, Any], str]] | None
        )
        min_table_width: int | None
        max_table_width: int | None
        padding_width: int
        left_padding_width: int | None
        right_padding_width: int | None
        vertical_char: str
        horizontal_char: str
        horizontal_align_char: str
        header_horizontal_char: str | None
        header_vertical_char: str | None
        junction_char: str
        header_style: HeaderStyleType
        xhtml: bool
        print_empty: bool
        oldsortslice: bool
        top_junction_char: str
        bottom_junction_char: str
        right_junction_char: str
        left_junction_char: str
        top_right_junction_char: str
        top_left_junction_char: str
        bottom_right_junction_char: str
        bottom_left_junction_char: str
        align: dict[str, AlignType]
        header_align: dict[str, AlignType] | AlignType
        valign: dict[str, VAlignType]
        min_width: int | dict[str, int] | None
        max_width: int | dict[str, int] | None
        none_format: str | dict[str, str | None] | None
        escape_header: bool
        escape_data: bool
        break_on_hyphens: bool
        first_col_is_header: bool


class HRuleStyle(IntEnum):
    FRAME = 0
    ALL = 1
    NONE = 2
    HEADER = 3


class VRuleStyle(IntEnum):
    FRAME = 0
    ALL = 1
    NONE = 2


class TableStyle(IntEnum):
    DEFAULT = 10
    MSWORD_FRIENDLY = 11
    PLAIN_COLUMNS = 12
    MARKDOWN = 13
    ORGMODE = 14
    DOUBLE_BORDER = 15
    SINGLE_BORDER = 16
    RST = 17
    DOKUWIKI = 18
    RANDOM = 20


# keep for backwards compatibility
_DEPRECATED_FRAME: Final = 0
_DEPRECATED_ALL: Final = 1
_DEPRECATED_NONE: Final = 2
_DEPRECATED_HEADER: Final = 3
_DEPRECATED_DEFAULT: Final = TableStyle.DEFAULT
_DEPRECATED_MSWORD_FRIENDLY: Final = TableStyle.MSWORD_FRIENDLY
_DEPRECATED_PLAIN_COLUMNS: Final = TableStyle.PLAIN_COLUMNS
_DEPRECATED_MARKDOWN: Final = TableStyle.MARKDOWN
_DEPRECATED_ORGMODE: Final = TableStyle.ORGMODE
_DEPRECATED_DOUBLE_BORDER: Final = TableStyle.DOUBLE_BORDER
_DEPRECATED_SINGLE_BORDER: Final = TableStyle.SINGLE_BORDER
_DEPRECATED_RANDOM: Final = TableStyle.RANDOM
# --------------------------------

BASE_ALIGN_VALUE: Final = "base_align_value"

RowType: TypeAlias = list[Any]
AlignType: TypeAlias = Literal["l", "c", "r"]
VAlignType: TypeAlias = Literal["t", "m", "b"]
HeaderStyleType: TypeAlias = Literal["cap", "title", "upper", "lower"] | None


class ObservableDict(dict[str, Any]):
    """A dictionary that notifies a callback when items are set or changed.

    This dictionary subclass allows setting a callback function that will be
    invoked whenever an item is set or its value changes. This is used to
    maintain consistency between related format dictionaries.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the observable dictionary.

        Arguments:
            *args: Positional arguments passed to dict.__init__
            **kwargs: Keyword arguments passed to dict.__init__
        """
        super().__init__(*args, **kwargs)
        self.callback = None

    def __setitem__(self, key: str, value: Any):
        """Set an item and trigger callback if value changed.

        Sets the item in the dictionary and calls the callback function
        (if set) with the key, old value, and new value when the value
        actually changes.

        Arguments:
            key: The dictionary key
            value: The new value to set
        """
        old_value = self.get(key)
        if self.callback is not None and old_value != value:
            self.callback(key, old_value, value)
        super().__setitem__(key, value)


@lru_cache
def _get_size(text: str) -> tuple[int, int]:
    lines = text.split("\n")
    height = len(lines)
    width = max(_str_block_width(line) for line in lines)
    return width, height


##############################
# UNICODE WIDTH FUNCTION     #
##############################


@lru_cache
def _str_block_width(val: str) -> int:
    import wcwidth

    return wcwidth.width(val)
