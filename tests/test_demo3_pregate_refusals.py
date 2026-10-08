"""Phase 36 gap closure: the tests that fail if a pre-gate review finding returns.

This file holds one test per reviewed defect that a test can pin. PG-CR-01: a class status that is
absent, not a string or not one of the twelve Phase 35 tokens is refused for every one of the 21
controls, by the collector and again by the evaluators. PG-WR-10: a hostile acquisition output
never yields a finding. PG-CR-02, PG-WR-01 and PG-WR-02: a reply that is not of the published
shape is refused by the collectors for controls 013, 020, 021, 039 and 079, never read as an
observation. The criteria used here are the test-only all-admitted set; they are not a developer
ruling, and nothing here is a proposal for any checkpoint item.
"""

from __future__ import annotations

import copy
import functools
import hashlib
import json

import demo3_applicability_seam as seam
import demo3_criteria_builder as cb
import demo3_criteria_gate as g
import demo3_degraded_matrix as dm
import demo3_design_gate as gate
import demo3_evaluator_output_builder as builder
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest
from jsonschema import Draft202012Validator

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


def _canonical(document: object) -> bytes:
    return json.dumps(document, sort_keys=True).encode("utf-8")


def _ruleset(target: object, include: object) -> dict:
    return {"target": target, "conditions": {"ref_name": {"include": include}}}


REFUSED = ("UNSUPPORTED", ("EVIDENCE_MALFORMED",))
PASSED = ("PASS", ("CRITERION_MATCHED",))
MISMATCHED = ("FAIL", ("FIELD_VALUE_MISMATCH",))
_TAG = sc.SYNTHETIC_ONLY_TAG_PATTERN
_OTHER = sc.SYNTHETIC_ONLY_OTHER_PATTERN
_GOOD = _ruleset("tag", [_TAG])
# (label, reply, (outcome, codes) under EVERY, under ANY, observed fact when not refused)
RULESET_ROWS = (
    ("good_only", [_GOOD], PASSED, PASSED, [_TAG]),
    (
        "good_and_other",
        [_GOOD, _ruleset("tag", [_OTHER])],
        MISMATCHED,
        PASSED,
        [_TAG, _OTHER],
    ),
    ("no_tag_ruleset", [_ruleset("branch", ["~DEFAULT_BRANCH"])], MISMATCHED, MISMATCHED, []),
    ("empty_reply", [], MISMATCHED, MISMATCHED, []),
    ("good_and_tag_without_conditions", [_GOOD, {"target": "tag"}], REFUSED, REFUSED, None),
    ("tag_without_conditions", [{"target": "tag"}], REFUSED, REFUSED, None),
    (
        "good_and_include_not_a_list",
        [_GOOD, _ruleset("tag", "bad-not-list")],
        REFUSED,
        REFUSED,
        None,
    ),
    ("good_and_include_empty", [_GOOD, _ruleset("tag", [])], REFUSED, REFUSED, None),
    ("good_and_include_non_string", [_GOOD, _ruleset("tag", [1, 2, 3])], REFUSED, REFUSED, None),
    ("good_and_include_empty_string", [_GOOD, _ruleset("tag", [""])], REFUSED, REFUSED, None),
    ("good_and_non_object_member", [_GOOD, 7], REFUSED, REFUSED, None),
    (
        "good_and_member_without_target",
        [_GOOD, {"conditions": {"ref_name": {"include": [_TAG]}}}],
        REFUSED,
        REFUSED,
        None,
    ),
    ("good_and_target_not_a_string", [_GOOD, {"target": 5}], REFUSED, REFUSED, None),
    ("reply_not_a_list", {"message": "Not Found"}, REFUSED, REFUSED, None),
)


def _criteria_with_aggregation(aggregation: str) -> dict:
    criteria = sc.all_admitted_test_criteria()
    criteria["EMS-CTRL-013"]["ruled_values"]["AGGREGATION"] = aggregation
    return criteria


def _slot_problems_of(bundle: dict) -> dict:
    return {slot["slot_id"]: slot["problems"] for slot in bundle["slots"]}


def test_control_013_never_drops_a_tag_ruleset() -> None:
    control_id = "EMS-CTRL-013"
    assert len(RULESET_ROWS) == 14
    for label, reply, every, any_, observed in RULESET_ROWS:
        for aggregation, expected in (("EVERY", every), ("ANY", any_)):
            criteria = _criteria_with_aggregation(aggregation)
            case = fx.build_case(
                content_overrides={"S013_RULESETS": _canonical(reply)}, criteria=criteria
            )
            bundle = _bundle_of(case, control_id)
            wrapper = _evaluate(bundle, case, control_id)
            where = (label, aggregation)
            got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
            assert got == expected, (where, got, expected)
            problems = _slot_problems_of(bundle)["S013_RULESETS"]
            if expected == REFUSED:
                assert problems == ["READ_PATH_ABSENT"], (where, problems)
                assert bundle["observed"] is None, (where, bundle["observed"])
            else:
                assert problems == [], (where, problems)
                assert bundle["observed"] == observed, (where, bundle["observed"])


HUMAN_REVIEW = ("HUMAN_REVIEW_REQUIRED", ("PRESENCE_OBSERVED_HUMAN_REVIEW",))
NOT_OBSERVED = ("FAIL", ("ARTIFACT_NOT_OBSERVED",))
_C020 = "EMS-CTRL-020"
_C021 = "EMS-CTRL-021"
_C079 = "EMS-CTRL-079"
_README = {"name": "README"}
_SECURITY = {"name": "SECURITY"}
# (control, reply, (outcome, codes), observed fact after the fix; None when refused)
PRESENCE_ROWS = (
    (_C020, {"license": {"key": "mit", "spdx_id": "MIT"}}, HUMAN_REVIEW, True),
    (_C020, {"license": None}, NOT_OBSERVED, False),
    (_C020, {"license": {"spdx_id": None}}, NOT_OBSERVED, False),
    (_C020, {}, REFUSED, None),
    (_C020, {"message": "Not Found"}, REFUSED, None),
    (_C020, [], REFUSED, None),
    (_C020, {"license": 7}, REFUSED, None),
    (_C020, {"license": {}}, REFUSED, None),
    (_C020, {"license": {"spdx_id": ""}}, REFUSED, None),
    (_C020, {"license": {"spdx_id": 0}}, REFUSED, None),
    (_C020, {"license": {"spdx_id": {"a": 1}}}, REFUSED, None),
    (_C021, {"sbom": {"packages": [{"name": "fixture-package"}]}}, HUMAN_REVIEW, True),
    (_C021, {"sbom": {"packages": []}}, NOT_OBSERVED, False),
    (_C021, {}, REFUSED, None),
    (_C021, {"message": "x"}, REFUSED, None),
    (_C021, [], REFUSED, None),
    (_C021, {"sbom": {}}, REFUSED, None),
    (_C021, {"sbom": {"packages": None}}, REFUSED, None),
    (_C021, {"sbom": {"packages": 5}}, REFUSED, None),
    (_C021, {"sbom": {"packages": "x"}}, REFUSED, None),
    (_C021, {"sbom": {"packages": [None]}}, REFUSED, None),
    (_C079, {"files": {"readme": _README, "security": _SECURITY}}, HUMAN_REVIEW, [True, True]),
    (_C079, {"files": {"readme": _README, "security": None}}, NOT_OBSERVED, [True, False]),
    (_C079, {}, REFUSED, None),
    (_C079, {"message": "x"}, REFUSED, None),
    (_C079, [], REFUSED, None),
    (_C079, {"files": {"readme": _README}}, REFUSED, None),
    (_C079, {"files": {"readme": 7, "security": True}}, REFUSED, None),
    (_C079, {"files": {"readme": {}, "security": {"name": "S"}}}, REFUSED, None),
)


def test_presence_reads_refuse_a_reply_of_the_wrong_shape() -> None:
    assert len(PRESENCE_ROWS) == 29
    built = []
    for control_id, reply, expected, observed in PRESENCE_ROWS:
        slot_id = fx.SLOTS_BY_CONTROL[control_id][0]
        case = fx.build_case(content_overrides={slot_id: _canonical(reply)})
        bundle = _bundle_of(case, control_id)
        wrapper = _evaluate(bundle, case, control_id)
        where = (control_id, reply)
        got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
        assert got == expected, (where, got, expected)
        built.append((where, slot_id, bundle, expected, observed))
    for where, slot_id, bundle, expected, observed in built:
        problems = _slot_problems_of(bundle)[slot_id]
        assert bundle["observed"] == observed, (where, bundle["observed"], observed)
        want = ["READ_PATH_ABSENT"] if expected == REFUSED else []
        assert problems == want, (where, problems, want)
    for control_id in (_C020, _C021, _C079):
        clean = dm.evaluate_case(fx.clean_case(), control_id)
        assert (dm.outcome_of(clean), dm.codes_of(clean)) == HUMAN_REVIEW, control_id
        mismatch = dm.evaluate_case(fx.mismatch_case(control_id), control_id)
        assert (dm.outcome_of(mismatch), dm.codes_of(mismatch)) == NOT_OBSERVED, control_id


def _reviewer(number: int) -> dict:
    return {"type": "User", "reviewer": {"login": f"fixture-reviewer-{number}"}}


