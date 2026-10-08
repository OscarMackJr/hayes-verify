"""Phase 36 plan 10: the evaluators under the developer's ruled-criteria record (D36-05 stage 4).

The criteria argument of the evaluators is the `criteria` object of
`docs/demo3/CRITERIA_RULING_RECORD.json`, loaded here by the driver layer through
`load_ruled_criteria` (`src` reads no file). Per control the outcome on clean seam input is what the
recorded decision and values allow; presence alone never passes (D36-08); real EMS authority still
refuses all 21 at applicability (D36-14); no synthetic criterion value is in the record (D36-07).
The second regime of the degraded-input matrix (D36-10, D36-11) runs here too: each of the 126
(control, kind) cases is a refusal with its evidence-quality code, with its own disarm and restore
leg. No ruled value is typed in this file: every expectation is read from the record or derived from
the evaluators' own recorded reasons.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_ruled_criteria_regime.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_criteria_builder as cb
import demo3_degraded_matrix as dm
import demo3_design_gate as gate
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest

import hayes_verify.demo3_comparison_kinds as kinds
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

RULED_REGIME = ("RULED_RECORD", cb.load_ruled_criteria)
ASKED = sc.ASKED_CONTROL_IDS
EVALUATED_OUTCOMES = ("PASS", "FAIL", "HUMAN_REVIEW_REQUIRED")
REFUSAL_CODES = ("EVALUATOR_NOT_INVOKED", "EMS_NOT_APPLICABLE_RULE_ABSENT")
# Gate 3 order for an admitted entry with an unruled value: threshold, then pattern, then reading.
_UNRULED_VALUE_CODES = (
    (("REVIEW_COUNT", "SAMPLE_SIZE", "LINK_MINIMUM"), evaluators.THRESHOLD_NOT_DEVELOPER_RULED),
    (("TAG_PATTERN", "PATTERN"), evaluators.PATTERN_NOT_DEVELOPER_RULED),
    (("AGGREGATION",), evaluators.READING_NOT_DEVELOPER_RULED),
)


class _Spy:
    """Records every `kinds.compare` call as `(kind, observed)` and forwards to the real one."""

    def __init__(self) -> None:
        self.calls: list[tuple[object, object]] = []
        self._real = kinds.compare

    def __call__(self, kind: object, observed: object, criterion: object) -> str:
        self.calls.append((kind, observed))
        return self._real(kind, observed, criterion)


def ruled_criteria() -> dict:
    return RULED_REGIME[1]()


def is_presence_only(control_id: str) -> bool:
    design = evaluators.CRITERION_DESIGN.get(control_id)
    return design is not None and design[0] in kinds.PRESENCE_KINDS


def recorded_decision_code(control_id: str, entry: object) -> str | None:
    """The stop code the recorded decision and values allow, or None when the entry is evaluable.

    Derived from the entry alone, not from the evaluators' availability walk."""
    if control_id in evaluators.RECORDED_REASONS:
        return evaluators.RECORDED_REASONS[control_id]
    if not isinstance(entry, dict):
        return evaluators.CRITERIA_MALFORMED
    if entry["decision"] == evaluators.NOT_ADMITTED:
        return evaluators.CRITERION_NOT_ADMITTED
    if entry["decision"] == evaluators.NOT_RULED:
        return evaluators.CRITERION_NOT_DEVELOPER_RULED
    values = entry["ruled_values"]
    for value_ids, code in _UNRULED_VALUE_CODES:
        if any(values.get(value_id) == evaluators.NOT_RULED for value_id in value_ids):
            return code
    return None


def assert_follows_recorded_decision(control_id: str, criteria: dict) -> None:
    """One control, clean seam input, `criteria` as the evaluators' criteria argument."""
    case = fx.clean_case(criteria)
    entry = criteria.get(control_id)
    expected_code = recorded_decision_code(control_id, entry)
    spy = _Spy()
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(kinds, "compare", spy)
        result = dm.evaluate_case(case, control_id)
    if result.get("input_problem") is not None:
        raise AssertionError((control_id, result.get("input_problem")))
    available = evaluators.criterion_availability_code(control_id, entry)
    if available != expected_code:
        raise AssertionError((control_id, available, expected_code))
    if expected_code is not None:
        dm.assert_refused_with(result, expected_code)
        if spy.calls:
            raise AssertionError((control_id, "compared without an available criterion"))
        return
    outcome = dm.outcome_of(result)
    if outcome not in EVALUATED_OUTCOMES:
        raise AssertionError((control_id, outcome, dm.codes_of(result)))
    if not spy.calls:
        raise AssertionError((control_id, "an available criterion was never compared"))
    if is_presence_only(control_id) and outcome == "PASS":
        raise AssertionError((control_id, "presence alone passed"))


def presence_only_outcomes(criteria: dict) -> dict[str, str]:
    """The outcome of every presence-only control on the clean case under `criteria`."""
    case = fx.clean_case(criteria)
    return {
        control_id: dm.outcome_of(dm.evaluate_case(case, control_id))
        for control_id in dm.CONTROL_IDS
        if is_presence_only(control_id)
    }


def record_sweep_problems(files: list[Path]) -> list[str]:
    """One `path:pattern` entry per file and synthetic pattern found in the file's raw bytes."""
    problems: list[str] = []
    patterns = (*sc.SYNTHETIC_VALUES, sc.SENTINEL_PREFIX)
    for path in files:
        data = path.read_bytes()
        for pattern in patterns:
            if pattern.encode("utf-8") in data:
                problems.append(f"{path.as_posix()}:{pattern}")
    return problems


def _bundles(case: dict) -> dict:
    return collectors.collect_every_control(case["acquisition_output"], case["observed_content"])


def _spy_every_evaluator(patch: pytest.MonkeyPatch) -> list[str]:
    calls: list[str] = []
    for _control, _collector, evaluator_id in collectors.CONTROL_BINDINGS:
        name = "evaluator_" + evaluator_id[len("hayes.evaluator.") :]
        real = getattr(evaluators, name)

        def spied(bundle, criterion, _real=real, _name=name):
            calls.append(_name)
            return _real(bundle, criterion)

        patch.setattr(evaluators, name, spied)
    return calls


# ---------------------------------------------------------------------------------------------
# Task 1: per-control outcome under the ruled record, real authority, the record sweep
# ---------------------------------------------------------------------------------------------


def test_the_ruled_record_is_the_evaluators_criteria_input() -> None:
    criteria = ruled_criteria()
    assert set(criteria) == set(ASKED)
    for control_id, entry in criteria.items():
        code = evaluators.criterion_availability_code(control_id, entry)
        assert code != evaluators.CRITERIA_MALFORMED, control_id
    case = fx.clean_case(criteria)
    assert case["criteria"] is criteria
    results = evaluators.evaluate_every_control(_bundles(case), case["applicability"], criteria)
    assert [wrapper["control_id"] for wrapper in results] == list(fx.CONTROL_IDS)
    assert len(results) == 21
    for wrapper in results:
        assert wrapper["input_problem"] is None, wrapper["control_id"]


@pytest.mark.parametrize("control_id", fx.CONTROL_IDS)
def test_each_control_follows_its_recorded_decision(control_id: str) -> None:
    assert_follows_recorded_decision(control_id, ruled_criteria())


def test_no_presence_only_control_emits_pass_under_the_ruled_record() -> None:
    outcomes = presence_only_outcomes(ruled_criteria())
    assert outcomes
    assert "PASS" not in outcomes.values(), outcomes
    admitted = [
        control_id
        for control_id in outcomes
        if recorded_decision_code(control_id, ruled_criteria().get(control_id)) is None
    ]
    for control_id in admitted:
        assert outcomes[control_id] in ("HUMAN_REVIEW_REQUIRED", "FAIL"), control_id


def test_real_ems_authority_still_refuses_every_control_under_the_ruled_record(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    stamped = seam.ems_authority_records(gate.real_applicability_records(profile))
    assert len(stamped) == 21
    criteria = ruled_criteria()
    case = fx.clean_case(criteria)
    calls = _spy_every_evaluator(monkeypatch)
    results = evaluators.evaluate_every_control(_bundles(case), stamped, criteria)
    assert [wrapper["control_id"] for wrapper in results] == list(fx.CONTROL_IDS)
    for wrapper in results:
        assert dm.outcome_of(wrapper) == evaluators.STOP_OUTCOME, wrapper["control_id"]
        assert dm.codes_of(wrapper) == REFUSAL_CODES, wrapper["control_id"]
        assert wrapper["applicability_source"] == "EMS_AUTHORITY"
        assert wrapper["input_problem"] is None
    assert calls == []
    # The spy is live: the same bundles under the seam records reach all 21 evaluators.
    evaluators.evaluate_every_control(_bundles(case), case["applicability"], criteria)
    assert len(calls) == 21


def test_no_synthetic_criterion_value_in_the_ruled_record() -> None:
    assert cb.RECORD_PATH.is_file()
    assert record_sweep_problems([cb.RECORD_PATH]) == []


def test_the_record_sweep_fires_on_a_planted_copy(tmp_path: Path) -> None:
    raw = cb.RECORD_PATH.read_bytes()
    clean = tmp_path / "clean_copy.json"
    clean.write_bytes(raw)
    assert record_sweep_problems([clean]) == []
    for index, pattern in enumerate((*sc.SYNTHETIC_VALUES, sc.SENTINEL_PREFIX)):
        planted = tmp_path / f"planted_{index}.json"
        planted.write_bytes(raw.replace(b"{", b'{"' + pattern.encode("utf-8") + b'": 1,', 1))
        assert f"{planted.as_posix()}:{pattern}" in record_sweep_problems([planted]), pattern
    assert record_sweep_problems([]) == []


# ---------------------------------------------------------------------------------------------
# Task 2: the second D36-11 regime, 126 refusals and 126 legs under the ruled record
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(("control_id", "kind"), dm.CONTROL_KIND_PAIRS, ids=dm.PAIR_IDS)
def test_degraded_input_never_yields_a_positive_outcome_under_the_ruled_record(
    control_id: str, kind: str
) -> None:
    result = dm.drive(control_id, kind, RULED_REGIME[1]())
    dm.assert_refused_with(result, dm.KIND_CODE[kind])
    assert not dm.is_positive(result), (control_id, kind, dm.outcome_of(result))


@pytest.mark.parametrize(("control_id", "kind"), dm.CONTROL_KIND_PAIRS, ids=dm.PAIR_IDS)
def test_each_control_each_kind_is_load_bearing_under_the_ruled_record(
    monkeypatch: pytest.MonkeyPatch, control_id: str, kind: str
) -> None:
    regime = RULED_REGIME[1]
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


def test_the_ruled_regime_covers_the_full_matrix() -> None:
    criteria = ruled_criteria()
    assert dm.CONTROL_KIND_PAIRS == tuple(
        (control_id, kind) for control_id in dm.CONTROL_IDS for kind in fx.DEGRADED_KINDS
    )
    assert len(dm.CONTROL_IDS) == 21
    assert len(dm.CONTROL_KIND_PAIRS) == 126
    assert len(set(dm.PAIR_IDS)) == 126
    follow = [
        fx.FOLLOW_ON(control_id, kind, criteria) for control_id, kind in dm.CONTROL_KIND_PAIRS
    ]
    assert follow.count(fx.CLEAN) == 21
    assert follow.count(fx.CODE_CHANGED) == 105
    # Control 014's insufficient construction follows the record's SAMPLE_SIZE state.
    slot = "S014_PULL_REQUESTS"
    record_id = fx.RECORD_ID_BY_SLOT[slot]
    size = criteria[fx.SAMPLE_CONTROL]["ruled_values"]["SAMPLE_SIZE"]
    assert isinstance(size, int) and not isinstance(size, bool) and size > 0
    assert fx._ruled_sample_size(criteria) == size
    built = fx.degraded_case(fx.SAMPLE_CONTROL, "insufficient", criteria)
    assert built["observed_content"][record_id]["content"] == fx._sample_bytes(size - 1)
    unruled = {
        **criteria,
        fx.SAMPLE_CONTROL: {
            **criteria[fx.SAMPLE_CONTROL],
            "ruled_values": {
                **criteria[fx.SAMPLE_CONTROL]["ruled_values"],
                "SAMPLE_SIZE": evaluators.NOT_RULED,
            },
        },
    }
    assert fx._ruled_sample_size(unruled) is None
    fallback = fx.degraded_case(fx.SAMPLE_CONTROL, "insufficient", unruled)
    assert fallback["observed_content"][record_id]["content"] == fx._base_content(slot)
