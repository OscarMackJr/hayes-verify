"""Negative controls proving `demo0_summary.schema.json`'s structural constraints actually fire --
CLAUDE.md's own rule that a structural constraint is only a mitigation "with the negative control
that proves rejection fires" (Phase 19 plan 19-01 Task 2, D19-12, D19-13, T-19-01, T-19-03).

Mirrors `tests/test_demo0_runtime_gap_matrix_schema.py`'s per-constraint-negative-control shape:
the schema is loaded once at module level via `demo0_summary.SCHEMA_PATH`, `Draft202012Validator.
check_schema` runs at import time so a malformed schema fails at collection rather than inside a
test, and the committed artifact (`generated/demo/demo_0_summary.json`) is the base record every
negative control mutates by exactly one targeted change via `copy.deepcopy` -- never a hand-typed
fixture -- so a passing test proves the SCHEMA rejects the mutation, not that a hand-built fixture
was already invalid.
"""

from __future__ import annotations

import copy
import json

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_summary as m


def _schema() -> dict:
    return json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))


Draft202012Validator.check_schema(_schema())


def _committed_record() -> dict:
    return json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))


_BASE_RECORD: dict = _committed_record()
_SCHEMA: dict = _schema()

# The spec section 13 "at minimum" key set (§ 13's own JSON template), fourteen keys exactly.
_SECTION_THIRTEEN_KEYS: tuple[str, ...] = (
    "demo_profile_status",
    "ems_commit",
    "hayes_verify_commit",
    "control_population",
    "machine_ready_count",
    "demo_eligible_count",
    "demo_eligible_control_ids",
    "human_review_control_ids",
    "unsupported_for_demo",
    "reusable_aa4_components",
    "runtime_gaps_to_close",
    "generic_cli_demo_ready",
    "external_target_class",
    "next_specifications",
)
assert len(_SECTION_THIRTEEN_KEYS) == 14, len(_SECTION_THIRTEEN_KEYS)


def test_the_committed_summary_validates_against_the_schema() -> None:
    """The positive control -- without it, every rejection test below could be passing because
    the schema rejects everything, not because it rejects the one thing each test names."""
    assert list(Draft202012Validator(_SCHEMA).iter_errors(_BASE_RECORD)) == []


def test_an_unknown_key_is_rejected_at_the_root() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["surprise"] = 1
    with pytest.raises(ValidationError, match="surprise"):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_ruling_key_is_rejected_at_the_root() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["ruling"] = "approved"
    with pytest.raises(ValidationError, match="ruling"):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_ruling_key_is_rejected_in_the_next_gate_record() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["next_gate_record"]["ruling"] = "approved"
    with pytest.raises(ValidationError, match="ruling"):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_ruling_key_is_rejected_in_the_prepared_recommendation() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["next_gate_record"]["RECOMMENDATION_PREPARED"]["ruling"] = "approved"
    with pytest.raises(ValidationError, match="ruling"):
        Draft202012Validator(_SCHEMA).validate(record)


def test_the_gate_state_cannot_claim_the_gate_was_performed() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["next_gate_record"]["gate_state"] = "PERFORMED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_the_recommendation_label_cannot_claim_performance() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["next_gate_record"]["RECOMMENDATION_PREPARED"]["label"] = "PERFORMED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


@pytest.mark.parametrize("key", _SECTION_THIRTEEN_KEYS, ids=_SECTION_THIRTEEN_KEYS)
def test_a_missing_section_thirteen_key_is_rejected(key: str) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    del record[key]
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_an_out_of_vocabulary_terminal_status_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["DEMO_0_STATUS"] = "PARTIALLY_READY"
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_blocking_reason_is_required_exactly_when_blocked() -> None:
    ready_record = copy.deepcopy(_BASE_RECORD)
    ready_record["DEMO_0_STATUS"] = "READY_FOR_SPECIFICATION"
    ready_record["BLOCKING_REASON"] = "CONTROL_POPULATION_INCOMPLETE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(ready_record)

    blocked_record = copy.deepcopy(_BASE_RECORD)
    blocked_record["DEMO_0_STATUS"] = "BLOCKED"
    blocked_record["BLOCKING_REASON"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(blocked_record)


@pytest.mark.parametrize(
    "bad_value", [-1, True, "0", None], ids=["negative", "bool", "str", "null"]
)
def test_a_counter_accepts_only_a_non_negative_integer_or_unresolved(bad_value: object) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["SOURCE_CONTROL_SEMANTICS_CHANGED"] = bad_value
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


@pytest.mark.parametrize("good_value", [0, 3, "UNRESOLVED"], ids=["zero", "positive", "unresolved"])
def test_a_counter_accepts_zero_positive_and_unresolved(good_value: object) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["LIVE_ASSESSMENTS_EXECUTED"] = good_value
    for evidence in record["reconciliation_evidence"]["counter_evidence"]:
        if evidence["counter"] == "LIVE_ASSESSMENTS_EXECUTED":
            evidence["value"] = good_value
    assert list(Draft202012Validator(_SCHEMA).iter_errors(record)) == []


def test_a_review_item_subject_outside_the_declared_vocabulary_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["next_gate_record"]["RECOMMENDATION_PREPARED"]["review_items"][0]["subject"] = (
        "SOMETHING_ELSE"
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_provenance_entry_with_an_unknown_source_kind_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["reconciliation_evidence"]["key_provenance"][0]["source_kind"] = "MADE_UP"
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_derived_figure_outside_the_declared_members_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["reconciliation_evidence"]["derived_figures"]["surprise"] = 1
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_departure_entry_is_the_structured_key_statement_shape() -> None:
    """Plan 19-04 widened `departures` from an array of bare strings to an array of
    `{"key", "statement"}` objects (the shape the task's own action text and acceptance command
    require -- `x["key"]` on a bare string would raise `TypeError`, not merely fail validation).
    The committed record already carries at least one entry (the `subprocess_route` departure);
    this asserts the schema's own positive shape, complementing the negative controls below."""
    assert _BASE_RECORD["reconciliation_evidence"]["departures"]
    for entry in _BASE_RECORD["reconciliation_evidence"]["departures"]:
        assert set(entry) == {"key", "statement"}


def test_a_bare_string_departure_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["reconciliation_evidence"]["departures"] = ["a bare string is no longer valid"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_departure_entry_missing_statement_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["reconciliation_evidence"]["departures"] = [{"key": "subprocess_route"}]
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


def test_a_departure_entry_with_an_unknown_field_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["reconciliation_evidence"]["departures"] = [
        {"key": "subprocess_route", "statement": "x", "extra": "not allowed"}
    ]
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


