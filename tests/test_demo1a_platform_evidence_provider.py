"""ACQUIRE-02, D24-02, D24-03: the platform-evidence provider seam's own test file -- the two
committed recorded-response fixtures correspond to exactly the approved profile's two
`EMS_PLATFORM_EVIDENCE` controls, the seam returns one schema-valid record per fixture, every seam
takes only `self`, a fixture path outside the bound directory is refused, a fixture's own declared
digest is never trusted, a read failure is classified rather than raised, and two independent,
non-overlapping controls stand behind the "no network call is possible" claim (D24-03, T-24-41,
T-24-42, T-24-55).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_platform_evidence_provider.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_platform_evidence_provider as provider
from hayes_verify import demo1a_profile_approval_gate as gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-20T00:00:00Z"


# ---------------------------------------------------------------------------------------------
# Task 1 -- the committed fixtures and the seam's positive path
# ---------------------------------------------------------------------------------------------


def test_the_committed_platform_fixtures_are_the_two_platform_controls() -> None:
    """The committed fixture set corresponds to exactly the approved profile's two
    `EMS_PLATFORM_EVIDENCE` controls, derived from the profile rather than retyped -- so a fixture
    that stops corresponding to a platform control is red (T-24-47)."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    expected_control_ids = {
        control["control_id"]
        for control in profile["controls"]
        if control["evidence_source_classes"] == [provider.PLATFORM_EVIDENCE_SOURCE_CLASS]
    }
    assert expected_control_ids == {"EMS-CTRL-022", "EMS-CTRL-042"}

    fixture_paths = sorted(provider.PLATFORM_FIXTURE_DIR.glob(provider.PLATFORM_FIXTURE_GLOB))
    assert len(fixture_paths) == 2

    for fixture_path in fixture_paths:
        payload = json.loads(fixture_path.read_text(encoding="utf-8"))
        assert payload["control_id"] in expected_control_ids


def test_the_seam_returns_one_record_per_committed_fixture() -> None:
    """A `PlatformEvidenceSource` bound to the committed fixture directory returns two
    schema-valid records, one per fixture, in sorted order, each carrying the `fixture:` marker."""
    source = provider.PlatformEvidenceSource(recorded_at_utc=_FIXED_RECORDED_AT_UTC)
    result = source()

    assert result["read_error"] is None
    assert [record["evidence_record_id"] for record in result["records"]] == [
        "EV-1001",
        "EV-1002",
    ]
    for record in result["records"]:
        assert record["source"].startswith(provider.FIXTURE_SOURCE_PREFIX)
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors
