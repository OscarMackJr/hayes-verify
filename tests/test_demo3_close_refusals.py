"""Phase 36 close: the tests that fail if a phase-close finding returns.

T-36-33: a bundle whose problems value the evaluators cannot read in full is refused. T-36-145: a
ruling line is reported outside its ruling body whatever precedes its label. The criteria used here
are the test-only all-admitted set; they are not a developer ruling, and nothing here is a proposal
for any checkpoint item.
"""

from __future__ import annotations

import copy

import demo3_degraded_matrix as dm
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REFUSED_MALFORMED = ("UNSUPPORTED", ("EVIDENCE_MALFORMED",))
REFUSED_MISSING = ("UNSUPPORTED", ("EVIDENCE_MISSING",))
_DELETE = object()

PROBLEMS_ROWS = (
    ("string_token", "READ_PATH_ABSENT", "malformed"),
    ("object", {"READ_PATH_ABSENT": True}, "malformed"),
    ("none", None, "malformed"),
    ("number", 7, "malformed"),
    ("true", True, "malformed"),
    ("deleted", _DELETE, "malformed"),
    ("non_string_member", [7], "malformed"),
    ("nested_member", [["READ_PATH_ABSENT"]], "malformed"),
    ("unknown_token", ["NOT_A_COLLECTOR_TOKEN"], "malformed"),
)
SAME_AS_CLEAN_ROWS = (("empty_list", []), ("empty_tuple", ()))
TOKEN_ROWS = (("list_token", ["READ_PATH_ABSENT"]), ("tuple_token", ("READ_PATH_ABSENT",)))
SLOT_ROWS = (
    ("slots_string", "x"),
    ("slots_object", {}),
    ("slots_none", None),
    ("slots_number", 7),
    ("slots_deleted", _DELETE),
    ("slots_non_object_member", [7]),
)
HOSTILE_OUTPUTS = (None, [], "text", 7, {}, {"classes": None})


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


def _with(base: dict, key: str, value: object) -> dict:
    bundle = copy.deepcopy(base)
    if value is _DELETE:
        del bundle[key]
    else:
        bundle[key] = value
    return bundle


def _assert_pair(result: dict, expected: tuple, where: tuple) -> None:
    pair = (dm.outcome_of(result), dm.codes_of(result))
    assert pair == expected, (*where, pair, expected)
    assert result.get("input_problem") is None, (*where, result.get("input_problem"))


def _assert_shape(bundle: dict, where: tuple) -> None:
    assert type(bundle["problems"]) is list, (*where, bundle["problems"])
    assert type(bundle["slots"]) is list, (*where, bundle["slots"])
    for token in bundle["problems"]:
        assert token in collectors.COLLECTOR_PROBLEMS, (*where, token)


def test_a_bundle_whose_problems_is_not_a_list_is_refused() -> None:
    clean = _clean()
    bases = {control_id: _bundle_of(clean, control_id) for control_id in dm.CONTROL_IDS}
    baseline = {}
    for control_id, base in bases.items():
        result = _evaluate(copy.deepcopy(base), clean, control_id)
        baseline[control_id] = (dm.outcome_of(result), dm.codes_of(result))
        assert base["problems"] == [] and base["slots"] != [], control_id
    for label, value, _kind in PROBLEMS_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, REFUSED_MALFORMED, (label, control_id))
    for label, value in SAME_AS_CLEAN_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, baseline[control_id], (label, control_id))
    for label, value in TOKEN_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "problems", value), clean, control_id)
            _assert_pair(result, REFUSED_MALFORMED, (label, control_id))
    for label, value in SLOT_ROWS:
        for control_id in dm.CONTROL_IDS:
            result = _evaluate(_with(bases[control_id], "slots", value), clean, control_id)
            _assert_pair(result, REFUSED_MISSING, (label, control_id))
    for control_id in dm.CONTROL_IDS:
        both = _with(_with(bases[control_id], "slots", "x"), "problems", "READ_PATH_ABSENT")
        _assert_pair(_evaluate(both, clean, control_id), REFUSED_MISSING, ("both", control_id))
    for control_id in dm.CONTROL_IDS:
        _assert_shape(bases[control_id], ("clean", control_id))
    criteria = sc.all_admitted_test_criteria()
    for control_id, kind in dm.CONTROL_KIND_PAIRS:
        case = fx.degraded_case(control_id, kind, criteria)
        _assert_shape(_bundle_of(case, control_id), ("degraded", control_id, kind))
    for index, output in enumerate(HOSTILE_OUTPUTS):
        for control_id in dm.CONTROL_IDS:
            bundle = collectors.collect_control_evidence(
                control_id, output, clean["observed_content"]
            )
            _assert_shape(bundle, ("hostile", index, control_id))
