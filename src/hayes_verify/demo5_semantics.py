"""D5SEM-03: the ruled report-read semantics table, loaded as data, and its key lookup.

D76-05: the table is `docs/demo5/SEMANTICS_TABLE.json`. This module reads that one file, by
`read_bytes`, and nothing else; it reads no clock and no environment and writes nothing. D76-06:
the file holds the rows the developer ruled in the Phase 75 semantics sitting; the test that
compares it with the ruling is the only reader of the planning records, never this module.

D76-07: `lookup(table, field, value, qualifier)` returns the one ruled row for a key. A key with
no ruled row, or with more than one, raises `UnknownToken` (code SEMANTICS_UNKNOWN_TOKEN). There
is no default category and no catch-all branch: a value the ruling never categorised stops the
report. An open-pattern row (the cause code and the trailing applicability-record code) matches a
string value the pattern fully matches, with no qualifier.

Q9 ("PASS (criterion matched)" (Recommended)): `outcome_display` shows PASS as
`PASS_DISPLAY`. Every other outcome token is shown as itself, because Q9 rules only PASS's
display.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Final

TABLE_PATH: Final[Path] = (
    Path(__file__).resolve().parents[2] / "docs" / "demo5" / "SEMANTICS_TABLE.json"
)
TABLE_RECORD_KIND: Final[str] = "DEMO5_SEMANTICS_TABLE"
OPEN_PATTERN_EMISSION: Final[str] = "open_pattern"
UNKNOWN_TOKEN_CODE: Final[str] = "SEMANTICS_UNKNOWN_TOKEN"
PASS_OUTCOME: Final[str] = "PASS"
PASS_DISPLAY: Final[str] = "PASS (criterion matched)"


class UnknownToken(ValueError):
    """A key with no ruled row, or with more than one."""

    code: Final[str] = UNKNOWN_TOKEN_CODE

    def __init__(self, key: tuple[str, str | None, str | None], reason: str) -> None:
        self.key = key
        field, value, qualifier = key
        super().__init__(
            f"{UNKNOWN_TOKEN_CODE}: {reason} for field {field!r}, value {value!r}, "
            f"qualifier {qualifier!r}"
        )


def load_table(raw: bytes | None = None) -> dict:
    """The semantics table, from `raw` or from the committed data file."""
    data = TABLE_PATH.read_bytes() if raw is None else raw
    table = json.loads(data.decode("utf-8"))
    if not isinstance(table, dict) or table.get("record_kind") != TABLE_RECORD_KIND:
        raise ValueError(f"the semantics table is not a {TABLE_RECORD_KIND} record")
    return table


def _matches(row: dict, field: str, value: str | None, qualifier: str | None) -> bool:
    if row["field"] != field:
        return False
    if row["emission"] == OPEN_PATTERN_EMISSION:
        return (
            row["qualifier"] is None
            and qualifier is None
            and isinstance(value, str)
            and re.fullmatch(row["value"], value) is not None
        )
    return row["value"] == value and row["qualifier"] == qualifier


def lookup(table: dict, field: str, value: str | None, qualifier: str | None) -> dict:
    """The one ruled row for (field, value, qualifier); UnknownToken for none or several."""
    key = (field, value, qualifier)
    matches = [row for row in table["rows"] if _matches(row, field, value, qualifier)]
    if not matches:
        raise UnknownToken(key, "no ruled row")
    if len(matches) > 1:
        raise UnknownToken(key, f"{len(matches)} ruled rows (ambiguous)")
    return matches[0]


def outcome_display(outcome: str | None) -> str | None:
    """Q9: PASS is shown as PASS_DISPLAY; every other outcome token as itself."""
    if outcome == PASS_OUTCOME:
        return PASS_DISPLAY
    return outcome
