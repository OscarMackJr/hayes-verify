"""The Phase 36 evaluators: one named, total evaluator per profiled control (D36-15).

This is the only Phase 36 module that spells an outcome token. Its routing exemption is earned by
the test `test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping` in
`tests/test_demo3_module_surface.py`, which proves every outcome it emits is the chain's single
stop outcome under a declared code, or the verdict mapping's answer for the verdict the pure
comparison returned.

**Four gates, first match wins at each, in this order (D36-14).**

1. Applicability. A record that is absent, malformed, unstamped by a recognised
   `applicability_source`, or not resolved applicable stops here, before any evidence or
   criterion is looked at. Under real authority every control stops at
   `EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT`.
2. Evidence quality, over the collector's bundle: nothing acquired, then integrity, then missing,
   conflicting, malformed and insufficient. A class status that is not ACQUIRED or
   ACQUISITION_INCOMPLETE (absent, not a string, or unknown) is malformed. The chain is copied
   from `demo1a_control_evaluators` in shape and never imported from it (D36-15).
3. Criterion availability. Five controls emit their recorded reason and never consult a
   criterion; an admitted criterion whose value is unruled emits its own distinct reason, never a
   default (D36-03, D36-04).
4. Comparison. The kind criterion is built from the ruled entry, the pure comparison returns a
   verdict, and `_outcome_for_verdict` maps it: presence-only controls never reach the pass
   outcome (D36-08) and a clean mismatch is a failure carrying `mismatch_detail` (D36-09).

Every chain predicate, `_outcome_for_verdict`, `_is_presence_only` and every
`evaluator_ems_ctrl_NNN` is resolved through `globals()` at call time, so a rebinding is observed.
The module imports only `__future__`, `typing` and the two sibling Phase 36 modules, and holds no
criterion, threshold or pattern value: those arrive only in the criterion argument.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_module_surface.py
"""

from __future__ import annotations

from typing import Final

import hayes_verify.demo3_comparison_kinds as kinds
import hayes_verify.demo3_control_collectors as collectors

MODULE_NAME: Final[str] = "demo3_control_evaluators"
SCHEMA_VERSION: Final[str] = "1.0.0"
CONTROL_VERSION: Final[str] = "1.0.0"

# The six outcome tokens. The chain's one stop outcome is spelled exactly once, here.
STOP_OUTCOME: Final[str] = "UNSUPPORTED"
PASS: Final[str] = "PASS"
FAIL: Final[str] = "FAIL"
HUMAN_REVIEW_REQUIRED: Final[str] = "HUMAN_REVIEW_REQUIRED"
AUTHORITY_GAP: Final[str] = "AUTHORITY_GAP"
NOT_APPLICABLE: Final[str] = "NOT_APPLICABLE"
OUTCOME_TOKENS: Final[tuple[str, ...]] = (
    PASS,
    FAIL,
    STOP_OUTCOME,
    HUMAN_REVIEW_REQUIRED,
    AUTHORITY_GAP,
    NOT_APPLICABLE,
)

# The closed marker of where an applicability record came from (D36-13).
EMS_AUTHORITY: Final[str] = "EMS_AUTHORITY"
TEST_ONLY_SEAM: Final[str] = "TEST_ONLY_SEAM"
APPLICABILITY_SOURCES: Final[tuple[str, ...]] = (EMS_AUTHORITY, TEST_ONLY_SEAM)

# The resolver's own tokens, restated (this module cannot import the resolver) and pinned against
# the resolver's constants by `test_the_restated_outcome_and_resolver_tokens_match_their_sources`.
RESOLVER_APPLICABILITY_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
RESOLVER_APPLICABLE: Final[str] = "APPLICABLE"
RESOLVER_RESOLVED_APPLICABLE: Final[str] = "RESOLVED_APPLICABLE"
RESOLVER_RESOLVED_NOT_APPLICABLE: Final[str] = "RESOLVED_NOT_APPLICABLE"
_APPLICABILITY_CITATION_KEYS: Final[frozenset[str]] = frozenset({"ems_commit", "path", "blob"})
# The resolver's seven record keys and the stamp; any other key makes the record malformed.
_APPLICABILITY_RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "control_id",
        "applicability",
        "code",
        "applicability_rule_citations",
        "ems_unresolved_reason",
        "ems_required_non_repository_authority",
        "resolution_basis",
        "applicability_source",
    }
)
# ASCII-only character sets, so the frozen shapes are restated without `re` and without the
# Unicode-aware `str` predicates (`isdigit` accepts U+0663).
_UPPER_CASE_LETTERS: Final[str] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_LOWER_CASE_LETTERS: Final[str] = "abcdefghijklmnopqrstuvwxyz"
_DIGITS: Final[str] = "0123456789"
_CODE_CHARACTERS: Final[str] = _UPPER_CASE_LETTERS + _DIGITS + "_"
_LOWER_HEX_CHARACTERS: Final[str] = _DIGITS + "abcdef"
_PATH_CHARACTERS: Final[str] = _UPPER_CASE_LETTERS + _LOWER_CASE_LETTERS + _DIGITS + "._-"

# Gate 1 codes.
APPLICABILITY_RECORD_ABSENT: Final[str] = "APPLICABILITY_RECORD_ABSENT"
APPLICABILITY_RECORD_MALFORMED: Final[str] = "APPLICABILITY_RECORD_MALFORMED"
APPLICABILITY_SOURCE_UNSTAMPED: Final[str] = "APPLICABILITY_SOURCE_UNSTAMPED"
EVALUATOR_NOT_INVOKED: Final[str] = "EVALUATOR_NOT_INVOKED"

# Gate 2 codes.
EVIDENCE_UNSUPPORTED: Final[str] = "EVIDENCE_UNSUPPORTED"
EVIDENCE_TAMPERED: Final[str] = "EVIDENCE_TAMPERED"
EVIDENCE_MISSING: Final[str] = "EVIDENCE_MISSING"
EVIDENCE_CONFLICTING: Final[str] = "EVIDENCE_CONFLICTING"
EVIDENCE_MALFORMED: Final[str] = "EVIDENCE_MALFORMED"
EVIDENCE_INSUFFICIENT: Final[str] = "EVIDENCE_INSUFFICIENT"

