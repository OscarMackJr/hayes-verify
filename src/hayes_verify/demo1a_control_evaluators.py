"""EVALUATE-02/03's evaluator half: the evidence-quality judgement itself, and the frozen Phase 21
`control_result` it emits.

**D25-01: one outcome, four condition codes, a fixed precedence.** Every evidence-quality stop
resolves to outcome `UNSUPPORTED` (`STOP_OUTCOME`, spelled exactly once below); missing,
unsupported, conflicting and insufficient evidence each carry their own condition code instead of
their own outcome, because the Phase 21 outcome enum stays closed at six. The chain,
`_EVIDENCE_QUALITY_CHECKS`, is walked first-match-wins in the ruled precedence order --
`EVIDENCE_UNSUPPORTED` > `EVIDENCE_MISSING` > `EVIDENCE_CONFLICTING` > `EVIDENCE_INSUFFICIENT` --
and `EVIDENCE_QUALITY_CODES` is derived from it by comprehension, never a second literal. Each
position's reachability is proven by a committed defective-fixture case observed RED before the
predicate existed (D25-06); the enforcing tests are `test_no_governed_outcome_raises_uncaught`,
`test_the_evidence_quality_codes_are_declared_in_ruled_precedence` and
`test_every_evidence_quality_check_is_load_bearing`, all in
`tests/test_demo1a_control_evaluators.py`.

**OQ1 (orchestrator decision, not a developer ruling): the narrow import path.** This module's only
first-party import is `hayes_verify.demo1a_evidence_acquisition`; it imports
`hayes_verify.demo1a_contracts` nowhere. `demo1a_contracts`'s own transitive closure reaches a
filesystem-capable call site (`aa4_run_record_sink.open`), a reachable-but-unused capability this
layer's whole purpose -- capability-free evidence judgement -- exists to not carry. The cost of the
narrow path is that this module spells its outcome and status tokens as pinned local constants
rather than importing them; the test module -- which imports `demo1a_contracts` freely -- proves by
membership that nothing here needs what it does not import
(`test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary`). The measured
closure is exactly `{__future__, typing, hayes_verify}`, with an empty dynamic-call-site list --
proven by `test_the_evaluator_import_closure_is_the_measured_set` -- and this module imports
neither the collectors module nor any evidence provider
(`test_the_evaluators_do_not_import_the_collectors_or_any_provider`) nor the contracts module
(`test_the_evaluators_do_not_import_the_contracts_module`).

**OQ2: `EVIDENCE_MINIMUM_RECORD_COUNT` is an evaluator-owned policy, not an EMS declaration.** It is
`2`: at `1` the insufficient condition would be unreachable and indistinguishable from missing,
which D25-01 requires it not to be. Proven both ways by
`test_the_insufficient_minimum_is_pinned_and_bounded`.

**No per-control pass criterion is declared anywhere in this milestone's source artifacts.** An
evaluator reaching the end of the chain with no evidence-quality condition firing
does not emit `PASS` or `FAIL` -- nothing rules that a clean bundle is a passing one. It emits the
same `UNSUPPORTED` stop under `EVALUATION_CRITERION_UNDECLARED`, a planner choice recorded here and
in `25-02-SUMMARY.md` as awaiting a ruling, not as a ruled EMS token.

**This module assigns an outcome, and routes through the Phase 23 fallback's own declared
agreement rather than importing the gate.** `STOP_OUTCOME` is proven, by
`test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback`, to equal
`demo1a_profile_approval_gate.outcome_when_authority_absent`'s answer for every profiled control
and every authority-absent reason -- this module cannot import that gate (D25-04's allowlist
excludes it), so the agreement is proven from the test side and the routing-allowlist entry this
plan adds to `tests/test_demo1a_profile_boundaries.py` is earned by that test, not by its own
comment.

**Every predicate is total; no `assert` statement appears in this module.** A malformed record, a
non-mapping bundle, a non-string id or an unhashable field resolves to a condition code, never a
raised exception -- `evaluate_control_evidence` returns a mapping for every input shape, proven by
`test_no_governed_outcome_raises_uncaught`, which drives every committed defective-fixture case
through the public entry.

**D25-05: the applicability gate.** `evaluate_control` reaches a control's own evaluator function
only when its applicability record is well formed, its `applicability` is the resolver's own
`APPLICABLE` token and its `code` is `RESOLVED_APPLICABLE`. Every other case -- unresolved,
malformed, absent, or a resolved `NOT_APPLICABLE` -- is a governed applicability stop: outcome
`STOP_OUTCOME`, empty `evidence_citations`, and condition codes naming the record's own
`applicability`, its `code` (or the record's own problem code when it is malformed or absent) and
`EVALUATOR_NOT_INVOKED`, deduplicated in order. Non-invocation is expressed by condition code, never
by a field the frozen shape has no room for (D25-07). The gate's own non-vacuity -- zero calls on
the unresolved path, one call on the resolved-applicable path -- is proven by a call-counting stub
in `test_an_unresolved_applicability_stops_before_the_evaluator` and
`test_a_resolved_applicable_control_invokes_its_evaluator_exactly_once`; the invocation RED is
recorded in `25-RED-OBSERVATIONS.md` before the gate existed.

**OQ3 (orchestrator decision, not a developer ruling): `applicability_rule_citations` is carried
only on the applicability-stop path.** An evidence-quality result -- reached only when applicability
resolved applicable -- always carries an empty `applicability_rule_citations`, because the field
names a claim about applicability specifically. Both sides are asserted by
`test_applicability_rule_citations_are_carried_only_for_applicability_stops`.

**Planner choice, flagged rather than assumed:** a resolver record reporting a resolved
`NOT_APPLICABLE` is recorded as a stop carrying that resolver code in its condition codes, not as a
`NOT_APPLICABLE` outcome -- emitting a resolved outcome is a claim no D25 ruling makes, and the case
is unreachable at this pin. Pinned by
`test_a_resolved_not_applicable_record_is_recorded_as_a_stop_not_an_outcome`.

**D25-04's import boundary holds even here.** The resolver's own tokens
(`RESOLVER_APPLICABILITY_UNRESOLVED`, `RESOLVER_APPLICABLE`, `RESOLVER_RESOLVED_APPLICABLE`,
`RESOLVER_RESOLVED_NOT_APPLICABLE`) are spelled once each as pinned local constants, never imported
from `demo1a_applicability_resolution`;
`test_the_applicability_tokens_match_the_resolvers_own_constants` pins them against that module's
own constants from the test side.

**D25-07: determinism.** `evaluate_every_control` emits `control_results` through the named
module-level helper `_ordered_results`, looked up through `globals()` at call time so a rebinding is
observed; two runs over the same inputs, and a run over the same inputs in reversed order, produce
byte-identical `canonical_json_bytes`. The unsorted-order RED leg,
`test_the_determinism_check_fires_on_an_unsorted_emission`, proves the ordering load-bearing by
observing the reversed-order run diverge from the forward-order run once `_ordered_results` is
monkeypatched to the identity.

**`CAPABILITY_CONTROL_GATES`** pairs every declared capability of this module with the real
top-level test that enforces it (CLAUDE.md's threat-model rule, made executable rather than
asserted in prose), proven by `test_every_declared_capability_control_names_a_gate_that_exists`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_evaluators.py
"""

