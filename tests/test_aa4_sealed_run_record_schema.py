import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SEALED_RECORD_SCHEMA = REPO_ROOT / "schemas" / "aa4_sealed_run_record.schema.json"


def _schema() -> dict:
    return json.loads(SEALED_RECORD_SCHEMA.read_text(encoding="utf-8-sig"))


def _authorization() -> dict:
    return {
        "authorization_id": "AA4-BLUTO-ONE-RUN-002",
        "window_start_utc": "2026-01-01T00:00:00+00:00",
        "window_end_utc": "2026-01-02T00:00:00+00:00",
        "consumed": False,
        "status": "expired",
        "record_kind": "AUTHORIZATION_OF_RECORD",
    }


def _underlying_results() -> list:
    return [
        {
            "source_module": "aa4_github_app_launcher",
            "classification": "UNRESOLVED",
            "primary_reason": None,
        },
        {
            "source_module": "aa4_live_runtime",
            "classification": "UNRESOLVED",
            "primary_reason": None,
        },
        {
            "source_module": "aa4_real_evidence",
            "classification": "FAIL",
            "primary_reason": "ORCH_EVIDENCE_BLOCKED",
        },
    ]


def _gate_trail() -> list:
    return [
        {"gate": "underlying_results", "outcome": "PASSED", "unmet_prerequisite": None},
        {
            "gate": "run_authorization",
            "outcome": "STOPPED",
            "unmet_prerequisite": "authorization_active",
        },
        {"gate": "result_aggregation", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
        {"gate": "record_conformance", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
        {"gate": "record_persistence", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
    ]


def _sealed_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "record_kind": "SEALED_RUN_RECORD",
        "run_id": "AA4-RUN-FIXTURE-20260829T000000",
        "sealed_at_utc": "2026-08-29T00:00:00+00:00",
        "execution_state": "EXECUTION_BLOCKED",
        "result_state": "UNRESOLVED",
        "aggregate_underlying_result": "FAIL",
        "primary_reason": "ORCH_AUTHORIZATION_EXPIRED",
        "reason_codes": ["ORCH_AUTHORIZATION_EXPIRED"],
        "authorization": _authorization(),
        "underlying_results": _underlying_results(),
        "gate_trail": _gate_trail(),
    }


def test_sealed_run_record_schema_is_self_valid():
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False


def test_a_complete_sealed_record_validates():
    """The positive-reach control for the whole file.

    Without this, every rejection test below could be passing because the schema
    rejects everything, not because it rejects the one thing each test names.
    """
    assert list(Draft202012Validator(_schema()).iter_errors(_sealed_record())) == []


def test_schema_rejects_an_unlisted_top_level_key():
    record = copy.deepcopy(_sealed_record())
    record["promotion_state"] = "PROMOTED"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)


def test_execution_state_and_result_state_enums_are_disjoint():
    """ORCH-02, D4-10 layer one."""
    schema = _schema()
    execution_enum = set(schema["properties"]["execution_state"]["enum"])
    result_enum = set(schema["properties"]["result_state"]["enum"])

    # Second arm: disjointness cannot be satisfied vacuously by an empty set.
    assert execution_enum, "execution_state enum must not be empty"
    assert result_enum, "result_state enum must not be empty"

    assert execution_enum & result_enum == set()

    # Mandatory inline synthetic control: proves the assertion above is capable
    # of failing, by adding one shared probe member to each synthetic set.
    probe = "SHARED_PROBE_VALUE"
    synthetic_execution = execution_enum | {probe}
    synthetic_result = result_enum | {probe}
    assert synthetic_execution & synthetic_result == {probe}


@pytest.mark.parametrize("bad_value", ["PASS", "FAIL", "WARNING", "EXECUTION_BLOCKED"])
def test_result_state_rejects_pass(bad_value):
    """ORCH-04, D4-13 layer two.

    The EXECUTION_BLOCKED-shaped case matters as much as PASS: it proves the
    result field cannot silently take the execution field's value, which is the
    substitution ORCH-02 exists to prevent.
    """
    record = copy.deepcopy(_sealed_record())
    record["result_state"] = bad_value
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_schema()).validate(record)


