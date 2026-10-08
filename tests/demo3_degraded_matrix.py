"""Phase 36 degraded-input matrix helper (EVAL-02, D36-10, D36-11). Not a test file.

Drives the 21 controls against six degraded kinds under a criteria regime, and holds the chain-leg
table that the per-position load-bearing tests walk. The criteria regime is a parameter: `REGIMES`
maps a regime name to a zero-argument criteria factory, so a later plan can pass its own factory to
the same functions. The one regime here is the test-only all-admitted set; its values are not a
proposal for any checkpoint item (S12).

This module never imports from `src` anything but the three Phase 36 modules, and it is never
imported by `src`. Helpers do not use `assert`; only the `assert_*` functions raise
`AssertionError`.
"""

from __future__ import annotations

import copy
import functools
from collections.abc import Callable

import demo3_applicability_seam as seam
import demo3_fixture_content as fc
import demo3_synthetic_criteria as sc

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REGIMES: dict[str, Callable[[], dict]] = {"ALL_ADMITTED_TEST": sc.all_admitted_test_criteria}

CONTROL_IDS = fc.CONTROL_IDS
KINDS = fc.DEGRADED_KINDS
CONTROL_KIND_PAIRS = tuple((control_id, kind) for control_id in CONTROL_IDS for kind in KINDS)
PAIR_IDS = tuple(f"{control_id}-{kind}" for control_id, kind in CONTROL_KIND_PAIRS)

KIND_CODE = {
    "missing": "EVIDENCE_MISSING",
    "malformed": "EVIDENCE_MALFORMED",
    "conflicting": "EVIDENCE_CONFLICTING",
    "insufficient": "EVIDENCE_INSUFFICIENT",
    "unsupported": "EVIDENCE_UNSUPPORTED",
    "tampered": "EVIDENCE_TAMPERED",
}
PREDICATE_OF_KIND = {
    "missing": "_missing_evidence",
    "malformed": "_malformed_evidence",
    "conflicting": "_conflicting_evidence",
    "insufficient": "_insufficient_evidence",
    "unsupported": "_unsupported_evidence",
    "tampered": "_tampered_evidence",
}
POSITIVE_OUTCOMES = ("PASS", "HUMAN_REVIEW_REQUIRED")
ASKED = sc.ASKED_CONTROL_IDS
RECORDED = tuple(sorted(evaluators.RECORDED_REASONS))
STOP = evaluators.STOP_OUTCOME


def neutralised(*args, **kwargs) -> bool:
    """The stub a disarm rebinds a chain predicate to: it never applies."""
    return False


def _criteria_of(criteria: dict | None) -> dict:
    return REGIMES["ALL_ADMITTED_TEST"]() if criteria is None else criteria


def evaluate_case(case: dict, control_id: str) -> dict:
    """Collect and evaluate one control of a built case."""
    bundle = collectors.collect_control_evidence(
        control_id, case["acquisition_output"], case["observed_content"]
    )
    return evaluators.evaluate_control(
        bundle, case["applicability"].get(control_id), case["criteria"].get(control_id)
    )


def drive(control_id: str, kind: str, criteria: dict | None = None) -> dict:
    """The control's evaluator wrapper over the degraded case of `kind`."""
    case = fc.degraded_case(control_id, kind, _criteria_of(criteria))
    return evaluate_case(case, control_id)


def clean_result(control_id: str, criteria: dict | None = None) -> dict:
    return evaluate_case(fc.clean_case(_criteria_of(criteria)), control_id)


def outcome_of(result: dict) -> object:
    body = result.get("control_result")
    return body.get("outcome") if isinstance(body, dict) else None


def codes_of(result: dict) -> tuple:
    body = result.get("control_result")
    if not isinstance(body, dict):
        return ()
    return tuple(body["rationale"]["condition_codes"])


def is_positive(result: dict) -> bool:
    return outcome_of(result) in POSITIVE_OUTCOMES


def position_of(result: dict) -> object:
    """The chain position a stop sits at: a recorded reason reads as `RECORDED_REASON`."""
    codes = codes_of(result)
    if not codes:
        return None
    if codes[0] in evaluators.RECORDED_REASONS.values():
        return evaluators.RECORDED_REASON
    return codes[0]


def assert_refused_with(result: dict, code: str) -> None:
    if outcome_of(result) != STOP or codes_of(result) != (code,):
        raise AssertionError((outcome_of(result), codes_of(result), code))
    if result.get("input_problem") is not None:
        raise AssertionError(result.get("input_problem"))