from __future__ import annotations

from typing import Final

from hayes_verify import demo1a_evidence_acquisition as acquisition

MODULE_NAME: Final[str] = "demo1a_control_evaluators"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"

# D25-01: the outcome every evidence-quality stop resolves to. Spelled exactly once -- this module
# holds no other outcome literal -- and its agreement with the contracts vocabulary is proven from
# the test side by `test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary`,
# never restated or imported here (OQ1).
STOP_OUTCOME: Final[str] = "UNSUPPORTED"

# The four evidence-quality condition codes (D25-01), each a constant whose value equals its own
# name. Two further governed-stop codes -- one for an unresolvable evaluator binding, one for a
# bundle too malformed to identify its own control -- are declared beside them.
EVIDENCE_UNSUPPORTED: Final[str] = "EVIDENCE_UNSUPPORTED"
EVIDENCE_MISSING: Final[str] = "EVIDENCE_MISSING"
EVIDENCE_CONFLICTING: Final[str] = "EVIDENCE_CONFLICTING"
EVIDENCE_INSUFFICIENT: Final[str] = "EVIDENCE_INSUFFICIENT"
EVALUATION_CRITERION_UNDECLARED: Final[str] = "EVALUATION_CRITERION_UNDECLARED"
EVALUATOR_BINDING_ABSENT: Final[str] = "EVALUATOR_BINDING_ABSENT"
EVIDENCE_BUNDLE_MALFORMED: Final[str] = "EVIDENCE_BUNDLE_MALFORMED"

# D25-05's three further governed-stop codes: a control whose evaluator was never reached because
# applicability did not resolve applicable, and the two shapes an applicability record itself can
# fail in.
EVALUATOR_NOT_INVOKED: Final[str] = "EVALUATOR_NOT_INVOKED"
APPLICABILITY_RECORD_MALFORMED: Final[str] = "APPLICABILITY_RECORD_MALFORMED"
APPLICABILITY_RECORD_ABSENT: Final[str] = "APPLICABILITY_RECORD_ABSENT"

# D21-04's three run-status literals, spelled here rather than imported (OQ1): the module's own
# pinned vocabulary, proven equal to `contracts.RUN_STATUSES` from the test side by
# `test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary`.
NO_CONTROL_RESOLVED: Final[str] = "NO_CONTROL_RESOLVED"
ALL_SCOPED_CONTROLS_RESOLVED: Final[str] = "ALL_SCOPED_CONTROLS_RESOLVED"
SOME_SCOPED_CONTROLS_UNRESOLVED: Final[str] = "SOME_SCOPED_CONTROLS_UNRESOLVED"

# D21-04's resolved-outcome vocabulary, spelled here rather than imported (OQ1): the same test
# proves this set equal to `contracts.RESOLVED_OUTCOMES`.
RESOLVED_OUTCOME_TOKENS: Final[tuple[str, ...]] = ("PASS", "FAIL", "NOT_APPLICABLE")

