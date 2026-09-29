"""TRANSPORT-05 (orchestrator side), D30-09 (acquisition half): 11 named tests for
`src/hayes_verify/demo1b_evidence_acquisition.py` (30-06).

Every test in this file runs only under the installed netblock, over the byte-pinned synthetic
corpus and in-memory stub seams -- never a live response. The approved profile is reached only
through `test_demo1a_evidence_acquisition._approved_profile`, the same Phase 23 gate route the
fixture orchestrator's own test file uses; the module under test never reads a profile file.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_evidence_acquisition.py
"""

from __future__ import annotations

import ast
import inspect
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest
from test_demo1a_evidence_acquisition import _approved_profile

from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_evidence_acquisition as demo1a_acquisition
from hayes_verify import demo1b_evidence_acquisition as acquisition
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_platform_evidence_provider as platform_provider
from hayes_verify import demo1b_live_repository_evidence_provider as repo_provider

THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()

_ACQUISITION_PATHS: Final[tuple[str, ...]] = ("README.md", "docs/SECURITY.md")

_EXPECTED_ACQUISITION_CODES: Final[tuple[str, ...]] = (
    "EVIDENCE_TARGET_NOT_RESOLVED",
    "EVIDENCE_PROFILE_UNUSABLE",
    "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
    "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE",
    "EVIDENCE_REPOSITORY_COMMIT_MISMATCH",
    "EVIDENCE_NOTHING_ACQUIRED",
    "EVIDENCE_RECORD_NOT_LIVE_MARKED",
    "EVIDENCE_RECORD_MALFORMED",
    "EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE",
)

_RESULT_KEYS: Final[frozenset[str]] = frozenset(
    {
        "schema_version",
        "module",
        "mode",
        "state",
        "primary_reason",
        "reasons",
        "checks",
        "records",
        "missing_paths",
        "contracted_commit",
        "repository_commit",
        "acquired_classes",
        "acquired_controls",
        "unacquired_controls",
    }
)

_SYNTHETIC_RECORD_ID: Final[str] = "EV-9001"
_SECOND_SYNTHETIC_RECORD_ID: Final[str] = "EV-9002"
_SYNTHETIC_DIGEST: Final[str] = "a" * 64
_SYNTHETIC_PLATFORM_SOURCE: Final[str] = f"{acquisition.LIVE_SOURCE_PREFIX}platform/synthetic"
_SECOND_SYNTHETIC_PLATFORM_SOURCE: Final[str] = (
    f"{acquisition.LIVE_SOURCE_PREFIX}platform/synthetic_two"
)
_OUT_OF_SCOPE_RECORD_CLASS: Final[str] = "EMS_SERVICE_EVIDENCE"


def _target_seam() -> dict:
    return {
        "refusal": None,
        "repository_name": "RiskMVP",
        "commit_sha": double.COMMIT_SHA,
    }


def _real_live_seams() -> dict:
    """A fresh binding of `acquire_live_evidence`'s four keyword seams, each closing over a real
    capability holder rather than a stub -- the live providers over a fresh `RecordedFetch`, never
    a live response."""
    fetch = double.RecordedFetch()
    repository_evidence_provider = repo_provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=_ACQUISITION_PATHS
    )
    platform_evidence_provider = platform_provider.LivePlatformEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA
    )
    return {
        "profile_provider": _approved_profile,
        "target_provider": _target_seam,
        "repository_evidence_provider": repository_evidence_provider,
        "platform_evidence_provider": platform_evidence_provider,
    }


def _stub_seam(value: object):
    """A zero-argument callable returning `value`."""

    def _seam() -> object:
        return value

    return _seam


def _seams_with(**overrides) -> dict:
    """`_real_live_seams()` with the named seams replaced and nothing else changed. A keyword
    naming no declared seam is rejected rather than silently ignored."""
    seams = _real_live_seams()
    unknown = sorted(set(overrides) - set(seams))
    assert unknown == [], f"no such seam on acquire_live_evidence: {unknown}"
    seams.update(overrides)
    return seams


def _well_formed_live_record(**overrides) -> dict:
    """One synthetic platform evidence record carrying exactly the six frozen required fields,
    live-marked and well-formed unless `overrides` degrades it."""
    record = {
        "evidence_record_id": _SYNTHETIC_RECORD_ID,
        "evidence_source_class": "EMS_PLATFORM_EVIDENCE",
        "source": _SYNTHETIC_PLATFORM_SOURCE,
        "acquisition_method": "DEMO1B_SYNTHETIC_RECORDED_RESPONSE",
        "recorded_at_utc": double.FIXED_RETRIEVED_AT_UTC,
        "content_sha256": _SYNTHETIC_DIGEST,
    }
    assert tuple(record) == acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS, sorted(record)
    record.update(overrides)
    return record