# Gate 3 codes. RECORDED_REASON names the chain position of the five recorded reasons; the code
# emitted there is the control's own reason from `RECORDED_REASONS`.
RECORDED_REASON: Final[str] = "RECORDED_REASON"
CRITERIA_MALFORMED: Final[str] = "CRITERIA_MALFORMED"
CRITERION_NOT_ADMITTED: Final[str] = "CRITERION_NOT_ADMITTED"
CRITERION_NOT_DEVELOPER_RULED: Final[str] = "CRITERION_NOT_DEVELOPER_RULED"
THRESHOLD_NOT_DEVELOPER_RULED: Final[str] = "THRESHOLD_NOT_DEVELOPER_RULED"
PATTERN_NOT_DEVELOPER_RULED: Final[str] = "PATTERN_NOT_DEVELOPER_RULED"
READING_NOT_DEVELOPER_RULED: Final[str] = "READING_NOT_DEVELOPER_RULED"

# The recorded reasons (design record, D36-04) and the one ruled by design for control 033.
OWNER_ISSUED_RECORD_ONLY: Final[str] = "OWNER_ISSUED_RECORD_ONLY"
SHAPE_UNKNOWN: Final[str] = "SHAPE_UNKNOWN"
EMS_ISSUED_RECORD_ONLY: Final[str] = "EMS_ISSUED_RECORD_ONLY"
CTRL_033_UNSUPPORTED_BY_DESIGN_RULED: Final[str] = "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"
RECORDED_REASONS: Final[dict[str, str]] = {
    "EMS-CTRL-030": OWNER_ISSUED_RECORD_ONLY,
    "EMS-CTRL-052": OWNER_ISSUED_RECORD_ONLY,
    "EMS-CTRL-062": SHAPE_UNKNOWN,
    "EMS-CTRL-075": EMS_ISSUED_RECORD_ONLY,
    "EMS-CTRL-033": CTRL_033_UNSUPPORTED_BY_DESIGN_RULED,
}

# Gate 4 codes.
CRITERION_MATCHED: Final[str] = "CRITERION_MATCHED"
FIELD_VALUE_MISMATCH: Final[str] = "FIELD_VALUE_MISMATCH"
PRESENCE_OBSERVED_HUMAN_REVIEW: Final[str] = "PRESENCE_OBSERVED_HUMAN_REVIEW"
ARTIFACT_NOT_OBSERVED: Final[str] = "ARTIFACT_NOT_OBSERVED"
COMPARISON_NOT_COMPARABLE: Final[str] = "COMPARISON_NOT_COMPARABLE"

# Input problems and the one code for an evaluator that did not answer in the contract's shape.
EVIDENCE_BUNDLE_MALFORMED: Final[str] = "EVIDENCE_BUNDLE_MALFORMED"
EVALUATOR_BINDING_ABSENT: Final[str] = "EVALUATOR_BINDING_ABSENT"

# The criterion decisions, and the token a ruled value holds until the developer rules it.
ADMITTED: Final[str] = "ADMITTED"
NOT_ADMITTED: Final[str] = "NOT_ADMITTED"
NOT_RULED: Final[str] = "NOT_RULED"
CRITERION_DECISIONS: Final[tuple[str, ...]] = (ADMITTED, NOT_ADMITTED, NOT_RULED)

REVIEW_COUNT: Final[str] = "REVIEW_COUNT"
SAMPLE_SIZE: Final[str] = "SAMPLE_SIZE"
LINK_MINIMUM: Final[str] = "LINK_MINIMUM"
TAG_PATTERN: Final[str] = "TAG_PATTERN"
PATTERN: Final[str] = "PATTERN"
AGGREGATION: Final[str] = "AGGREGATION"

# The design record's per-control criterion (comparison kind and proposed `expected`), restated
# from docs/demo3/PER_CONTROL_DESIGN_RECORD.json for the 17 CRITERION rows, in design order.
CRITERION_DESIGN: Final[dict[str, tuple[str, str]]] = {
    "EMS-CTRL-009": (kinds.FIELD_EQUALS, "true"),
    "EMS-CTRL-010": (kinds.FIELD_AT_LEAST, "UNRULED"),
    "EMS-CTRL-011": (kinds.ARTIFACT_PRESENT, "present"),
    "EMS-CTRL-012": (kinds.FIELD_EQUALS, "true"),
    "EMS-CTRL-013": (kinds.FIELD_IN_SET, "UNRULED"),
    "EMS-CTRL-014": (kinds.FIELD_AT_LEAST, "UNRULED"),
    "EMS-CTRL-015": (kinds.FIELD_EQUALS, "true"),
    "EMS-CTRL-017": (kinds.ARTIFACT_PRESENT, "present"),
    "EMS-CTRL-018": (kinds.FIELD_EQUALS, "enabled"),
    "EMS-CTRL-019": (kinds.FIELD_EQUALS, "204"),
    "EMS-CTRL-020": (kinds.ARTIFACT_PRESENT, "present"),
    "EMS-CTRL-021": (kinds.ARTIFACT_PRESENT, "present"),
    "EMS-CTRL-022": (kinds.FIELD_EQUALS, "enabled"),
    "EMS-CTRL-033": (kinds.TEXT_PATTERN_PRESENT, "lockfile-pinned install command"),
    "EMS-CTRL-039": (kinds.FIELD_AT_LEAST, "UNRULED"),
    "EMS-CTRL-042": (kinds.TEXT_PATTERN_PRESENT, "infrastructure scanner name"),
    "EMS-CTRL-079": (kinds.ARTIFACT_PRESENT, "present"),
}