def assert_result_is(result: dict, outcome: str, codes: tuple) -> None:
    if outcome_of(result) != outcome or codes_of(result) != tuple(codes):
        raise AssertionError((outcome_of(result), codes_of(result), outcome, tuple(codes)))


def assert_follow_on(
    result: dict, control_id: str, kind: str, criteria: dict | None = None, clean=None
) -> None:
    """The pre-registered follow-on of a disarmed check: `CLEAN` (the control's clean-input result)
    or `CODE_CHANGED` (not positive, and a code other than the kind's own)."""
    regime = _criteria_of(criteria)
    follow = fc.FOLLOW_ON(control_id, kind, regime)
    if follow == fc.CLEAN:
        baseline = clean_result(control_id, regime) if clean is None else clean
        if (outcome_of(result), codes_of(result)) != (outcome_of(baseline), codes_of(baseline)):
            raise AssertionError(
                (outcome_of(result), codes_of(result), outcome_of(baseline), codes_of(baseline))
            )
        return
    if follow != fc.CODE_CHANGED:
        raise AssertionError(follow)
    if is_positive(result):
        raise AssertionError((control_id, kind, outcome_of(result), codes_of(result)))
    if codes_of(result) == (KIND_CODE[kind],):
        raise AssertionError((control_id, kind, "the code did not change", codes_of(result)))


# ---------------------------------------------------------------------------------------------
# Tampering variants (a digest mismatch against the Phase 35 binding)
# ---------------------------------------------------------------------------------------------


def _first_record_id(control_id: str) -> str:
    return fc.RECORD_ID_BY_SLOT[fc.SLOTS_BY_CONTROL[control_id][0]]


def _entry_of(case: dict, control_id: str) -> dict:
    return case["acquisition_output"]["classes"][fc.CLASS_BY_CONTROL[control_id]]


def tampered_variants(control_id: str, criteria: dict | None = None) -> dict:
    """Four tampered cases of one control: both digests replaced, content bytes extended by one
    byte, the record digest alone replaced, and content keyed by an id Phase 35 never bound."""
    regime = _criteria_of(criteria)
    record_id = _first_record_id(control_id)
    variants: dict[str, dict] = {}
    variants["record_and_observation_digests_replaced"] = fc.degraded_case(
        control_id, "tampered", regime
    )

    extended = copy.deepcopy(fc.clean_case(regime))
    extended["observed_content"][record_id]["content"] += b"x"
    variants["content_bytes_extended_by_one_byte"] = extended

    record_only = copy.deepcopy(fc.clean_case(regime))
    for item in _entry_of(record_only, control_id)["records"]:
        if item["evidence_record_id"] == record_id:
            item["content_sha256"] = fc.TAMPER_DIGEST
    variants["record_digest_alone_replaced"] = record_only

    unknown = copy.deepcopy(fc.clean_case(regime))
    unknown["observed_content"]["EV-9999"] = unknown["observed_content"].pop(record_id)
    variants["content_keyed_by_an_unknown_record_id"] = unknown
    return variants


# ---------------------------------------------------------------------------------------------
# Class statuses outside the Phase 35 contract (a post-acquisition mutation of a deep copy)
# ---------------------------------------------------------------------------------------------

OUT_OF_CONTRACT_STATUS_VARIANTS = (
    "absent",
    "none",
    "int",
    "empty",
    "unknown",
    "lower",
    "padded",
    "entry_emptied",
)
_OUT_OF_CONTRACT_STATUS_VALUE = {
    "none": None,
    "int": 7,
    "empty": "",
    "unknown": "BOGUS",
    "lower": "acquired",
    "padded": "ACQUIRED ",
}


def out_of_contract_status_case(
    control_id: str, variant: str, criteria: dict | None = None
) -> dict:
    """The clean case with the control's own class entry carrying a status outside Phase 35's
    twelve tokens. These outputs are out of contract on purpose; they are not constructions."""
    if variant not in OUT_OF_CONTRACT_STATUS_VARIANTS:
        raise ValueError(f"unknown out-of-contract status variant {variant!r}")
    case = copy.deepcopy(fc.clean_case(_criteria_of(criteria)))
    classes = case["acquisition_output"]["classes"]
    name = fc.CLASS_BY_CONTROL[control_id]
    if variant == "entry_emptied":
        classes[name] = {}
    elif variant == "absent":
        del classes[name]["status"]
    else:
        classes[name]["status"] = _OUT_OF_CONTRACT_STATUS_VALUE[variant]
    return case


# ---------------------------------------------------------------------------------------------
# Every non-ACQUIRED Phase 35 status, produced through acquisition seams
# ---------------------------------------------------------------------------------------------

