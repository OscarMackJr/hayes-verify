"""Phase 36 plan 04: the 21 evaluators, per control (EVAL-01 SC1, EVAL-03).

Each control either compares the observed content to its criterion (a comparison spy records the
control's own kind and observed fact) or emits its recorded reason without consulting a criterion.
A presence-only control never passes (D36-08), a clean mismatch is a failure that names the read,
the expected and the observed value (D36-09), an unruled value has its own reason (D36-03), and
applicability is the first gate under real authority (D36-14). The criteria used here are the
test-only all-admitted set or synthetic values; nothing here is a developer ruling and no value
here is a proposal for the D36-01 checkpoint.
"""

from __future__ import annotations

import copy
import functools
import hashlib

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest

import hayes_verify.demo1a_contracts as contracts
import hayes_verify.demo3_comparison_kinds as kinds
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

ROWS = {row["control_id"]: row for row in fx.DESIGN_ROWS}
ASKED = sc.ASKED_CONTROL_IDS
FIELD_CONTROLS = (
    "EMS-CTRL-009",
    "EMS-CTRL-010",
    "EMS-CTRL-012",
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-015",
    "EMS-CTRL-018",
    "EMS-CTRL-019",
    "EMS-CTRL-022",
    "EMS-CTRL-039",
)
PRESENCE_ASKED = (
    "EMS-CTRL-011",
    "EMS-CTRL-017",
    "EMS-CTRL-020",
    "EMS-CTRL-021",
    "EMS-CTRL-042",
    "EMS-CTRL-079",
)
D36_08_SET = frozenset(PRESENCE_ASKED) | {"EMS-CTRL-033"}
RECORDED = {
    "EMS-CTRL-030": "OWNER_ISSUED_RECORD_ONLY",
    "EMS-CTRL-033": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
    "EMS-CTRL-052": "OWNER_ISSUED_RECORD_ONLY",
    "EMS-CTRL-062": "SHAPE_UNKNOWN",
    "EMS-CTRL-075": "EMS_ISSUED_RECORD_ONLY",
}
REFUSAL_CODES = ["EVALUATOR_NOT_INVOKED", "EMS_NOT_APPLICABLE_RULE_ABSENT"]
CRITERION_STOP_CODES = (
    "CRITERIA_MALFORMED",
    "CRITERION_NOT_ADMITTED",
    "CRITERION_NOT_DEVELOPER_RULED",
    "THRESHOLD_NOT_DEVELOPER_RULED",
    "PATTERN_NOT_DEVELOPER_RULED",
    "READING_NOT_DEVELOPER_RULED",
)
# The value each clean-case FIELD control is compared against, and the well-formed mismatching
# value its mismatch case carries (36-01 contract and test-only all-admitted criteria).
FIELD_FACTS = {
    "EMS-CTRL-009": (True, False),
    "EMS-CTRL-010": (sc.TEST_REVIEW_COUNT, 1),
    "EMS-CTRL-012": (True, False),
    "EMS-CTRL-013": ([sc.SYNTHETIC_ONLY_TAG_PATTERN], [sc.SYNTHETIC_ONLY_OTHER_PATTERN]),
    "EMS-CTRL-014": (sc.TEST_LINK_MINIMUM, [0] + [1] * (sc.TEST_SAMPLE_SIZE - 1)),
    "EMS-CTRL-015": (True, False),
    "EMS-CTRL-018": ("enabled", "disabled"),
    "EMS-CTRL-019": (204, 404),
    "EMS-CTRL-022": ("enabled", "disabled"),
    "EMS-CTRL-039": (sc.TEST_REVIEW_COUNT, [1]),
}
LIST_CONTROLS = ("EMS-CTRL-013", "EMS-CTRL-014", "EMS-CTRL-039", "EMS-CTRL-079")
_CASE = object()


def _expected_clean(control_id: str) -> tuple[str, str]:
    if control_id in RECORDED:
        return ("UNSUPPORTED", RECORDED[control_id])
    if control_id in PRESENCE_ASKED:
        return ("HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW")
    return ("PASS", "CRITERION_MATCHED")