def test_result_state_accepts_unresolved():
    """Reach control for test_result_state_rejects_pass."""
    record = copy.deepcopy(_sealed_record())
    record["result_state"] = "UNRESOLVED"
    Draft202012Validator(_schema()).validate(record)


def test_aggregate_underlying_result_has_no_pass_member():
    """The independent structural refusal that holds even if plan 04-05's
    aggregation is later changed."""
    schema = _schema()
    enum = schema["properties"]["aggregate_underlying_result"]["enum"]
    assert "PASS" not in enum

    record = copy.deepcopy(_sealed_record())
    record["aggregate_underlying_result"] = "PASS"
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(schema).validate(record)


@pytest.mark.parametrize("legit_value", ["UNRESOLVED", "EXECUTION_BLOCKED", "FAIL"])
def test_aggregate_underlying_result_accepts_its_legitimate_values(legit_value):
    """Reach control: each of the three legitimate values validates."""
    record = copy.deepcopy(_sealed_record())
    record["aggregate_underlying_result"] = legit_value
    Draft202012Validator(_schema()).validate(record)


def test_underlying_result_classification_can_express_pass():
    """The counterpart that keeps the file honest.

    This is the schema-level half of D4-13's positive control -- PASS must be
    reachable somewhere for its absence elsewhere to mean anything, and a schema
    in which no field could ever carry PASS would make ORCH-04 unfalsifiable
    (04-RESEARCH.md §K).
    """
    schema = _schema()
    classification_enum = schema["$defs"]["underlying_result"]["properties"]["classification"][
        "enum"
    ]
    assert "PASS" in classification_enum

    record = copy.deepcopy(_sealed_record())
    record["underlying_results"] = [
        {
            "source_module": "aa4_github_app_launcher",
            "classification": "PASS",
            "primary_reason": None,
        },
        {"source_module": "aa4_live_runtime", "classification": "PASS", "primary_reason": None},
        {"source_module": "aa4_real_evidence", "classification": "PASS", "primary_reason": None},
    ]
    Draft202012Validator(schema).validate(record)


@pytest.mark.parametrize(
    "field", ["authorization_id", "window_start_utc", "window_end_utc", "consumed"]
)
def test_authorization_metadata_fields_are_required(field):
    """ORCH-03."""
    record = copy.deepcopy(_sealed_record())
    del record["authorization"][field]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize(
    "field", ["authorization_id", "window_start_utc", "window_end_utc", "consumed"]
)
def test_authorization_metadata_fields_accept_explicit_null(field):
    """The distinct second half of ORCH-03: absent (malformed) and explicitly
    null (verified-unknown) stay distinguishable -- the D-11 discriminator this
    repository has used since Phase 3."""
    record = copy.deepcopy(_sealed_record())
    record["authorization"][field] = None
    Draft202012Validator(_schema()).validate(record)


def test_record_kind_is_required_and_const_pinned():
    """D4-14."""
    record = copy.deepcopy(_sealed_record())
    del record["record_kind"]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize(
    "bad_value", ["FIXTURE_NOT_A_REAL_GRANT", "WAVE2D_EVALUATION_RESULT"]
)
def test_record_kind_rejects_other_record_kinds(bad_value):
    record = copy.deepcopy(_sealed_record())
    record["record_kind"] = bad_value
    with pytest.raises(ValidationError, match="was expected"):
        Draft202012Validator(_schema()).validate(record)


def test_record_kind_accepts_sealed_run_record():
    """Reach control for the record_kind const pin."""
    record = copy.deepcopy(_sealed_record())
    record["record_kind"] = "SEALED_RUN_RECORD"
    Draft202012Validator(_schema()).validate(record)


def test_gate_trail_rejects_four_entries():
    """ORCH-06, D4-11."""
    record = copy.deepcopy(_sealed_record())
    record["gate_trail"] = record["gate_trail"][:4]
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(_schema()).validate(record)