STATUS_CODE = {
    "SOURCE_UNAVAILABLE": "EVIDENCE_UNSUPPORTED",
    "EVIDENCE_ARTIFACT_REFUSED": "EVIDENCE_UNSUPPORTED",
    "CLASS_NOT_WALKED_RUN_REFUSED": "EVIDENCE_UNSUPPORTED",
    "EVIDENCE_REPOSITORY_COMMIT_MISMATCH": "EVIDENCE_UNSUPPORTED",
    "EVIDENCE_MISSING": "EVIDENCE_MISSING",
    "EVIDENCE_WRONG_CLASS": "EVIDENCE_CONFLICTING",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE": "EVIDENCE_CONFLICTING",
    "EVIDENCE_RECORD_MALFORMED": "EVIDENCE_MALFORMED",
    "EVIDENCE_SUPPLIED_METADATA_MALFORMED": "EVIDENCE_MALFORMED",
    "EVIDENCE_RECORD_NOT_FIXTURE_MARKED": "EVIDENCE_MALFORMED",
    "ACQUISITION_INCOMPLETE": "EVIDENCE_INSUFFICIENT",
}
SUPPLIED_ONLY_STATUSES = ("EVIDENCE_SUPPLIED_METADATA_MALFORMED",)


def _bent_record(envelope: dict, **changes) -> dict:
    records = list(envelope["records"])
    records[0] = dict(records[0], **changes)
    return dict(envelope, records=tuple(records))


def _mutator_for(status: str, cls: str):
    """`(class, envelope) -> envelope` that makes acquisition report `status` for `cls`."""
    if status == "EVIDENCE_ARTIFACT_REFUSED":
        return lambda c, e: dict(e, refused="SYNTHETIC_ONLY_REFUSAL") if c == cls else e
    if status == "EVIDENCE_RECORD_NOT_FIXTURE_MARKED":
        return lambda c, e: _bent_record(e, source="live:synthetic") if c == cls else e
    if status == "EVIDENCE_WRONG_CLASS":
        other = next(name for name in fc.CLASSES if name != cls)
        return lambda c, e: _bent_record(e, evidence_source_class=other) if c == cls else e
    if status == "EVIDENCE_REPOSITORY_COMMIT_MISMATCH":
        return lambda c, e: dict(e, commit_sha="b" * 40) if c == cls else e
    if status == "EVIDENCE_MISSING":
        return lambda c, e: dict(e, records=()) if c == cls else e
    raise ValueError(f"no envelope mutation for {status!r}")


def status_case(control_id: str, status: str, criteria: dict | None = None) -> dict:
    """A case in which the control's class reads `status` after real acquisition."""
    cls = fc.CLASS_BY_CONTROL[control_id]
    regime = _criteria_of(criteria)
    if status in ("SOURCE_UNAVAILABLE", "EVIDENCE_RECORD_MALFORMED"):
        return fc.build_case(status_overrides={cls: status}, criteria=regime)
    if status in ("EVIDENCE_SUPPLIED_METADATA_MALFORMED", "EVIDENCE_RECORD_ID_NOT_UNIQUE"):
        return fc.build_case(status_overrides={cls: status}, criteria=regime)
    if status == "ACQUISITION_INCOMPLETE":
        counts = {cls: fc._class_record_count(cls) + 1}
        return fc.build_case(minimum_count_overrides=counts, criteria=regime)
    contents = {slot_id: fc._base_content(slot_id) for slot_id in fc.SLOT_ORDER}
    by_class = fc._class_records(contents, [])
    arguments: dict = {
        "profile_provider": fc._stub_seam(fc._profile()),
        "target_provider": fc._stub_seam(fc._target()),
        "minimum_counts": dict.fromkeys(fc.CLASSES, 1),
    }
    if status == "CLASS_NOT_WALKED_RUN_REFUSED":
        arguments["target_provider"] = fc._stub_seam(dict(fc._target(), refusal="SYNTHETIC_ONLY"))
    mutate = None if status == "CLASS_NOT_WALKED_RUN_REFUSED" else _mutator_for(status, cls)
    for name in fc.CLASSES:
        envelope = fc._envelope(name, by_class[name])
        if mutate is not None:
            envelope = mutate(name, envelope)
        arguments[fc.KWARG_BY_CLASS[name]] = fc._stub_seam(envelope)
    output = fc.acquisition.acquire_six_class_evidence(**arguments)
    observed = {
        record_id: {"slot_id": slot_id, "content": data}
        for held in by_class.values()
        for record_id, slot_id, data in held
    }
    return {
        "acquisition_output": output,
        "observed_content": observed,
        "applicability": seam.seam_applicability_records(fc.CONTROL_IDS),
        "criteria": regime,
    }


