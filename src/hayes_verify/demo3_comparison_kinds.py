"""The Phase 36 comparison engine: five pure, total comparison kinds and one aggregator (D36-07).

Every kind is a pure function of `(observed, criterion)` and answers one of three verdicts,
`MATCH`, `MISMATCH` or `NOT_COMPARABLE`. A function never raises, never reads a file, never holds
a clock, and never decides a control outcome: this module carries no outcome token, and the
evaluators module alone maps a verdict to an outcome. It holds no criterion, threshold or pattern
value either: a criterion arrives as an argument, supplied by the caller.

Imports are exactly `__future__`, `json` and `typing`, so the module is capability-free. It is
pinned by `tests/test_demo3_module_surface.py`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_module_surface.py
"""

from __future__ import annotations

import json
from typing import Final

MODULE_NAME: Final[str] = "demo3_comparison_kinds"
SCHEMA_VERSION: Final[str] = "1.0.0"

MATCH: Final[str] = "MATCH"
MISMATCH: Final[str] = "MISMATCH"
NOT_COMPARABLE: Final[str] = "NOT_COMPARABLE"
VERDICTS: Final[tuple[str, ...]] = (MATCH, MISMATCH, NOT_COMPARABLE)

FIELD_EQUALS: Final[str] = "FIELD_EQUALS"
FIELD_AT_LEAST: Final[str] = "FIELD_AT_LEAST"
FIELD_IN_SET: Final[str] = "FIELD_IN_SET"
ARTIFACT_PRESENT: Final[str] = "ARTIFACT_PRESENT"
TEXT_PATTERN_PRESENT: Final[str] = "TEXT_PATTERN_PRESENT"
COMPARISON_KINDS: Final[tuple[str, ...]] = (
    FIELD_EQUALS,
    FIELD_AT_LEAST,
    FIELD_IN_SET,
    ARTIFACT_PRESENT,
    TEXT_PATTERN_PRESENT,
)
PRESENCE_KINDS: Final[tuple[str, ...]] = (ARTIFACT_PRESENT, TEXT_PATTERN_PRESENT)

EVERY: Final[str] = "EVERY"
ANY: Final[str] = "ANY"
AGGREGATIONS: Final[tuple[str, ...]] = (EVERY, ANY)

UNREPRESENTABLE: Final[str] = "UNREPRESENTABLE"
PRESENT: Final[str] = "present"

# Each kind's function, named here and resolved through `globals()` at call time in `compare`, so
# a rebinding of any function is observed rather than frozen at import time.
KIND_FUNCTION_NAMES: Final[dict[str, str]] = {
    FIELD_EQUALS: "field_equals",
    FIELD_AT_LEAST: "field_at_least",
    FIELD_IN_SET: "field_in_set",
    ARTIFACT_PRESENT: "artifact_present",
    TEXT_PATTERN_PRESENT: "text_pattern_present",
}


def expected_value(text: object) -> tuple[bool, object]:
    """The typed reading of a design record's string `expected` (OQ5).

    A non-string reads `(False, None)`. A string that JSON reads as a boolean gives that boolean,
    as an integer (exactly `int`) that integer, as a string that string; any other JSON value
    reads `(False, None)`. A string JSON cannot read is itself, `(True, text)`. So `"true"` is the
    boolean true, `"204"` the integer 204 and `"enabled"` the string."""
    if not isinstance(text, str):
        return (False, None)
    try:
        value = json.loads(text)
    except (ValueError, RecursionError):
        return (True, text)
    if isinstance(value, bool):
        return (True, value)
    if type(value) is int:
        return (True, value)
    if isinstance(value, str):
        return (True, value)
    return (False, None)


