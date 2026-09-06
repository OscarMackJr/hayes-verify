import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _provenance() -> dict:
    return {
        "collector": "aa4_github_app_launcher",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-28T00:00:00+00:00",
        "command_or_method": "static_binding_check",
    }


def _ready_static_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "module": "aa4_github_app_launcher",
        "mode": "STATIC",
        "state": "READY_STATIC",
        "reasons": [],
        "primary_reason": None,
        "checks": [
            {"check": "identity", "verdict": "PASS", "reason_codes": []},
            {"check": "scope", "verdict": "PASS", "reason_codes": []},
            {"check": "permissions", "verdict": "PASS", "reason_codes": []},
            {"check": "credential", "verdict": "PASS", "reason_codes": []},
        ],
        "provenance": _provenance(),
        "detail": {},
    }


def _blocked_dpapi_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "module": "aa4_github_app_launcher",
        "mode": "STATIC",
        "state": "BLOCKED",
        "reasons": [
            {
                "code": "LAUNCH_CREDENTIAL_PROVISIONING_FAILED",
                "message": (
                    "Credential provider reported the DPAPI secure-edit helper is unavailable."
                ),
                "detail": {
                    "provider_failure_code": "0x8009000B",
                    "recognized_failure": True,
                },
            }
        ],
        "primary_reason": "LAUNCH_CREDENTIAL_PROVISIONING_FAILED",
        "checks": [
            {"check": "identity", "verdict": "PASS", "reason_codes": []},
            {"check": "scope", "verdict": "PASS", "reason_codes": []},
            {"check": "permissions", "verdict": "PASS", "reason_codes": []},
            {
                "check": "credential",
                "verdict": "FAIL",
                "reason_codes": ["LAUNCH_CREDENTIAL_PROVISIONING_FAILED"],
            },
        ],
        "provenance": _provenance(),
        "detail": {},
    }


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_ready_static_record_validates():
    Draft202012Validator(_schema()).validate(_ready_static_record())


def test_blocked_dpapi_record_validates():
    Draft202012Validator(_schema()).validate(_blocked_dpapi_record())


def _mutate_ready_static_carries_reason(record: dict) -> dict:
    record["reasons"] = [{"code": "LAUNCH_STRAY_REASON", "message": "should not be here"}]
    return record


def _mutate_blocked_with_no_reason(record: dict) -> dict:
    record["reasons"] = []
    return record


def _mutate_mode_live(record: dict) -> dict:
    record["mode"] = "LIVE"
    return record


def _mutate_stray_token_key(record: dict) -> dict:
    record["token"] = "STRAY-TOKEN-SHOULD-NOT-BE-HERE"
    return record


def _mutate_state_ready(record: dict) -> dict:
    record["state"] = "READY"
    return record


@pytest.mark.parametrize(
    ("builder", "mutate", "expected_match"),
    [
        (_ready_static_record, _mutate_ready_static_carries_reason, "is expected to be empty"),
        (_blocked_dpapi_record, _mutate_blocked_with_no_reason, "should be non-empty"),
        (_ready_static_record, _mutate_mode_live, "'STATIC' was expected"),
        (_ready_static_record, _mutate_stray_token_key, "Additional properties are not allowed"),
        (_ready_static_record, _mutate_state_ready, "is not one of"),
    ],
)
def test_schema_rejects_malformed_record(builder, mutate, expected_match):
    record = mutate(copy.deepcopy(builder()))
    with pytest.raises(ValidationError, match=expected_match):
        Draft202012Validator(_schema()).validate(record)


def test_schema_rejects_unlisted_provenance_key():
    record = copy.deepcopy(_ready_static_record())
    record["provenance"]["repository_path_or_url"] = "C:/repo"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)


def test_phase_two_check_names_validate():
    phase_two_check_names = [
        "tuple_reconstruction",
        "revision_match",
        "request_method",
        "identity_collision",
    ]
    schema = _schema()
    assert set(phase_two_check_names) <= set(
        schema["$defs"]["check"]["properties"]["check"]["enum"]
    )

    record = {
        "schema_version": "1.0.0",
        "module": "aa4_live_runtime",
        "mode": "STATIC",
        "state": "READY_STATIC",
        "reasons": [],
        "primary_reason": None,
        "checks": [
            {"check": name, "verdict": "PASS", "reason_codes": []}
            for name in phase_two_check_names
        ],
        "provenance": {
            "collector": None,
            "collector_version": None,
            "repository_commit_sha": None,
            "collected_at_utc": None,
            "command_or_method": None,
        },
        "detail": {},
    }
    Draft202012Validator(schema).validate(record)