def _platform_envelope(*records: dict) -> dict:
    return {"records": tuple(records), "read_error": None}


def _assert_refused_with(result: dict, code: str) -> None:
    assert result["state"] == acquisition.ACQUISITION_STATE_REFUSED, result["state"]
    assert result["primary_reason"] == code, (result["primary_reason"], result["reasons"])
    assert result["records"] == (), result["records"]


# ---------------------------------------------------------------------------------------------
# 1. The composed happy path over the recorded corpus
# ---------------------------------------------------------------------------------------------


def test_recorded_live_seams_acquire_both_classes() -> None:
    seams = _real_live_seams()
    result = acquisition.acquire_live_evidence(**seams)

    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED
    assert result["primary_reason"] is None
    assert result["module"] == acquisition.MODULE_NAME
    assert result["mode"] == acquisition.MODE

    records = result["records"]
    assert [record["evidence_record_id"] for record in records] == ["EV-0001", "EV-1001", "EV-1002"]
    for record in records:
        assert record["source"].startswith(acquisition.LIVE_SOURCE_PREFIX)

    assert result["acquired_classes"] == acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
    assert result["missing_paths"] == ("docs/SECURITY.md",)


# ---------------------------------------------------------------------------------------------
# 2. The declared codes are derived from the enforced chain
# ---------------------------------------------------------------------------------------------


def test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain() -> None:
    assert acquisition.ACQUISITION_REFUSAL_CODES == tuple(
        code for code, _predicate in acquisition._ACQUISITION_CHECKS
    )
    assert acquisition.ACQUISITION_REFUSAL_CODES == _EXPECTED_ACQUISITION_CODES
    assert len(set(acquisition.ACQUISITION_REFUSAL_CODES)) == 10
    for code, predicate_name in acquisition._ACQUISITION_CHECKS:
        assert getattr(acquisition, code) == code
        assert callable(getattr(acquisition, predicate_name))

    assert acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES == (
        "EMS_REPOSITORY_EVIDENCE",
        "EMS_PLATFORM_EVIDENCE",
    )


# ---------------------------------------------------------------------------------------------
# 3. One driving case per declared refusal code
# ---------------------------------------------------------------------------------------------


def _drive_target_not_resolved() -> dict:
    seams = _seams_with(
        target_provider=_stub_seam(
            {
                "refusal": "TARGET_SHA_TOO_SHORT",
                "repository_name": "RiskMVP",
                "commit_sha": double.COMMIT_SHA,
            }
        )
    )
    return acquisition.acquire_live_evidence(**seams)


def _drive_profile_unusable() -> dict:
    seams = _seams_with(profile_provider=_stub_seam({"schema_version": "1.0.0"}))
    return acquisition.acquire_live_evidence(**seams)


def _drive_repository_provider_unavailable() -> dict:
    seams = _seams_with(
        repository_evidence_provider=_stub_seam(["not", "an", "envelope"])
    )
    return acquisition.acquire_live_evidence(**seams)


def _drive_platform_provider_unavailable() -> dict:
    seams = _seams_with(platform_evidence_provider=_stub_seam(["not", "an", "envelope"]))
    return acquisition.acquire_live_evidence(**seams)


def _drive_repository_commit_mismatch() -> dict:
    mismatched_commit = "b" * 40
    seams = _seams_with(
        repository_evidence_provider=_stub_seam(
            {
                "records": (),
                "missing_paths": (),
                "read_error": None,
                "commit_sha": mismatched_commit,
            }
        )
    )
    return acquisition.acquire_live_evidence(**seams)


def _drive_nothing_acquired() -> dict:
    seams = _seams_with(
        repository_evidence_provider=_stub_seam(
            {
                "records": (),
                "missing_paths": _ACQUISITION_PATHS,
                "read_error": None,
                "commit_sha": double.COMMIT_SHA,
            }
        ),
        platform_evidence_provider=_stub_seam({"records": (), "read_error": None}),
    )
    return acquisition.acquire_live_evidence(**seams)


def _drive_record_not_live_marked() -> dict:
    unmarked = _well_formed_live_record(source="not_live_marked:platform/synthetic")
    seams = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(unmarked)))
    return acquisition.acquire_live_evidence(**seams)