# The resolver's own applicability tokens (D25-04: this module cannot import
# `demo1a_applicability_resolution`), spelled once each and pinned against that module's own
# constants by `test_the_applicability_tokens_match_the_resolvers_own_constants`. Only
# `RESOLVER_APPLICABLE` and `RESOLVER_RESOLVED_APPLICABLE` are load-bearing in
# `_is_resolved_applicable` below; the other two exist so a reader, and the pinning test, can name
# every token this module's behaviour depends on the resolver never silently changing.
RESOLVER_APPLICABILITY_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
RESOLVER_APPLICABLE: Final[str] = "APPLICABLE"
RESOLVER_RESOLVED_APPLICABLE: Final[str] = "RESOLVED_APPLICABLE"
RESOLVER_RESOLVED_NOT_APPLICABLE: Final[str] = "RESOLVED_NOT_APPLICABLE"

# The three required keys of one applicability-rule citation (D21-02), spelled here rather than
# read from the schema module -- this module's own import closure stays `{__future__, typing,
# hayes_verify}` (OQ1).
_APPLICABILITY_CITATION_KEYS: Final[frozenset[str]] = frozenset({"ems_commit", "path", "blob"})

# OQ2: an evaluator-owned policy, not an EMS declaration -- no source artifact this milestone reads
# declares a per-control evidence minimum. At 1 the insufficient condition would be unreachable and
# indistinguishable from missing (D25-01 requires it not to be); 2 is the smallest value that keeps
# the two conditions distinguishable in both directions
# (`test_the_insufficient_minimum_is_pinned_and_bounded`).
EVIDENCE_MINIMUM_RECORD_COUNT: Final[int] = 2

# D25-01's ruled precedence, highest first: UNSUPPORTED (no provider or class out of scope) ->
# MISSING (provider answered, zero usable records or a declared path absent) -> CONFLICTING
# (records present and mutually inconsistent) -> INSUFFICIENT (records present and consistent, but
# below the evaluator's stated minimum). Declared empty here; Task 2 of plan 25-02 fills each
# position only after that position's own RED is observed against a committed defective-fixture case
# (D25-06) -- see `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md`.
# Every predicate named here is resolved through `globals()` at call time in
# `_evidence_quality_codes`, so a rebinding of this tuple or of any predicate is observed rather
# than frozen at import time.
_EVIDENCE_QUALITY_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_UNSUPPORTED, "_unsupported_evidence"),
    (EVIDENCE_MISSING, "_missing_evidence"),
    (EVIDENCE_CONFLICTING, "_conflicting_evidence"),
    (EVIDENCE_INSUFFICIENT, "_insufficient_evidence"),
)

# Derived from the enforced chain by comprehension, never a second literal.
# `test_the_evidence_quality_codes_are_declared_in_ruled_precedence` is the enforcing check.
EVIDENCE_QUALITY_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _EVIDENCE_QUALITY_CHECKS
)

# Every declared capability of this module paired with the real top-level test that enforces it
# (CLAUDE.md's threat-model rule, the `demo1a_applicability_resolution.CAPABILITY_CONTROL_GATES`
# precedent). Each first element is a real name on this module; each second element is a real
# top-level `def` in `tests/test_demo1a_control_evaluators.py`, checked by `ast` rather than by
# substring search: `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_UNSUPPORTED, "test_a_class_without_a_provider_yields_evidence_unsupported"),
    (EVIDENCE_MISSING, "test_zero_records_yield_evidence_missing"),
    (EVIDENCE_CONFLICTING, "test_disagreeing_records_yield_evidence_conflicting"),
    (EVIDENCE_INSUFFICIENT, "test_records_below_the_minimum_yield_evidence_insufficient"),
    (
        "_EVIDENCE_QUALITY_CHECKS",
        "test_the_evidence_quality_codes_are_declared_in_ruled_precedence",
    ),
    ("EVIDENCE_MINIMUM_RECORD_COUNT", "test_the_insufficient_minimum_is_pinned_and_bounded"),
    (
        "STOP_OUTCOME",
        "test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback",
    ),
    ("evaluate_control_evidence", "test_no_governed_outcome_raises_uncaught"),
    ("_summary_of", "test_the_summary_is_built_only_from_the_results_own_fields"),
    (
        "EVALUATOR_NOT_INVOKED",
        "test_an_unresolved_applicability_stops_before_the_evaluator",
    ),
    (
        "evaluate_control",
        "test_a_resolved_applicable_control_invokes_its_evaluator_exactly_once",
    ),
    (
        "_carried_citations",
        "test_applicability_rule_citations_are_carried_only_for_applicability_stops",
    ),
    (
        "_applicability_problem",
        "test_a_malformed_applicability_record_is_a_governed_stop",
    ),
    (
        "RESOLVER_RESOLVED_NOT_APPLICABLE",
        "test_a_resolved_not_applicable_record_is_recorded_as_a_stop_not_an_outcome",
    ),
    ("run_status_of", "test_the_run_status_is_derived_from_resolved_outcomes"),
    (
        "RESOLVER_APPLICABLE",
        "test_the_applicability_tokens_match_the_resolvers_own_constants",
    ),
    (
        "_ordered_results",
        "test_the_determinism_check_fires_on_an_unsorted_emission",
    ),
)

_EVALUATOR_ID_PREFIX: Final[str] = "hayes.evaluator."
_CONTROL_ID_PREFIX: Final[str] = "EMS-CTRL-"
_CONTROL_ID_LENGTH: Final[int] = 12
_EVIDENCE_RECORD_ID_PREFIX: Final[str] = "EV-"
_EVIDENCE_RECORD_ID_LENGTH: Final[int] = 7
_DIGITS: Final[str] = "0123456789"
_FALLBACK_CONTROL_VERSION: Final[str] = "1.0.0"
_SUMMARY_MAX_LENGTH: Final[int] = 2000
_DETAIL_MAX_LENGTH: Final[int] = 2000