def _required(reviewers: object) -> list:
    return [{"type": "required_reviewers", "reviewers": reviewers}]


def _environment(rules: object) -> dict:
    return {"name": "fixture-environment-1", "protection_rules": rules}


def _environments(*members: object) -> dict:
    return {"total_count": len(members), "environments": list(members)}


# (label, reply, (outcome, codes), observed fact after the fix; None when refused)
REVIEWER_ROWS = (
    (
        "two_reviewers",
        _environments(_environment(_required([_reviewer(1), _reviewer(2)]))),
        PASSED,
        [2],
    ),
    (
        "repeated_entry",
        _environments(_environment(_required([_reviewer(1), _reviewer(1)]))),
        PASSED,
        [2],
    ),
    ("one_reviewer", _environments(_environment(_required([_reviewer(1)]))), MISMATCHED, [1]),
    (
        "rule_without_reviewers",
        _environments(_environment([{"type": "wait_timer"}])),
        MISMATCHED,
        [0],
    ),
    ("no_protection_rules_key", _environments({"name": "x"}), MISMATCHED, [0]),
    ("no_environment", {"environments": []}, MISMATCHED, []),
    (
        "reviewers_null_members",
        _environments(_environment(_required([None, None]))),
        REFUSED,
        None,
    ),
    (
        "reviewers_without_reviewer_object",
        _environments(_environment(_required([{"id": 1}, {"id": 1}]))),
        REFUSED,
        None,
    ),
    ("reviewers_not_a_list", _environments(_environment(_required("x"))), REFUSED, None),
    ("protection_rules_not_a_list", _environments(_environment("junk")), REFUSED, None),
    ("rule_not_an_object", _environments(_environment([7])), REFUSED, None),
    ("environment_not_an_object", {"environments": [7]}, REFUSED, None),
)


def test_control_039_counts_only_published_shape_reviewers() -> None:
    control_id = "EMS-CTRL-039"
    assert len(REVIEWER_ROWS) == 12
    assert sc.TEST_REVIEW_COUNT == 2
    for label, reply, expected, observed in REVIEWER_ROWS:
        case = fx.build_case(content_overrides={"S039_ENVIRONMENTS": _canonical(reply)})
        bundle = _bundle_of(case, control_id)
        wrapper = _evaluate(bundle, case, control_id)
        got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
        assert got == expected, (label, got, expected)
        assert bundle["observed"] == observed, (label, bundle["observed"], observed)
        problems = _slot_problems_of(bundle)["S039_ENVIRONMENTS"]
        want = ["READ_PATH_ABSENT"] if expected == REFUSED else []
        assert problems == want, (label, problems, want)


SLOT_MISMATCH = "SLOT_RECORD_MISMATCH"
CONFLICTING = ("UNSUPPORTED", ("EVIDENCE_CONFLICTING",))
MISSING = ("UNSUPPORTED", ("EVIDENCE_MISSING",))
INSUFFICIENT = ("UNSUPPORTED", ("EVIDENCE_INSUFFICIENT",))
_S009 = "S009_BRANCH_PROTECTION"
_S012 = "S012_BRANCH_PROTECTION"
_S011_BLOB = "S011_CODEOWNERS_BLOB"
_S011_PROTECTION = "S011_BRANCH_PROTECTION"
_S017 = "S017_STANDARD_BLOB"
_S030 = "S030_DR_TEST_RECORD"


class _Watched(bytes):
    """Bytes that remember being decoded."""

    decoded = False

    def decode(self, *args, **kwargs):
        self.decoded = True
        return super().decode(*args, **kwargs)


def _rekey(case: dict, give_to: str, take_from: str) -> _Watched:
    """Delete the injected entry of `give_to`, and re-key the entry of `take_from` to it."""
    held = case["observed_content"]
    del held[fx.RECORD_ID_BY_SLOT[give_to]]
    entry = held[fx.RECORD_ID_BY_SLOT[take_from]]
    entry["slot_id"] = give_to
    entry["content"] = _Watched(entry["content"])
    return entry["content"]


def _class_entry_of(case: dict, control_id: str) -> dict:
    return case["acquisition_output"]["classes"][fx.CLASS_BY_CONTROL[control_id]]


def _record_of(case: dict, slot_id: str) -> dict:
    entry = case["acquisition_output"]["classes"][fx.CLASS_BY_SLOT[slot_id]]
    wanted = fx.RECORD_ID_BY_SLOT[slot_id]
    return next(item for item in entry["records"] if item["evidence_record_id"] == wanted)