def _drive_record_malformed() -> dict:
    field = "recorded_at_utc"
    assert field in acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS
    record = _well_formed_live_record()
    del record[field]
    seams = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(record)))
    return acquisition.acquire_live_evidence(**seams)


def _drive_record_class_out_of_scope() -> dict:
    out_of_scope = _well_formed_live_record(evidence_source_class=_OUT_OF_SCOPE_RECORD_CLASS)
    seams = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(out_of_scope)))
    return acquisition.acquire_live_evidence(**seams)


def _drive_record_id_not_unique() -> dict:
    first = _well_formed_live_record()
    second = _well_formed_live_record(source=_SECOND_SYNTHETIC_PLATFORM_SOURCE)
    assert second["evidence_record_id"] == first["evidence_record_id"]
    seams = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(first, second)))
    return acquisition.acquire_live_evidence(**seams)


_CODE_DRIVERS: Final[dict[str, tuple[str, object]]] = {
    "target_not_resolved": (
        acquisition.EVIDENCE_TARGET_NOT_RESOLVED,
        _drive_target_not_resolved,
    ),
    "profile_unusable": (acquisition.EVIDENCE_PROFILE_UNUSABLE, _drive_profile_unusable),
    "repository_provider_unavailable": (
        acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
        _drive_repository_provider_unavailable,
    ),
    "platform_provider_unavailable": (
        acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE,
        _drive_platform_provider_unavailable,
    ),
    "repository_commit_mismatch": (
        acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH,
        _drive_repository_commit_mismatch,
    ),
    "nothing_acquired": (acquisition.EVIDENCE_NOTHING_ACQUIRED, _drive_nothing_acquired),
    "record_not_live_marked": (
        acquisition.EVIDENCE_RECORD_NOT_LIVE_MARKED,
        _drive_record_not_live_marked,
    ),
    "record_malformed": (acquisition.EVIDENCE_RECORD_MALFORMED, _drive_record_malformed),
    "record_class_out_of_scope": (
        acquisition.EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE,
        _drive_record_class_out_of_scope,
    ),
    "record_id_not_unique": (
        acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE,
        _drive_record_id_not_unique,
    ),
}

assert list(_CODE_DRIVERS) == [
    "target_not_resolved",
    "profile_unusable",
    "repository_provider_unavailable",
    "platform_provider_unavailable",
    "repository_commit_mismatch",
    "nothing_acquired",
    "record_not_live_marked",
    "record_malformed",
    "record_class_out_of_scope",
    "record_id_not_unique",
]


@pytest.mark.parametrize("case_id", list(_CODE_DRIVERS))
def test_each_refusal_code_is_load_bearing(case_id: str) -> None:
    code, driver = _CODE_DRIVERS[case_id]
    _assert_refused_with(driver(), code)


# ---------------------------------------------------------------------------------------------
# 4. The live marker, both edge shapes
# ---------------------------------------------------------------------------------------------


def test_a_fixture_marked_record_is_refused_as_not_live_marked() -> None:
    fixture_marked = _well_formed_live_record(source="fixture:RiskMVP/README.md")
    seams = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(fixture_marked)))
    result = acquisition.acquire_live_evidence(**seams)
    _assert_refused_with(result, acquisition.EVIDENCE_RECORD_NOT_LIVE_MARKED)

    exact_prefix = _well_formed_live_record(source=acquisition.LIVE_SOURCE_PREFIX)
    seams2 = _seams_with(platform_evidence_provider=_stub_seam(_platform_envelope(exact_prefix)))
    result2 = acquisition.acquire_live_evidence(**seams2)
    _assert_refused_with(result2, acquisition.EVIDENCE_RECORD_NOT_LIVE_MARKED)


# ---------------------------------------------------------------------------------------------
# 5. Call discipline
# ---------------------------------------------------------------------------------------------


def test_the_seams_are_each_called_exactly_once() -> None:
    seams = _real_live_seams()
    counts: dict[str, int] = {name: 0 for name in seams}

    def _counting(name: str, seam):
        def _wrapped() -> object:
            counts[name] += 1
            return seam()

        return _wrapped

    wrapped = {name: _counting(name, seam) for name, seam in seams.items()}
    result = acquisition.acquire_live_evidence(**wrapped)

    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED
    assert counts == {name: 1 for name in seams}