# The value ids each control's criterion entry must carry, from the Phase 36 criteria contract.
REQUIRED_VALUE_IDS: Final[dict[str, tuple[str, ...]]] = {
    "EMS-CTRL-010": (REVIEW_COUNT,),
    "EMS-CTRL-013": (TAG_PATTERN, AGGREGATION),
    "EMS-CTRL-014": (SAMPLE_SIZE, LINK_MINIMUM, AGGREGATION),
    "EMS-CTRL-039": (REVIEW_COUNT, AGGREGATION),
    "EMS-CTRL-042": (PATTERN,),
}
_POSITIVE_INT_IDS: Final[tuple[str, ...]] = (REVIEW_COUNT, SAMPLE_SIZE, LINK_MINIMUM)
_TEXT_IDS: Final[tuple[str, ...]] = (TAG_PATTERN, PATTERN)
_ENTRY_KEYS: Final[frozenset[str]] = frozenset(
    {"decision", "comparison_kind", "expected", "ruled_values"}
)
_THRESHOLD_IDS: Final[tuple[str, ...]] = (REVIEW_COUNT, SAMPLE_SIZE, LINK_MINIMUM, TAG_PATTERN)

# Controls whose observed fact is a list compared member by member, then aggregated.
_LIST_CONTROLS: Final[tuple[str, ...]] = (
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-039",
    "EMS-CTRL-079",
)
_SAMPLE_CONTROL: Final[str] = "EMS-CTRL-014"
_FIXED_AGGREGATION_CONTROL: Final[str] = "EMS-CTRL-079"

_SUMMARY_MAX_LENGTH: Final[int] = 2000
_DETAIL_MAX_LENGTH: Final[int] = 2000
# R36-E9: the controls whose observed value is carried in a failure as a digest reference only.
_DIGEST_REFERENCE_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-013", "EMS-CTRL-079")
_EVALUATOR_ID_PREFIX: Final[str] = "hayes.evaluator."

_BINDING_BY_CONTROL: Final[dict[str, tuple[str, str, str]]] = {
    entry[0]: entry for entry in collectors.CONTROL_BINDINGS
}

_UNSUPPORTED_STATUSES: Final[tuple[str, ...]] = (
    collectors.SOURCE_UNAVAILABLE,
    collectors.EVIDENCE_ARTIFACT_REFUSED,
    collectors.CLASS_NOT_WALKED_RUN_REFUSED,
    collectors.EVIDENCE_REPOSITORY_COMMIT_MISMATCH,
)
_TAMPER_PROBLEMS: Final[tuple[str, ...]] = (
    collectors.CONTENT_RECORD_UNKNOWN,
    collectors.RECORD_OBSERVATION_DIGEST_MISMATCH,
    collectors.CONTENT_DIGEST_MISMATCH,
)
_CONFLICT_STATUSES: Final[tuple[str, ...]] = (
    collectors.EVIDENCE_WRONG_CLASS,
    collectors.EVIDENCE_RECORD_ID_NOT_UNIQUE,
)
_CONFLICT_PROBLEMS: Final[tuple[str, ...]] = (
    collectors.SLOT_CONTENT_DUPLICATED,
    collectors.SLOT_CLASS_MISMATCH,
    collectors.SUPPLIED_SLOT_MISMATCH,
    collectors.SLOT_RECORD_MISMATCH,
    collectors.RECORD_ID_NOT_UNIQUE,
)
_MALFORMED_STATUSES: Final[tuple[str, ...]] = (
    collectors.EVIDENCE_RECORD_MALFORMED,
    collectors.EVIDENCE_SUPPLIED_METADATA_MALFORMED,
    collectors.EVIDENCE_RECORD_NOT_FIXTURE_MARKED,
)
_MALFORMED_PROBLEMS: Final[tuple[str, ...]] = (
    collectors.ACQUISITION_OUTPUT_MALFORMED,
    collectors.OBSERVED_CONTENT_MALFORMED,
    collectors.CONTENT_NOT_JSON,
    collectors.CONTENT_NOT_TEXT,
    collectors.READ_PATH_ABSENT,
)


# ---------------------------------------------------------------------------------------------
# Gate 1: applicability. Predicates take the record; True when the condition applies.
# ---------------------------------------------------------------------------------------------


def _applicability_absent(record: object) -> bool:
    return record is None


def _code_is_well_formed(code: object) -> bool:
    """The frozen `condition_code` shape: a string of 3 to 64 characters, the first `A-Z`, the
    rest `A-Z`, `0-9` or `_`. Total."""
    if not isinstance(code, str) or not 3 <= len(code) <= 64:
        return False
    return code[0] in _UPPER_CASE_LETTERS and all(
        character in _CODE_CHARACTERS for character in code[1:]
    )


def _citation_is_well_formed(citation: object) -> bool:
    """The frozen `applicability_rule_citation` shape: exactly `ems_commit`, `path` and `blob`;
    the two ids are 40 lower-case hexadecimal characters; the path is 1 to 400 characters of
    non-empty `/`-separated segments of `A-Z a-z 0-9 . _ -`, none equal to `.` or `..`. Total."""
    if not isinstance(citation, dict) or set(citation) != _APPLICABILITY_CITATION_KEYS:
        return False
    for key in ("ems_commit", "blob"):
        value = citation[key]
        if not isinstance(value, str) or len(value) != 40:
            return False
        if not all(character in _LOWER_HEX_CHARACTERS for character in value):
            return False
    path = citation["path"]
    if not isinstance(path, str) or not 1 <= len(path) <= 400:
        return False
    return all(
        segment not in ("", ".", "..")
        and all(character in _PATH_CHARACTERS for character in segment)
        for segment in path.split("/")
    )


def _applicability_malformed(record: object) -> bool:
    """True unless `record` is a mapping that carries only the resolver's keys and the stamp, a
    non-empty `applicability`, a `code` of the frozen condition-code shape, and a sequence of
    citations each of the frozen citation shape. Total."""
    if not isinstance(record, dict):
        return True
    if not set(record) <= _APPLICABILITY_RECORD_KEYS:
        return True
    applicability = record.get("applicability")
    if not isinstance(applicability, str) or applicability == "":
        return True
    if not _code_is_well_formed(record.get("code")):
        return True
    citations = record.get("applicability_rule_citations")
    if not isinstance(citations, (tuple, list)):
        return True
    return any(not _citation_is_well_formed(citation) for citation in citations)