def canonical_text(value: object) -> str:
    """A deterministic text of `value`: `true` or `false` for a boolean, decimal for an integer,
    the string itself for a string, `null` for None, otherwise compact sorted JSON, or
    `UNREPRESENTABLE` when that fails. Total."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return value
    if value is None:
        return "null"
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"))
    except (TypeError, ValueError, RecursionError):
        return UNREPRESENTABLE


def field_equals(observed: object, criterion: object) -> str:
    """MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as.
    A boolean never equals an integer."""
    if not isinstance(criterion, dict):
        return NOT_COMPARABLE
    readable, value = expected_value(criterion.get("expected"))
    if not readable:
        return NOT_COMPARABLE
    if not isinstance(observed, (bool, int, str)):
        return NOT_COMPARABLE
    if type(observed) is type(value) and observed == value:
        return MATCH
    return MISMATCH


def field_at_least(observed: object, criterion: object) -> str:
    """MATCH iff `observed >= threshold`, both genuine integers and the threshold at least 0."""
    if not isinstance(criterion, dict):
        return NOT_COMPARABLE
    threshold = criterion.get("threshold")
    if not isinstance(threshold, int) or isinstance(threshold, bool) or threshold < 0:
        return NOT_COMPARABLE
    if not isinstance(observed, int) or isinstance(observed, bool):
        return NOT_COMPARABLE
    return MATCH if observed >= threshold else MISMATCH


def field_in_set(observed: object, criterion: object) -> str:
    """MATCH iff the string `observed` is, exactly, a member of the criterion's `members`."""
    if not isinstance(criterion, dict):
        return NOT_COMPARABLE
    members = criterion.get("members")
    if not isinstance(members, (list, tuple)) or len(members) == 0:
        return NOT_COMPARABLE
    if not all(isinstance(member, str) for member in members):
        return NOT_COMPARABLE
    if not isinstance(observed, str):
        return NOT_COMPARABLE
    return MATCH if observed in members else MISMATCH


def artifact_present(observed: object, criterion: object) -> str:
    """MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping."""
    if not isinstance(criterion, dict) or criterion.get("expected") != PRESENT:
        return NOT_COMPARABLE
    if observed is None or observed is False:
        return MISMATCH
    if isinstance(observed, (str, bytes, list, tuple, dict)) and len(observed) == 0:
        return MISMATCH
    return MATCH


def text_pattern_present(observed: object, criterion: object) -> str:
    """MATCH iff any pattern of the criterion is a case-sensitive substring of `observed`."""
    if not isinstance(criterion, dict):
        return NOT_COMPARABLE
    patterns = criterion.get("patterns")
    if not isinstance(patterns, (list, tuple)) or len(patterns) == 0:
        return NOT_COMPARABLE
    if not all(isinstance(pattern, str) and pattern != "" for pattern in patterns):
        return NOT_COMPARABLE
    if not isinstance(observed, str):
        return NOT_COMPARABLE
    return MATCH if any(pattern in observed for pattern in patterns) else MISMATCH


def aggregate(verdicts: object, aggregation: object) -> str:
    """One verdict over many. An unknown aggregation or any member that is not MATCH or MISMATCH
    reads NOT_COMPARABLE; an empty collection reads MISMATCH; EVERY is MATCH iff every member is,
    ANY iff at least one is."""
    if not isinstance(aggregation, str) or aggregation not in AGGREGATIONS:
        return NOT_COMPARABLE
    if not isinstance(verdicts, (list, tuple)):
        return NOT_COMPARABLE
    if any(member not in (MATCH, MISMATCH) for member in verdicts):
        return NOT_COMPARABLE
    if len(verdicts) == 0:
        return MISMATCH
    if aggregation == EVERY:
        return MATCH if all(member == MATCH for member in verdicts) else MISMATCH
    return MATCH if any(member == MATCH for member in verdicts) else MISMATCH


def compare(kind: object, observed: object, criterion: object) -> str:
    """The verdict of the function `kind` names, resolved through `globals()` at call time. An
    unknown kind is NOT_COMPARABLE. Total."""
    name = KIND_FUNCTION_NAMES.get(kind) if isinstance(kind, str) else None
    function = globals().get(name) if name else None
    if not callable(function):
        return NOT_COMPARABLE
    verdict = function(observed, criterion)
    return verdict if verdict in VERDICTS else NOT_COMPARABLE