def _evaluator_function_name(evaluator_id: object) -> str | None:
    """Map `hayes.evaluator.ems_ctrl_NNN` to `evaluator_ems_ctrl_NNN`, and anything else to `None`.
    Total: never raises for any input shape."""
    if not isinstance(evaluator_id, str) or not evaluator_id.startswith(_EVALUATOR_ID_PREFIX):
        return None
    suffix = evaluator_id[len(_EVALUATOR_ID_PREFIX) :]
    if not suffix:
        return None
    return f"evaluator_{suffix}"


def _bundle_get(bundle: object, key: str) -> object:
    """`bundle[key]` when `bundle` is a mapping carrying it, `None` for any other shape -- the one
    total accessor every predicate and builder below reads a bundle field through."""
    if not isinstance(bundle, dict):
        return None
    return bundle.get(key)


def _is_control_id_shaped(value: object) -> bool:
    """The frozen `EMS-CTRL-NNN` shape, checked by length, prefix and digit membership -- `re` is
    outside this module's import closure."""
    if not isinstance(value, str) or len(value) != _CONTROL_ID_LENGTH:
        return False
    if not value.startswith(_CONTROL_ID_PREFIX):
        return False
    return all(character in _DIGITS for character in value[len(_CONTROL_ID_PREFIX) :])


def _is_evidence_record_id_shaped(value: object) -> bool:
    """The frozen `EV-NNNN` shape, checked by length, prefix and digit membership -- `re` is
    outside this module's import closure."""
    if not isinstance(value, str) or len(value) != _EVIDENCE_RECORD_ID_LENGTH:
        return False
    if not value.startswith(_EVIDENCE_RECORD_ID_PREFIX):
        return False
    return all(character in _DIGITS for character in value[len(_EVIDENCE_RECORD_ID_PREFIX) :])


def _usable_records(bundle: object) -> tuple[dict, ...]:
    """The records of `bundle["records"]` that are mappings carrying every
    `acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS` member, with an `evidence_record_id` of the
    frozen `EV-` shape. Total: any other shape of `bundle`, or of an individual record, simply
    contributes nothing to the returned tuple rather than raising."""
    records = _bundle_get(bundle, "records")
    if not isinstance(records, (tuple, list)):
        return ()
    usable: list[dict] = []
    for record in records:
        if not isinstance(record, dict):
            continue
        if not all(field in record for field in acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS):
            continue
        if not _is_evidence_record_id_shaped(record.get("evidence_record_id")):
            continue
        usable.append(record)
    return tuple(usable)


# ---------------------------------------------------------------------------------------------
# The four evidence-quality predicates (D25-01). Every one is total: it is handed the same bundle
# and returns a bool for any shape of input. Polarity, stated once here rather than per function:
# a predicate returns True when its own condition APPLIES -- the opposite polarity from
# `demo1a_evidence_acquisition`'s own chain, where a predicate returns True when its check PASSES
# (25-PATTERNS.md's stated caveat).
# ---------------------------------------------------------------------------------------------


def _unsupported_evidence(bundle: object) -> bool:
    """Fires when the control's declared evidence-source class has no acquisition provider, when
    no acquisition was attempted for it, or when the collector itself reported a binding problem.
    The chain's head position: none of the record-level positions below it means anything for a
    control this fundamentally out of scope."""
    evidence_source_class = _bundle_get(bundle, "evidence_source_class")
    if evidence_source_class not in acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES:
        return True
    if _bundle_get(bundle, "acquisition_attempted") is not True:
        return True
    return _bundle_get(bundle, "binding_problem") is not None


def _missing_evidence(bundle: object) -> bool:
    """Fires when there are no usable records, when the bundle's own `records` member is not a
    sequence at all, when at least one supplied record is unusable, or when `missing_paths` is a
    non-empty sequence."""
    records = _bundle_get(bundle, "records")
    if not isinstance(records, (tuple, list)):
        return True
    usable = _usable_records(bundle)
    if len(usable) == 0:
        return True
    if len(usable) != len(records):
        return True
    missing_paths = _bundle_get(bundle, "missing_paths")
    return isinstance(missing_paths, (tuple, list)) and len(missing_paths) > 0


def _conflicting_evidence(bundle: object) -> bool:
    """Fires when two usable records share a `source` with differing `content_sha256`, when two
    share an `evidence_record_id` while differing in any other field, or when any usable record's
    `evidence_source_class` differs from the bundle's own declared class. A non-hashable digest is
    read through its own `repr` before it ever reaches a `set`, so an unhashable field degrades the
    comparison rather than raising."""
    usable = _usable_records(bundle)
    declared_class = _bundle_get(bundle, "evidence_source_class")
    digests_by_source: dict[object, set[object]] = {}
    seen_by_id: dict[str, dict] = {}
    for record in usable:
        source = record.get("source")
        digest = record.get("content_sha256")
        hashable_source = source if isinstance(source, str) else repr(source)
        hashable_digest = digest if isinstance(digest, str) else repr(digest)
        digests = digests_by_source.setdefault(hashable_source, set())
        digests.add(hashable_digest)
        if len(digests) > 1:
            return True

        record_id = record.get("evidence_record_id")
        if isinstance(record_id, str):
            if record_id in seen_by_id and seen_by_id[record_id] != record:
                return True
            seen_by_id[record_id] = record

        if record.get("evidence_source_class") != declared_class:
            return True
    return False


