"""Schema-tier negative controls for `schemas/portfolio_certification_outcome.schema.json` (D9-06,
Task 1 of plan 09-04).

Mirrors `tests/test_portfolio_coverage_matrix_schema.py`'s own shape: one hand-built,
schema-conformant fixture per positive case, then one named negative control per constraint, each
asserting a `jsonschema.ValidationError` is genuinely raised -- CLAUDE.md's rule that a structural
constraint counts as a mitigation only with the negative control that proves rejection fires.

This file validates the outcome's own *shape*; it never imports
`src/hayes_verify/portfolio_certification_gate.py` and never calls `evaluate_portfolio_
certification()` -- that is Task 2's and Task 3's job respectively
(`tests/test_portfolio_certification_gate.py`,
`tests/test_portfolio_purity.py::test_the_gate_outcome_validates_against_its_own_schema`).

This file is not swept by `tests/test_portfolio_phase_governance.py`'s D9-05 verdict-token absence
sweep -- that sweep is scoped to `src/hayes_verify/portfolio_*.py` and `schemas/portfolio_*.json`
only, never `tests/test_portfolio_*.py` -- so the negative controls below may spell an affirmative
verdict token literally, as a driven offender, without tripping it.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "portfolio_certification_outcome.schema.json"


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _refusal(*, stream_id: str, code: str) -> dict:
    return {"stream_id": stream_id, "code": code}


def _blocked_outcome() -> dict:
    """A hand-built, schema-conformant BLOCKED fixture, one refusal per stream -- the shape
    `tests/test_portfolio_certification_gate.py::test_the_gate_refuses_the_real_portfolio_today`
    proves the real gate produces today, re-measured there rather than trusted here."""
    return {
        "schema_version": "1.0.0",
        "outcome_kind": "portfolio_certification_outcome",
        "outcome": "BLOCKED",
        "refusals": [
            _refusal(stream_id="aa4", code="CERTIFICATION_STREAM_BLOCKED"),
            _refusal(stream_id="ruby", code="CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"),
            _refusal(stream_id="cpp3", code="CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"),
        ],
    }


def _prepared_outcome() -> dict:
    return {
        "schema_version": "1.0.0",
        "outcome_kind": "portfolio_certification_outcome",
        "outcome": "RECOMMENDATION_PREPARED",
        "refusals": [],
    }


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_a_blocked_outcome_fixture_validates():
    Draft202012Validator(_schema()).validate(_blocked_outcome())


def test_a_prepared_outcome_fixture_validates():
    Draft202012Validator(_schema()).validate(_prepared_outcome())


def test_an_unknown_root_key_is_rejected():
    outcome = copy.deepcopy(_prepared_outcome())
    outcome["stray_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(outcome)


def test_an_affirmative_outcome_value_is_rejected():
    """The schema-side half of ROADMAP criterion 4: an outcome value spelled as an affirmative
    verdict is rejected, never merely absent from the shipped set."""
    outcome = copy.deepcopy(_prepared_outcome())
    outcome["outcome"] = "APPROVED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)


def test_a_blocked_outcome_with_no_refusal_is_rejected():
    outcome = copy.deepcopy(_blocked_outcome())
    outcome["refusals"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)


def test_a_prepared_outcome_carrying_a_refusal_is_rejected():
    outcome = copy.deepcopy(_prepared_outcome())
    outcome["refusals"] = [_refusal(stream_id="aa4", code="CERTIFICATION_STREAM_BLOCKED")]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)


def test_a_refusal_code_outside_the_five_is_rejected():
    outcome = copy.deepcopy(_blocked_outcome())
    outcome["refusals"][0]["code"] = "CERTIFICATION_UNKNOWN_CODE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)


def test_a_refusal_naming_an_unknown_stream_is_rejected():
    outcome = copy.deepcopy(_blocked_outcome())
    outcome["refusals"][0]["stream_id"] = "rb6g18"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)


def test_more_than_three_refusals_is_rejected():
    outcome = copy.deepcopy(_blocked_outcome())
    outcome["refusals"].append(_refusal(stream_id="cpp3", code="CERTIFICATION_STREAM_BLOCKED"))
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(outcome)
