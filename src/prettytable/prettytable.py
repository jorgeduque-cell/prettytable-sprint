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
from ._factories import TableHandler as TableHandler
from ._factories import _make_table_handler as _make_table_handler
from ._factories import from_csv as from_csv
from ._factories import from_db_cursor as from_db_cursor
from ._factories import from_html as from_html
from ._factories import from_html_one as from_html_one
from ._factories import from_json as from_json
from ._factories import from_mediawiki as from_mediawiki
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
    from ._types import OptionsType as OptionsType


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