def _insufficient_evidence(bundle: object) -> bool:
    """Fires when the usable-record count is below `EVIDENCE_MINIMUM_RECORD_COUNT` and above
    zero -- zero usable records is `_missing_evidence`'s statement, never this one's (OQ2)."""
    count = len(_usable_records(bundle))
    return 0 < count < EVIDENCE_MINIMUM_RECORD_COUNT


def _evidence_quality_codes(bundle: object) -> tuple[str, ...]:
    """Walk `_EVIDENCE_QUALITY_CHECKS` first-match-wins, resolving each predicate through
    `globals()` at call time so a rebinding is observed, and return the single winning code as a
    one-tuple, or the empty tuple when nothing fires."""
    namespace = globals()
    for code, predicate_name in _EVIDENCE_QUALITY_CHECKS:
        predicate = namespace[predicate_name]
        if bool(predicate(bundle)):
            return (code,)
    return ()


# ---------------------------------------------------------------------------------------------
# The 21 evaluator functions (D25-02: one small function per control), each delegating in one line
# to `_evidence_quality_codes`.
# ---------------------------------------------------------------------------------------------


def evaluator_ems_ctrl_009(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_010(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_011(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_012(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_013(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_014(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_015(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_017(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_018(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_019(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_020(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_021(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_022(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_030(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_033(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_039(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_042(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_052(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_062(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_075(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


def evaluator_ems_ctrl_079(bundle: dict) -> tuple[str, ...]:
    return _evidence_quality_codes(bundle)


# ---------------------------------------------------------------------------------------------
# The public entry, and the frozen-shape builders (D25-07)
# ---------------------------------------------------------------------------------------------


def _condition_codes_of(bundle: object, quality_codes: tuple[str, ...]) -> tuple[str, ...]:
    """The winning evidence-quality code (or `EVALUATION_CRITERION_UNDECLARED` when none fired),
    followed by the collector's own `binding_problem` and, when the acquisition was refused, the
    acquisition's own `primary_reason` -- each appended only once, deduplicated in order."""
    codes: list[str] = list(quality_codes) if quality_codes else [EVALUATION_CRITERION_UNDECLARED]
    binding_problem = _bundle_get(bundle, "binding_problem")
    if isinstance(binding_problem, str) and binding_problem not in codes:
        codes.append(binding_problem)
    if _bundle_get(bundle, "acquisition_state") == acquisition.ACQUISITION_STATE_REFUSED:
        primary_reason = _bundle_get(bundle, "acquisition_primary_reason")
        if isinstance(primary_reason, str) and primary_reason not in codes:
            codes.append(primary_reason)
    return tuple(codes)


def _control_version_of(bundle: object) -> str:
    """The profiled control's own `control_version`, read from the bundle's `profile_entry` when
    present and a string; the ruled Hayes-local fill otherwise, so a bundle with no profile entry
    still emits a schema-valid `control_result`."""
    profile_entry = _bundle_get(bundle, "profile_entry")
    version = profile_entry.get("control_version") if isinstance(profile_entry, dict) else None
    return version if isinstance(version, str) else _FALLBACK_CONTROL_VERSION


def _summary_of(result: dict) -> str:
    """One deterministic sentence built only from `result`'s own fields: the control id, the
    outcome, the condition codes in order, and the citation count. At least twenty characters by
    construction; truncated deterministically to `_SUMMARY_MAX_LENGTH`."""
    codes = result["rationale"]["condition_codes"]
    codes_text = ", ".join(codes) if codes else "no condition codes"
    summary = (
        f"Control {result['control_id']} resolved {result['outcome']} with condition codes "
        f"[{codes_text}], citing {len(result['evidence_citations'])} evidence record(s)."
    )
    return summary[:_SUMMARY_MAX_LENGTH]


def _control_result_of(
    bundle: object,
    *,
    control_id: str,
    condition_codes: tuple[str, ...],
    evidence_citations: list[str] | None = None,
    applicability_rule_citations: list[dict] | None = None,
) -> dict:
    """The frozen Phase 21 `control_result`, exactly the eight required keys (D25-07). `outcome`
    is always `STOP_OUTCOME`; `authority_gap_reason` is always `None`; `provenance` carries the
    bundle's own `collector_id` and `evaluator_id`.

    `evidence_citations` defaults to the sorted unique ids of the usable records considered, and
    `applicability_rule_citations` defaults to `[]` -- the evidence-quality path's own shape
    (D25-01/06). Plan 25-03's applicability-stop path passes both explicitly: an empty
    `evidence_citations` (an applicability stop never cites evidence) and the resolver's own
    carried citations, so only that path ever populates `applicability_rule_citations` (OQ3)."""
    if evidence_citations is None:
        usable = _usable_records(bundle)
        usable_ids = (
            record["evidence_record_id"]
            for record in usable
            if isinstance(record.get("evidence_record_id"), str)
        )
        evidence_citations = sorted(set(usable_ids))
    citations = applicability_rule_citations if applicability_rule_citations is not None else []
    collector_id = _bundle_get(bundle, "collector_id")
    evaluator_id = _bundle_get(bundle, "evaluator_id")
    result = {
        "control_id": control_id,
        "control_version": _control_version_of(bundle),
        "outcome": STOP_OUTCOME,
        "rationale": {
            "summary": "",
            "condition_codes": list(condition_codes),
        },
        "evidence_citations": evidence_citations,
        "applicability_rule_citations": citations,
        "authority_gap_reason": None,
        "provenance": {
            "collector_id": collector_id if isinstance(collector_id, str) else None,
            "evaluator_id": evaluator_id if isinstance(evaluator_id, str) else None,
        },
    }
    result["rationale"]["summary"] = _summary_of(result)
    return result


def _unresolved_condition_of(
    bundle: object, *, control_id: str, condition_codes: tuple[str, ...]
) -> dict:
    """The RESULT-04 entry, `{control_id, condition_code, detail}`. `condition_code` is the first
    condition code; `detail` is deterministic -- for `EVIDENCE_MISSING` reached through absent
    declared paths, it names those paths in the seam's own order, otherwise it names the code, the
    usable-record count, the control's declared class and the minimum. Truncated deterministically
    to `_DETAIL_MAX_LENGTH`."""
    code = condition_codes[0] if condition_codes else EVALUATION_CRITERION_UNDECLARED
    missing_paths = _bundle_get(bundle, "missing_paths")
    if code == EVIDENCE_MISSING and isinstance(missing_paths, (tuple, list)) and missing_paths:
        detail = f"{code}: declared evidence paths absent: " + ", ".join(
            path if isinstance(path, str) else repr(path) for path in missing_paths
        )
    else:
        usable_count = len(_usable_records(bundle))
        evidence_source_class = _bundle_get(bundle, "evidence_source_class")
        detail = (
            f"{code}: {usable_count} usable evidence record(s) for {control_id} "
            f"(declared class {evidence_source_class!r}, minimum {EVIDENCE_MINIMUM_RECORD_COUNT})"
        )
    return {
        "control_id": control_id,
        "condition_code": code,
        "detail": detail[:_DETAIL_MAX_LENGTH],
    }


def evaluate_control_evidence(bundle: object) -> dict:
    """The public entry for the invoked-evaluator path. Returns
    `{"control_result": dict | None, "unresolved_condition": dict | None, "input_problem": str |
    None}` and never raises for any input shape (D25-06).

    A bundle that is not a mapping, or whose `control_id` is not of the frozen control-id shape,
    yields `input_problem` `EVIDENCE_BUNDLE_MALFORMED` with both other members `None` -- there is
    no control identity to build a result or a condition entry around. Otherwise this resolves the
    bundle's `evaluator_id` through `globals()`; an unresolvable id contributes
    `EVALUATOR_BINDING_ABSENT` in place of the evidence-quality chain's own answer, and every other
    input still yields a full `control_result` and `unresolved_condition` pair.
    """
    if not isinstance(bundle, dict) or not _is_control_id_shaped(bundle.get("control_id")):
        return {
            "control_result": None,
            "unresolved_condition": None,
            "input_problem": EVIDENCE_BUNDLE_MALFORMED,
        }

    control_id = bundle["control_id"]
    function_name = _evaluator_function_name(bundle.get("evaluator_id"))
    namespace = globals()
    evaluator_function = namespace.get(function_name) if function_name else None
    if callable(evaluator_function):
        codes = evaluator_function(bundle)
    else:
        codes = (EVALUATOR_BINDING_ABSENT,)
    if not isinstance(codes, tuple):
        codes = (EVALUATOR_BINDING_ABSENT,)

    condition_codes = _condition_codes_of(bundle, codes)
    control_result = _control_result_of(
        bundle, control_id=control_id, condition_codes=condition_codes
    )
    unresolved_condition = _unresolved_condition_of(
        bundle, control_id=control_id, condition_codes=condition_codes
    )
    return {
        "control_result": control_result,
        "unresolved_condition": unresolved_condition,
        "input_problem": None,
    }


# ---------------------------------------------------------------------------------------------
# D25-05: the applicability gate and the whole-run entry point (plan 25-03)
# ---------------------------------------------------------------------------------------------


def _dedupe_in_order(items: list[object]) -> tuple[str, ...]:
    """The `str` members of `items`, in first-seen order, each kept once. A non-`str` member is
    silently dropped rather than raising -- total, like every builder in this module."""
    seen: list[str] = []
    for item in items:
        if isinstance(item, str) and item not in seen:
            seen.append(item)
    return tuple(seen)


def _applicability_problem(record: object) -> str | None:
    """`None` for a well-formed applicability record; otherwise the problem code. Total: never
    raises for any input shape.

    `None` (no record at all) is `APPLICABILITY_RECORD_ABSENT`. Anything else that is not a
    mapping, or is a mapping whose `applicability` or `code` is not a non-empty string, or whose
    `applicability_rule_citations` is not a sequence of mappings each carrying exactly
    `_APPLICABILITY_CITATION_KEYS`, is `APPLICABILITY_RECORD_MALFORMED`."""
    if record is None:
        return APPLICABILITY_RECORD_ABSENT
    if not isinstance(record, dict):
        return APPLICABILITY_RECORD_MALFORMED
    applicability = record.get("applicability")
    code = record.get("code")
    if not isinstance(applicability, str) or applicability == "":
        return APPLICABILITY_RECORD_MALFORMED
    if not isinstance(code, str) or code == "":
        return APPLICABILITY_RECORD_MALFORMED
    citations = record.get("applicability_rule_citations")
    if not isinstance(citations, (tuple, list)):
        return APPLICABILITY_RECORD_MALFORMED
    for citation in citations:
        if not isinstance(citation, dict) or set(citation) != _APPLICABILITY_CITATION_KEYS:
            return APPLICABILITY_RECORD_MALFORMED
    return None


def _carried_citations(record: object) -> list[dict]:
    """The well-formed citations of a stop record, in the resolver's own order. Only the
    applicability-stop path in `evaluate_control` ever calls this (OQ3): an evidence-quality
    result's `applicability_rule_citations` is always `[]` (`_control_result_of`'s own default).
    Total: called only after `_applicability_problem` has already found `None`, but still degrades
    to `[]` for any other shape rather than raising."""
    if not isinstance(record, dict):
        return []
    citations = record.get("applicability_rule_citations")
    if not isinstance(citations, (tuple, list)):
        return []
    return [dict(citation) for citation in citations if isinstance(citation, dict)]


def _is_resolved_applicable(applicability: object) -> bool:
    """D25-05's gate condition: `True` exactly when `applicability` is well formed
    (`_applicability_problem` is `None`) and names the resolver's own applicable token and
    resolved-applicable code. Every other case -- unresolved, malformed, absent, or a resolved
    `NOT_APPLICABLE` -- is `False`, and `evaluate_control` below routes it to an applicability
    stop rather than the control's own evaluator. RED-observed in
    `25-RED-OBSERVATIONS.md#25-03-task-1` before this predicate existed: a stub always returning
    `True` let a call-counting evaluator stub record one call where zero was expected."""
    if _applicability_problem(applicability) is not None:
        return False
    return (
        applicability.get("applicability") == RESOLVER_APPLICABLE
        and applicability.get("code") == RESOLVER_RESOLVED_APPLICABLE
    )


def _applicability_condition_of(
    bundle: object, *, control_id: str, condition_codes: tuple[str, ...]
) -> dict:
    """The RESULT-04 entry for an applicability stop, `{control_id, condition_code, detail}`.
    `condition_code` is the first condition code; `detail` names every condition code the stop
    carries, deterministically, so a reader never needs the production module to reconstruct why
    the evaluator was not invoked. Truncated deterministically to `_DETAIL_MAX_LENGTH`."""
    code = condition_codes[0] if condition_codes else EVALUATOR_NOT_INVOKED
    codes_text = ", ".join(condition_codes) if condition_codes else "no condition codes"
    detail = f"{code}: applicability stop for {control_id}, condition codes [{codes_text}]"
    return {
        "control_id": control_id,
        "condition_code": code,
        "detail": detail[:_DETAIL_MAX_LENGTH],
    }


def _applicability_stop_of(
    bundle: object, *, condition_codes: tuple[str, ...], citations: list[dict]
) -> dict:
    """The stop-shaped `{"control_result", "unresolved_condition", "input_problem"}` triple for a
    bundle whose applicability condition codes are already decided. Total: a bundle that cannot
    identify its own control (not a mapping, or whose `control_id` is not of the frozen shape)
    yields `EVIDENCE_BUNDLE_MALFORMED` with both other members `None`, exactly as
    `evaluate_control_evidence` does for the same shape. `evidence_citations` is always `[]`: an
    applicability stop never cites evidence (D25-05)."""
    if not isinstance(bundle, dict) or not _is_control_id_shaped(bundle.get("control_id")):
        return {
            "control_result": None,
            "unresolved_condition": None,
            "input_problem": EVIDENCE_BUNDLE_MALFORMED,
        }
    control_id = bundle["control_id"]
    control_result = _control_result_of(
        bundle,
        control_id=control_id,
        condition_codes=condition_codes,
        evidence_citations=[],
        applicability_rule_citations=citations,
    )
    unresolved_condition = _applicability_condition_of(
        bundle, control_id=control_id, condition_codes=condition_codes
    )
    return {
        "control_result": control_result,
        "unresolved_condition": unresolved_condition,
        "input_problem": None,
    }


def evaluate_control(bundle: object, applicability: object) -> dict:
    """The public per-control entry (D25-05). Returns the same
    `{"control_result": dict | None, "unresolved_condition": dict | None, "input_problem": str |
    None}` shape as `evaluate_control_evidence`, and never raises for any input shape.

    The per-control evaluator function is reached only when `_is_resolved_applicable(applicability)`
    is `True` -- delegating to `evaluate_control_evidence(bundle)` exactly, so its result's
    `applicability_rule_citations` is always `[]` (OQ3). Every other case is an applicability stop:
    condition codes are the record's own `applicability` value, its `code`, and
    `EVALUATOR_NOT_INVOKED`, deduplicated in order, with empty `evidence_citations` and the
    resolver's own carried citations. A malformed or absent record contributes its own problem
    code (`_applicability_problem`) in place of the resolver's `applicability`/`code` pair.
    """
    if not isinstance(bundle, dict) or not _is_control_id_shaped(bundle.get("control_id")):
        return {
            "control_result": None,
            "unresolved_condition": None,
            "input_problem": EVIDENCE_BUNDLE_MALFORMED,
        }

    if _is_resolved_applicable(applicability):
        return evaluate_control_evidence(bundle)

    problem = _applicability_problem(applicability)
    if problem is None:
        condition_codes = _dedupe_in_order(
            [applicability.get("applicability"), applicability.get("code"), EVALUATOR_NOT_INVOKED]
        )
        citations = _carried_citations(applicability)
    else:
        condition_codes = _dedupe_in_order([problem, EVALUATOR_NOT_INVOKED])
        citations = []

    return _applicability_stop_of(bundle, condition_codes=condition_codes, citations=citations)


def run_status_of(results: object) -> str:
    """`NO_CONTROL_RESOLVED` when `results` is empty, is not a sequence, or holds no element whose
    `outcome` is a member of `RESOLVED_OUTCOME_TOKENS`; the all-resolved token when every element's
    is; the mixed token otherwise. Total over a malformed element -- a non-mapping element
    contributes nothing to either count rather than raising. The vocabulary read is this module's
    own pinned constant, never an import (OQ1)."""
    if not isinstance(results, (tuple, list)):
        return NO_CONTROL_RESOLVED
    outcomes = [result.get("outcome") for result in results if isinstance(result, dict)]
    if not outcomes:
        return NO_CONTROL_RESOLVED
    resolved_count = sum(1 for outcome in outcomes if outcome in RESOLVED_OUTCOME_TOKENS)
    if resolved_count == 0:
        return NO_CONTROL_RESOLVED
    if resolved_count == len(outcomes):
        return ALL_SCOPED_CONTROLS_RESOLVED
    return SOME_SCOPED_CONTROLS_UNRESOLVED


def _ordered_results(results: object) -> tuple[dict, ...]:
    """`control_results`, ordered by `control_id` (T-25-41's own sorted-and-unique semantic rule).
    Looked up through `globals()` at call time in `evaluate_every_control`, so a rebinding is
    observed rather than frozen at import time -- D25-07's unsorted-order RED leg monkeypatches
    this exact name to the identity. A non-sequence or a non-mapping element contributes nothing,
    total like every builder here."""
    if not isinstance(results, (tuple, list)):
        return ()
    valid = [result for result in results if isinstance(result, dict)]
    return tuple(sorted(valid, key=lambda result: result.get("control_id") or ""))


def evaluate_every_control(*, collected: object, applicability_records: object) -> dict:
    """The whole-run entry (D25-05). Matches each of the collectors' bundles to its applicability
    record by `control_id`, calls `evaluate_control` once per bundle, and returns `schema_version`,
    `module`, `control_results` (ordered by `control_id` through `_ordered_results`),
    `unresolved_conditions` (ordered by `control_id` then `condition_code`), `input_problems` and
    `run_status`. Total: neither a malformed `collected` nor a malformed `applicability_records`
    argument raises.

    A `control_id` named by two or more applicability records is `APPLICABILITY_RECORD_MALFORMED`
    for that control -- the ambiguity is a property of the *records*, not of `evaluate_control`'s
    own per-record judgement, so it is decided here, before `evaluate_control` is ever called for
    that bundle.
    """
    bundles = collected if isinstance(collected, (tuple, list)) else ()
    records = applicability_records if isinstance(applicability_records, (tuple, list)) else ()

    records_by_control: dict[str, object] = {}
    duplicate_control_ids: set[str] = set()
    for record in records:
        control_id = record.get("control_id") if isinstance(record, dict) else None
        if not isinstance(control_id, str) or control_id == "":
            continue
        if control_id in records_by_control:
            duplicate_control_ids.add(control_id)
        else:
            records_by_control[control_id] = record

    control_results: list[dict] = []
    unresolved_conditions: list[dict] = []
    input_problems: list[str] = []

    for bundle in bundles:
        control_id = _bundle_get(bundle, "control_id")
        if isinstance(control_id, str) and control_id in duplicate_control_ids:
            outcome = _applicability_stop_of(
                bundle,
                condition_codes=_dedupe_in_order(
                    [APPLICABILITY_RECORD_MALFORMED, EVALUATOR_NOT_INVOKED]
                ),
                citations=[],
            )
        else:
            applicability = (
                records_by_control.get(control_id) if isinstance(control_id, str) else None
            )
            outcome = evaluate_control(bundle, applicability)

        if outcome["control_result"] is not None:
            control_results.append(outcome["control_result"])
        if outcome["unresolved_condition"] is not None:
            unresolved_conditions.append(outcome["unresolved_condition"])
        if outcome["input_problem"] is not None:
            input_problems.append(outcome["input_problem"])

    ordered_results = globals()["_ordered_results"](tuple(control_results))
    ordered_conditions = tuple(
        sorted(
            unresolved_conditions,
            key=lambda condition: (
                condition.get("control_id") or "",
                condition.get("condition_code") or "",
            ),
        )
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "control_results": ordered_results,
        "unresolved_conditions": ordered_conditions,
        "input_problems": tuple(input_problems),
        "run_status": run_status_of(ordered_results),
    }