def _applicability_misbound(record: object, control_id: str) -> bool:
    """True for a mapping that names a control other than the one under evaluation, and for a
    mapping stamped `EMS_AUTHORITY` that names none. Total."""
    if not isinstance(record, dict):
        return False
    if "control_id" in record:
        return record["control_id"] != control_id
    return record.get("applicability_source") == EMS_AUTHORITY


def _applicability_unstamped(record: object) -> bool:
    """True when the record carries no recognised `applicability_source` stamp."""
    if not isinstance(record, dict):
        return True
    return record.get("applicability_source") not in APPLICABILITY_SOURCES


def _applicability_not_resolved(record: object) -> bool:
    """True unless the record names the resolver's applicable token and resolved-applicable code."""
    if not isinstance(record, dict):
        return True
    return not (
        record.get("applicability") == RESOLVER_APPLICABLE
        and record.get("code") == RESOLVER_RESOLVED_APPLICABLE
    )


# Gate 1, first match wins. Every predicate is resolved through `globals()` at call time.
_APPLICABILITY_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (APPLICABILITY_RECORD_ABSENT, "_applicability_absent"),
    (APPLICABILITY_RECORD_MALFORMED, "_applicability_malformed"),
    (APPLICABILITY_SOURCE_UNSTAMPED, "_applicability_unstamped"),
    (EVALUATOR_NOT_INVOKED, "_applicability_not_resolved"),
)
APPLICABILITY_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _APPLICABILITY_CHECKS)


def _dedupe_in_order(items: list[object]) -> tuple[str, ...]:
    seen: list[str] = []
    for item in items:
        if isinstance(item, str) and item not in seen:
            seen.append(item)
    return tuple(seen)


def _carried_citations(record: object) -> list[dict]:
    """The citations of a well-formed record, in the resolver's own order; `[]` otherwise."""
    if not isinstance(record, dict) or globals()["_applicability_malformed"](record):
        return []
    return [dict(citation) for citation in record["applicability_rule_citations"]]


def _applicability_stop_of(record: object) -> tuple[tuple[str, ...], list[dict]] | None:
    """The `(condition codes, carried citations)` of the first applicability check that applies,
    or None when the record is stamped and resolved applicable."""
    namespace = globals()
    for code, predicate_name in _APPLICABILITY_CHECKS:
        if bool(namespace[predicate_name](record)):
            if code == EVALUATOR_NOT_INVOKED:
                record_code = record.get("code") if isinstance(record, dict) else None
                codes = _dedupe_in_order([EVALUATOR_NOT_INVOKED, record_code])
            else:
                codes = (code,)
            return (codes, _carried_citations(record))
    return None


def _recognised_source(record: object) -> str | None:
    """The record's stamp when it is a member of `APPLICABILITY_SOURCES`, else None."""
    if not isinstance(record, dict):
        return None
    source = record.get("applicability_source")
    if isinstance(source, str) and source in APPLICABILITY_SOURCES:
        return source
    return None


# ---------------------------------------------------------------------------------------------
# Gate 2: evidence quality. Predicates take (bundle, criterion); True when the condition applies.
# ---------------------------------------------------------------------------------------------


def _bundle_get(bundle: object, key: str) -> object:
    if not isinstance(bundle, dict):
        return None
    return bundle.get(key)


def _problem_tokens(bundle: object) -> frozenset[str]:
    problems = _bundle_get(bundle, "problems")
    if not isinstance(problems, (list, tuple)):
        return frozenset()
    return frozenset(problem for problem in problems if isinstance(problem, str))


def _slot_flags(bundle: object) -> list[bool]:
    slots = _bundle_get(bundle, "slots")
    if not isinstance(slots, (list, tuple)):
        return []
    return [isinstance(slot, dict) and slot.get("has_content") is True for slot in slots]


def _ruled_values(criterion: object) -> dict:
    values = criterion.get("ruled_values") if isinstance(criterion, dict) else None
    return values if isinstance(values, dict) else {}


def _ruled_positive_int(criterion: object, value_id: str) -> int | None:
    value = _ruled_values(criterion).get(value_id)
    if isinstance(value, int) and not isinstance(value, bool) and value > 0:
        return value
    return None


def _unsupported_evidence(bundle: object, criterion: object) -> bool:
    if _bundle_get(bundle, "class_status") in _UNSUPPORTED_STATUSES:
        return True
    return collectors.CLASS_ENTRY_ABSENT in _problem_tokens(bundle)


def _tampered_evidence(bundle: object, criterion: object) -> bool:
    return bool(_problem_tokens(bundle) & set(_TAMPER_PROBLEMS))


def _missing_evidence(bundle: object, criterion: object) -> bool:
    if _bundle_get(bundle, "class_status") == collectors.EVIDENCE_MISSING:
        return True
    return not any(_slot_flags(bundle))


def _conflicting_evidence(bundle: object, criterion: object) -> bool:
    if _bundle_get(bundle, "class_status") in _CONFLICT_STATUSES:
        return True
    return bool(_problem_tokens(bundle) & set(_CONFLICT_PROBLEMS))


def _status_outside_allow_list(bundle: object) -> bool:
    """True unless the bundle's class status is a string that carries content: ACQUIRED or
    ACQUISITION_INCOMPLETE. Every other Phase 35 status is refused by an earlier position."""
    status = _bundle_get(bundle, "class_status")
    return not (isinstance(status, str) and status in collectors.CONTENT_BEARING_STATUSES)


def _evidence_ids_malformed(bundle: object) -> bool:
    """True when the bundle's `evidence_record_ids` is a list or tuple holding a member that is not
    of the frozen shape (the collectors' own rule), so no outcome ever cites such an id."""
    ids = _bundle_get(bundle, "evidence_record_ids")
    if not isinstance(ids, (list, tuple)):
        return False
    return any(not collectors._record_id_is_well_formed(record_id) for record_id in ids)


