"""Conformance, D3-25's attribution sweep, and D3-26's reserved-prefix guard for the AA4 one-run
execution authorization substrate.

This file tests committed and fixture *data*, not code -- it imports no `hayes_verify` module.
`AA4-BLUTO-ONE-RUN-002`'s grantee is recorded nowhere in this repository; the developer ruled an
explicit null (D3-07, 2026-08-28). `handoff.md:19` names a real person -- the CTRL-039 *reviewer* --
one line from the authorization, which is precisely the conflation an agent filling `granted_to`
would reach for. `test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier`
is the named enforcing check that converts that ruling from a record into a gate.
"""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORIZATION_SCHEMA = REPO_ROOT / "schemas" / "aa4_one_run_authorization.schema.json"
AUTHORIZATION_RECORD = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"
FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_evidence"

RESERVED_FIXTURE_ID_PREFIX = "FIXTURE-NOT-A-GRANT-"
REAL_GRANT_ID_PREFIX = "AA4-BLUTO-ONE-RUN-"

# D3-25: the whole file is swept, not only `granted_to`, because the D3-07 conflation would
# actually take the shape of a name in an adjacent field such as `grantee_note` or `requested_by`.
_PERSONAL_IDENTIFIER_PATTERNS = ("jo2082", "Meara", "James O", "@")

# G-4: `.pytest-temp/` has bitten a tree derivation in this repository once already.
_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})


def _schema() -> dict:
    return json.loads(AUTHORIZATION_SCHEMA.read_text(encoding="utf-8-sig"))


def _record() -> dict:
    return json.loads(AUTHORIZATION_RECORD.read_text(encoding="utf-8-sig"))


def _fixture(name: str) -> dict:
    return json.loads((FIXTURE_DIR / name).read_text(encoding="utf-8-sig"))


def _contains_personal_identifier(text: str) -> list[str]:
    return [pattern for pattern in _PERSONAL_IDENTIFIER_PATTERNS if pattern in text]


def _fixture_is_offending(record: dict, raw_text: str) -> bool:
    """D3-26 direction one: a fixture must carry the reserved prefix, the fixture record kind,
    and must never mention a real-grant id anywhere in its raw text."""
    authorization_id = record.get("authorization_id", "")
    if not isinstance(authorization_id, str) or not authorization_id.startswith(
        RESERVED_FIXTURE_ID_PREFIX
    ):
        return True
    if record.get("record_kind") != "FIXTURE_NOT_A_REAL_GRANT":
        return True
    return REAL_GRANT_ID_PREFIX in raw_text


def _contains_reserved_prefix(text: str) -> bool:
    """D3-26 direction two: no committed artifact outside the fixture directory may carry the
    reserved prefix -- a sealed record carries the authorization id, not the path it came from."""
    return RESERVED_FIXTURE_ID_PREFIX in text


def test_authorization_schema_is_self_valid():
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False


def test_committed_authorization_record_validates():
    errors = list(Draft202012Validator(_schema()).iter_errors(_record()))
    assert errors == []


def test_committed_authorization_is_the_expired_002_window():
    record = _record()
    assert record["authorization_id"] == "AA4-BLUTO-ONE-RUN-002"
    assert record["status"] == "expired"
    assert record["consumed"] is False
    assert record["record_kind"] == "AUTHORIZATION_OF_RECORD"
    assert record["window_start_utc"] == "2026-08-27T16:29:37Z"
    assert record["window_end_utc"] == "2026-08-27T17:29:37Z"


def test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier():
    """D3-25's named enforcing check."""
    record = _record()
    assert record["granted_to"] is None
    assert record["granted_by"] is None

    raw_text = AUTHORIZATION_RECORD.read_text(encoding="utf-8")
    offenders = _contains_personal_identifier(raw_text)
    assert offenders == [], f"personal identifier pattern(s) found in committed record: {offenders}"

    # Non-vacuity, mandatory: a copy of the committed record carrying a name in an adjacent field
    # must be reported as an offender, or the sweep could be passing by scanning nothing.
    synthetic_record = dict(record)
    synthetic_record["grantee_note"] = "Requested by James O'Meara"
    synthetic_text = json.dumps(synthetic_record)
    synthetic_offenders = _contains_personal_identifier(synthetic_text)
    assert synthetic_offenders != [], "non-vacuity control failed: synthetic grantee_note undetected"


def test_absent_granted_to_key_and_explicit_null_are_distinguishable():
    """The D3-07 discriminator and the D-11 conflation guard for this artifact."""
    missing = _fixture("authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json")
    assert "granted_to" not in missing
    missing_errors = list(Draft202012Validator(_schema()).iter_errors(missing))
    assert len(missing_errors) >= 1
    assert any("'granted_to' is a required property" in e.message for e in missing_errors)

    unattributable = _fixture("authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json")
    assert "granted_to" in unattributable
    assert unattributable["granted_to"] is None
    unattributable_errors = list(Draft202012Validator(_schema()).iter_errors(unattributable))
    assert unattributable_errors == []


def test_absent_status_key_is_rejected():
    """D3-06's structural half: activity cannot be silently defaulted because the key cannot be
    silently absent."""
    missing_status = _fixture("authorization_malformed_missing_status_NOT_A_REAL_GRANT.json")
    assert "status" not in missing_status
    errors = list(Draft202012Validator(_schema()).iter_errors(missing_status))
    assert any("'status' is a required property" in e.message for e in errors)


def test_fixture_authorizations_use_the_reserved_prefix_and_never_a_real_grant_id():
    """D3-26 direction one, derived by glob rather than enumerated (T-2-43)."""
    fixtures = sorted(FIXTURE_DIR.glob("authorization_*.json"))
    assert len(fixtures) >= 6, "fixture derivation found fewer than the expected six fixtures"

    for path in fixtures:
        raw_text = path.read_text(encoding="utf-8")
        record = json.loads(path.read_text(encoding="utf-8-sig"))
        assert not _fixture_is_offending(record, raw_text), (
            f"{path.name} failed the reserved-prefix / record-kind guard"
        )

    # Non-vacuity, mandatory synthetic offender control.
    synthetic_record = {
        "authorization_id": "AA4-BLUTO-ONE-RUN-999",
        "record_kind": "FIXTURE_NOT_A_REAL_GRANT",
    }
    assert _fixture_is_offending(synthetic_record, json.dumps(synthetic_record))


def test_no_committed_artifact_outside_the_fixture_directory_uses_the_reserved_prefix():
    """D3-26 direction two -- the one that survives Phase 4 sealing, because a sealed record
    carries the authorization id, not the path the fixture came from."""
    visited_top_dirs: set[str] = set()
    offenders: list[str] = []

    for top in ("schemas", "src", "contracts", "tests"):
        top_dir = REPO_ROOT / top
        for path in top_dir.rglob("*.json"):
            if any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.is_relative_to(FIXTURE_DIR):
                continue
            visited_top_dirs.add(top)
            text = path.read_text(encoding="utf-8")
            if _contains_reserved_prefix(text):
                offenders.append(str(path.relative_to(REPO_ROOT)))

    assert offenders == [], f"reserved fixture prefix found outside the fixture directory: {offenders}"
    # Non-emptiness: the sweep must genuinely have visited files, not silently found nothing.
    assert "schemas" in visited_top_dirs
    assert "contracts" in visited_top_dirs

    # Non-vacuity, mandatory synthetic offender control.
    assert _contains_reserved_prefix("FIXTURE-NOT-A-GRANT-001") is True