@functools.cache
def _clean() -> dict:
    """The clean case. Shared and read-only: a test that changes anything copies it first."""
    return fx.clean_case()


def _bundle(case: dict, control_id: str) -> dict:
    return collectors.collect_control_evidence(
        control_id, case["acquisition_output"], case["observed_content"]
    )


def _run(case: dict, control_id: str, criterion: object = _CASE, applicability: object = _CASE):
    bundle = _bundle(case, control_id)
    if criterion is _CASE:
        criterion = case["criteria"].get(control_id)
    if applicability is _CASE:
        applicability = case["applicability"][control_id]
    return evaluators.evaluate_control(bundle, applicability, criterion)


def _outcome(wrapper: dict) -> str:
    return wrapper["control_result"]["outcome"]


def _codes(wrapper: dict) -> list[str]:
    return wrapper["control_result"]["rationale"]["condition_codes"]


def _entry(control_id: str, **changes: object) -> dict:
    entry = copy.deepcopy(sc.all_admitted_test_criteria()[control_id])
    entry.update(changes)
    return entry


def _with_value(control_id: str, **values: object) -> dict:
    entry = _entry(control_id)
    entry["ruled_values"].update(values)
    return entry


class _Spy:
    """Records every `kinds.compare` call as `(kind, observed)` and forwards to the real one."""

    def __init__(self) -> None:
        self.calls: list[tuple[object, object]] = []
        self._real = kinds.compare

    def __call__(self, kind: object, observed: object, criterion: object) -> str:
        self.calls.append((kind, observed))
        return self._real(kind, observed, criterion)


def _members_of(control_id: str, observed: object) -> list:
    if control_id == "EMS-CTRL-014":
        return list(observed[: sc.TEST_SAMPLE_SIZE])
    if control_id in LIST_CONTROLS:
        return list(observed)
    return [observed]


def pass_emitters(results: dict) -> list[str]:
    """The control ids whose wrapper reports the pass outcome."""
    return sorted(cid for cid, w in results.items() if _outcome(w) == "PASS")