def _sample_of(control_id: object, observed: object, criterion: object) -> object:
    """The one place the control 014 sample is cut: for control 014 with a list fact and a ruled
    positive SAMPLE_SIZE N, the first N members; otherwise `observed` unchanged. The unreadable
    member check, the comparison and the failure detail all take the sample from here."""
    if control_id == _SAMPLE_CONTROL and isinstance(observed, list):
        size = _ruled_positive_int(criterion, SAMPLE_SIZE)
        if size is not None:
            return observed[:size]
    return observed


def _sample_node_unreadable(bundle: object, criterion: object) -> bool:
    """True for control 014 when the fact is a list and its sample holds a None, a member the
    collector could not read as a count of 0 or more. With no ruled size every member is in the
    sample."""
    if _bundle_get(bundle, "control_id") != _SAMPLE_CONTROL:
        return False
    observed = _bundle_get(bundle, "observed")
    if not isinstance(observed, list):
        return False
    sample = globals()["_sample_of"](_SAMPLE_CONTROL, observed, criterion)
    return any(member is None for member in sample)


def _problems_outside_contract(bundle: object) -> bool:
    """True unless `problems` is a list or tuple whose every member is a collector problem token.

    An absent, non-list or partly unreadable `problems` is never read as no problems."""
    problems = _bundle_get(bundle, "problems")
    if not isinstance(problems, (list, tuple)):
        return True
    return not all(
        isinstance(problem, str) and problem in collectors.COLLECTOR_PROBLEMS
        for problem in problems
    )


def _malformed_evidence(bundle: object, criterion: object) -> bool:
    if globals()["_problems_outside_contract"](bundle):
        return True
    if globals()["_status_outside_allow_list"](bundle):
        return True
    if globals()["_evidence_ids_malformed"](bundle):
        return True
    if globals()["_sample_node_unreadable"](bundle, criterion):
        return True
    if _bundle_get(bundle, "class_status") in _MALFORMED_STATUSES:
        return True
    return bool(_problem_tokens(bundle) & set(_MALFORMED_PROBLEMS))


def _insufficient_evidence(bundle: object, criterion: object) -> bool:
    """Completeness, last: an incomplete class, a control with some slots read and some not, or
    for control 014 only, fewer observed nodes than a ruled sample size."""
    if _bundle_get(bundle, "class_status") == collectors.ACQUISITION_INCOMPLETE:
        return True
    flags = _slot_flags(bundle)
    if any(flags) and not all(flags):
        return True
    if _bundle_get(bundle, "control_id") == _SAMPLE_CONTROL:
        size = _ruled_positive_int(criterion, SAMPLE_SIZE)
        observed = _bundle_get(bundle, "observed")
        if size is not None and isinstance(observed, list) and len(observed) < size:
            return True
    return False


# Gate 2, first match wins. Nothing acquired, then integrity before content, then missing before
# conflicting, then shape, then completeness last (a malformed or conflicting record is never
# counted toward completeness).
_EVIDENCE_QUALITY_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_UNSUPPORTED, "_unsupported_evidence"),
    (EVIDENCE_TAMPERED, "_tampered_evidence"),
    (EVIDENCE_MISSING, "_missing_evidence"),
    (EVIDENCE_CONFLICTING, "_conflicting_evidence"),
    (EVIDENCE_MALFORMED, "_malformed_evidence"),
    (EVIDENCE_INSUFFICIENT, "_insufficient_evidence"),
)
EVIDENCE_QUALITY_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _name in _EVIDENCE_QUALITY_CHECKS
)


def _evidence_quality_codes(bundle: object, criterion: object) -> tuple[str, ...]:
    """Walk `_EVIDENCE_QUALITY_CHECKS` first-match-wins, resolving each predicate through
    `globals()` at call time, and return the winning code as a one-tuple, or `()`."""
    namespace = globals()
    for code, predicate_name in _EVIDENCE_QUALITY_CHECKS:
        if bool(namespace[predicate_name](bundle, criterion)):
            return (code,)
    return ()


# ---------------------------------------------------------------------------------------------
# Gate 3: criterion availability. Predicates take (control_id, criterion).
# ---------------------------------------------------------------------------------------------


def _value_is_valid(value_id: str, value: object) -> bool:
    if isinstance(value, str) and value == NOT_RULED:
        return True
    if value_id in _POSITIVE_INT_IDS:
        return isinstance(value, int) and not isinstance(value, bool) and value > 0
    if value_id in _TEXT_IDS:
        return isinstance(value, str) and value != ""
    if value_id == AGGREGATION:
        return isinstance(value, str) and value in kinds.AGGREGATIONS
    return False


def _recorded_reason(control_id: object, criterion: object) -> bool:
    return isinstance(control_id, str) and control_id in RECORDED_REASONS


def _criteria_malformed(control_id: object, criterion: object) -> bool:
    """True for a present entry that is not of the contract's shape, or whose kind or expected
    differs from the design record. An absent entry is not malformed, it is not ruled."""
    if criterion is None:
        return False
    if not isinstance(criterion, dict) or set(criterion) != _ENTRY_KEYS:
        return True
    if criterion.get("decision") not in CRITERION_DECISIONS:
        return True
    design = CRITERION_DESIGN.get(control_id) if isinstance(control_id, str) else None
    if design is None:
        return True
    if (criterion.get("comparison_kind"), criterion.get("expected")) != design:
        return True
    values = criterion.get("ruled_values")
    required = REQUIRED_VALUE_IDS.get(control_id, ())
    if not isinstance(values, dict) or set(values) != set(required):
        return True
    return any(not _value_is_valid(value_id, values[value_id]) for value_id in required)


def _criterion_not_admitted(control_id: object, criterion: object) -> bool:
    return isinstance(criterion, dict) and criterion.get("decision") == NOT_ADMITTED


def _criterion_not_ruled(control_id: object, criterion: object) -> bool:
    if criterion is None:
        return True
    return isinstance(criterion, dict) and criterion.get("decision") == NOT_RULED