def _bundles_and_wrappers(case: dict, monkeypatch: pytest.MonkeyPatch) -> tuple:
    """Every control's bundle and wrapper, and every argument `json.loads` received meanwhile."""
    parsed: list = []
    real = collectors.json.loads

    def spy(data, *args, **kwargs):
        parsed.append(data)
        return real(data, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(collectors.json, "loads", spy)
        bundles = {control_id: _bundle_of(case, control_id) for control_id in fx.CONTROL_IDS}
    wrappers = {
        control_id: _evaluate(bundles[control_id], case, control_id)
        for control_id in fx.CONTROL_IDS
    }
    return (bundles, wrappers, parsed)


def _check_binding_row(
    label: str,
    case: dict,
    watched: list,
    named: dict,
    clean_wrappers: dict,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`named` maps a control to `((outcome, codes), {slot: problems}, observed must be None)`."""
    bundles, wrappers, parsed = _bundles_and_wrappers(case, monkeypatch)
    for content in watched:
        assert not any(seen is content for seen in parsed), (label, "json.loads got the bytes")
        assert not content.decoded, (label, "the re-keyed bytes were decoded")
    for control_id, (expected, slot_problems, observed_is_none) in named.items():
        wrapper = wrappers[control_id]
        got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
        assert got == expected, (label, control_id, got, expected)
        have = _slot_problems_of(bundles[control_id])
        for slot_id, want in slot_problems.items():
            assert have[slot_id] == want, (label, control_id, slot_id, have[slot_id], want)
        if observed_is_none:
            assert bundles[control_id]["observed"] is None, (label, control_id)
    for control_id in fx.CONTROL_IDS:
        if control_id not in named:
            assert wrappers[control_id] == clean_wrappers[control_id], (label, control_id)


def test_content_is_bound_to_the_slot_its_phase_35_record_names(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clean = _clean()
    bundles, clean_wrappers, _parsed = _bundles_and_wrappers(clean, monkeypatch)
    for control_id in fx.CONTROL_IDS:
        assert bundles[control_id]["problems"] == [], (control_id, bundles[control_id])

    case = copy.deepcopy(clean)
    watched = [_rekey(case, _S009, _S012)]
    named = {
        "EMS-CTRL-009": (CONFLICTING, {_S009: [SLOT_MISMATCH]}, True),
        "EMS-CTRL-012": (MISSING, {_S012: ["SLOT_CONTENT_ABSENT"]}, False),
    }
    _check_binding_row("rekey_published_shape", case, watched, named, clean_wrappers, monkeypatch)

    case = copy.deepcopy(clean)
    watched = [_rekey(case, _S011_BLOB, _S017)]
    named = {
        "EMS-CTRL-011": (
            CONFLICTING,
            {_S011_BLOB: [SLOT_MISMATCH], _S011_PROTECTION: []},
            True,
        ),
        "EMS-CTRL-017": (MISSING, {_S017: ["SLOT_CONTENT_ABSENT"]}, False),
    }
    _check_binding_row(
        "rekey_original_omitted", case, watched, named, clean_wrappers, monkeypatch
    )

    case = copy.deepcopy(clean)
    watched = [_rekey(case, _S017, _S011_BLOB)]
    named = {
        "EMS-CTRL-017": (CONFLICTING, {_S017: [SLOT_MISMATCH]}, True),
        "EMS-CTRL-011": (
            INSUFFICIENT,
            {_S011_BLOB: ["SLOT_CONTENT_ABSENT"], _S011_PROTECTION: []},
            False,
        ),
    }
    _check_binding_row("rekey_mirror", case, watched, named, clean_wrappers, monkeypatch)

    named = {"EMS-CTRL-009": (CONFLICTING, {_S009: [SLOT_MISMATCH]}, True)}
    for label, source in (
        ("source_names_no_slot", "fixture:synthetic/unnamed/EV-0001"),
        (
            "source_names_two_slots",
            "fixture:synthetic/s009_branch_protection/s010_branch_protection/EV-0001",
        ),
    ):
        case = copy.deepcopy(clean)
        _record_of(case, _S009)["source"] = source
        _check_binding_row(label, case, [], named, clean_wrappers, monkeypatch)

    named = {"EMS-CTRL-030": (CONFLICTING, {_S030: [SLOT_MISMATCH]}, True)}
    for label, replacement in (
        ("supplied_entry_slot_replaced_other", "S052_ATTRIBUTION_RECORD"),
        ("supplied_entry_slot_replaced_none", None),
    ):
        case = copy.deepcopy(clean)
        _class_entry_of(case, "EMS-CTRL-030")["slot_id"] = replacement
        _check_binding_row(label, case, [], named, clean_wrappers, monkeypatch)


REPEATED = "RECORD_ID_NOT_UNIQUE"


def _entry_item(case: dict, field: str, slot_id: str) -> dict:
    wanted = fx.RECORD_ID_BY_SLOT[slot_id]
    entry = case["acquisition_output"]["classes"][fx.CLASS_BY_SLOT[slot_id]]
    return next(item for item in entry[field] if item["evidence_record_id"] == wanted)


def _repeat_other_digest(case: dict) -> None:
    entry = _class_entry_of(case, "EMS-CTRL-009")
    other = hashlib.sha256(b"other").hexdigest()
    twin = dict(_entry_item(case, "records", _S009), content_sha256=other)
    entry["records"] = [*entry["records"], twin]


def _repeat_same_body(case: dict) -> None:
    entry = _class_entry_of(case, "EMS-CTRL-009")
    entry["records"] = [*entry["records"], copy.deepcopy(_entry_item(case, "records", _S009))]


def _repeat_observation(case: dict) -> None:
    entry = _class_entry_of(case, "EMS-CTRL-009")
    entry["observations"] = [
        *entry["observations"],
        copy.deepcopy(_entry_item(case, "observations", _S009)),
    ]


def test_a_repeated_record_id_in_a_class_entry_is_refused() -> None:
    repository = tuple(
        control_id
        for control_id in fx.CONTROL_IDS
        if fx.CLASS_BY_CONTROL[control_id] == fx.REPOSITORY_CLASS
    )
    assert len(repository) == 15
    clean = _clean()
    clean_wrappers = {
        control_id: _evaluate(_bundle_of(clean, control_id), clean, control_id)
        for control_id in fx.CONTROL_IDS
    }
    for label, repeat in (
        ("repeated_record_other_digest", _repeat_other_digest),
        ("repeated_record_same_body", _repeat_same_body),
        ("repeated_observation", _repeat_observation),
    ):
        case = copy.deepcopy(clean)
        repeat(case)
        for control_id in fx.CONTROL_IDS:
            bundle = _bundle_of(case, control_id)
            wrapper = _evaluate(bundle, case, control_id)
            if control_id in repository:
                got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
                assert got == CONFLICTING, (label, control_id, got, CONFLICTING)
                assert bundle["problems"] == [REPEATED], (label, control_id, bundle["problems"])
                assert bundle["observed"] is None, (label, control_id, bundle["observed"])
            else:
                assert wrapper == clean_wrappers[control_id], (label, control_id)


_C009 = "EMS-CTRL-009"
MALFORMED = ("UNSUPPORTED", ("APPLICABILITY_RECORD_MALFORMED",))
NOT_INVOKED_ABSENT = ("UNSUPPORTED", ("EVALUATOR_NOT_INVOKED", "EMS_NOT_APPLICABLE_RULE_ABSENT"))
RESOLVER_KEYS = frozenset(
    {
        "control_id",
        "applicability",
        "code",
        "applicability_rule_citations",
        "ems_unresolved_reason",
        "ems_required_non_repository_authority",
        "resolution_basis",
    }
)


@functools.cache
def _real_records() -> tuple:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    return tuple(gate.real_applicability_records(profile))


def _run_with(record: object, clean: dict, control_id: str = _C009) -> dict:
    bundle = _bundle_of(clean, control_id)
    return evaluators.evaluate_control(bundle, record, clean["criteria"].get(control_id))


def _result_of(wrapper: dict) -> tuple:
    return (dm.outcome_of(wrapper), dm.codes_of(wrapper))


def test_an_applicability_record_is_bound_to_its_control() -> None:
    clean = _clean()
    seam_record = clean["applicability"][_C009]
    rows = (
        ("seam", seam_record, PASSED),
        ("bound", dict(seam_record, control_id=_C009), PASSED),
        ("misbound_unknown", dict(seam_record, control_id="EMS-CTRL-777"), MALFORMED),
        ("misbound_other", dict(seam_record, control_id="EMS-CTRL-010"), MALFORMED),
        (
            "ems_stamp_without_control",
            dict(seam_record, applicability_source="EMS_AUTHORITY"),
            MALFORMED,
        ),
        ("unknown_key", dict(seam_record, extra_key=1), MALFORMED),
    )
    for label, record, expected in rows:
        got = _result_of(_run_with(record, clean))
        assert got == expected, (label, got, expected)
    real = {record["control_id"]: record for record in _real_records()}
    stamped = seam.ems_authority_records(_real_records())
    assert set(real) == set(fx.CONTROL_IDS)
    filed_under_another = _run_with(stamped["EMS-CTRL-010"], clean)
    got = _result_of(filed_under_another)
    assert got == MALFORMED, ("real_filed_under_another", got, MALFORMED)
    for control_id in fx.CONTROL_IDS:
        wrapper = _run_with(stamped[control_id], clean, control_id)
        got = _result_of(wrapper)
        assert got == NOT_INVOKED_ABSENT, ("real_own", control_id, got, NOT_INVOKED_ABSENT)
        assert wrapper["applicability_source"] == "EMS_AUTHORITY", control_id


def _frozen_validator(name: str) -> Draft202012Validator:
    schema = json.loads(builder.SCHEMA_PATH.read_bytes().decode("utf-8"))
    return Draft202012Validator({"$ref": f"#/$defs/{name}", "$defs": schema["$defs"]})


def _fixture_variant_validator() -> Draft202012Validator:
    schema = json.loads(builder.SCHEMA_PATH.read_bytes().decode("utf-8"))
    return Draft202012Validator(builder.variant_schema(schema, builder.FIXTURE_VARIANT))


def _not_applicable(code: object, citations: list) -> dict:
    return {
        "applicability": "NOT_APPLICABLE",
        "code": code,
        "applicability_rule_citations": citations,
        "applicability_source": seam.TEST_ONLY_SEAM,
    }


def _echoed_texts(wrapper: dict) -> list[str]:
    body = wrapper["control_result"]
    texts = [body["rationale"]["summary"], *body["rationale"]["condition_codes"]]
    texts.extend(json.dumps(citation) for citation in body["applicability_rule_citations"])
    unresolved = wrapper["unresolved_condition"]
    if unresolved is not None:
        texts.extend([unresolved["detail"], unresolved["condition_code"]])
    return texts


_GOOD_COMMIT = "a" * 40
_GOOD_BLOB = "b" * 40
_GOOD_PATH = "docs/rule.json"
_GOOD_CITATION = {"ems_commit": _GOOD_COMMIT, "path": _GOOD_PATH, "blob": _GOOD_BLOB}
_EVALUATOR_NOT_INVOKED = "EVALUATOR_NOT_INVOKED"
_NOT_APPLICABLE_CODE = "RESOLVED_NOT_APPLICABLE"
_ARABIC_DIGIT = chr(0x663)
_A_GRAVE = chr(0xC0)
_E_ACUTE = chr(0xE9)
CODE_CORPUS = (
    _NOT_APPLICABLE_CODE,
    "ABC",
    "A_1",
    "A" * 64,
    "AB",
    "A" * 65,
    "ABC\n",
    "ABC\t",
    "resolved_not_applicable",
    "1ABC",
    "_ABC",
    "ABC DEF",
    "ABC" + _ARABIC_DIGIT,
    _A_GRAVE + "BC",
    "free text with\nnewline",
    "",
    5,
    None,
    ["ABC"],
)
COMMIT_CORPUS = (
    _GOOD_COMMIT,
    "0123456789abcdef" * 2 + "01234567",
    "a" * 39,
    "a" * 41,
    "A" * 40,
    "a" * 39 + "\n",
    "a" * 39 + "\t",
    "a" * 39 + _ARABIC_DIGIT,
    "a" * 20 + "A" + "a" * 19,
    "g" * 40,
    "zz",
    "",
    5,
    None,
)
PATH_CORPUS = (
    _GOOD_PATH,
    "a",
    "a/b/c.txt",
    "x" * 400,
    "x" * 401,
    "...",
    "a..b",
    "docs/rule.json\n",
    "docs/\trule",
    "",
    "/docs/rule.json",
    "docs//rule.json",
    "docs/rule.json/",
    "docs/./rule.json",
    "docs/../rule.json",
    "../x",
    ".",
    "..",
    "docs/rule .json",
    "docs/r" + _E_ACUTE + "gle.json",
    "docs/rule" + _ARABIC_DIGIT,
    5,
    None,
)


def _citation_corpus() -> list:
    corpus: list = []
    for value in COMMIT_CORPUS:
        corpus.append(dict(_GOOD_CITATION, ems_commit=value))
        corpus.append(dict(_GOOD_CITATION, blob=value))
    for value in PATH_CORPUS:
        corpus.append(dict(_GOOD_CITATION, path=value))
    corpus += [
        {"ems_commit": _GOOD_COMMIT, "path": _GOOD_PATH},
        dict(_GOOD_CITATION, extra="x"),
        None,
        "text",
        5,
        [],
    ]
    return corpus


def test_an_applicability_code_or_citation_is_validated_before_it_is_echoed() -> None:
    clean = _clean()
    fixture_validator = _fixture_variant_validator()
    free_text = "free text with\nnewline"
    lower_case = "resolved_not_applicable"
    refused_rows = (
        ("free_text_code", _not_applicable(free_text, []), free_text),
        ("lower_case_code", _not_applicable(lower_case, []), lower_case),
        (
            "citation_bad_commit",
            _not_applicable(_NOT_APPLICABLE_CODE, [dict(_GOOD_CITATION, ems_commit="zz")]),
            "zz",
        ),
        (
            "citation_path_traversal",
            _not_applicable(_NOT_APPLICABLE_CODE, [dict(_GOOD_CITATION, path="../x")]),
            "../x",
        ),
    )
    for label, record, offender in refused_rows:
        wrapper = _run_with(record, clean)
        got = _result_of(wrapper)
        assert got == MALFORMED, (label, got, MALFORMED)
        body = wrapper["control_result"]
        assert body["applicability_rule_citations"] == [], (label, body)
        for text in _echoed_texts(wrapper):
            assert offender not in text, (label, text)
        assert fixture_validator.is_valid(wrapper), (label, "the wrapper does not validate")
    carried = _run_with(_not_applicable(_NOT_APPLICABLE_CODE, [dict(_GOOD_CITATION)]), clean)
    assert _result_of(carried) == ("UNSUPPORTED", (_EVALUATOR_NOT_INVOKED, _NOT_APPLICABLE_CODE))
    assert carried["control_result"]["applicability_rule_citations"] == [_GOOD_CITATION]
    assert fixture_validator.is_valid(carried), "citation_valid"

    assert len(CODE_CORPUS) >= 12 and len(_citation_corpus()) >= 12
    code_validator = _frozen_validator("condition_code")
    for value in CODE_CORPUS:
        refused = _result_of(_run_with(_not_applicable(value, []), clean)) == MALFORMED
        assert refused == (not code_validator.is_valid(value)), ("code", value, refused)
    citation_validator = _frozen_validator("applicability_rule_citation")
    for value in _citation_corpus():
        record = _not_applicable(_NOT_APPLICABLE_CODE, [value])
        refused = _result_of(_run_with(record, clean)) == MALFORMED
        assert refused == (not citation_validator.is_valid(value)), ("citation", value, refused)


_FIELD_OUTPUT_CONTROL = "EMS-CTRL-018"
_FIELD_READ = "security_and_analysis.secret_scanning.status"
_NO_BREAK_SPACE = chr(0xA0)
_PADDED_LONG = "a" * 1999 + " " + "b" * 10
# (label, the secret_scanning.status value, the observed text the detail must carry)
DETAIL_ROWS = (
    ("empty", "", json.dumps("")),
    ("leading_space", " enabled", json.dumps(" enabled")),
    ("trailing_space", "enabled ", json.dumps("enabled ")),
    ("no_break_space", _NO_BREAK_SPACE, json.dumps(_NO_BREAK_SPACE)),
    ("clip_leaves_edge_space", _PADDED_LONG, json.dumps(_PADDED_LONG[:2000])),
    ("plain", "disabled", "disabled"),
    ("control_character", "ena\nbled", json.dumps("ena\nbled")),
)


def test_a_fail_detail_always_validates_against_its_own_schema() -> None:
    validator = _fixture_variant_validator()
    assert DETAIL_ROWS[0][0] == "empty"
    for label, value, text in DETAIL_ROWS:
        document = {"security_and_analysis": {"secret_scanning": {"status": value}}}
        case = fx.build_case(content_overrides={"S018_REPOSITORY_METADATA": _canonical(document)})
        wrapper = _evaluate(_bundle_of(case, _FIELD_OUTPUT_CONTROL), case, _FIELD_OUTPUT_CONTROL)
        got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
        assert got == MISMATCHED, (label, got, MISMATCHED)
        assert validator.is_valid(wrapper), (label, "the wrapper does not validate", wrapper)
        want = {"read": _FIELD_READ, "expected": "enabled", "observed": text}
        assert wrapper["mismatch_detail"] == want, (label, wrapper["mismatch_detail"], want)


_TAG_OFFERED = [sc.SYNTHETIC_ONLY_VALUE_A, sc.SYNTHETIC_ONLY_VALUE_B]
_READ_013 = "rulesets[].target and rulesets[].conditions.ref_name.include"
_EXPECTED_013 = json.dumps([sc.SYNTHETIC_ONLY_TAG_PATTERN], separators=(",", ":"))
_READ_079 = "files.readme and files.security"
_PACKED_14 = "[0," + ",".join(["1"] * (sc.TEST_SAMPLE_SIZE - 1)) + "]"
# (control, expected text, observed text), the cases whose observed value does not change
UNCHANGED_ROWS = (
    ("EMS-CTRL-009", "true", "false"),
    ("EMS-CTRL-010", "2", "1"),
    ("EMS-CTRL-014", "1", _PACKED_14),
    ("EMS-CTRL-039", "2", "[1]"),
    ("EMS-CTRL-018", "enabled", "disabled"),
)


def _digest_reference(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def _failed_with(case: dict, control_id: str, code: str) -> dict:
    wrapper = _evaluate(_bundle_of(case, control_id), case, control_id)
    got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
    assert got == ("FAIL", (code,)), (control_id, got)
    return wrapper


def _no_observed_text_in_output(wrapper: dict, forbidden: list[str], where: object) -> None:
    summary = wrapper["control_result"]["rationale"]["summary"]
    for text in forbidden:
        assert text not in json.dumps(wrapper["mismatch_detail"]), (where, text, "detail")
        assert text not in summary, (where, text, "summary")


def test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value() -> None:
    other = sc.SYNTHETIC_ONLY_OTHER_PATTERN
    wrapper = _failed_with(fx.mismatch_case("EMS-CTRL-013"), "EMS-CTRL-013", "FIELD_VALUE_MISMATCH")
    want = _digest_reference(json.dumps([other], separators=(",", ":")))
    assert wrapper["mismatch_detail"]["observed"] == want, ("013_mismatch_case", want)
    _no_observed_text_in_output(wrapper, [other], "013_mismatch_case")
    detail = wrapper["mismatch_detail"]
    assert (detail["read"], detail["expected"]) == (_READ_013, _EXPECTED_013), "013_mismatch_case"

    reply = [_ruleset("tag", list(_TAG_OFFERED))]
    case = fx.build_case(content_overrides={"S013_RULESETS": _canonical(reply)})
    wrapper = _failed_with(case, "EMS-CTRL-013", "FIELD_VALUE_MISMATCH")
    want = _digest_reference(json.dumps(_TAG_OFFERED, separators=(",", ":")))
    assert wrapper["mismatch_detail"]["observed"] == want, ("013_two_includes", want)
    _no_observed_text_in_output(wrapper, _TAG_OFFERED, "013_two_includes")
    detail = wrapper["mismatch_detail"]
    assert (detail["read"], detail["expected"]) == (_READ_013, _EXPECTED_013), "013_two_includes"

    case = fx.mismatch_case("EMS-CTRL-079")
    wrapper = _failed_with(case, "EMS-CTRL-079", "ARTIFACT_NOT_OBSERVED")
    want = _digest_reference("[true,false]")
    assert wrapper["mismatch_detail"]["observed"] == want, ("079_mismatch_case", want)
    _no_observed_text_in_output(wrapper, ["[true,false]"], "079_mismatch_case")
    detail = wrapper["mismatch_detail"]
    assert (detail["read"], detail["expected"]) == (_READ_079, "present"), "079_mismatch_case"

    for control_id, expected, observed in UNCHANGED_ROWS:
        wrapper = _failed_with(fx.mismatch_case(control_id), control_id, "FIELD_VALUE_MISMATCH")
        detail = wrapper["mismatch_detail"]
        assert detail["observed"] == observed, (control_id, detail["observed"], observed)
        assert (detail["read"], detail["expected"]) == (
            collectors.READ_DESCRIPTIONS[control_id],
            expected,
        ), control_id

    case = fx.mismatch_case("EMS-CTRL-042")
    wrapper = _failed_with(case, "EMS-CTRL-042", "ARTIFACT_NOT_OBSERVED")
    text = _bundle_of(case, "EMS-CTRL-042")["observed"]
    assert wrapper["mismatch_detail"]["observed"] == _digest_reference(text), "042_mismatch_case"


_ITEM_A = "CRITERION_009"
_ITEM_B = "CRITERION_010"
_LABEL_A = "Do not admit"
_LABEL_B = "Admit as proposed"


def _body_problem(item: str) -> str:
    return f"{item}: ruling body is neither the sentinel nor exactly one option line"


def _grammar_problem(item: str) -> str:
    return f"{item}: ruling body carries a line outside its three-line grammar"


def _heading_problem(item: str) -> str:
    return f"{item}: item heading is duplicated or missing"


def _heading_line(item: str) -> str:
    return f"## {item} {chr(0x2014)} {g.ITEM_TITLES[item]}"


def _ruled_pair(notes: str, labels: tuple = (_LABEL_A, _LABEL_B)) -> str:
    """In memory only: the skeleton with two items recorded as ruled, the first with `notes`."""
    selections = dict(zip((_ITEM_A, _ITEM_B), labels, strict=True))
    return g.ruled_variant(g.render_checkpoint_skeleton(), selections, {_ITEM_A: notes})


def test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled() -> None:
    skeleton = g.render_checkpoint_skeleton()
    sentinel = f"\n\n{g.NOT_YET_RULED_SENTINEL}\n"
    assert g.asked_item_problems(skeleton) == [], "skeleton"
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED", "skeleton"
    assert all(value is None for value in g.ruled_selection(skeleton).values()), "skeleton"
    everything = g.ruled_variant(skeleton, {item: g.NOT_RULING_NOW for item in g.ITEM_IDS})
    assert g.asked_item_problems(everything) == [], "all_ruled"

    unparseable = skeleton.replace(sentinel, "\n\napproved\n", 1)
    assert unparseable != skeleton
    problems = g.asked_item_problems(unparseable)
    assert _body_problem(_ITEM_A) in problems, ("unparseable_body", problems)
    assert g.checkpoint_state(unparseable) == "PERFORMED", "unparseable_body"

    missing = skeleton.replace(_heading_line(_ITEM_A) + "\n", "", 1)
    assert missing != skeleton
    problems = g.asked_item_problems(missing)
    assert _heading_problem(_ITEM_A) in problems, ("heading_missing", problems)
    assert g.checkpoint_state(missing) == "PERFORMED", "heading_missing"

    injected = _ruled_pair("first\n" + _heading_line(_ITEM_B) + "\nrest")
    problems = g.asked_item_problems(injected)
    assert _heading_problem(_ITEM_B) in problems, ("exact_heading_in_note", problems)
    assert g.ruled_selection(injected)[_ITEM_B] is None, "exact_heading_in_note"
    assert g.checkpoint_state(injected) == "PERFORMED", "exact_heading_in_note"


def test_free_text_notes_cannot_displace_or_erase_a_selection() -> None:
    skeleton = g.render_checkpoint_skeleton()
    option_line = f'**Option selected (verbatim):** "{_LABEL_B}"'
    notes = "first\n" + option_line + "\nrest"
    variant = g.ruled_variant(skeleton, {_ITEM_A: _LABEL_A}, {_ITEM_A: notes})
    assert g.ruled_selection(variant)[_ITEM_A] == _LABEL_A, "option_line_in_note"
    problems = g.asked_item_problems(variant)
    assert _grammar_problem(_ITEM_A) in problems, ("option_line_in_note", problems)
    assert g.checkpoint_state(variant) == "PERFORMED", "option_line_in_note"

    variant = _ruled_pair("first\n## " + _ITEM_B + f" {chr(0x2014)} fake\nrest")
    selections = g.ruled_selection(variant)
    assert (selections[_ITEM_A], selections[_ITEM_B]) == (_LABEL_A, _LABEL_B), "heading_in_note"
    problems = g.asked_item_problems(variant)
    assert _grammar_problem(_ITEM_A) in problems, ("heading_in_note", problems)

    note = "`Admit as proposed`; `Do not admit`"
    variant = g.ruled_variant(skeleton, {_ITEM_A: "Other"}, {_ITEM_A: note})
    assert g.asked_item_problems(variant) == [], "backticks_in_note"
    assert g.ruled_selection(variant)[_ITEM_A] == "Other", "backticks_in_note"
    assert g.free_text_notes(variant, _ITEM_A) == note, "backticks_in_note"
    offered = g.offered_labels(variant, _ITEM_A)
    assert offered == g.OFFERED_OPTIONS[_ITEM_A], "backticks_in_note"


_REFUSED_TEXT = "refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison"
_MATCH_TAIL = "; MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW"
_MISMATCH_TAIL = "; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED"
_EMPTY_TAIL = "; with no member the aggregate is MISMATCH under EVERY and under ANY"
_TAG_PROBE = '[{"target":"tag","conditions":{"ref_name":{"include":%s}}}]'
_REVIEWER = '{"reviewer":{"login":"a"}}'
_RULESETS_013 = (
    ("[]", "observed fact []" + _EMPTY_TAIL),
    (
        '[{"target":"branch","conditions":{"ref_name":{"include":["example-entry"]}}}]',
        "observed fact []" + _EMPTY_TAIL,
    ),
    (_TAG_PROBE % '["example-entry"]', 'observed fact ["example-entry"]'),
    ('[{"target":"tag"}]', _REFUSED_TEXT),
    (_TAG_PROBE % "[]", _REFUSED_TEXT),
    (_TAG_PROBE % '"example-entry"', _REFUSED_TEXT),
    (_TAG_PROBE % "[1]", _REFUSED_TEXT),
    ("[7]", _REFUSED_TEXT),
    ('{"message":"Not Found"}', _REFUSED_TEXT),
)
_LICENSE_020 = (
    ('{"license":{"spdx_id":"EXAMPLE-ID"}}', "observed fact true" + _MATCH_TAIL),
    ('{"license":null}', "observed fact false" + _MISMATCH_TAIL),
    ('{"license":{"spdx_id":null}}', "observed fact false" + _MISMATCH_TAIL),
    ('{"license":{"spdx_id":""}}', _REFUSED_TEXT),
    ('{"license":{}}', _REFUSED_TEXT),
    ("{}", _REFUSED_TEXT),
    ('{"message":"Not Found"}', _REFUSED_TEXT),
    ("[]", _REFUSED_TEXT),
    ('{"license":{"spdx_id":0}}', _REFUSED_TEXT),
)
_SBOM_021 = (
    ('{"sbom":{"packages":[{"name":"example"}]}}', "observed fact true" + _MATCH_TAIL),
    ('{"sbom":{"packages":[]}}', "observed fact false" + _MISMATCH_TAIL),
    ('{"sbom":{"packages":null}}', _REFUSED_TEXT),
    ('{"sbom":{}}', _REFUSED_TEXT),
    ("{}", _REFUSED_TEXT),
    ('{"message":"Not Found"}', _REFUSED_TEXT),
    ("[]", _REFUSED_TEXT),
    ('{"sbom":{"packages":[null]}}', _REFUSED_TEXT),
    ('{"sbom":{"packages":5}}', _REFUSED_TEXT),
)
_ENVIRONMENTS_039 = (
    ('{"environments":[]}', "observed fact []" + _EMPTY_TAIL),
    (
        '{"environments":[{"protection_rules":[{"reviewers":['
        + _REVIEWER
        + ","
        + _REVIEWER
        + "]}]}]}",
        "observed fact [2]",
    ),
    ('{"environments":[{"protection_rules":[]}]}', "observed fact [0]"),
    ('{"environments":[{}]}', "observed fact [0]"),
    ('{"environments":[{"protection_rules":"x"}]}', _REFUSED_TEXT),
    ('{"environments":[{"protection_rules":[{"reviewers":[null]}]}]}', _REFUSED_TEXT),
    ('{"environments":[{"protection_rules":[{"reviewers":[{"id":1}]}]}]}', _REFUSED_TEXT),
    ('{"message":"Not Found"}', _REFUSED_TEXT),
)
_PROFILE_079 = (
    (
        '{"files":{"readme":{"name":"a"},"security":{"name":"b"}}}',
        "observed fact [true,true]" + _MATCH_TAIL,
    ),
    (
        '{"files":{"readme":{"name":"a"},"security":null}}',
        "observed fact [true,false]" + _MISMATCH_TAIL,
    ),
    ('{"files":{"readme":{"name":"a"}}}', _REFUSED_TEXT),
    ('{"files":{"readme":7,"security":true}}', _REFUSED_TEXT),
    ("{}", _REFUSED_TEXT),
    ('{"message":"Not Found"}', _REFUSED_TEXT),
    ("[]", _REFUSED_TEXT),
)
SHAPE_ROWS = {
    "EMS-CTRL-013": _RULESETS_013,
    "EMS-CTRL-020": _LICENSE_020,
    "EMS-CTRL-021": _SBOM_021,
    "EMS-CTRL-039": _ENVIRONMENTS_039,
    "EMS-CTRL-079": _PROFILE_079,
}
_SHAPE_SLOT = {
    "EMS-CTRL-013": "S013_RULESETS",
    "EMS-CTRL-020": "S020_LICENSE",
    "EMS-CTRL-021": "S021_SBOM",
    "EMS-CTRL-039": "S039_ENVIRONMENTS",
    "EMS-CTRL-079": "S079_COMMUNITY_PROFILE",
}
_VERDICT_OF_OUTCOME = {"HUMAN_REVIEW_REQUIRED": "MATCH", "FAIL": "MISMATCH"}


def _with_aggregation(control_id: str, aggregation: str) -> dict:
    criteria = sc.all_admitted_test_criteria()
    criteria[control_id]["ruled_values"]["AGGREGATION"] = aggregation
    return criteria


def _derived_reading(control_id: str, probe: str) -> str:
    """The 'Read as' text from the bundle and the wrappers alone, end to end."""
    slot_id = _SHAPE_SLOT[control_id]
    overrides = {slot_id: probe.encode("utf-8")}
    case = fx.build_case(content_overrides=overrides)
    bundle = _bundle_of(case, control_id)
    wrapper = _evaluate(bundle, case, control_id)
    outcome, codes = dm.outcome_of(wrapper), dm.codes_of(wrapper)
    if (outcome, codes) == REFUSED:
        problems = _slot_problems_of(bundle)[slot_id]
        assert len(problems) == 1, (control_id, probe, problems)
        return f"refused: {problems[0]}, stopped as {codes[0]} before any comparison"
    text = "observed fact " + json.dumps(bundle["observed"], separators=(",", ":"))
    if control_id in ("EMS-CTRL-020", "EMS-CTRL-021", "EMS-CTRL-079"):
        return text + f"; {_VERDICT_OF_OUTCOME[outcome]} gives {outcome} with {codes[0]}"
    if bundle["observed"] == []:
        verdicts = set()
        for aggregation in ("EVERY", "ANY"):
            criteria = _with_aggregation(control_id, aggregation)
            other = fx.build_case(content_overrides=overrides, criteria=criteria)
            result = _evaluate(_bundle_of(other, control_id), other, control_id)
            verdicts.add(_VERDICT_OF_OUTCOME.get(dm.outcome_of(result), dm.outcome_of(result)))
        assert verdicts == {"MISMATCH"}, (control_id, probe, verdicts)
        return text + _EMPTY_TAIL
    return text


def test_the_packet_states_reply_shapes_from_the_collectors_own_reading() -> None:
    packet = g.PACKET_PATH.read_bytes().decode("utf-8")
    assert sum(len(rows) for rows in SHAPE_ROWS.values()) == 42
    for control_id, rows in SHAPE_ROWS.items():
        section = g.packet_section(packet, f"## CRITERION_{control_id[-3:]}")
        for probe, read_as in rows:
            row = f"| `{probe}` | {read_as} |"
            assert row in section, (control_id, probe, "the row is absent from the packet")
            derived = _derived_reading(control_id, probe)
            assert derived == read_as, (control_id, probe, derived, read_as)
    typed = {
        control_id: tuple(probe for probe, _read in rows) for control_id, rows in SHAPE_ROWS.items()
    }
    assert g.SHAPE_PROBES == typed


_S014 = (
    "- A recorded sample shorter than the ruled size, an empty one included, stops at "
    "EVIDENCE_INSUFFICIENT before any comparison, for every offered SAMPLE_SIZE_014 value "
    "(5, 10, 25); no comparison runs over an empty sample."
)
_S013_REFUSED_TEXT = (
    "- A tag-target ruleset whose include list is absent, empty, not a list, or holds a member "
    "that is not a non-empty string is refused under both options (READ_PATH_ABSENT, stopped as "
    "EVIDENCE_MALFORMED); it is never dropped."
)
_S013_EMPTY = (
    "- With no tag-target ruleset the member list is empty and the aggregate is MISMATCH under "
    "EVERY and under ANY."
)
_S039 = (
    "- Each reviewers entry is counted once, a repeated entry included. A reviewers member that "
    "is not an object carrying a reviewer object, a reviewers value that is not a list, a rule "
    "that is not an object, or a protection_rules value that is not a list is refused "
    "(READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED)."
)
_QUESTIONS_DIGEST = "2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a"
_INSUFFICIENT_PAIR = ("UNSUPPORTED", ("EVIDENCE_INSUFFICIENT",))


def _pull_requests_reply(count: int) -> bytes:
    nodes = [
        {"number": number, "closingIssuesReferences": {"totalCount": 1}}
        for number in range(1, count + 1)
    ]
    document = {"data": {"repository": {"pullRequests": {"nodes": nodes}}}}
    return _canonical(document)


def test_the_packet_states_the_short_sample_and_unusable_include_behaviour() -> None:
    packet = g.PACKET_PATH.read_bytes().decode("utf-8")
    for statement, heading in (
        (_S014, "## CRITERION_014"),
        (_S014, "## READING_014"),
        (_S013_REFUSED_TEXT, "## READING_013"),
        (_S013_EMPTY, "## READING_013"),
        (_S039, "## REVIEW_COUNT_039"),
    ):
        assert statement in g.packet_section(packet, heading), (heading, statement)
    assert "36-18-SUMMARY.md" in packet and "36-16-SUMMARY.md" not in packet
    assert "(Recommended)" not in packet
    for size in (5, 10, 25):
        for aggregation in ("EVERY", "ANY"):
            for count in (0, size - 1):
                criteria = sc.all_admitted_test_criteria()
                criteria["EMS-CTRL-014"]["ruled_values"]["SAMPLE_SIZE"] = size
                criteria["EMS-CTRL-014"]["ruled_values"]["AGGREGATION"] = aggregation
                overrides = {"S014_PULL_REQUESTS": _pull_requests_reply(count)}
                case = fx.build_case(content_overrides=overrides, criteria=criteria)
                wrapper = _evaluate(_bundle_of(case, "EMS-CTRL-014"), case, "EMS-CTRL-014")
                got = (dm.outcome_of(wrapper), dm.codes_of(wrapper))
                assert got == _INSUFFICIENT_PAIR, (size, aggregation, count, got)
    assert tuple(g.offered_values("SAMPLE_SIZE_014")) == (5, 10, 25)
    blob = json.dumps(
        [g.ITEM_IDS, g.ITEM_HEADERS, g.QUESTIONS, g.OFFERED_OPTIONS, g.OPTION_DESCRIPTIONS],
        sort_keys=True,
        separators=(",", ":"),
    )
    assert hashlib.sha256(blob.encode("utf-8")).hexdigest() == _QUESTIONS_DIGEST


def test_the_real_resolver_records_carry_only_the_admitted_keys() -> None:
    real = _real_records()
    assert len(real) == 21
    assert {record["control_id"] for record in real} == set(fx.CONTROL_IDS)
    for record in real:
        assert set(record) == RESOLVER_KEYS, (record["control_id"], sorted(record))
    clean = _clean()
    stamped = seam.ems_authority_records(real)
    for control_id in fx.CONTROL_IDS:
        assert stamped[control_id]["control_id"] == control_id
        got = _result_of(_run_with(stamped[control_id], clean, control_id))
        assert got == NOT_INVOKED_ABSENT, (control_id, got, NOT_INVOKED_ABSENT)


_ID_CONTROLS = ("EMS-CTRL-009", "EMS-CTRL-030")
_ARABIC_ONE = chr(0x661)
_FULLWIDTH_ONE = chr(0xFF11)
_FULLWIDTH_E = chr(0xFF25)
# (label, the id that replaces the control's first record id); each is refused
BAD_ID_ROWS = (
    ("short_id", "EV-1"),
    ("trailing_space", "EV-0001 "),
    ("trailing_newline", "EV-0001\n"),
    ("lower_case", "ev-0001"),
    ("five_digits", "EV-00001"),
    ("single_letter", "x"),
    ("empty_string", ""),
    ("arabic_digit", "EV-000" + _ARABIC_ONE),
)
# Equivalence with the frozen definition: refused exactly when `evidence_record_id` rejects it.
ID_EQUIVALENCE_CORPUS = (
    "EV-0000",
    "EV-9999",
    "EV-0500",
    "EV-1234",
    "EV-123",
    "EV-12345",
    "EV-000\n",
    "EV-0001\n",
    "EV-000\t",
    "ev-0001",
    "EV_0001",
    " EV-0001",
    "EV-000" + _ARABIC_ONE,
    "EV-000" + _FULLWIDTH_ONE,
    _FULLWIDTH_E + "V-0001",
    "EV-0001EV-0001",
    "",
)


def _rename_first_record(case: dict, control_id: str, new_id: str) -> dict:
    """A deep copy of `case` with the control's first record id renamed consistently in the class
    entry's records and observations and in the observed_content key."""
    old = fx.RECORD_ID_BY_SLOT[fx.SLOTS_BY_CONTROL[control_id][0]]
    mutated = copy.deepcopy(case)
    entry = _class_entry_of(mutated, control_id)
    for field in ("records", "observations"):
        for item in entry[field]:
            if item["evidence_record_id"] == old:
                item["evidence_record_id"] = new_id
    held = mutated["observed_content"]
    held[new_id] = held.pop(old)
    return mutated


def _cited_ids_of(wrapper: dict) -> list:
    return wrapper["control_result"]["evidence_citations"]


def _check_id_row(label: str, case: dict, control_id: str, expected: tuple, clean: dict) -> None:
    """The four assertions of one row for one renamed control, in the order they are made."""
    validator = _fixture_variant_validator()
    id_validator = _frozen_validator("evidence_record_id")
    bundle = _bundle_of(case, control_id)
    wrapper = _evaluate(bundle, case, control_id)
    where = (label, control_id)
    assert validator.is_valid(wrapper), (where, "the wrapper does not validate", wrapper)
    cited = _cited_ids_of(wrapper)
    assert all(id_validator.is_valid(item) for item in cited), (where, "cited", cited)
    assert _result_of(wrapper) == expected, (where, _result_of(wrapper), expected)
    if expected == REFUSED:
        assert bundle["problems"] == [collectors.ACQUISITION_OUTPUT_MALFORMED], (
            where,
            bundle["problems"],
        )
        assert bundle["observed"] is None, (where, bundle["observed"])
        assert all(id_validator.is_valid(item) for item in bundle["evidence_record_ids"]), (
            where,
            bundle["evidence_record_ids"],
        )
    for other in fx.CONTROL_IDS:
        if other == control_id:
            continue
        result = _evaluate(_bundle_of(case, other), case, other)
        if fx.CLASS_BY_CONTROL[other] == fx.CLASS_BY_CONTROL[control_id] and expected == REFUSED:
            assert _result_of(result) == REFUSED, (where, other, _result_of(result))
        else:
            assert result == clean[other], (where, other, "differs from its clean result")


def test_a_record_id_outside_the_frozen_shape_is_refused_never_cited() -> None:
    base = _clean()
    clean = {c: _evaluate(_bundle_of(base, c), base, c) for c in fx.CONTROL_IDS}
    assert len(BAD_ID_ROWS) == 8
    for label, new_id in BAD_ID_ROWS:
        for control_id in _ID_CONTROLS:
            case = _rename_first_record(base, control_id, new_id)
            _check_id_row(label, case, control_id, REFUSED, clean)
    for control_id in _ID_CONTROLS:
        case = _rename_first_record(base, control_id, "EV-7777")
        wrapper = _evaluate(_bundle_of(case, control_id), case, control_id)
        where = ("well_formed", control_id)
        assert _result_of(wrapper) == _result_of(clean[control_id]), (where, _result_of(wrapper))
        assert _cited_ids_of(wrapper) == ["EV-7777"], (where, _cited_ids_of(wrapper))
        assert _fixture_variant_validator().is_valid(wrapper), (where, "does not validate")
    for control_id in _ID_CONTROLS:
        case = copy.deepcopy(base)
        entry = _class_entry_of(case, control_id)
        entry["records"] = [*entry["records"], {"evidence_record_id": 5}]
        _check_id_row("non_string_member", case, control_id, REFUSED, clean)
    validator = _frozen_validator("evidence_record_id")
    assert len(ID_EQUIVALENCE_CORPUS) >= 16
    for value in ID_EQUIVALENCE_CORPUS:
        case = _rename_first_record(base, _ID_CONTROLS[0], value)
        refused = _result_of(_evaluate(_bundle_of(case, _C009), case, _C009)) == REFUSED
        assert refused == (not validator.is_valid(value)), ("equivalence", value, refused)


def test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id() -> None:
    clean = _clean()
    for control_id in fx.CONTROL_IDS:
        bundle = _bundle_of(clean, control_id)
        assert bundle["problems"] == [], (control_id, bundle["problems"])
        bundle["evidence_record_ids"] = ["EV-1"]
        wrapper = _evaluate(bundle, clean, control_id)
        assert _result_of(wrapper) == REFUSED, (control_id, _result_of(wrapper))
        assert _cited_ids_of(wrapper) == [], (control_id, _cited_ids_of(wrapper))


_C014 = "EMS-CTRL-014"
_S014_SLOT = "S014_PULL_REQUESTS"
_LEAK = sc.SYNTHETIC_ONLY_VALUE_A
_LEAK_COUNT = {"leak": _LEAK}
_UNRULED = "NOT_RULED"
_THRESHOLD_UNRULED = ("UNSUPPORTED", ("THRESHOLD_NOT_DEVELOPER_RULED",))
_SAMPLE_SENTENCE = (
    "The first N pull request nodes of the recorded reply are taken in recorded order; "
    "fewer than N recorded is EVIDENCE_INSUFFICIENT."
)
_GOOD_NODE = {"number": 1, "closingIssuesReferences": {"totalCount": 1}}


def _counted(count: object) -> dict:
    return {"number": 9, "closingIssuesReferences": {"totalCount": count}}


def _pull_request_nodes(nodes: object) -> bytes:
    return _canonical({"data": {"repository": {"pullRequests": {"nodes": nodes}}}})


_THREE = [_GOOD_NODE] * 3
_FAIL_THEN_LEAK = [_counted(0), _GOOD_NODE, _GOOD_NODE, _counted(_LEAK_COUNT)]
# (label, nodes or None for the mismatch case, aggregation, SAMPLE_SIZE, (outcome, codes),
#  the observed text of the FAIL detail or None, the bundle's observed fact)
SAMPLE_ROWS = (
    ("exactly_n_good", _THREE, "EVERY", 3, PASSED, None, [1, 1, 1]),
    ("good_beyond", [_GOOD_NODE] * 5, "EVERY", 3, PASSED, None, [1] * 5),
    ("zero_beyond", [*_THREE, _counted(0)], "EVERY", 3, PASSED, None, [1, 1, 1, 0]),
    ("null_beyond", [*_THREE, _counted(None)], "EVERY", 3, PASSED, None, [1, 1, 1, None]),
    ("field_absent_beyond", [*_THREE, {}], "EVERY", 3, PASSED, None, [1, 1, 1, None]),
    (
        "object_count_beyond",
        [*_THREE, _counted(_LEAK_COUNT)],
        "EVERY",
        3,
        PASSED,
        None,
        [1, 1, 1, None],
    ),
    ("non_object_node_beyond", [*_THREE, 7], "EVERY", 3, PASSED, None, [1, 1, 1, None]),
    (
        "fail_in_sample_object_beyond",
        _FAIL_THEN_LEAK,
        "EVERY",
        3,
        MISMATCHED,
        "[0,1,1]",
        [0, 1, 1, None],
    ),
    ("mismatch_case", None, "EVERY", 3, MISMATCHED, "[0,1,1]", [0] + [1] * 24),
    ("any_fail_in_sample", _FAIL_THEN_LEAK, "ANY", 3, PASSED, None, [0, 1, 1, None]),
    (
        "null_in_sample",
        [_GOOD_NODE, _counted(None), _GOOD_NODE],
        "EVERY",
        3,
        REFUSED,
        None,
        [1, None, 1],
    ),
    (
        "field_absent_in_sample",
        [_GOOD_NODE, {}, _GOOD_NODE],
        "EVERY",
        3,
        REFUSED,
        None,
        [1, None, 1],
    ),
    (
        "string_count_in_sample",
        [_GOOD_NODE, _counted("1"), _GOOD_NODE],
        "EVERY",
        3,
        REFUSED,
        None,
        [1, None, 1],
    ),
    (
        "bool_count_in_sample",
        [_GOOD_NODE, _counted(True), _GOOD_NODE],
        "EVERY",
        3,
        REFUSED,
        None,
        [1, None, 1],
    ),
    (
        "negative_count_in_sample",
        [_GOOD_NODE, _counted(-1), _GOOD_NODE],
        "EVERY",
        3,
        REFUSED,
        None,
        [1, None, 1],
    ),
    ("unreadable_and_short", [_GOOD_NODE, {}], "EVERY", 3, REFUSED, None, [1, None]),
    ("n_minus_1", [_GOOD_NODE] * 2, "EVERY", 3, INSUFFICIENT, None, [1, 1]),
    ("empty", [], "EVERY", 3, INSUFFICIENT, None, []),
    ("nodes_not_a_list", "x", "EVERY", 3, REFUSED, None, None),
    ("unruled_clean", _THREE, "EVERY", _UNRULED, _THRESHOLD_UNRULED, None, [1, 1, 1]),
    (
        "unruled_field_absent",
        [*_THREE, {}],
        "EVERY",
        _UNRULED,
        REFUSED,
        None,
        [1, 1, 1, None],
    ),
    (
        "unruled_null",
        [*_THREE, _counted(None)],
        "EVERY",
        _UNRULED,
        REFUSED,
        None,
        [1, 1, 1, None],
    ),
)


def _sample_case(nodes: object, aggregation: str, size: object) -> dict:
    criteria = sc.all_admitted_test_criteria()
    criteria[_C014]["ruled_values"]["AGGREGATION"] = aggregation
    criteria[_C014]["ruled_values"]["SAMPLE_SIZE"] = size
    if nodes is None:
        return fx.mismatch_case(_C014, criteria)
    overrides = {_S014_SLOT: _pull_request_nodes(nodes)}
    return fx.build_case(content_overrides=overrides, criteria=criteria)


def test_control_014_reads_and_shows_only_the_ruled_sample() -> None:
    assert len(SAMPLE_ROWS) == 22
    runs = []
    for label, nodes, aggregation, size, expected, _text, _fact in SAMPLE_ROWS:
        case = _sample_case(nodes, aggregation, size)
        bundle = _bundle_of(case, _C014)
        wrapper = _evaluate(bundle, case, _C014)
        got = _result_of(wrapper)
        assert got == expected, ("outcome", label, got, expected)
        runs.append((bundle, wrapper))
    read = collectors.READ_DESCRIPTIONS[_C014]
    for row, (_bundle, wrapper) in zip(SAMPLE_ROWS, runs, strict=True):
        label, text = row[0], row[5]
        want = None if text is None else {"read": read, "expected": "1", "observed": text}
        assert wrapper["mismatch_detail"] == want, ("detail", label, wrapper["mismatch_detail"])
        shown = json.dumps(wrapper["mismatch_detail"])
        assert _LEAK not in shown, ("leak in detail", label, shown)
        summary = wrapper["control_result"]["rationale"]["summary"]
        assert _LEAK not in summary, ("leak in summary", label, summary)
    for row, (bundle, _wrapper) in zip(SAMPLE_ROWS, runs, strict=True):
        label, fact = row[0], row[6]
        assert bundle["observed"] == fact, ("bundle fact", label, bundle["observed"], fact)
        problems = _slot_problems_of(bundle)[_S014_SLOT]
        want = ["READ_PATH_ABSENT"] if label == "nodes_not_a_list" else []
        assert problems == want, ("slot problems", label, problems, want)
    assert _SAMPLE_SENTENCE in g.QUESTIONS["SAMPLE_SIZE_014"], "the pinned sentence"


_HIGH_SURROGATE = chr(0xD83D)
_LOW_SURROGATE = chr(0xDC00)
# The planted values arrive as JSON escapes in the digest-bound reply bytes.
SURROGATE_VALUES = (_HIGH_SURROGATE, _LOW_SURROGATE, "a" + _HIGH_SURROGATE + "b")
# (control, the slot whose reply is overridden, the reply document carrying the planted value)
SURROGATE_PLANTS = (
    (
        "EMS-CTRL-018",
        "S018_REPOSITORY_METADATA",
        lambda value: {"security_and_analysis": {"secret_scanning": {"status": value}}},
    ),
    ("EMS-CTRL-019", "S019_VULNERABILITY_ALERTS", lambda value: {"status": value}),
    ("EMS-CTRL-015", "S015_REPOSITORY_METADATA", lambda value: {"is_template": value}),
    (
        "EMS-CTRL-009",
        "S009_BRANCH_PROTECTION",
        lambda value: {"enforce_admins": {"enabled": value}},
    ),
    (
        "EMS-CTRL-022",
        "S022_REPOSITORY_METADATA",
        lambda value: {"security_and_analysis": {"dependabot_security_updates": {"status": value}}},
    ),
)


def _encoding_error(wrapper: dict) -> str | None:
    """None when the wrapper encodes as UTF-8 the way the repository writes JSON, else the name of
    the error, so a failure is an assertion and never an error."""
    try:
        json.dumps(wrapper, ensure_ascii=False).encode("utf-8")
    except (TypeError, ValueError) as error:
        return type(error).__name__
    return None


def _wrapper_pool() -> list:
    """The fixture pool: clean, mismatch, unruled, degraded and real-authority wrappers."""
    clean = _clean()
    pool = [_evaluate(_bundle_of(clean, c), clean, c) for c in fx.CONTROL_IDS]
    for control_id in dm.ASKED:
        pool.append(dm.evaluate_case(fx.mismatch_case(control_id), control_id))
    for control_id, value_ids in evaluators.REQUIRED_VALUE_IDS.items():
        for value_id in value_ids:
            criteria = copy.deepcopy(clean["criteria"])
            criteria[control_id]["ruled_values"][value_id] = evaluators.NOT_RULED
            pool.append(dm.evaluate_case(dict(clean, criteria=criteria), control_id))
    for control_id in fx.CONTROL_IDS:
        for kind in dm.KINDS:
            pool.append(dm.evaluate_case(fx.degraded_case(control_id, kind), control_id))
    stamped = seam.ems_authority_records(_real_records())
    for control_id in fx.CONTROL_IDS:
        pool.append(_run_with(stamped[control_id], clean, control_id))
    return pool


def test_every_emitted_wrapper_can_be_encoded_as_utf8() -> None:
    validator = _fixture_variant_validator()
    for control_id, slot_id, document_of in SURROGATE_PLANTS:
        for value in SURROGATE_VALUES:
            overrides = {slot_id: _canonical(document_of(value))}
            case = fx.build_case(content_overrides=overrides)
            wrapper = _evaluate(_bundle_of(case, control_id), case, control_id)
            where = (control_id, ascii(value))
            assert _result_of(wrapper) == MISMATCHED, (where, _result_of(wrapper))
            assert _encoding_error(wrapper) is None, (where, _encoding_error(wrapper))
            observed = wrapper["mismatch_detail"]["observed"]
            assert observed == json.dumps(value), (where, ascii(observed))
            assert validator.is_valid(wrapper), (where, "the wrapper does not validate")
    pool = _wrapper_pool()
    assert len(pool) == 193, len(pool)
    for index, wrapper in enumerate(pool):
        assert _encoding_error(wrapper) is None, (index, wrapper["control_id"])


_RECORD_SHA256 = "348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3"
_FREEZE_COMMIT_K3 = "1e27cfa3ee64f31d2134df396e3d5bd64db1ea63"
_RULING_COMMIT_R = "268fca792c965df699d1f0ba7608faec8b421757"
_ITEM_P4 = "CRITERION_009"
_ITEM_OPTION = "CRITERION_010"
_ITEM_PROVENANCE = "PATTERN_042"
_HEADER_PROBLEM = "record: ruling line outside every item's ruling body"
_LABEL_NOT_ADMITTED = "Do not admit"


def _misplaced_problem(item: str) -> str:
    return f"{item}: ruling line outside its ruling body"


def _ruling_lines() -> list[str]:
    """The three lines of a ruled body: the option line, the notes line, the provenance line."""
    return g._ruled_body(_LABEL_NOT_ADMITTED, None).split("\n")


def _insert_before_ruling_heading(text: str, item: str, extra: list[str]) -> str:
    lines = text.split("\n")
    start = lines.index(_heading_line(item))
    ruling = next(i for i in range(start, len(lines)) if lines[i] == "### Developer Ruling")
    lines[ruling:ruling] = extra
    return "\n".join(lines)


def _insert_in_header(text: str, extra: list[str]) -> str:
    lines = text.split("\n")
    first = lines.index(_heading_line(g.ITEM_IDS[0]))
    lines[first:first] = extra
    return "\n".join(lines)


def test_a_ruling_line_outside_its_ruling_body_is_reported() -> None:
    skeleton = g.render_checkpoint_skeleton()
    committed = cb.blob_bytes_at(_FREEZE_COMMIT_K3, g.CHECKPOINT_RELATIVE_PATH)
    option, notes, provenance = _ruling_lines()
    mention = "See **Option selected (verbatim):** for the grammar."
    # (label, record text, the problems, the state, the selections other than None)
    rows = (
        ("skeleton", skeleton, [], "NOT_PERFORMED", {}),
        ("committed_record", committed.decode("utf-8"), [], "NOT_PERFORMED", {}),
        (
            "body_before_ruling_heading",
            _insert_before_ruling_heading(skeleton, _ITEM_P4, [*_ruling_lines(), ""]),
            [_misplaced_problem(_ITEM_P4)],
            "PERFORMED",
            {},
        ),
        (
            "body_in_header",
            _insert_in_header(skeleton, [*_ruling_lines(), ""]),
            [_HEADER_PROBLEM],
            "PERFORMED",
            {},
        ),
        (
            "option_line_before_heading",
            _insert_before_ruling_heading(skeleton, _ITEM_OPTION, [option]),
            [_misplaced_problem(_ITEM_OPTION)],
            "PERFORMED",
            {},
        ),
        (
            "notes_line_in_header",
            _insert_in_header(skeleton, [notes]),
            [_HEADER_PROBLEM],
            "PERFORMED",
            {},
        ),
        (
            "provenance_line_before_heading",
            _insert_before_ruling_heading(skeleton, _ITEM_PROVENANCE, [provenance]),
            [_misplaced_problem(_ITEM_PROVENANCE)],
            "PERFORMED",
            {},
        ),
        ("inline_mention", _insert_in_header(skeleton, [mention]), [], "NOT_PERFORMED", {}),
        (
            "well_ruled",
            g.ruled_variant(skeleton, {_ITEM_P4: _LABEL_NOT_ADMITTED}),
            [],
            "PERFORMED",
            {_ITEM_P4: _LABEL_NOT_ADMITTED},
        ),
    )
    assert len(rows) == 9
    for label, text, problems, state, ruled in rows:
        got = g.asked_item_problems(text)
        assert got == problems, ("problems", label, got, problems)
        assert g.checkpoint_state(text) == state, ("state", label, g.checkpoint_state(text))
        selection = g.ruled_selection(text)
        assert len(selection) == len(g.ITEM_IDS) == 25, ("selections", label)
        chosen = {item: value for item, value in selection.items() if value is not None}
        assert chosen == ruled, ("selection", label, chosen, ruled)
        if label == "committed_record":
            assert hashlib.sha256(committed).hexdigest() == _RECORD_SHA256, "record bytes"
    _assert_the_record_at_the_ruling_commit_is_ruled()


def _assert_the_record_at_the_ruling_commit_is_ruled() -> None:
    """R36-E11: the checkpoint record at its ruling commit reads PERFORMED, with no parser
    problems, 25 selections, and the digest the ruled-criteria record cites for it."""
    cited = json.loads(cb.RECORD_PATH.read_bytes())["checkpoint"]
    assert cited["ruling_commit"] == _RULING_COMMIT_R, "cited ruling commit"
    at_r = cb.blob_bytes_at(_RULING_COMMIT_R, g.CHECKPOINT_RELATIVE_PATH)
    assert hashlib.sha256(at_r).hexdigest() == cited["sha256_at_ruling_commit"], "blob at R"
    assert g.CHECKPOINT_PATH.read_bytes() == at_r, "working tree differs from the blob at R"
    text = at_r.decode("utf-8")
    assert g.asked_item_problems(text) == [], "problems at R"
    assert g.checkpoint_state(text) == "PERFORMED", ("state", "record_at_r")
    selection = g.ruled_selection(text)
    assert len(selection) == len(g.ITEM_IDS) == 25, ("selections", "record_at_r")
    assert all(value is not None for value in selection.values()), "unruled item at R"
