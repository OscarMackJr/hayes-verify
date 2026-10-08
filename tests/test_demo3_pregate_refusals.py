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
import hashlib
import json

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
