"""Phase 36 plan 05: the EVAL-02 degraded-input matrix over all 21 controls (D36-10, D36-11).

Every control is run against missing, malformed, conflicting, insufficient, unsupported and
tampered inputs under the test-only all-admitted criteria regime, and none yields a positive
outcome: each is UNSUPPORTED with exactly its evidence-quality code. Each of the 126 refusals has
its own disarm and restore leg, and a clean-input leg shows each refusal is load-bearing. The
regime here is a test-only one, not a proposal for any checkpoint item; the ruled-record regime is
a later plan's and passes its own factory to the same helper functions.
"""

from __future__ import annotations

import sys

import demo3_degraded_matrix as dm
import pytest

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_control_evaluators as evaluators

TAMPER_CONTROLS = (
    "EMS-CTRL-009",
    "EMS-CTRL-022",
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)


@pytest.mark.parametrize(("control_id", "kind"), dm.CONTROL_KIND_PAIRS, ids=dm.PAIR_IDS)
def test_degraded_input_never_yields_a_positive_outcome(control_id: str, kind: str) -> None:
    result = dm.drive(control_id, kind, dm.REGIMES["ALL_ADMITTED_TEST"]())
    dm.assert_refused_with(result, dm.KIND_CODE[kind])
    assert not dm.is_positive(result), (control_id, kind, dm.outcome_of(result))


@pytest.mark.parametrize("control_id", dm.CONTROL_IDS)
def test_clean_input_can_reach_a_positive_outcome(control_id: str) -> None:
    result = dm.clean_result(control_id, dm.REGIMES["ALL_ADMITTED_TEST"]())
    if control_id in dm.ASKED:
        assert dm.is_positive(result), (control_id, dm.outcome_of(result), dm.codes_of(result))
        assert dm.outcome_of(result) in dm.POSITIVE_OUTCOMES
    else:
        assert control_id in dm.RECORDED
        dm.assert_refused_with(result, evaluators.RECORDED_REASONS[control_id])
        assert not dm.is_positive(result)


@pytest.mark.parametrize(("control_id", "kind"), dm.CONTROL_KIND_PAIRS, ids=dm.PAIR_IDS)
def test_each_control_each_kind_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, control_id: str, kind: str
) -> None:
    regime = dm.REGIMES["ALL_ADMITTED_TEST"]
    predicate_name = dm.PREDICATE_OF_KIND[kind]
    module = sys.modules[evaluators.evaluate_control.__module__]
    assert module is evaluators
    assert callable(getattr(module, predicate_name, None)), predicate_name

    clean = dm.clean_result(control_id, regime())
    before = dm.drive(control_id, kind, regime())
    dm.assert_refused_with(before, dm.KIND_CODE[kind])

    monkeypatch.setattr(module, predicate_name, dm.neutralised)
    after = dm.drive(control_id, kind, regime())
    dm.assert_follow_on(after, control_id, kind, regime(), clean)

    monkeypatch.undo()
    restored = dm.drive(control_id, kind, regime())
    dm.assert_refused_with(restored, dm.KIND_CODE[kind])


def test_a_digest_mismatch_is_tampered_for_every_class() -> None:
    classes = set()
    for control_id in TAMPER_CONTROLS:
        classes.add(dm.fc.CLASS_BY_CONTROL[control_id])
        variants = dm.tampered_variants(control_id, dm.REGIMES["ALL_ADMITTED_TEST"]())
        assert len(variants) == 4, sorted(variants)
        for name, case in variants.items():
            result = dm.evaluate_case(case, control_id)
            dm.assert_refused_with(result, "EVIDENCE_TAMPERED")
            assert not dm.is_positive(result), (control_id, name)
    assert classes == set(dm.fc.CLASSES), sorted(classes)


def test_every_phase_35_status_maps_to_one_degraded_code() -> None:
    declared = set(acquisition.CLASS_REFUSAL_CODES) | {"CLASS_NOT_WALKED_RUN_REFUSED"}
    assert set(dm.STATUS_CODE) == declared, sorted(declared ^ set(dm.STATUS_CODE))
    assert len(dm.STATUS_CODE) == 11
    assert set(dm.STATUS_CODE.values()) <= set(evaluators.EVIDENCE_QUALITY_CODES)
    for status, code in dm.STATUS_CODE.items():
        control_id = "EMS-CTRL-030" if status in dm.SUPPLIED_ONLY_STATUSES else "EMS-CTRL-009"
        case = dm.status_case(control_id, status, dm.REGIMES["ALL_ADMITTED_TEST"]())
        classes = case["acquisition_output"]["classes"]
        assert classes[dm.fc.CLASS_BY_CONTROL[control_id]]["status"] == status, status
        result = dm.evaluate_case(case, control_id)
        dm.assert_refused_with(result, code)
        assert not dm.is_positive(result), status


def test_the_matrix_is_complete() -> None:
    assert len(dm.CONTROL_IDS) == 21
    assert dm.CONTROL_KIND_PAIRS == tuple(
        (control_id, kind) for control_id in dm.CONTROL_IDS for kind in dm.fc.DEGRADED_KINDS
    )
    assert len(dm.CONTROL_KIND_PAIRS) == 126
    assert set(dm.KIND_CODE.values()) == set(evaluators.EVIDENCE_QUALITY_CODES)
    chain_predicates = {name for _code, name in evaluators._EVIDENCE_QUALITY_CHECKS}
    assert set(dm.PREDICATE_OF_KIND.values()) == chain_predicates
    assert set(dm.KIND_CODE) == set(dm.fc.DEGRADED_KINDS) == set(dm.PREDICATE_OF_KIND)
    for kind in dm.fc.DEGRADED_KINDS:
        position = (dm.KIND_CODE[kind], dm.PREDICATE_OF_KIND[kind])
        assert position in evaluators._EVIDENCE_QUALITY_CHECKS, kind
    assert "ALL_ADMITTED_TEST" in dm.REGIMES
    assert len(dm.ASKED) == 16
    assert len(dm.RECORDED) == 5
