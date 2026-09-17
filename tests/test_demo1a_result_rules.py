"""RESULT-01..05, D21-02 and D21-06 result-rule negative controls over the assessment-package
schema.

RESULT-01's closed outcome enum and RESULT-05's closed objects already exist from 21-03 (the
shared `control_outcome` enum, `additionalProperties: false` throughout), so their RED is the
load-bearing leg alone: the same negative control run against a schema copy with that one
constraint removed, observed accepting the invalid document. RESULT-02, RESULT-04, D21-02 and
RESULT-03 are new `$defs.control_result` and root `allOf` conditionals this plan adds: their
tests are written first and run against 21-03's committed schema, which lacks them entirely, so
each rejection test fails for the real reason (no error at all is produced for a document its own
outcome should forbid), and each load-bearing test errors trying to remove a branch that does not
yet exist -- both are legitimate RED signals, quoted in `21-RED-OBSERVATIONS.md` under
`## 21-04 Task 1`. RESULT-03's own tests are appended by Task 2, run the same way against Task 1's
schema, and recorded under `## 21-04 Task 2`.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- and asserts both that the error list is
non-empty and that at least one entry's `json_path` starts `$.control_results[<index>]`, so a
rejection for an unrelated reason cannot pass it.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_result_rules.py tests/test_demo1a_assessment_package_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "assessment_package.valid.json"
)


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _result(document: dict, control_id: str) -> tuple[int, dict]:
    """The `(index, dict)` pair for the `control_results` entry whose `control_id` is
    `control_id`. The returned dict is the same object nested inside `document`, so mutating it
    mutates `document` in place."""
    for index, result in enumerate(document["control_results"]):
        if result["control_id"] == control_id:
            return index, result
    raise KeyError(control_id)


def _weakened_package(mutator) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with `mutator` applied, in place, to the package
    schema (`schemas[c.ASSESSMENT_PACKAGE_SCHEMA_NAME]`) -- the seam every load-bearing leg uses
    to prove a constraint is what makes its negative control fire, by removing it and observing
    the invalid document accepted."""
    schemas = copy.deepcopy(c.load_contract_schemas())
    mutator(schemas[c.ASSESSMENT_PACKAGE_SCHEMA_NAME])
    return schemas


# ---------------------------------------------------------------------------------------------
# RESULT-02: an evaluated PASS or FAIL citing zero evidence records is rejected
# ---------------------------------------------------------------------------------------------


def test_an_evaluated_pass_citing_zero_evidence_records_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-901")
    assert result["outcome"] == "PASS"
    result["evidence_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_an_evaluated_fail_citing_zero_evidence_records_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-902")
    assert result["outcome"] == "FAIL"
    result["evidence_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_evidence_citation_rule_is_load_bearing() -> None:
    """With the PASS/FAIL `allOf` branch removed from an in-memory copy of the package schema,
    the same evidence-free PASS validates with zero errors -- proving the rejection above fires
    because of that branch, not for some unrelated reason."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-901")
    result["evidence_citations"] = []

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(0)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# D21-02: a NOT_APPLICABLE citing no applicability rule source is rejected
# ---------------------------------------------------------------------------------------------


def test_a_not_applicable_citing_no_applicability_rule_source_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-906")
    assert result["outcome"] == "NOT_APPLICABLE"
    result["applicability_rule_citations"] = []

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_applicability_citation_rule_is_load_bearing() -> None:
    """With the NOT_APPLICABLE `allOf` branch removed from an in-memory copy of the package
    schema, the same uncited NOT_APPLICABLE validates with zero errors."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-906")
    result["applicability_rule_citations"] = []

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(1)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# RESULT-04/D21-03: AUTHORITY_GAP requires a closed reason; no other outcome may carry one
# ---------------------------------------------------------------------------------------------


def test_an_authority_gap_without_a_reason_code_is_rejected() -> None:
    document = _valid()
    index, result = _result(document, "EMS-CTRL-905")
    assert result["outcome"] == "AUTHORITY_GAP"
    result["authority_gap_reason"] = None

    errors = c.assessment_package_errors(document)
    assert errors
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


@pytest.mark.parametrize(
    "control_id",
    ["EMS-CTRL-901", "EMS-CTRL-902", "EMS-CTRL-903", "EMS-CTRL-904", "EMS-CTRL-906"],
    ids=["PASS", "FAIL", "UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "NOT_APPLICABLE"],
)
def test_an_authority_gap_reason_on_any_other_outcome_is_rejected(control_id: str) -> None:
    document = _valid()
    index, result = _result(document, control_id)
    assert result["outcome"] != "AUTHORITY_GAP"
    result["authority_gap_reason"] = "EVIDENCE_AUTHORITY_MISSING"

    errors = c.assessment_package_errors(document)
    assert errors, control_id
    assert any(error.startswith(f"$.control_results[{index}]") for error in errors), errors


def test_the_authority_gap_reason_rule_is_load_bearing() -> None:
    """With the AUTHORITY_GAP `allOf` branch removed from an in-memory copy of the package
    schema, the same reason-free AUTHORITY_GAP validates with zero errors."""
    document = _valid()
    _, result = _result(document, "EMS-CTRL-905")
    result["authority_gap_reason"] = None

    weakened = _weakened_package(
        lambda package: package["$defs"]["control_result"]["allOf"].pop(2)
    )
    assert c.assessment_package_errors(document, schemas=weakened) == []


def test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources() -> None:
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    reasons = defs_schema["$defs"]["authority_gap_reason"]["enum"]
    assert reasons == [
        "EVIDENCE_AUTHORITY_MISSING",
        "EVIDENCE_AUTHORITY_SOURCES_DISAGREE",
        "EVIDENCE_AUTHORITY_CANDIDATE_ONLY",
    ]
    assert "EVIDENCE_AUTHORITY_MISSING" in reasons
    assert "EVIDENCE_AUTHORITY_SOURCES_DISAGREE" in reasons
