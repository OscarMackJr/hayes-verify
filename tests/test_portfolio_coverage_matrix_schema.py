"""Schema-tier negative controls for `schemas/portfolio_coverage_matrix.schema.json` (D9-04, Task
1 of plan 09-02).

Mirrors `tests/test_stream_portfolio_envelope_schema.py`'s own shape: one hand-built,
schema-conformant fixture per positive case, then one named negative control per constraint, each
asserting a `jsonschema.ValidationError` is genuinely raised -- CLAUDE.md's rule that a structural
constraint counts as a mitigation only with the negative control that proves rejection fires.

This file validates the matrix's own *shape*; it never imports
`src/hayes_verify/portfolio_coverage_matrix.py` and never calls `read_all_streams()` -- that is
Task 2's and Task 3's job respectively (`tests/test_portfolio_coverage_matrix.py`,
`tests/test_portfolio_purity.py::test_the_built_matrix_validates_against_its_own_schema`).
"""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "portfolio_coverage_matrix.schema.json"


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _cell(*, stream_id: str, declared_by: str, value: object) -> dict:
    return {"stream_id": stream_id, "declared_by": declared_by, "value": value}


def _identity_presence(**overrides: str) -> dict:
    base = {
        "target": "NOT_DECLARED",
        "authorization": "NOT_DECLARED",
        "reviewer": "NOT_DECLARED",
        "evidence": "NOT_DECLARED",
        "certification": "NOT_DECLARED",
    }
    base.update(overrides)
    return base


def _column(
    *,
    stream_id: str,
    declared_by: str,
    read_state: str,
    identity_presence: dict,
    citations_pinned: int,
    citations_resolved: int,
    recorded_entries: int,
    recorded_field_paths: list,
    reachable_from_ref: bool,
    is_ancestor_of_head: bool,
) -> dict:
    return {
        "stream_id": stream_id,
        "cells": {
            "read_state": _cell(stream_id=stream_id, declared_by=declared_by, value=read_state),
            "identity_presence": _cell(
                stream_id=stream_id, declared_by=declared_by, value=identity_presence
            ),
            "citations": _cell(
                stream_id=stream_id,
                declared_by=declared_by,
                value={"pinned": citations_pinned, "resolved": citations_resolved},
            ),
            "recorded_state": _cell(
                stream_id=stream_id,
                declared_by=declared_by,
                value={"entries": recorded_entries, "field_paths": recorded_field_paths},
            ),
            "anchor_durability": _cell(
                stream_id=stream_id,
                declared_by=declared_by,
                value={
                    "reachable_from_ref": reachable_from_ref,
                    "is_ancestor_of_head": is_ancestor_of_head,
                },
            ),
        },
    }


def _matrix() -> dict:
    """A hand-built, schema-conformant fixture. Measured today (per plan 09-02's own
    `<matrix_shape>` block): AA4 resolved/anchored/0 citations, Ruby resolved/unanchored/2
    citations, CPP3 resolved/unanchored/7 citations -- re-measured against the real build in
    `tests/test_portfolio_coverage_matrix.py`, not trusted here. This fixture exists only to prove
    the schema's own shape, never to assert what the real matrix contains."""
    return {
        "schema_version": "1.0.0",
        "matrix_kind": "portfolio_coverage_matrix",
        "streams": {
            "aa4": _column(
                stream_id="aa4",
                declared_by="stream_adapter_aa4",
                read_state="RESOLVED",
                identity_presence=_identity_presence(
                    target="DECLARED",
                    authorization="DECLARED",
                    reviewer="DECLARED_NULL",
                    evidence="NOT_DECLARED",
                    certification="DECLARED",
                ),
                citations_pinned=0,
                citations_resolved=0,
                recorded_entries=5,
                recorded_field_paths=[
                    "status",
                    "consumed",
                    "authorization_ledger.pinned_counters.executions",
                    "record_kind",
                    "gap_dispositions.sealed_blocked_record_persistence.disposition",
                ],
                reachable_from_ref=True,
                is_ancestor_of_head=True,
            ),
            "ruby": _column(
                stream_id="ruby",
                declared_by="stream_adapter_ruby",
                read_state="RESOLVED",
                identity_presence=_identity_presence(
                    evidence="DECLARED",
                    certification="DECLARED",
                ),
                citations_pinned=2,
                citations_resolved=2,
                recorded_entries=3,
                recorded_field_paths=["certification_id", "status", "result"],
                reachable_from_ref=False,
                is_ancestor_of_head=False,
            ),
            "cpp3": _column(
                stream_id="cpp3",
                declared_by="stream_adapter_cpp3",
                read_state="RESOLVED",
                identity_presence=_identity_presence(
                    authorization="DECLARED",
                    reviewer="DECLARED",
                    evidence="DECLARED",
                ),
                citations_pinned=7,
                citations_resolved=7,
                recorded_entries=7,
                recorded_field_paths=[
                    "artifact_type",
                    "status",
                    "accepted_aggregate_result.active_controls",
                    "accepted_aggregate_result.failure_count",
                    "accepted_aggregate_result.persistent_control_results",
                    "remaining_mandatory_cpp3_demonstration_gates",
                    "new_authority_granted",
                ],
                reachable_from_ref=False,
                is_ancestor_of_head=False,
            ),
        },
    }


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_matrix_fixture_validates():
    Draft202012Validator(_schema()).validate(_matrix())


def test_an_unknown_root_key_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["stray_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(matrix)


def test_an_unknown_cell_key_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["streams"]["aa4"]["cells"]["citations"]["value"]["stray"] = "nope"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(matrix)


def test_a_missing_cell_is_rejected():
    matrix = copy.deepcopy(_matrix())
    del matrix["streams"]["ruby"]["cells"]["recorded_state"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_a_presence_token_outside_the_three_states_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["streams"]["cpp3"]["cells"]["identity_presence"]["value"]["target"] = "MAYBE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_a_cell_declared_by_another_streams_module_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["streams"]["aa4"]["cells"]["read_state"]["declared_by"] = "stream_adapter_ruby"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_a_cell_carrying_another_streams_stream_id_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["streams"]["ruby"]["cells"]["citations"]["stream_id"] = "cpp3"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_a_drifted_matrix_schema_version_is_rejected():
    matrix = copy.deepcopy(_matrix())
    matrix["schema_version"] = "0.9.0"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_an_identity_presence_map_missing_one_of_the_five_labels_is_rejected():
    matrix = copy.deepcopy(_matrix())
    del matrix["streams"]["aa4"]["cells"]["identity_presence"]["value"]["evidence"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)