def _value_not_ruled(criterion: object, value_ids: tuple[str, ...]) -> bool:
    values = _ruled_values(criterion)
    return any(
        isinstance(values.get(value_id), str) and values.get(value_id) == NOT_RULED
        for value_id in value_ids
    )


def _threshold_not_ruled(control_id: object, criterion: object) -> bool:
    return _value_not_ruled(criterion, _THRESHOLD_IDS)


def _pattern_not_ruled(control_id: object, criterion: object) -> bool:
    return _value_not_ruled(criterion, (PATTERN,))


def _reading_not_ruled(control_id: object, criterion: object) -> bool:
    return _value_not_ruled(criterion, (AGGREGATION,))


# Gate 3, first match wins. Every predicate is resolved through `globals()` at call time.
_CRITERION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (RECORDED_REASON, "_recorded_reason"),
    (CRITERIA_MALFORMED, "_criteria_malformed"),
    (CRITERION_NOT_ADMITTED, "_criterion_not_admitted"),
    (CRITERION_NOT_DEVELOPER_RULED, "_criterion_not_ruled"),
    (THRESHOLD_NOT_DEVELOPER_RULED, "_threshold_not_ruled"),
    (PATTERN_NOT_DEVELOPER_RULED, "_pattern_not_ruled"),
    (READING_NOT_DEVELOPER_RULED, "_reading_not_ruled"),
)
CRITERION_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _CRITERION_CHECKS)


def criterion_availability_code(control_id: object, criterion: object) -> str | None:
    """Walk Gate 3 alone and return the code that stops the control there, or None when the
    criterion is available. A recorded-reason control returns its own reason."""
    namespace = globals()
    for code, predicate_name in _CRITERION_CHECKS:
        if bool(namespace[predicate_name](control_id, criterion)):
            if code == RECORDED_REASON:
                return RECORDED_REASONS.get(control_id, code)
            return code
    return None


# ---------------------------------------------------------------------------------------------
# Gate 4: the comparison and the verdict mapping.
# ---------------------------------------------------------------------------------------------


def _design_kind(control_id: object) -> str | None:
    design = CRITERION_DESIGN.get(control_id) if isinstance(control_id, str) else None
    return design[0] if design is not None else None


def _is_presence_only(control_id: object) -> bool:
    return _design_kind(control_id) in kinds.PRESENCE_KINDS


def _kind_criterion(control_id: object, criterion: object) -> dict:
    """The criterion the pure comparison takes, built from the ruled entry. Total: a value the
    entry does not carry reads None and the comparison answers NOT_COMPARABLE."""
    kind = _design_kind(control_id)
    values = {
        value_id: (None if isinstance(value, str) and value == NOT_RULED else value)
        for value_id, value in _ruled_values(criterion).items()
    }
    expected = criterion.get("expected") if isinstance(criterion, dict) else None
    if kind == kinds.FIELD_AT_LEAST:
        key = LINK_MINIMUM if control_id == _SAMPLE_CONTROL else REVIEW_COUNT
        return {"threshold": values.get(key)}
    if kind == kinds.FIELD_IN_SET:
        return {"members": [values.get(TAG_PATTERN)]}
    if kind == kinds.TEXT_PATTERN_PRESENT:
        return {"patterns": [values.get(PATTERN)]}
    return {"expected": expected}


def _verdict_of(control_id: object, observed: object, criterion: object) -> str:
    """The pure comparison's verdict for the control's observed fact. Controls 013, 014, 039 and
    079 compare per member and aggregate (control 014 over the sample `_sample_of` returns, the
    first N members when a size is ruled); an observed fact that is not a list is NOT_COMPARABLE,
    with no member comparison and no aggregation."""
    kind = _design_kind(control_id)
    kind_criterion = _kind_criterion(control_id, criterion)
    if control_id not in _LIST_CONTROLS:
        return kinds.compare(kind, observed, kind_criterion)
    if not isinstance(observed, list):
        return kinds.NOT_COMPARABLE
    members = globals()["_sample_of"](control_id, observed, criterion)
    verdicts = [kinds.compare(kind, member, kind_criterion) for member in members]
    if control_id == _FIXED_AGGREGATION_CONTROL:
        aggregation: object = kinds.EVERY
    else:
        aggregation = _ruled_values(criterion).get(AGGREGATION)
    return kinds.aggregate(verdicts, aggregation)


def _outcome_for_verdict(verdict: object, control_id: object) -> tuple[str, str]:
    """The verdict mapping: `(outcome, condition code)`. A presence-only control's MATCH is a
    human-review outcome and never the pass outcome (D36-08)."""
    presence = globals()["_is_presence_only"](control_id)
    if verdict == kinds.MATCH:
        if presence:
            return (HUMAN_REVIEW_REQUIRED, PRESENCE_OBSERVED_HUMAN_REVIEW)
        return (PASS, CRITERION_MATCHED)
    if verdict == kinds.MISMATCH:
        if presence:
            return (FAIL, ARTIFACT_NOT_OBSERVED)
        return (FAIL, FIELD_VALUE_MISMATCH)
    return (STOP_OUTCOME, COMPARISON_NOT_COMPARABLE)


def _clip(text: str) -> str:
    return text[:_DETAIL_MAX_LENGTH]


def _expected_of(kind: object, kind_criterion: dict) -> object:
    if kind == kinds.FIELD_EQUALS:
        return kinds.expected_value(kind_criterion.get("expected"))[1]
    if kind == kinds.FIELD_AT_LEAST:
        return kind_criterion.get("threshold")
    if kind == kinds.FIELD_IN_SET:
        return kind_criterion.get("members")
    if kind == kinds.TEXT_PATTERN_PRESENT:
        return kind_criterion.get("patterns")
    return kind_criterion.get("expected")


def _needs_escape(text: str) -> bool:
    """True when the text would not stand alone on one line of a schema-valid detail that encodes
    as UTF-8: it is empty, begins or ends with a whitespace character, carries a control
    character, or carries a surrogate code point (U+D800 to U+DFFF), which UTF-8 cannot encode."""
    return (
        text == ""
        or text[0].isspace()
        or text[-1].isspace()
        or any(ord(char) < 0x20 or ord(char) == 0x7F for char in text)
        or any(0xD800 <= ord(char) <= 0xDFFF for char in text)
    )