# ---------------------------------------------------------------------------------------------
# Task 1: per-control comparison, presence-only, mismatch and criterion availability
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("control_id", fx.CONTROL_IDS)
def test_each_control_compares_or_emits_its_recorded_reason(
    control_id: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    spy = _Spy()
    monkeypatch.setattr(kinds, "compare", spy)
    case = _clean()
    wrapper = _run(case, control_id)
    outcome, code = _expected_clean(control_id)
    assert (_outcome(wrapper), _codes(wrapper)) == (outcome, [code])
    assert wrapper["input_problem"] is None
    if control_id in RECORDED:
        assert spy.calls == []
        return
    design_kind = ROWS[control_id]["proposal"]["comparison_kind"]
    members = _members_of(control_id, _bundle(case, control_id)["observed"])
    assert members
    assert spy.calls == [(design_kind, member) for member in members]


def _detail_observed(control_id: str, observed: object) -> str:
    """The observed text a failure carries: a digest reference for control 013 (R36-E9)."""
    text = kinds.canonical_text(observed)
    if control_id == "EMS-CTRL-013":
        return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()
    return text


@pytest.mark.parametrize("control_id", FIELD_CONTROLS)
def test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed(
    control_id: str,
) -> None:
    wrapper = _run(fx.mismatch_case(control_id), control_id)
    assert (_outcome(wrapper), _codes(wrapper)) == ("FAIL", ["FIELD_VALUE_MISMATCH"])
    expected, observed = FIELD_FACTS[control_id]
    detail = wrapper["mismatch_detail"]
    assert detail == {
        "read": ROWS[control_id]["observation"]["reads"],
        "expected": kinds.canonical_text(expected),
        "observed": _detail_observed(control_id, observed),
    }
    assert wrapper["control_result"]["rationale"]["summary"].count(detail["expected"]) >= 1
    assert detail["observed"] in wrapper["control_result"]["rationale"]["summary"]
    assert detail["read"] in wrapper["control_result"]["rationale"]["summary"]
    assert wrapper["control_result"]["evidence_citations"] != []


def test_no_presence_only_control_emits_pass(monkeypatch: pytest.MonkeyPatch) -> None:
    derived = {
        cid
        for cid, row in ROWS.items()
        if row["proposal"].get("comparison_kind") in kinds.PRESENCE_KINDS
    }
    assert derived == D36_08_SET
    clean = _clean()
    clean_results = {cid: _run(clean, cid) for cid in PRESENCE_ASKED}
    mismatch_results = {cid: _run(fx.mismatch_case(cid), cid) for cid in PRESENCE_ASKED}
    outcomes = {_outcome(w) for w in clean_results.values()}
    outcomes |= {_outcome(w) for w in mismatch_results.values()}

    # Control 033 were it admitted (R36-E2): the plan's rebinding of `_recorded_reason`, then the
    # comparison forced in memory, because 033 reads no fact and the real comparison cannot run.
    row = ROWS["EMS-CTRL-033"]["proposal"]
    hypothetical = {
        "decision": "ADMITTED",
        "comparison_kind": row["comparison_kind"],
        "expected": row["expected"],
        "ruled_values": {},
    }
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(evaluators, "_recorded_reason", lambda control_id, criterion: False)
        unforced = _run(clean, "EMS-CTRL-033", hypothetical)
        assert (_outcome(unforced), _codes(unforced)) == (
            "UNSUPPORTED",
            ["COMPARISON_NOT_COMPARABLE"],
        )
        patch.setattr(kinds, "compare", lambda kind, observed, criterion: kinds.MATCH)
        forced_match = _run(clean, "EMS-CTRL-033", hypothetical)
        assert (_outcome(forced_match), _codes(forced_match)) == (
            "HUMAN_REVIEW_REQUIRED",
            ["PRESENCE_OBSERVED_HUMAN_REVIEW"],
        )
        patch.setattr(kinds, "compare", lambda kind, observed, criterion: kinds.MISMATCH)
        forced_mismatch = _run(clean, "EMS-CTRL-033", hypothetical)
        assert (_outcome(forced_mismatch), _codes(forced_mismatch)) == (
            "FAIL",
            ["ARTIFACT_NOT_OBSERVED"],
        )
        outcomes |= {_outcome(forced_match), _outcome(forced_mismatch)}
    assert outcomes <= {"HUMAN_REVIEW_REQUIRED", "FAIL"}
    assert "PASS" not in outcomes
    assert pass_emitters(clean_results) == []
    assert pass_emitters(mismatch_results) == []

    # The disarm leg: with the presence-only predicate always False, the six pass.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(evaluators, "_is_presence_only", lambda control_id: False)
        disarmed = {cid: _run(clean, cid) for cid in PRESENCE_ASKED}
        assert pass_emitters(disarmed) == sorted(PRESENCE_ASKED)
    restored = {cid: _run(clean, cid) for cid in PRESENCE_ASKED}
    assert pass_emitters(restored) == []


def test_presence_alone_never_passes_without_an_admitting_ruling(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    spy = _Spy()
    monkeypatch.setattr(kinds, "compare", spy)
    clean = _clean()
    for control_id in PRESENCE_ASKED:
        for decision, code in (
            ("NOT_ADMITTED", "CRITERION_NOT_ADMITTED"),
            ("NOT_RULED", "CRITERION_NOT_DEVELOPER_RULED"),
        ):
            wrapper = _run(clean, control_id, _entry(control_id, decision=decision))
            assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", [code])
        absent = _run(clean, control_id, None)
        assert (_outcome(absent), _codes(absent)) == (
            "UNSUPPORTED",
            ["CRITERION_NOT_DEVELOPER_RULED"],
        )
    assert spy.calls == []


@pytest.mark.parametrize("control_id", ASKED)
def test_a_criterion_not_admitted_or_not_ruled_emits_its_reason(
    control_id: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    spy = _Spy()
    monkeypatch.setattr(kinds, "compare", spy)
    clean = _clean()
    cases = (
        (_entry(control_id, decision="NOT_ADMITTED"), "CRITERION_NOT_ADMITTED"),
        (_entry(control_id, decision="NOT_RULED"), "CRITERION_NOT_DEVELOPER_RULED"),
        (None, "CRITERION_NOT_DEVELOPER_RULED"),
    )
    for criterion, code in cases:
        wrapper = _run(clean, control_id, criterion)
        assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", [code])
    assert spy.calls == []
    bare = collectors.collect_control_evidence(
        control_id, clean["acquisition_output"], clean["observed_content"]
    )
    by_mapping = evaluators.evaluate_every_control({control_id: bare}, clean["applicability"], {})[
        fx.CONTROL_IDS.index(control_id)
    ]
    assert _codes(by_mapping) == ["CRITERION_NOT_DEVELOPER_RULED"]


def test_an_unruled_value_emits_its_distinct_reason(monkeypatch: pytest.MonkeyPatch) -> None:
    spy = _Spy()
    monkeypatch.setattr(kinds, "compare", spy)
    threshold = "THRESHOLD_NOT_DEVELOPER_RULED"
    pattern = "PATTERN_NOT_DEVELOPER_RULED"
    reading = "READING_NOT_DEVELOPER_RULED"
    single = (
        ("EMS-CTRL-010", "REVIEW_COUNT", threshold),
        ("EMS-CTRL-013", "TAG_PATTERN", threshold),
        ("EMS-CTRL-014", "SAMPLE_SIZE", threshold),
        ("EMS-CTRL-014", "LINK_MINIMUM", threshold),
        ("EMS-CTRL-039", "REVIEW_COUNT", threshold),
        ("EMS-CTRL-042", "PATTERN", pattern),
        ("EMS-CTRL-013", "AGGREGATION", reading),
        ("EMS-CTRL-014", "AGGREGATION", reading),
        ("EMS-CTRL-039", "AGGREGATION", reading),
    )
    clean = _clean()
    for control_id, value_id, code in single:
        wrapper = _run(clean, control_id, _with_value(control_id, **{value_id: "NOT_RULED"}))
        assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", [code])
    both = (
        ("EMS-CTRL-013", {"TAG_PATTERN": "NOT_RULED", "AGGREGATION": "NOT_RULED"}),
        ("EMS-CTRL-014", {"SAMPLE_SIZE": "NOT_RULED", "AGGREGATION": "NOT_RULED"}),
        ("EMS-CTRL-039", {"REVIEW_COUNT": "NOT_RULED", "AGGREGATION": "NOT_RULED"}),
    )
    for control_id, values in both:
        wrapper = _run(clean, control_id, _with_value(control_id, **values))
        assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", [threshold])
    order = evaluators.CRITERION_CODES
    assert order.index(threshold) < order.index(pattern) < order.index(reading)
    assert spy.calls == []


def _malformed_variants() -> list[tuple[str, str, object]]:
    variants: list[tuple[str, str, object]] = [
        ("EMS-CTRL-009", "wrong kind", _entry("EMS-CTRL-009", comparison_kind="FIELD_AT_LEAST")),
        ("EMS-CTRL-009", "wrong expected", _entry("EMS-CTRL-009", expected="false")),
        ("EMS-CTRL-009", "extra key", _entry("EMS-CTRL-009", extra_key=1)),
        ("EMS-CTRL-009", "unknown decision", _entry("EMS-CTRL-009", decision="MAYBE")),
        ("EMS-CTRL-009", "extra value id", _with_value("EMS-CTRL-009", REVIEW_COUNT=2)),
        ("EMS-CTRL-010", "missing value id", _entry("EMS-CTRL-010", ruled_values={})),
        ("EMS-CTRL-010", "bool REVIEW_COUNT", _with_value("EMS-CTRL-010", REVIEW_COUNT=True)),
        ("EMS-CTRL-010", "zero REVIEW_COUNT", _with_value("EMS-CTRL-010", REVIEW_COUNT=0)),
        ("EMS-CTRL-014", "zero SAMPLE_SIZE", _with_value("EMS-CTRL-014", SAMPLE_SIZE=0)),
        ("EMS-CTRL-013", "unknown AGGREGATION", _with_value("EMS-CTRL-013", AGGREGATION="SOME")),
        ("EMS-CTRL-042", "empty PATTERN", _with_value("EMS-CTRL-042", PATTERN="")),
        ("EMS-CTRL-009", "string entry", "ADMITTED"),
        ("EMS-CTRL-009", "list entry", ["ADMITTED"]),
        ("EMS-CTRL-009", "int entry", 7),
        ("EMS-CTRL-009", "empty list entry", []),
        ("EMS-CTRL-011", "wrong kind", _entry("EMS-CTRL-011", comparison_kind="FIELD_EQUALS")),
    ]
    return variants


def test_a_malformed_criteria_entry_is_refused_never_raised() -> None:
    clean = _clean()
    variants = _malformed_variants()
    assert len(variants) >= 16
    for control_id, label, entry in variants:
        wrapper = _run(clean, control_id, entry)
        assert (_outcome(wrapper), _codes(wrapper)) == (
            "UNSUPPORTED",
            ["CRITERIA_MALFORMED"],
        ), label
        assert wrapper["input_problem"] is None, label


def _availability_variants() -> list[tuple[str, str, object]]:
    variants = list(_malformed_variants())
    for control_id in ASKED:
        variants.append((control_id, "admitted", _entry(control_id)))
        variants.append((control_id, "not admitted", _entry(control_id, decision="NOT_ADMITTED")))
        variants.append((control_id, "not ruled", _entry(control_id, decision="NOT_RULED")))
        variants.append((control_id, "absent", None))
    for control_id, value_id in (
        ("EMS-CTRL-010", "REVIEW_COUNT"),
        ("EMS-CTRL-013", "TAG_PATTERN"),
        ("EMS-CTRL-013", "AGGREGATION"),
        ("EMS-CTRL-014", "SAMPLE_SIZE"),
        ("EMS-CTRL-014", "LINK_MINIMUM"),
        ("EMS-CTRL-039", "AGGREGATION"),
        ("EMS-CTRL-042", "PATTERN"),
    ):
        variants.append(
            (control_id, "unruled " + value_id, _with_value(control_id, **{value_id: "NOT_RULED"}))
        )
    for control_id in RECORDED:
        variants.append((control_id, "recorded, absent", None))
    return variants


def test_criterion_availability_code_agrees_with_the_full_evaluation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    spy = _Spy()
    monkeypatch.setattr(kinds, "compare", spy)
    clean = _clean()
    ran = 0
    for control_id, label, entry in _availability_variants():
        before = len(spy.calls)
        code = evaluators.criterion_availability_code(control_id, entry)
        wrapper = _run(clean, control_id, entry)
        if code is None:
            ran += 1
            assert len(spy.calls) > before, (control_id, label)
            assert not set(_codes(wrapper)) & set(CRITERION_STOP_CODES), (control_id, label)
            assert not set(_codes(wrapper)) & set(RECORDED.values()), (control_id, label)
        else:
            assert len(spy.calls) == before, (control_id, label)
            assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", [code]), (
                control_id,
                label,
            )
    assert ran == len(ASKED)
    for control_id, reason in RECORDED.items():
        assert evaluators.criterion_availability_code(control_id, None) == reason


# ---------------------------------------------------------------------------------------------
# Task 2: applicability first, real authority, the frozen shape and totality
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def real_records() -> list[dict]:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    return gate.real_applicability_records(profile)


@pytest.fixture(scope="module")
def stamped_records(real_records: list[dict]) -> dict:
    return seam.ems_authority_records(real_records)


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


def test_real_ems_authority_refuses_every_control_at_applicability(
    monkeypatch: pytest.MonkeyPatch, stamped_records: dict
) -> None:
    assert len(stamped_records) == 21
    clean = _clean()
    calls = _spy_every_evaluator(monkeypatch)
    results = evaluators.evaluate_every_control(_bundles(clean), stamped_records, clean["criteria"])
    assert [w["control_id"] for w in results] == list(fx.CONTROL_IDS)
    for wrapper in results:
        assert (_outcome(wrapper), _codes(wrapper)) == ("UNSUPPORTED", REFUSAL_CODES)
        assert wrapper["applicability_source"] == "EMS_AUTHORITY"
        assert wrapper["input_problem"] is None
    assert calls == []
    # The spy is live: the same bundles under the stamped seam records reach all 21 evaluators.
    evaluators.evaluate_every_control(_bundles(clean), clean["applicability"], clean["criteria"])
    assert len(calls) == 21


def test_an_unstamped_or_unknown_stamped_record_is_refused(
    monkeypatch: pytest.MonkeyPatch, real_records: list[dict]
) -> None:
    clean = _clean()
    calls = _spy_every_evaluator(monkeypatch)
    unstamped_real = {record["control_id"]: record for record in real_records}
    assert all("applicability_source" not in record for record in unstamped_real.values())
    results = evaluators.evaluate_every_control(_bundles(clean), unstamped_real, clean["criteria"])
    assert len(results) == 21
    for wrapper in results:
        assert (_outcome(wrapper), _codes(wrapper)) == (
            "UNSUPPORTED",
            ["APPLICABILITY_SOURCE_UNSTAMPED"],
        )
        assert wrapper["applicability_source"] is None
    seam_record = clean["applicability"]["EMS-CTRL-009"]
    variants = {"no stamp": {k: v for k, v in seam_record.items() if k != "applicability_source"}}
    for label, stamp in (
        ("unknown", "SOMEWHERE_ELSE"),
        ("none", None),
        ("lower", "test_only_seam"),
    ):
        variants[label] = dict(seam_record, applicability_source=stamp)
    for label, record in variants.items():
        wrapper = _run(clean, "EMS-CTRL-009", applicability=record)
        assert (_outcome(wrapper), _codes(wrapper)) == (
            "UNSUPPORTED",
            ["APPLICABILITY_SOURCE_UNSTAMPED"],
        ), label
        assert wrapper["applicability_source"] is None, label
    assert calls == []
    recognised = _run(clean, "EMS-CTRL-009")
    assert _outcome(recognised) == "PASS"
    assert recognised["applicability_source"] == "TEST_ONLY_SEAM"


def test_applicability_precedes_evidence_quality_and_criterion(stamped_records: dict) -> None:
    real = stamped_records["EMS-CTRL-009"]
    seam_record = seam.seam_applicability_records(["EMS-CTRL-009"])["EMS-CTRL-009"]
    evidence_codes = set(evaluators.EVIDENCE_QUALITY_CODES)
    for kind in fx.DEGRADED_KINDS:
        case = fx.degraded_case("EMS-CTRL-009", kind)
        control = _run(case, "EMS-CTRL-009", applicability=seam_record)
        assert set(_codes(control)) & evidence_codes, kind
        refused = _run(case, "EMS-CTRL-009", applicability=real)
        assert (_outcome(refused), _codes(refused)) == ("UNSUPPORTED", REFUSAL_CODES), kind
    clean = _clean()
    for criterion in (_entry("EMS-CTRL-009", decision="NOT_RULED"), None, "not an entry"):
        control = _run(clean, "EMS-CTRL-009", criterion, applicability=seam_record)
        assert set(_codes(control)) & set(CRITERION_STOP_CODES)
        refused = _run(clean, "EMS-CTRL-009", criterion, applicability=real)
        assert (_outcome(refused), _codes(refused)) == ("UNSUPPORTED", REFUSAL_CODES)
    unruled = _run(clean, "EMS-CTRL-010", _with_value("EMS-CTRL-010", REVIEW_COUNT="NOT_RULED"))
    assert _codes(unruled) == ["THRESHOLD_NOT_DEVELOPER_RULED"]
    refused = _run(
        clean,
        "EMS-CTRL-010",
        _with_value("EMS-CTRL-010", REVIEW_COUNT="NOT_RULED"),
        applicability=stamped_records["EMS-CTRL-010"],
    )
    assert _codes(refused) == REFUSAL_CODES


def _pool(stamped_records: dict) -> list[dict]:
    """Wrappers from the clean, mismatch, unruled, degraded and real-authority runs."""
    clean = _clean()
    pool = evaluators.evaluate_every_control(
        _bundles(clean), clean["applicability"], clean["criteria"]
    )
    for control_id in ASKED:
        pool.append(_run(fx.mismatch_case(control_id), control_id))
    for control_id in ("EMS-CTRL-010", "EMS-CTRL-013", "EMS-CTRL-042"):
        value_id = next(iter(clean["criteria"][control_id]["ruled_values"]))
        pool.append(_run(clean, control_id, _with_value(control_id, **{value_id: "NOT_RULED"})))
    for kind in fx.DEGRADED_KINDS:
        pool.append(_run(fx.degraded_case("EMS-CTRL-009", kind), "EMS-CTRL-009"))
    pool.extend(
        evaluators.evaluate_every_control(_bundles(clean), stamped_records, clean["criteria"])
    )
    return pool


def _shape_problems(wrapper: dict) -> list[str]:
    result = wrapper["control_result"]
    problems = [
        f"schema: {error}"
        for error in contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "control_result", result
        )
    ]
    if result["outcome"] in ("PASS", "FAIL") and not result["evidence_citations"]:
        problems.append("a pass or fail result cites no evidence")
    if wrapper["unresolved_condition"] is not None:
        problems.extend(
            f"condition: {error}"
            for error in contracts.definition_errors(
                contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME,
                "condition",
                wrapper["unresolved_condition"],
            )
        )
    return problems


def test_every_result_satisfies_the_frozen_control_result_shape(stamped_records: dict) -> None:
    pool = _pool(stamped_records)
    assert {_outcome(w) for w in pool} >= {"PASS", "FAIL", "HUMAN_REVIEW_REQUIRED", "UNSUPPORTED"}
    for wrapper in pool:
        assert _shape_problems(wrapper) == [], (wrapper["control_id"], _outcome(wrapper))
    planted = copy.deepcopy(next(w for w in pool if _outcome(w) == "PASS"))
    planted["control_result"]["evidence_citations"] = []
    assert _shape_problems(planted) != []


def _condition_problems(wrapper: dict) -> list[str]:
    outcome = _outcome(wrapper)
    unresolved = wrapper["unresolved_condition"]
    if outcome in ("UNSUPPORTED", "HUMAN_REVIEW_REQUIRED"):
        if not isinstance(unresolved, dict):
            return ["no unresolved condition"]
        problems = []
        if unresolved.get("control_id") != wrapper["control_id"]:
            problems.append("wrong control id")
        if unresolved.get("condition_code") != _codes(wrapper)[0]:
            problems.append("wrong code")
        if not unresolved.get("detail"):
            problems.append("empty detail")
        return problems
    return [] if unresolved is None else ["unexpected unresolved condition"]


def test_every_human_review_and_unsupported_result_carries_an_unresolved_condition(
    stamped_records: dict,
) -> None:
    pool = _pool(stamped_records)
    seen = {_outcome(w) for w in pool}
    assert {"UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "PASS", "FAIL"} <= seen
    for wrapper in pool:
        assert _condition_problems(wrapper) == [], (wrapper["control_id"], _outcome(wrapper))
    planted = copy.deepcopy(next(w for w in pool if _outcome(w) == "HUMAN_REVIEW_REQUIRED"))
    planted["unresolved_condition"] = None
    assert _condition_problems(planted) != []


def test_evaluators_never_raise_on_hostile_input() -> None:
    clean = _clean()
    seam_record = clean["applicability"]["EMS-CTRL-009"]
    bundle = _bundle(clean, "EMS-CTRL-009")
    for hostile in (None, [], "text", 7, {}, {"control_id": "EMS-CTRL-009", "problems": "x"}):
        wrapper = evaluators.evaluate_control(
            hostile, seam_record, clean["criteria"]["EMS-CTRL-009"]
        )
        assert isinstance(wrapper, dict)
        body = wrapper["control_result"]
        assert body is None or body["outcome"] == "UNSUPPORTED", hostile
    for hostile in (None, [], "text", 7):
        wrapper = evaluators.evaluate_control(hostile, seam_record, None)
        assert wrapper["input_problem"] == "EVIDENCE_BUNDLE_MALFORMED"
        assert wrapper["control_result"] is None
    # A bundle filed under one control but naming another is refused by the every-control entry.
    filed = dict(_bundles(clean), **{"EMS-CTRL-009": dict(bundle, control_id="EMS-CTRL-010")})
    results = evaluators.evaluate_every_control(filed, clean["applicability"], clean["criteria"])
    assert results[0]["control_id"] == "EMS-CTRL-009"
    assert results[0]["input_problem"] == "EVIDENCE_BUNDLE_MALFORMED"
    assert results[0]["control_result"] is None
    wrong = dict(bundle, control_id="EMS-CTRL-999")
    assert evaluators.evaluate_control(wrong, seam_record, None)["input_problem"] == (
        "EVIDENCE_BUNDLE_MALFORMED"
    )
    for hostile, code in (
        (None, "CRITERION_NOT_DEVELOPER_RULED"),
        ([], "CRITERION_NOT_DEVELOPER_RULED"),
        ("text", "CRITERION_NOT_DEVELOPER_RULED"),
        (7, "CRITERION_NOT_DEVELOPER_RULED"),
        ({"EMS-CTRL-009": 3}, "CRITERIA_MALFORMED"),
    ):
        results = evaluators.evaluate_every_control(
            _bundles(clean), clean["applicability"], hostile
        )
        assert [w["control_id"] for w in results] == list(fx.CONTROL_IDS)
        by_control = {w["control_id"]: w for w in results}
        assert _codes(by_control["EMS-CTRL-009"]) == [code]
    for hostile in (None, "text", 7, [], {"EMS-CTRL-009": "x"}):
        results = evaluators.evaluate_every_control(_bundles(clean), hostile, clean["criteria"])
        assert len(results) == 21
        assert all(_outcome(w) == "UNSUPPORTED" for w in results)
    for hostile in (None, [], "text", 7, ["EMS-CTRL-009"]):
        results = evaluators.evaluate_every_control(
            hostile, clean["applicability"], clean["criteria"]
        )
        assert len(results) == 21
    for hostile in (None, "text", 7, [], {"applicability": 1}):
        wrapper = evaluators.evaluate_control(bundle, hostile, None)
        assert _outcome(wrapper) == "UNSUPPORTED"
        assert wrapper["applicability_source"] is None


def test_every_evaluator_is_resolved_through_module_globals() -> None:
    clean = _clean()
    real = _run(clean, "EMS-CTRL-009")
    assert (_outcome(real), _codes(real)) == ("PASS", ["CRITERION_MATCHED"])

    def marker(bundle, criterion):
        return {
            "outcome": "HUMAN_REVIEW_REQUIRED",
            "condition_codes": ("REBOUND_MARKER",),
            "mismatch_detail": None,
        }

    def raising(bundle, criterion):
        raise ValueError("an evaluator that raises")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(evaluators, "evaluator_ems_ctrl_009", marker)
        rebound = _run(clean, "EMS-CTRL-009")
        assert (_outcome(rebound), _codes(rebound)) == ("HUMAN_REVIEW_REQUIRED", ["REBOUND_MARKER"])
        patch.setattr(evaluators, "evaluator_ems_ctrl_009", raising)
        failed = _run(clean, "EMS-CTRL-009")
        assert (_outcome(failed), _codes(failed)) == ("UNSUPPORTED", ["EVALUATOR_BINDING_ABSENT"])
    restored = _run(clean, "EMS-CTRL-009")
    assert (_outcome(restored), _codes(restored)) == ("PASS", ["CRITERION_MATCHED"])
