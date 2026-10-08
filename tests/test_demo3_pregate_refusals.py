"""Phase 36 gap closure: the tests that fail if a pre-gate review finding returns.

This file holds one test per reviewed defect that a test can pin. PG-CR-01: a class status that is
absent, not a string or not one of the twelve Phase 35 tokens is refused for every one of the 21
controls, by the collector and again by the evaluators. PG-WR-10: a hostile acquisition output
never yields a finding. The criteria used here are the test-only all-admitted set; they are not a
developer ruling, and nothing here is a proposal for any checkpoint item.
"""

from __future__ import annotations

import copy

import demo3_degraded_matrix as dm
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

STATUS_CASES = tuple(
    (control_id, variant)
    for control_id in dm.CONTROL_IDS
    for variant in dm.OUT_OF_CONTRACT_STATUS_VARIANTS
)
STATUS_CASE_IDS = tuple(f"{control_id}-{variant}" for control_id, variant in STATUS_CASES)
NOT_FINDINGS = ("PASS", "FAIL", "HUMAN_REVIEW_REQUIRED")
HAND_SET_OUT_OF_CONTRACT = (
    ("deleted", None, True),
    ("none", None, False),
    ("int", 7, False),
    ("empty", "", False),
    ("unknown", "BOGUS", False),
    ("lower", "acquired", False),
    ("padded", "ACQUIRED ", False),
)


def _clean() -> dict:
    return fx.clean_case(sc.all_admitted_test_criteria())


def _bundle_of(case: dict, control_id: str) -> dict:
    return collectors.collect_control_evidence(
        control_id, case["acquisition_output"], case["observed_content"]
    )


def _evaluate(bundle: object, case: dict, control_id: str) -> dict:
    return evaluators.evaluate_control(
        bundle, case["applicability"].get(control_id), case["criteria"].get(control_id)
    )


@pytest.mark.parametrize(("control_id", "variant"), STATUS_CASES, ids=STATUS_CASE_IDS)
def test_a_class_status_outside_the_contract_is_refused_for_every_control(
    control_id: str, variant: str
) -> None:
    case = dm.out_of_contract_status_case(control_id, variant)
    result = dm.evaluate_case(case, control_id)
    dm.assert_refused_with(result, "EVIDENCE_MALFORMED")
    assert dm.outcome_of(result) not in NOT_FINDINGS, (control_id, variant, dm.outcome_of(result))


def test_the_collector_reports_a_class_status_outside_the_contract() -> None:
    token = collectors.ACQUISITION_OUTPUT_MALFORMED
    for control_id, variant in STATUS_CASES:
        case = dm.out_of_contract_status_case(control_id, variant)
        bundle = _bundle_of(case, control_id)
        assert token in bundle["problems"], (control_id, variant, bundle["problems"])
        assert bundle["observed"] is None, (control_id, variant, bundle["observed"])
    clean = _clean()
    for control_id in dm.CONTROL_IDS:
        bundle = _bundle_of(clean, control_id)
        assert token not in bundle["problems"], (control_id, bundle["problems"])
    assert len(dm.STATUS_CODE) == 11
    for status in dm.STATUS_CODE:
        control_id = "EMS-CTRL-030" if status in dm.SUPPLIED_ONLY_STATUSES else "EMS-CTRL-009"
        case = dm.status_case(control_id, status)
        bundle = _bundle_of(case, control_id)
        assert token not in bundle["problems"], (control_id, status, bundle["problems"])


def test_the_evaluators_require_an_admitted_class_status() -> None:
    clean = _clean()
    for control_id in dm.CONTROL_IDS:
        base = _bundle_of(clean, control_id)
        baseline = _evaluate(copy.deepcopy(base), clean, control_id)
        assert base["problems"] == [], (control_id, base["problems"])
        assert base["class_status"] == "ACQUIRED", (control_id, base["class_status"])
        for label, value, deleted in HAND_SET_OUT_OF_CONTRACT:
            bundle = copy.deepcopy(base)
            if deleted:
                del bundle["class_status"]
            else:
                bundle["class_status"] = value
            result = _evaluate(bundle, clean, control_id)
            try:
                dm.assert_refused_with(result, "EVIDENCE_MALFORMED")
            except AssertionError as error:
                raise AssertionError((control_id, label, error.args)) from None
        for status, code in dm.STATUS_CODE.items():
            bundle = copy.deepcopy(base)
            bundle["class_status"] = status
            result = _evaluate(bundle, clean, control_id)
            try:
                dm.assert_refused_with(result, code)
            except AssertionError as error:
                raise AssertionError((control_id, status, error.args)) from None
        bundle = copy.deepcopy(base)
        bundle["class_status"] = "ACQUIRED"
        result = _evaluate(bundle, clean, control_id)
        assert (dm.outcome_of(result), dm.codes_of(result)) == (
            dm.outcome_of(baseline),
            dm.codes_of(baseline),
        ), control_id


def _hostile_outputs(control_id: str) -> list:
    name = fx.CLASS_BY_CONTROL[control_id]
    junk_records = [None, 3, {"evidence_record_id": 5}, {"evidence_record_id": "EV-0001"}]
    return [
        None,
        [],
        "text",
        7,
        {},
        {"classes": None},
        {"classes": []},
        {"classes": {name: 3}},
        {"classes": {name: {"status": 7, "records": "x", "observations": 5}}},
        {
            "classes": {
                name: {
                    "status": "ACQUIRED",
                    "records": junk_records,
                    "observations": [{"evidence_record_id": "EV-0001", "content_sha256": 5}],
                }
            }
        },
    ]


def test_hostile_acquisition_output_never_yields_a_finding() -> None:
    clean = _clean()
    contents = [clean["observed_content"], {}, {"EV-0001": 3}, None]
    wrappers = []
    for control_id in fx.CONTROL_IDS:
        record = clean["applicability"].get(control_id)
        criterion = clean["criteria"].get(control_id)
        for output in _hostile_outputs(control_id):
            for content in contents:
                bundle = collectors.collect_control_evidence(control_id, output, content)
                wrapper = evaluators.evaluate_control(bundle, record, criterion)
                where = (control_id, output, content)
                assert wrapper["input_problem"] is None, where
                assert dm.outcome_of(wrapper) == "UNSUPPORTED", (where, dm.outcome_of(wrapper))
                wrappers.append((where, wrapper))
    assert len(wrappers) == 21 * 10 * 4
    for where, wrapper in wrappers:
        codes = dm.codes_of(wrapper)
        assert len(codes) == 1, (where, codes)
        assert codes[0] in evaluators.EVIDENCE_QUALITY_CODES, (where, codes)
