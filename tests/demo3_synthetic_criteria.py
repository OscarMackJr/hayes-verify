"""Phase 36 synthetic criteria and test-only criterion values (D36-07, D36-11). Not a test file.

Every string-valued synthetic criterion value carries the prefix `SYNTHETIC_ONLY_` and lives only
under `tests/`. The integer values are test-only too. None of these is a proposal for the D36-01
checkpoint: the checkpoint record alone supplies ruled values (S12). This module must never be
imported by `src`.
"""

from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DESIGN_RECORD_PATH = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"

SENTINEL_PREFIX = "SYNTHETIC_ONLY_"

SYNTHETIC_ONLY_VALUE_A = "SYNTHETIC_ONLY_VALUE_A"
SYNTHETIC_ONLY_VALUE_B = "SYNTHETIC_ONLY_VALUE_B"
SYNTHETIC_ONLY_TAG_PATTERN = "SYNTHETIC_ONLY_TAG_PATTERN"
SYNTHETIC_ONLY_OTHER_PATTERN = "SYNTHETIC_ONLY_OTHER_PATTERN"
SYNTHETIC_ONLY_SCANNER_TOKEN = "SYNTHETIC_ONLY_SCANNER_TOKEN"

SYNTHETIC_VALUES = (
    SYNTHETIC_ONLY_VALUE_A,
    SYNTHETIC_ONLY_VALUE_B,
    SYNTHETIC_ONLY_TAG_PATTERN,
    SYNTHETIC_ONLY_OTHER_PATTERN,
    SYNTHETIC_ONLY_SCANNER_TOKEN,
)

TEST_REVIEW_COUNT = 2
TEST_SAMPLE_SIZE = 3
TEST_LINK_MINIMUM = 1

ASKED_CONTROL_IDS = tuple(
    f"EMS-CTRL-{number:03d}"
    for number in (9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 39, 42, 79)
)

REQUIRED_VALUE_IDS = {
    "EMS-CTRL-010": ("REVIEW_COUNT",),
    "EMS-CTRL-013": ("TAG_PATTERN", "AGGREGATION"),
    "EMS-CTRL-014": ("SAMPLE_SIZE", "LINK_MINIMUM", "AGGREGATION"),
    "EMS-CTRL-039": ("REVIEW_COUNT", "AGGREGATION"),
    "EMS-CTRL-042": ("PATTERN",),
}

MATCH = "MATCH"
MISMATCH = "MISMATCH"
NOT_COMPARABLE = "NOT_COMPARABLE"

# (kind, observed, criterion, expected_verdict). Criterion keys are the ones the 36-02 module
# contract names: expected, threshold, members, patterns. Only sentinel strings and test integers
# appear. The ARTIFACT_PRESENT rows carry the design record's own `expected` value, `present`.
# The last ARTIFACT_PRESENT row is NOT_COMPARABLE because its criterion lacks that value.
KIND_CASES = (
    ("FIELD_EQUALS", SYNTHETIC_ONLY_VALUE_A, {"expected": SYNTHETIC_ONLY_VALUE_A}, MATCH),
    ("FIELD_EQUALS", SYNTHETIC_ONLY_VALUE_B, {"expected": SYNTHETIC_ONLY_VALUE_A}, MISMATCH),
    ("FIELD_EQUALS", None, {"expected": SYNTHETIC_ONLY_VALUE_A}, NOT_COMPARABLE),
    ("FIELD_AT_LEAST", TEST_REVIEW_COUNT + 1, {"threshold": TEST_REVIEW_COUNT}, MATCH),
    ("FIELD_AT_LEAST", TEST_REVIEW_COUNT - 1, {"threshold": TEST_REVIEW_COUNT}, MISMATCH),
    ("FIELD_AT_LEAST", SYNTHETIC_ONLY_VALUE_A, {"threshold": TEST_REVIEW_COUNT}, NOT_COMPARABLE),
    (
        "FIELD_IN_SET",
        SYNTHETIC_ONLY_VALUE_A,
        {"members": [SYNTHETIC_ONLY_VALUE_A, SYNTHETIC_ONLY_VALUE_B]},
        MATCH,
    ),
    (
        "FIELD_IN_SET",
        SYNTHETIC_ONLY_OTHER_PATTERN,
        {"members": [SYNTHETIC_ONLY_VALUE_A, SYNTHETIC_ONLY_VALUE_B]},
        MISMATCH,
    ),
    (
        "FIELD_IN_SET",
        None,
        {"members": [SYNTHETIC_ONLY_VALUE_A, SYNTHETIC_ONLY_VALUE_B]},
        NOT_COMPARABLE,
    ),
    ("ARTIFACT_PRESENT", SYNTHETIC_ONLY_VALUE_A, {"expected": "present"}, MATCH),
    ("ARTIFACT_PRESENT", None, {"expected": "present"}, MISMATCH),
    ("ARTIFACT_PRESENT", {"unreadable": SYNTHETIC_ONLY_VALUE_A}, {}, NOT_COMPARABLE),
    (
        "TEXT_PATTERN_PRESENT",
        "run: " + SYNTHETIC_ONLY_SCANNER_TOKEN,
        {"patterns": [SYNTHETIC_ONLY_SCANNER_TOKEN]},
        MATCH,
    ),
    (
        "TEXT_PATTERN_PRESENT",
        "run: nothing",
        {"patterns": [SYNTHETIC_ONLY_SCANNER_TOKEN]},
        MISMATCH,
    ),
    (
        "TEXT_PATTERN_PRESENT",
        None,
        {"patterns": [SYNTHETIC_ONLY_SCANNER_TOKEN]},
        NOT_COMPARABLE,
    ),
)

_TEST_RULED_VALUES = {
    "EMS-CTRL-010": {"REVIEW_COUNT": TEST_REVIEW_COUNT},
    "EMS-CTRL-013": {"TAG_PATTERN": SYNTHETIC_ONLY_TAG_PATTERN, "AGGREGATION": "EVERY"},
    "EMS-CTRL-014": {
        "SAMPLE_SIZE": TEST_SAMPLE_SIZE,
        "LINK_MINIMUM": TEST_LINK_MINIMUM,
        "AGGREGATION": "EVERY",
    },
    "EMS-CTRL-039": {"REVIEW_COUNT": TEST_REVIEW_COUNT, "AGGREGATION": "EVERY"},
    "EMS-CTRL-042": {"PATTERN": SYNTHETIC_ONLY_SCANNER_TOKEN},
}


def _design_rows() -> dict:
    record = json.loads(DESIGN_RECORD_PATH.read_bytes().decode("utf-8"))
    return {row["control_id"]: row for row in record["rows"]}


def all_admitted_test_criteria() -> dict:
    """A fresh criteria mapping for the 16 asked controls, every decision ADMITTED."""
    rows = _design_rows()
    criteria: dict = {}
    for control_id in ASKED_CONTROL_IDS:
        proposal = rows[control_id]["proposal"]
        criteria[control_id] = {
            "decision": "ADMITTED",
            "comparison_kind": proposal["comparison_kind"],
            "expected": proposal["expected"],
            "ruled_values": dict(_TEST_RULED_VALUES.get(control_id, {})),
        }
    return criteria