# ---------------------------------------------------------------------------------------------
# The chain legs: one row per position of gates 1 to 3
# ---------------------------------------------------------------------------------------------

C009 = "EMS-CTRL-009"
C010 = "EMS-CTRL-010"
C013 = "EMS-CTRL-013"
C033 = "EMS-CTRL-033"
C042 = "EMS-CTRL-042"

CHAIN_OF = {
    "applicability": evaluators._APPLICABILITY_CHECKS,
    "evidence": evaluators._EVIDENCE_QUALITY_CHECKS,
    "criterion": evaluators._CRITERION_CHECKS,
}


def _with_record(control_id: str, record: object, criterion_of=None) -> dict:
    case = fc.clean_case(REGIMES["ALL_ADMITTED_TEST"]())
    case["applicability"][control_id] = record
    if criterion_of is not None:
        case["criteria"][control_id] = criterion_of
    return evaluate_case(case, control_id)


def _with_criterion(control_id: str, criterion: object) -> dict:
    case = fc.clean_case(REGIMES["ALL_ADMITTED_TEST"]())
    case["criteria"][control_id] = criterion
    return evaluate_case(case, control_id)


def _entry(control_id: str, **changes) -> dict:
    entry = REGIMES["ALL_ADMITTED_TEST"]()[control_id]
    entry = dict(entry, ruled_values=dict(entry["ruled_values"]))
    for key, value in changes.items():
        entry[key] = value
    return entry


def _entry_with_value(control_id: str, value_id: str) -> dict:
    entry = _entry(control_id)
    entry["ruled_values"][value_id] = evaluators.NOT_RULED
    return entry


_NOT_APPLICABLE = {
    "applicability": "NOT_APPLICABLE",
    "code": evaluators.RESOLVER_RESOLVED_NOT_APPLICABLE,
    "applicability_rule_citations": [],
}


def _drive_applicability_record_absent() -> dict:
    return _with_record(C009, None)


def _drive_applicability_record_malformed() -> dict:
    # The citations key is present with a citation of the wrong shape, so the record is malformed
    # while a disarmed malformed check still finds a list to carry (the carry step reads it).
    record = {
        "applicability": evaluators.RESOLVER_APPLICABLE,
        "code": evaluators.RESOLVER_RESOLVED_APPLICABLE,
        "applicability_rule_citations": [{"path": "SYNTHETIC_ONLY_PATH"}],
    }
    return _with_record(C009, record)


def _drive_applicability_source_unstamped() -> dict:
    return _with_record(C009, dict(_NOT_APPLICABLE))


def _drive_evaluator_not_invoked() -> dict:
    return _with_record(C009, dict(_NOT_APPLICABLE, applicability_source=seam.TEST_ONLY_SEAM))


def _gate_two_driver(kind: str, name: str):
    def _driver() -> dict:
        return drive(C009, kind, REGIMES["ALL_ADMITTED_TEST"]())

    _driver.__name__ = name
    return _driver


_drive_evidence_unsupported = _gate_two_driver("unsupported", "_drive_evidence_unsupported")
_drive_evidence_tampered = _gate_two_driver("tampered", "_drive_evidence_tampered")
_drive_evidence_missing = _gate_two_driver("missing", "_drive_evidence_missing")
_drive_evidence_conflicting = _gate_two_driver("conflicting", "_drive_evidence_conflicting")
_drive_evidence_malformed = _gate_two_driver("malformed", "_drive_evidence_malformed")
_drive_evidence_insufficient = _gate_two_driver("insufficient", "_drive_evidence_insufficient")


def _drive_recorded_reason() -> dict:
    # R36-E4: driven on control 033 with a test entry for its design kind, so that a disarmed
    # recorded-reason check reaches the comparison.
    entry = {
        "decision": evaluators.ADMITTED,
        "comparison_kind": evaluators.CRITERION_DESIGN[C033][0],
        "expected": evaluators.CRITERION_DESIGN[C033][1],
        "ruled_values": {},
    }
    return _with_criterion(C033, entry)


def _drive_criteria_malformed() -> dict:
    return _with_criterion(C009, dict(_entry(C009, decision=evaluators.NOT_RULED), extra_key=1))


def _drive_criterion_not_admitted() -> dict:
    return _with_criterion(C009, _entry(C009, decision=evaluators.NOT_ADMITTED))