def _single_line(text: str) -> str:
    """The text unchanged, or its JSON-escaped form when `_needs_escape` applies to it."""
    if globals()["_needs_escape"](text):
        return kinds.json.dumps(text)
    return text


def _observed_text(control_id: object, observed: object) -> str:
    """The observed fact as text. File text (the read of a text-pattern control) is carried as its
    sha256 digest reference and never as the text (R36-E6); so is the canonical form of the observed
    fact of the controls in `_DIGEST_REFERENCE_CONTROLS` (R36-E9)."""
    if _design_kind(control_id) == kinds.TEXT_PATTERN_PRESENT and isinstance(observed, str):
        data = observed.encode("utf-8", errors="surrogatepass")
        return "sha256:" + collectors.hashlib.sha256(data).hexdigest()
    text = kinds.canonical_text(observed)
    if control_id in _DIGEST_REFERENCE_CONTROLS:
        data = text.encode("utf-8", errors="surrogatepass")
        return "sha256:" + collectors.hashlib.sha256(data).hexdigest()
    return text


def _mismatch_detail(control_id: object, observed: object, criterion: object) -> dict:
    """What a failure compared: the read, the expected value and the observed value, as text. Each
    is clipped first and normalised second, so a clip never leaves an edge space."""
    kind = _design_kind(control_id)
    expected = _expected_of(kind, _kind_criterion(control_id, criterion))
    read = collectors.READ_DESCRIPTIONS.get(control_id, "") if isinstance(control_id, str) else ""
    return {
        "read": _single_line(_clip(read)),
        "expected": _single_line(_clip(kinds.canonical_text(expected))),
        "observed": _single_line(_clip(_observed_text(control_id, observed))),
    }


def _answer(outcome: str, codes: tuple[str, ...], detail: dict | None) -> dict:
    return {"outcome": outcome, "condition_codes": tuple(codes), "mismatch_detail": detail}


def _evaluate_past_applicability(control_id: str, bundle: object, criterion: object) -> dict:
    """Gates 2, 3 and 4 for one control, applicability already resolved applicable."""
    namespace = globals()
    quality = namespace["_evidence_quality_codes"](bundle, criterion)
    if quality:
        return _answer(STOP_OUTCOME, quality, None)
    code = namespace["criterion_availability_code"](control_id, criterion)
    if code is not None:
        return _answer(STOP_OUTCOME, (code,), None)
    observed = _bundle_get(bundle, "observed")
    verdict = namespace["_verdict_of"](control_id, observed, criterion)
    outcome, condition_code = namespace["_outcome_for_verdict"](verdict, control_id)
    detail = None
    if outcome == FAIL:
        shown = namespace["_sample_of"](control_id, observed, criterion)
        detail = namespace["_mismatch_detail"](control_id, shown, criterion)
    return _answer(outcome, (condition_code,), detail)


# ---------------------------------------------------------------------------------------------
# The 21 evaluator functions: one small named function per control.
# ---------------------------------------------------------------------------------------------