def test_gate_trail_can_express_not_reached_on_trailing_gates():
    record = copy.deepcopy(_sealed_record())
    record["gate_trail"][-1]["outcome"] = "NOT_REACHED"
    record["gate_trail"][-2]["outcome"] = "NOT_REACHED"
    Draft202012Validator(_schema()).validate(record)


def test_gate_trail_entry_missing_unmet_prerequisite_is_rejected():
    record = copy.deepcopy(_sealed_record())
    del record["gate_trail"][0]["unmet_prerequisite"]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(_schema()).validate(record)


def test_gate_trail_entry_rejects_unlisted_outcome():
    record = copy.deepcopy(_sealed_record())
    record["gate_trail"][0]["outcome"] = "SKIPPED"
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_schema()).validate(record)


def test_underlying_results_is_pinned_at_exactly_three():
    """D4-07. The required set cannot be narrowed by dropping an entry."""
    short_record = copy.deepcopy(_sealed_record())
    short_record["underlying_results"] = short_record["underlying_results"][:2]
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(_schema()).validate(short_record)

    long_record = copy.deepcopy(_sealed_record())
    long_record["underlying_results"].append(
        {
            "source_module": "aa4_real_evidence",
            "classification": "PASS",
            "primary_reason": None,
        }
    )
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(_schema()).validate(long_record)


def test_underlying_results_accepts_exactly_three_entries():
    """Reach control for test_underlying_results_is_pinned_at_exactly_three."""
    record = copy.deepcopy(_sealed_record())
    assert len(record["underlying_results"]) == 3
    Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize(
    "bad_run_id",
    ["AA4-RUN-../escape", "AA4-RUN-a/b", "AA4-RUN-a\\b", "NOT-A-RUN-ID"],
)
def test_run_id_pattern_refuses_path_separators(bad_run_id):
    """The schema half of the sink's path-containment defence (plan 04-04
    builds the runtime half)."""
    record = copy.deepcopy(_sealed_record())
    record["run_id"] = bad_run_id
    with pytest.raises(ValidationError, match="does not match"):
        Draft202012Validator(_schema()).validate(record)


def test_run_id_pattern_accepts_a_well_formed_id():
    """Reach control for test_run_id_pattern_refuses_path_separators."""
    record = copy.deepcopy(_sealed_record())
    record["run_id"] = "AA4-RUN-AA4-BLUTO-ONE-RUN-002-20260829T000000"
    Draft202012Validator(_schema()).validate(record)


def test_validator_loads_the_committed_schema():
    """The generalized `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`
    idiom (04-RESEARCH.md §B): the sealed-record schema is new and self-owned, so freeze-pinning
    against a frozen bundle digest does not transfer -- "the loader reads the one committed copy
    and no parallel copy exists" is the equivalent proof.
    """
    from hayes_verify import aa4_run_record_sink

    loader_path = aa4_run_record_sink.SCHEMA_DIR / aa4_run_record_sink.SEALED_RECORD_SCHEMA_NAME
    assert loader_path.resolve() == SEALED_RECORD_SCHEMA.resolve()

    loaded_schema = json.loads(loader_path.read_bytes().decode("utf-8-sig"))
    assert loaded_schema["$id"] == _schema()["$id"]

    search_dirs = ("schemas", "src", "contracts", "tests")
    ignored_dirs = {"__pycache__", ".pytest-temp", ".venv", ".git"}
    matches: list[Path] = []
    visited_any_file = False
    for directory in search_dirs:
        base = REPO_ROOT / directory
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            if any(part in ignored_dirs for part in path.parts):
                continue
            visited_any_file = True
            if path.name == aa4_run_record_sink.SEALED_RECORD_SCHEMA_NAME:
                matches.append(path)

    # Non-vacuity: the sweep must have visited at least one real file, so an empty walk cannot
    # satisfy the uniqueness claim below.
    assert visited_any_file, "the tree sweep visited no files -- the uniqueness claim is vacuous"
    assert len(matches) == 1, f"expected exactly one committed schema copy, found: {matches}"