def test_no_seam_exception_or_non_dict_answer_escapes() -> None:
    def _raiser() -> dict:
        raise RuntimeError("the degraded seam could not answer")

    expected_by_seam = {
        "profile_provider": acquisition.EVIDENCE_PROFILE_UNUSABLE,
        "target_provider": acquisition.EVIDENCE_TARGET_NOT_RESOLVED,
        "repository_evidence_provider": acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
        "platform_evidence_provider": acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE,
    }

    for name, expected_code in expected_by_seam.items():
        result = acquisition.acquire_live_evidence(**_seams_with(**{name: _raiser}))
        assert isinstance(result, dict)
        _assert_refused_with(result, expected_code)

    for name, expected_code in expected_by_seam.items():
        result = acquisition.acquire_live_evidence(
            **_seams_with(**{name: _stub_seam(["not", "a", "dict"])})
        )
        assert isinstance(result, dict)
        _assert_refused_with(result, expected_code)


# ---------------------------------------------------------------------------------------------
# 6. A provider read error is a governed stop, never absence (TRANSPORT-05)
# ---------------------------------------------------------------------------------------------


def test_a_provider_read_error_is_a_governed_stop_never_absence() -> None:
    override_url = transport.blob_url(blob_sha=double.README_BLOB_SHA)
    override_reply = transport.RawReply(
        status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
    )
    fetch = double.RecordedFetch(overrides={override_url: override_reply})
    degraded_repository_provider = repo_provider.LiveRepositoryEvidenceSource(
        fetch=fetch, commit_sha=double.COMMIT_SHA, acquisition_paths=("README.md",)
    )
    seams = _seams_with(repository_evidence_provider=degraded_repository_provider)
    result = acquisition.acquire_live_evidence(**seams)

    _assert_refused_with(result, acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE)
    assert result["state"] == acquisition.ACQUISITION_STATE_REFUSED


# ---------------------------------------------------------------------------------------------
# 7. Result shape and state tokens agree with the fixture orchestrator's own consumers
# ---------------------------------------------------------------------------------------------


def test_the_result_keys_and_state_tokens_match_the_demo1a_consumers() -> None:
    result = acquisition.acquire_live_evidence(**_real_live_seams())
    assert set(result) == _RESULT_KEYS
    assert len(_RESULT_KEYS) == 14

    assert acquisition.ACQUISITION_STATE_ACQUIRED == demo1a_acquisition.ACQUISITION_STATE_ACQUIRED
    assert acquisition.ACQUISITION_STATE_REFUSED == demo1a_acquisition.ACQUISITION_STATE_REFUSED
    assert (
        acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
        == demo1a_acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
    )
    assert (
        acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS
        == demo1a_acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS
    )


# ---------------------------------------------------------------------------------------------
# 8. The demo1a collectors consume the live result unchanged
# ---------------------------------------------------------------------------------------------


def test_the_demo1a_collectors_consume_the_live_result_unchanged() -> None:
    result = acquisition.acquire_live_evidence(**_real_live_seams())
    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED

    profile = _approved_profile()
    entries_by_control = {control["control_id"]: control for control in profile["controls"]}

    for control_id, collector_id, _evaluator_id in collectors.CONTROL_BINDINGS:
        function_name = collectors._collector_function_name(collector_id)
        collector_function = getattr(collectors, function_name)
        profile_entry = entries_by_control.get(control_id)
        bundle = collector_function(result, profile_entry)

        assert bundle["binding_problem"] is None, (control_id, bundle["binding_problem"])
        if bundle["evidence_source_class"] == "EMS_REPOSITORY_EVIDENCE":
            assert {record["evidence_record_id"] for record in bundle["records"]} == {"EV-0001"}
        elif bundle["evidence_source_class"] == "EMS_PLATFORM_EVIDENCE":
            assert {record["evidence_record_id"] for record in bundle["records"]} == {
                "EV-1001",
                "EV-1002",
            }


# ---------------------------------------------------------------------------------------------
# 9. Every seam's call signature is zero-argument
# ---------------------------------------------------------------------------------------------


def test_every_acquisition_seam_call_signature_is_zero_argument() -> None:
    seams = (
        acquisition.ProfileProvider,
        acquisition.TargetProvider,
        acquisition.RepositoryEvidenceProvider,
        acquisition.PlatformEvidenceProvider,
    )
    assert len(seams) == 4
    for seam in seams:
        parameters = tuple(inspect.signature(seam.__call__).parameters)
        assert parameters == ("self",), (seam.__name__, parameters)


# ---------------------------------------------------------------------------------------------
# 10. Every declared capability control names a gate that exists
# ---------------------------------------------------------------------------------------------


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    assert acquisition.CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in acquisition.CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(acquisition, capability.split(".")[0]), capability