def evaluator_ems_ctrl_009(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-009", bundle, criterion)


def evaluator_ems_ctrl_010(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-010", bundle, criterion)


def evaluator_ems_ctrl_011(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-011", bundle, criterion)


def evaluator_ems_ctrl_012(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-012", bundle, criterion)


def evaluator_ems_ctrl_013(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-013", bundle, criterion)


def evaluator_ems_ctrl_014(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-014", bundle, criterion)


def evaluator_ems_ctrl_015(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-015", bundle, criterion)


def evaluator_ems_ctrl_017(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-017", bundle, criterion)


def evaluator_ems_ctrl_018(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-018", bundle, criterion)


def evaluator_ems_ctrl_019(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-019", bundle, criterion)


def evaluator_ems_ctrl_020(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-020", bundle, criterion)


def evaluator_ems_ctrl_021(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-021", bundle, criterion)


def evaluator_ems_ctrl_022(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-022", bundle, criterion)


def evaluator_ems_ctrl_030(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-030", bundle, criterion)


def evaluator_ems_ctrl_033(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-033", bundle, criterion)


def evaluator_ems_ctrl_039(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-039", bundle, criterion)


def evaluator_ems_ctrl_042(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-042", bundle, criterion)


def evaluator_ems_ctrl_052(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-052", bundle, criterion)


def evaluator_ems_ctrl_062(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-062", bundle, criterion)


def evaluator_ems_ctrl_075(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-075", bundle, criterion)


def evaluator_ems_ctrl_079(bundle: object, criterion: object) -> dict:
    return _evaluate_past_applicability("EMS-CTRL-079", bundle, criterion)


# ---------------------------------------------------------------------------------------------
# The result builders and the public entries. Total: no input shape makes any of these raise.
# ---------------------------------------------------------------------------------------------


def _evaluator_function_name(evaluator_id: object) -> str | None:
    if not isinstance(evaluator_id, str) or not evaluator_id.startswith(_EVALUATOR_ID_PREFIX):
        return None
    suffix = evaluator_id[len(_EVALUATOR_ID_PREFIX) :]
    return f"evaluator_{suffix}" if suffix else None


def _summary_of(control_id: str, outcome: str, codes: tuple[str, ...], detail: object) -> str:
    """One deterministic sentence from the result's own fields, at least twenty characters,
    truncated to `_SUMMARY_MAX_LENGTH`. A failure also names the read, expected and observed."""
    text = f"Control {control_id} resolved {outcome} with condition codes [{', '.join(codes)}]."
    if isinstance(detail, dict):
        text += (
            f" Read {detail.get('read')}: expected {detail.get('expected')},"
            f" observed {detail.get('observed')}."
        )
    return text[:_SUMMARY_MAX_LENGTH]


def _evidence_ids_of(bundle: object) -> list[str]:
    """The bundle's well-formed record ids, sorted and unique. An id outside the frozen shape is
    never cited."""
    ids = _bundle_get(bundle, "evidence_record_ids")
    if not isinstance(ids, (list, tuple)):
        return []
    return sorted({item for item in ids if collectors._record_id_is_well_formed(item)})


def _control_result_of(
    control_id: str,
    outcome: str,
    codes: tuple[str, ...],
    citations: list[str],
    rule_citations: list[dict],
    detail: object,
) -> dict:
    """The frozen eight-key result: `authority_gap_reason` is always None."""
    _control, collector_id, evaluator_id = _BINDING_BY_CONTROL[control_id]
    return {
        "control_id": control_id,
        "control_version": CONTROL_VERSION,
        "outcome": outcome,
        "rationale": {
            "summary": _summary_of(control_id, outcome, codes, detail),
            "condition_codes": list(codes),
        },
        "evidence_citations": citations,
        "applicability_rule_citations": rule_citations,
        "authority_gap_reason": None,
        "provenance": {"collector_id": collector_id, "evaluator_id": evaluator_id},
    }


def _unresolved_condition_of(control_id: str, outcome: str, codes: tuple[str, ...]) -> dict:
    code = codes[0] if codes else EVALUATOR_BINDING_ABSENT
    detail = f"{code}: {outcome} for {control_id}, condition codes [{', '.join(codes)}]"
    return {"control_id": control_id, "condition_code": code, "detail": detail[:_DETAIL_MAX_LENGTH]}


def _wrapper_of(
    control_id: object,
    result: dict | None,
    source: str | None,
    detail: object,
    input_problem: str | None,
) -> dict:
    unresolved = None
    if result is not None and result["outcome"] in (STOP_OUTCOME, HUMAN_REVIEW_REQUIRED):
        unresolved = _unresolved_condition_of(
            result["control_id"], result["outcome"], tuple(result["rationale"]["condition_codes"])
        )
    return {
        "control_id": control_id if isinstance(control_id, str) else None,
        "control_result": result,
        "unresolved_condition": unresolved,
        "applicability_source": source,
        "mismatch_detail": detail if isinstance(detail, dict) else None,
        "input_problem": input_problem,
    }


def _evaluator_answer(control_id: str, bundle: object, criterion: object) -> dict:
    """The control's own evaluator, resolved through `globals()`. An evaluator that is absent,
    raises or does not answer in the contract's shape yields a stop under
    `EVALUATOR_BINDING_ABSENT`."""
    function_name = _evaluator_function_name(_BINDING_BY_CONTROL[control_id][2])
    function = globals().get(function_name) if function_name else None
    answer: object = None
    if callable(function):
        try:
            answer = function(bundle, criterion)
        except Exception:  # noqa: BLE001 -- an evaluator must never propagate an exception
            answer = None
    if isinstance(answer, dict):
        codes = answer.get("condition_codes")
        if (
            isinstance(answer.get("outcome"), str)
            and answer["outcome"] in OUTCOME_TOKENS
            and isinstance(codes, (list, tuple))
            and codes
            and all(isinstance(code, str) for code in codes)
        ):
            return _answer(answer["outcome"], tuple(codes), answer.get("mismatch_detail"))
    return _answer(STOP_OUTCOME, (EVALUATOR_BINDING_ABSENT,), None)


def _evaluate(
    expected_id: str | None, bundle: object, applicability: object, criterion: object
) -> dict:
    source = _recognised_source(applicability)
    bundle_id = bundle.get("control_id") if isinstance(bundle, dict) else None
    control_id = expected_id if expected_id is not None else bundle_id
    if (
        not isinstance(bundle, dict)
        or not isinstance(control_id, str)
        or control_id not in _BINDING_BY_CONTROL
        or bundle_id != control_id
    ):
        return _wrapper_of(control_id, None, source, None, EVIDENCE_BUNDLE_MALFORMED)

    if globals()["_applicability_misbound"](applicability, control_id):
        result = _control_result_of(
            control_id, STOP_OUTCOME, (APPLICABILITY_RECORD_MALFORMED,), [], [], None
        )
        return _wrapper_of(control_id, result, source, None, None)

    stop = globals()["_applicability_stop_of"](applicability)
    if stop is not None:
        codes, rule_citations = stop
        result = _control_result_of(control_id, STOP_OUTCOME, codes, [], rule_citations, None)
        return _wrapper_of(control_id, result, source, None, None)

    answer = _evaluator_answer(control_id, bundle, criterion)
    detail = answer["mismatch_detail"]
    result = _control_result_of(
        control_id,
        answer["outcome"],
        answer["condition_codes"],
        _evidence_ids_of(bundle),
        [],
        detail,
    )
    return _wrapper_of(control_id, result, source, detail, None)


def evaluate_control(bundle: object, applicability: object, criterion: object) -> dict:
    """One control: applicability first, then the evidence-quality chain, the criterion chain and
    the comparison. Returns `control_id`, `control_result`, `unresolved_condition`,
    `applicability_source`, `mismatch_detail` and `input_problem`, and never raises."""
    return _evaluate(None, bundle, applicability, criterion)


def evaluate_every_control(
    bundles: object, applicability_records: object, criteria: object
) -> list[dict]:
    """The 21 controls in binding order. `bundles`, `applicability_records` and `criteria` are
    mappings keyed by control id; any other shape reads as empty. Never raises."""
    if isinstance(bundles, (list, tuple)):
        by_control = {
            bundle.get("control_id"): bundle
            for bundle in bundles
            if isinstance(bundle, dict) and isinstance(bundle.get("control_id"), str)
        }
    else:
        by_control = bundles if isinstance(bundles, dict) else {}
    records = applicability_records if isinstance(applicability_records, dict) else {}
    regime = criteria if isinstance(criteria, dict) else {}
    return [
        _evaluate(
            control_id,
            by_control.get(control_id),
            records.get(control_id),
            regime.get(control_id),
        )
        for control_id, _collector_id, _evaluator_id in collectors.CONTROL_BINDINGS
    ]