def test_phase_three_check_names_validate():
    phase_three_check_names = [
        "authorization",
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    ]
    schema = _schema()
    assert set(phase_three_check_names) <= set(
        schema["$defs"]["check"]["properties"]["check"]["enum"]
    )

    record = {
        "schema_version": "1.0.0",
        "module": "aa4_real_evidence",
        "mode": "STATIC",
        "state": "READY_STATIC",
        "reasons": [],
        "primary_reason": None,
        "checks": [
            {"check": name, "verdict": "PASS", "reason_codes": []}
            for name in phase_three_check_names
        ],
        "provenance": _provenance(),
        "detail": {},
    }
    Draft202012Validator(schema).validate(record)


def test_phase_one_to_three_check_names_survive_the_phase_four_widening():
    """Formerly test_phase_three_check_enum_is_exactly_thirteen_values.

    That name asserted the enum equals exactly thirteen values. An equality assertion
    cannot survive a widening — it was rewritten in the same commit as the Phase 4
    widening (thirteen to eighteen values) into subset assertions per prior phase, plus
    an in-order pin on the first thirteen entries so a re-ordering of the pre-existing
    values is still a named failure even though the length pin has moved. The new
    full-length pin on all eighteen values now lives in
    test_phase_four_check_enum_is_exactly_eighteen_values.
    """
    schema = _schema()
    enum = schema["$defs"]["check"]["properties"]["check"]["enum"]

    assert enum[:13] == [
        "identity",
        "scope",
        "permissions",
        "credential",
        "tuple_reconstruction",
        "revision_match",
        "request_method",
        "identity_collision",
        "authorization",
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    ]

    phase_one_check_names = ["identity", "scope", "permissions", "credential"]
    phase_two_check_names = [
        "tuple_reconstruction",
        "revision_match",
        "request_method",
        "identity_collision",
    ]
    phase_three_check_names = [
        "authorization",
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    ]
    assert set(phase_one_check_names) <= set(enum)
    assert set(phase_two_check_names) <= set(enum)
    assert set(phase_three_check_names) <= set(enum)


def test_phase_four_check_names_validate():
    phase_four_check_names = [
        "underlying_results",
        "run_authorization",
        "result_aggregation",
        "record_conformance",
        "record_persistence",
    ]
    schema = _schema()
    assert set(phase_four_check_names) <= set(
        schema["$defs"]["check"]["properties"]["check"]["enum"]
    )

    record = {
        "schema_version": "1.0.0",
        "module": "aa4_run_orchestration",
        "mode": "STATIC",
        "state": "READY_STATIC",
        "reasons": [],
        "primary_reason": None,
        "checks": [
            {"check": name, "verdict": "PASS", "reason_codes": []}
            for name in phase_four_check_names
        ],
        "provenance": _provenance(),
        "detail": {},
    }
    Draft202012Validator(schema).validate(record)


def test_phase_four_check_enum_is_exactly_eighteen_values():
    """Pins the full ordered enum after the Phase 4 widening.

    This is the successor to the equality assertion Task 1 retired from
    test_phase_three_check_enum_is_exactly_thirteen_values: an exact, in-order pin makes an
    accidental re-ordering or a silent later widening a named failure rather than a diff nobody
    reads. By construction, this is the assertion a Phase 5 or Phase 6 widening will have to
    rewrite in the same commit as its own widening — the established discipline this project has
    followed across three widenings (d81c3ea51e, 85c5796f8d, plan 03-01, and now this one).
    """
    schema = _schema()
    enum = schema["$defs"]["check"]["properties"]["check"]["enum"]
    assert enum == [
        "identity",
        "scope",
        "permissions",
        "credential",
        "tuple_reconstruction",
        "revision_match",
        "request_method",
        "identity_collision",
        "authorization",
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
        "underlying_results",
        "run_authorization",
        "result_aggregation",
        "record_conformance",
        "record_persistence",
    ]
