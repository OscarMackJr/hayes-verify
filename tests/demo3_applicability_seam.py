"""Test-only applicability supplier for Phase 36 (D36-12, D36-13). Not a test file.

This module is test-only and must never be imported by `src`. Every record it returns is stamped
`applicability_source` `TEST_ONLY_SEAM`, so a seam record can never be read as live authority.
It lives directly under `tests/`, outside every swept fixture directory.
"""

from __future__ import annotations

TEST_ONLY_SEAM = "TEST_ONLY_SEAM"
EMS_AUTHORITY = "EMS_AUTHORITY"
APPLICABILITY_SOURCES = (EMS_AUTHORITY, TEST_ONLY_SEAM)
SEAM_RECORD_KEYS = (
    "applicability",
    "applicability_rule_citations",
    "applicability_source",
    "code",
)


def seam_applicability_records(control_ids) -> dict:
    """`{control_id: seam record}`, a fresh dict per call, every record stamped TEST_ONLY_SEAM."""
    return {
        control_id: {
            "applicability": "APPLICABLE",
            "code": "RESOLVED_APPLICABLE",
            "applicability_rule_citations": [],
            "applicability_source": TEST_ONLY_SEAM,
        }
        for control_id in control_ids
    }


def ems_authority_records(records) -> dict:
    """Stamp resolver records EMS_AUTHORITY, keyed by the control id each record names.

    The stamp adds one key and never changes `applicability`, `code` or the citations."""
    stamped: dict = {}
    for record in records:
        control_id = record["control_id"]
        stamped[control_id] = dict(record, applicability_source=EMS_AUTHORITY)
    return stamped