def _drive_criterion_not_developer_ruled() -> dict:
    return _with_criterion(C009, _entry(C009, decision=evaluators.NOT_RULED))


def _drive_threshold_not_developer_ruled() -> dict:
    return _with_criterion(C010, _entry_with_value(C010, evaluators.REVIEW_COUNT))


def _drive_pattern_not_developer_ruled() -> dict:
    return _with_criterion(C042, _entry_with_value(C042, evaluators.PATTERN))


def _drive_reading_not_developer_ruled() -> dict:
    return _with_criterion(C013, _entry_with_value(C013, evaluators.AGGREGATION))


def _gate_two_follow(kind: str):
    return functools.partial(assert_follow_on, control_id=C009, kind=kind)


def _follows(outcome: str, *codes: str):
    return functools.partial(assert_result_is, outcome=outcome, codes=tuple(codes))


_NOT_COMPARABLE = (STOP, evaluators.COMPARISON_NOT_COMPARABLE)
_MATCHED = ("PASS", evaluators.CRITERION_MATCHED)

# (chain, code, predicate_name, driver, follow_on). The follow-on takes the disarmed result.
CHAIN_LEGS = (
    ("applicability", evaluators.APPLICABILITY_RECORD_ABSENT, "_applicability_absent",
     _drive_applicability_record_absent,
     _follows(STOP, evaluators.APPLICABILITY_RECORD_MALFORMED)),
    ("applicability", evaluators.APPLICABILITY_RECORD_MALFORMED, "_applicability_malformed",
     _drive_applicability_record_malformed,
     _follows(STOP, evaluators.APPLICABILITY_SOURCE_UNSTAMPED)),
    ("applicability", evaluators.APPLICABILITY_SOURCE_UNSTAMPED, "_applicability_unstamped",
     _drive_applicability_source_unstamped,
     _follows(STOP, evaluators.EVALUATOR_NOT_INVOKED,
              evaluators.RESOLVER_RESOLVED_NOT_APPLICABLE)),
    ("applicability", evaluators.EVALUATOR_NOT_INVOKED, "_applicability_not_resolved",
     _drive_evaluator_not_invoked, _follows(*_MATCHED)),
    ("evidence", evaluators.EVIDENCE_UNSUPPORTED, "_unsupported_evidence",
     _drive_evidence_unsupported, _gate_two_follow("unsupported")),
    ("evidence", evaluators.EVIDENCE_TAMPERED, "_tampered_evidence",
     _drive_evidence_tampered, _gate_two_follow("tampered")),
    ("evidence", evaluators.EVIDENCE_MISSING, "_missing_evidence",
     _drive_evidence_missing, _gate_two_follow("missing")),
    ("evidence", evaluators.EVIDENCE_CONFLICTING, "_conflicting_evidence",
     _drive_evidence_conflicting, _gate_two_follow("conflicting")),
    ("evidence", evaluators.EVIDENCE_MALFORMED, "_malformed_evidence",
     _drive_evidence_malformed, _gate_two_follow("malformed")),
    ("evidence", evaluators.EVIDENCE_INSUFFICIENT, "_insufficient_evidence",
     _drive_evidence_insufficient, _gate_two_follow("insufficient")),
    ("criterion", evaluators.RECORDED_REASON, "_recorded_reason",
     _drive_recorded_reason, _follows(*_NOT_COMPARABLE)),
    ("criterion", evaluators.CRITERIA_MALFORMED, "_criteria_malformed",
     _drive_criteria_malformed, _follows(STOP, evaluators.CRITERION_NOT_DEVELOPER_RULED)),
    ("criterion", evaluators.CRITERION_NOT_ADMITTED, "_criterion_not_admitted",
     _drive_criterion_not_admitted, _follows(*_MATCHED)),
    ("criterion", evaluators.CRITERION_NOT_DEVELOPER_RULED, "_criterion_not_ruled",
     _drive_criterion_not_developer_ruled, _follows(*_MATCHED)),
    ("criterion", evaluators.THRESHOLD_NOT_DEVELOPER_RULED, "_threshold_not_ruled",
     _drive_threshold_not_developer_ruled, _follows(*_NOT_COMPARABLE)),
    ("criterion", evaluators.PATTERN_NOT_DEVELOPER_RULED, "_pattern_not_ruled",
     _drive_pattern_not_developer_ruled, _follows(*_NOT_COMPARABLE)),
    ("criterion", evaluators.READING_NOT_DEVELOPER_RULED, "_reading_not_ruled",
     _drive_reading_not_developer_ruled, _follows(*_NOT_COMPARABLE)),
)
