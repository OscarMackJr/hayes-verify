"""REUSE-02: the three spec section 10 runtime gaps' criteria, pre-registered before any status is
derived (D18-09, D18-10, D18-11, D18-12).

This module pre-registers the yardstick for REUSE-02's three runtime-gap statuses. It writes
section 10's three phrases character for character, expands each into checkable criteria, declares
a three-valued outcome vocabulary, and declares the ordered rule mapping a gap's outcome vector to
a section 10 status. This commit derives, returns and names no status for any gap -- not in a
return value, not in a constant, not in a docstring example, and not in a comment. Plan 18-04 reads
`RUNTIME_GAP_CRITERIA` and `GAP_STATUS_RULE` and edits neither; its reproduction command,
`./.venv/Scripts/python.exe -m hayes_verify.demo0_runtime_gap_matrix`, is added there. This plan
adds no `main` function and no module execution guard.

D18-09: the D8 dispositions cited on each gap below (`nearest_d8_gap`) are recorded as inputs, not
as answers -- a D8 `closed` never carries a section 10 gap to `RESOLVED` on its face. D18-10: the
three phrases below are copied character for character from the governing spec; the D8 record and
the `handoff.md` line it quotes are cited only under the `named_in` role, recording where a gap was
previously named, never under an `evidence` role. D18-11: `RUNTIME_GAP_CRITERIA_DIGEST` pins this
commit's criteria; any later change to a criterion moves the digest, so a retuned yardstick shows in
the diff rather than hiding inside a judgement. D18-12: `CRITERION_OUTCOMES` carries a third value,
`OPEN_PENDING_UNPERFORMED_RULING`, for a criterion whose answer is a developer's judgement that has
not been given -- and `GAP_STATUS_RULE`'s `RULING_OPEN_CAPS_AT_PARTIAL` arm sits above
`ALL_SATISFIED`, so that value can never reach `RESOLVED` by any path.

D4-15 (the scope half of gap 3) is read here as a recorded fact about the state of the record, at
`.planning/phases/04-run-orchestration/04-09-SUMMARY.md`. This module authors no ruling on it and
records no ruling that was not given.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
from typing import Final

MODULE_DOTTED_NAME: Final[str] = "hayes_verify.demo0_runtime_gap_matrix"

SCHEMA_VERSION: Final[str] = "1.0.0"

# Built from two parts so no single physical line exceeds the project's 100-column limit -- the
# same literal every other demo0_* module citing the spec uses.
SPEC_FILENAME: Final[str] = (
    "DEMO-0 Current Authority and Supported-Control Reconciliation " "Specification.md"
)
SPEC_SECTION_TEN_LINES: Final[str] = "236-255"

D8_RECORD_PATH: Final[str] = "docs/aa4-d8-corrected-readiness-declaration.md"
D4_15_RECORD_PATH: Final[str] = ".planning/phases/04-run-orchestration/04-09-SUMMARY.md"

CITATION_KINDS: Final[tuple[str, ...]] = ("spec_section", "source_line")
CITATION_ROLES: Final[tuple[str, ...]] = ("criteria_source", "named_in")


@dataclasses.dataclass(frozen=True)
class SectionTenGap:
    gap_number: int
    phrase: str
    spec_citation: dict
    named_in: tuple[dict, ...]
    nearest_d8_gap: dict | None


@dataclasses.dataclass(frozen=True)
class GapCriterion:
    criterion_id: str
    gap_number: int
    question: str
    checkable_form: str
    fact_name: str
    evidence_kind: str
    notes: str


# ---------------------------------------------------------------------------------------------
# A. The three gaps (D18-10), in spec section 10's own order.
# ---------------------------------------------------------------------------------------------

SECTION_TEN_GAPS: Final[tuple[SectionTenGap, ...]] = (
    SectionTenGap(
        gap_number=1,
        phrase="authorization-aware GitHub App launcher",
        spec_citation={
            "kind": "spec_section",
            "ref": f"{SPEC_FILENAME}:{SPEC_SECTION_TEN_LINES}",
            "role": "criteria_source",
        },
        named_in=(
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:107-120", "role": "named_in"},
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:36-38", "role": "named_in"},
        ),
        nearest_d8_gap={"gap_id": "dedicated_launcher", "disposition": "closed"},
    ),
    SectionTenGap(
        gap_number=2,
        phrase="mixed typed-source representation",
        spec_citation={
            "kind": "spec_section",
            "ref": f"{SPEC_FILENAME}:{SPEC_SECTION_TEN_LINES}",
            "role": "criteria_source",
        },
        named_in=(
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:121-138", "role": "named_in"},
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:139-153", "role": "named_in"},
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:36-38", "role": "named_in"},
        ),
        # No single nearest D8 gap: the two adjacent D8 gaps (ctrl039_dual_source_binding,
        # get_only_evidence) both answer different questions than this one (D18-09).
        nearest_d8_gap=None,
    ),
    SectionTenGap(
        gap_number=3,
        phrase="complete fail-closed blocked-run persistence",
        spec_citation={
            "kind": "spec_section",
            "ref": f"{SPEC_FILENAME}:{SPEC_SECTION_TEN_LINES}",
            "role": "criteria_source",
        },
        named_in=(
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:154-171", "role": "named_in"},
            {"kind": "source_line", "ref": f"{D8_RECORD_PATH}:36-38", "role": "named_in"},
        ),
        nearest_d8_gap={
            "gap_id": "sealed_blocked_record_persistence",
            "disposition": "explicitly still open",
        },
    ),
)

assert len(SECTION_TEN_GAPS) == 3, (
    f"SECTION_TEN_GAPS lost or gained an entry -- found {len(SECTION_TEN_GAPS)}, expected exactly "
    "3 (spec section 10's own count)"
)
assert tuple(gap.gap_number for gap in SECTION_TEN_GAPS) == (1, 2, 3), (
    "SECTION_TEN_GAPS' gap_number values are not exactly 1, 2, 3 in order"
)

# ---------------------------------------------------------------------------------------------
# B. The criteria (D18-10, D18-11 step 1): at least three per gap, each expanding one word of
# section 10's own phrase for that gap. Criterion ids are namespaced per gap (G<n>-C<n>) so two
# gaps whose evidence lands on the same carrier module can never share a criterion.
# ---------------------------------------------------------------------------------------------

EVIDENCE_KINDS: Final[tuple[str, ...]] = ("source_analysis", "test_result", "governance_ruling")

RUNTIME_GAP_CRITERIA: Final[tuple[GapCriterion, ...]] = (
    GapCriterion(
        criterion_id="G1-C1",
        gap_number=1,
        question=(
            "does any launcher path check an authorization record before producing a credential "
            "or token?"
        ),
        checkable_form=(
            "walk src/hayes_verify/aa4_github_app_launcher.py's functions for a path that reads "
            "or checks an authorization record and only then returns or builds a credential or "
            "token value"
        ),
        fact_name="launcher_validates_authorization_before_credential",
        evidence_kind="source_analysis",
        notes=(
            "aa4_github_app_launcher.py is network-incapable by design and issues no token at "
            "all, so this question may have no code path to inspect. Whether that reads RESOLVED "
            "(nothing can leak) or UNRESOLVED (the capability was never built) is settled by "
            "these three criteria together, pre-registered before anyone looks at the answer."
        ),
    ),
    GapCriterion(
        criterion_id="G1-C2",
        gap_number=1,
        question="does any launcher path produce a credential or token at all?",
        checkable_form=(
            "search src/hayes_verify/aa4_github_app_launcher.py's public surface for a function "
            "that returns a credential value or a token value under any input"
        ),
        fact_name="launcher_produces_a_credential_or_token",
        evidence_kind="source_analysis",
        notes=(
            "Directly answers whether this module ever emits the thing gap 1's phrase presumes "
            "exists to be authorization-aware about."
        ),
    ),
    GapCriterion(
        criterion_id="G1-C3",
        gap_number=1,
        question="is the authorization record such a path would consult itself admitted authority?",
        checkable_form=(
            "classify the authorization record src/hayes_verify/aa4_github_app_launcher.py would "
            "need to consult (schemas/aa4_one_run_authorization.json) through "
            "demo0_source_classifier and read its admission"
        ),
        fact_name="consulted_authorization_record_is_admitted_authority",
        evidence_kind="source_analysis",
        notes=(
            "Names the authorization record any validating path would need to consult, so a "
            "not-yet-built validation path is never credited for consulting authority it does "
            "not reach."
        ),
    ),
    GapCriterion(
        criterion_id="G2-C1",
        gap_number=2,
        question=(
            "is there a representation carrying two or more distinct typed sources in one record "
            "or binding?"
        ),
        checkable_form=(
            "search the AA4 surface for a single record or binding type whose fields hold two or "
            "more distinctly-typed evidence or authorization sources at once"
        ),
        fact_name="representation_carries_two_or_more_typed_sources",
        evidence_kind="source_analysis",
        notes=(
            "D8 has no analogue for this gap; its criteria rest on this repository's own code "
            "alone, never on a D8 disposition."
        ),
    ),
    GapCriterion(
        criterion_id="G2-C2",
        gap_number=2,
        question="does it distinguish those sources by type rather than collapsing them?",
        checkable_form=(
            "check whether the representation found for G2-C1 keeps its typed sources "
            "distinguishable (for example a tagged union or distinct fields) rather than merging "
            "them into one untyped value"
        ),
        fact_name="representation_distinguishes_sources_by_type",
        evidence_kind="source_analysis",
        notes=(
            "Separates 'mixed' (present but collapsed) from a representation that genuinely keeps "
            "two typed sources apart."
        ),
    ),
    GapCriterion(
        criterion_id="G2-C3",
        gap_number=2,
        question=(
            "is it reachable from inside the AA4 governed surface rather than only from a Phase 7 "
            "adapter outside it?"
        ),
        checkable_form=(
            "classify the carrier path found for G2-C1/G2-C2 against the AA4 governed-surface "
            "prefixes (aa4_* modules, schemas/aa4_*, generated/aa4/, tests/test_aa4_*)"
        ),
        fact_name="representation_reachable_from_aa4_governed_surface",
        evidence_kind="source_analysis",
        notes=(
            "A representation reachable only through stream_adapter_aa4.py, outside the governed "
            "surface, does not answer this criterion favourably (D18-08's non-supersession "
            "finding is the adjacent fact)."
        ),
    ),
    GapCriterion(
        criterion_id="G3-C1",
        gap_number=3,
        question="is a blocked run persisted as a sealed record by a single writer?",
        checkable_form=(
            "read the result of "
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_sink_module_is_the_only_writer_in_phase_four"
        ),
        fact_name="blocked_run_sealed_by_a_single_writer",
        evidence_kind="test_result",
        notes=(
            "The capability half -- shipped and shown green by "
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_sink_module_is_the_only_writer_in_phase_four."
        ),
    ),
    GapCriterion(
        criterion_id="G3-C2",
        gap_number=3,
        question=(
            "is the persistence fail-closed, that is, is there any path on which a blocked run "
            "produces no record or an inferred pass?"
        ),
        checkable_form=(
            "walk src/hayes_verify/aa4_run_orchestration.py and "
            "src/hayes_verify/aa4_run_record_sink.py for a return path that reaches a blocked "
            "outcome without a corresponding sealed-record write"
        ),
        fact_name="blocked_run_persistence_is_fail_closed",
        evidence_kind="source_analysis",
        notes=(
            "Names the fail-closed half directly: any path producing no record or an inferred "
            "pass on a blocked run answers this criterion NOT_SATISFIED."
        ),
    ),
    GapCriterion(
        criterion_id="G3-C3",
        gap_number=3,
        question=(
            "is the persistence complete, that is, does its declared scope cover every "
            "blocked-run case section 10 contemplates?"
        ),
        checkable_form=f"read D4-15's scope ruling at {D4_15_RECORD_PATH}",
        fact_name="blocked_run_persistence_scope_is_complete",
        evidence_kind="governance_ruling",
        notes=(
            "The scope half is D4-15's judgement. Its record lives at "
            f"{D4_15_RECORD_PATH}, at RULING NOT PERFORMED; it was re-presented at Phase 6 "
            "GATE-02; only a developer can give it."
        ),
    ),
)

assert len(RUNTIME_GAP_CRITERIA) >= 9, (
    f"RUNTIME_GAP_CRITERIA has fewer than nine entries -- found {len(RUNTIME_GAP_CRITERIA)}"
)
_DECLARED_GAP_NUMBERS: Final[frozenset[int]] = frozenset(gap.gap_number for gap in SECTION_TEN_GAPS)
assert all(
    criterion.gap_number in _DECLARED_GAP_NUMBERS for criterion in RUNTIME_GAP_CRITERIA
), "a RUNTIME_GAP_CRITERIA entry names a gap_number outside SECTION_TEN_GAPS"
assert _DECLARED_GAP_NUMBERS == frozenset(
    criterion.gap_number for criterion in RUNTIME_GAP_CRITERIA
), "at least one gap in SECTION_TEN_GAPS has no criteria in RUNTIME_GAP_CRITERIA"
_CRITERION_IDS: Final[tuple[str, ...]] = tuple(c.criterion_id for c in RUNTIME_GAP_CRITERIA)
assert len(set(_CRITERION_IDS)) == len(_CRITERION_IDS), (
    f"RUNTIME_GAP_CRITERIA has duplicate criterion_id values: {_CRITERION_IDS!r}"
)
assert all(
    criterion.criterion_id.startswith(f"G{criterion.gap_number}-")
    for criterion in RUNTIME_GAP_CRITERIA
), "a criterion_id does not start with its own gap_number's namespace prefix"
assert all(criterion.evidence_kind in EVIDENCE_KINDS for criterion in RUNTIME_GAP_CRITERIA), (
    "a RUNTIME_GAP_CRITERIA entry names an evidence_kind outside EVIDENCE_KINDS"
)

# ---------------------------------------------------------------------------------------------
# C. The outcome vocabulary and the pre-registered status rule (D18-11, D18-12).
# ---------------------------------------------------------------------------------------------

# The third value exists so a criterion whose answer is a developer's unperformed judgement has a
# truthful value: recording it NOT_SATISFIED would state a ruling that was not given, and
# recording it SATISFIED would state one that was not given either.
CRITERION_OUTCOMES: Final[tuple[str, ...]] = (
    "SATISFIED",
    "NOT_SATISFIED",
    "OPEN_PENDING_UNPERFORMED_RULING",
)

# Section 10's own four states, in the spec's own order.
GAP_STATUSES: Final[tuple[str, ...]] = (
    "RESOLVED",
    "PARTIALLY_RESOLVED",
    "UNRESOLVED",
    "SUPERSEDED",
)

# The arm names, in the order GAP_STATUS_RULE below evaluates them -- first match wins. Read by
# test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm in
# tests/test_demo0_runtime_gap_matrix.py -- kept as prose rather than a single-line marker
# because this test's own name plus this file's own path cannot be cited as one unbroken token
# without exceeding this project's 100-column limit (no wrapped form of that token survives this
# file's claim-text joiner, which reintroduces a mid-token break).
GAP_STATUS_RULE_ARMS: Final[tuple[str, ...]] = (
    "SUPERSEDED_BY_PUBLISHED",
    "RULING_OPEN_CAPS_AT_PARTIAL",
    "ALL_SATISFIED",
    "NONE_SATISFIED",
    "SOME_SATISFIED",
)

# D18-12: RULING_OPEN_CAPS_AT_PARTIAL sits above ALL_SATISFIED so an outcome vector carrying
# OPEN_PENDING_UNPERFORMED_RULING can never reach RESOLVED by any path -- an unperformed developer
# ruling is never converted into a favourable status by an agent's silence. Read by
# test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm in
# tests/test_demo0_runtime_gap_matrix.py (see GAP_STATUS_RULE_ARMS above for why this is prose
# rather than a single-line marker).
GAP_STATUS_RULE: Final[tuple[dict, ...]] = (
    {
        "arm": "SUPERSEDED_BY_PUBLISHED",
        "predicate": (
            "the gap names a superseding artifact whose classification is admitted authority"
        ),
        "status": "SUPERSEDED",
    },
    {
        "arm": "RULING_OPEN_CAPS_AT_PARTIAL",
        "predicate": (
            "any outcome in the gap's outcome vector equals OPEN_PENDING_UNPERFORMED_RULING"
        ),
        "status": "PARTIALLY_RESOLVED",
    },
    {
        "arm": "ALL_SATISFIED",
        "predicate": "every outcome in the gap's outcome vector equals SATISFIED",
        "status": "RESOLVED",
    },
    {
        "arm": "NONE_SATISFIED",
        "predicate": "no outcome in the gap's outcome vector equals SATISFIED",
        "status": "UNRESOLVED",
    },
    {
        "arm": "SOME_SATISFIED",
        "predicate": (
            "at least one outcome equals SATISFIED and at least one equals NOT_SATISFIED, with "
            "none equal to OPEN_PENDING_UNPERFORMED_RULING"
        ),
        "status": "PARTIALLY_RESOLVED",
    },
)
"""An outcome vector's length always equals its gap's declared criterion count. A criterion whose
evidence set is empty resolves to NOT_SATISFIED rather than being dropped from the vector, and a
vector shorter than its gap's declared criterion count is a refusal, never a status. Plan 18-04
must satisfy this contract when computing each gap's outcome vector."""

assert tuple(arm["arm"] for arm in GAP_STATUS_RULE) == GAP_STATUS_RULE_ARMS, (
    "GAP_STATUS_RULE's arm order does not match GAP_STATUS_RULE_ARMS"
)
assert GAP_STATUS_RULE_ARMS.index("RULING_OPEN_CAPS_AT_PARTIAL") < GAP_STATUS_RULE_ARMS.index(
    "ALL_SATISFIED"
), "RULING_OPEN_CAPS_AT_PARTIAL must sit above ALL_SATISFIED (D18-12)"
assert "OPEN_PENDING_UNPERFORMED_RULING" in CRITERION_OUTCOMES, (
    "CRITERION_OUTCOMES lost the unperformed-ruling value (D18-12)"
)

# ---------------------------------------------------------------------------------------------
# D. The drift pin (D18-11).
# ---------------------------------------------------------------------------------------------


def criteria_digest() -> str:
    """SHA-256 hex digest over a canonical JSON serialization of `SECTION_TEN_GAPS`,
    `RUNTIME_GAP_CRITERIA`, `CRITERION_OUTCOMES`, `GAP_STATUSES` and `GAP_STATUS_RULE`, with
    `sort_keys=True`, `ensure_ascii=False` and a fixed separator pair -- stable across runs and
    platforms. Any later change to a criterion, a gap, the outcome vocabulary, the status
    vocabulary or the rule moves this digest, so a retuned yardstick shows in the diff."""
    payload = {
        "section_ten_gaps": [dataclasses.asdict(gap) for gap in SECTION_TEN_GAPS],
        "runtime_gap_criteria": [dataclasses.asdict(c) for c in RUNTIME_GAP_CRITERIA],
        "criterion_outcomes": list(CRITERION_OUTCOMES),
        "gap_statuses": list(GAP_STATUSES),
        "gap_status_rule": [dict(arm) for arm in GAP_STATUS_RULE],
    }
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


# D18-11's drift pin: computed by running criteria_digest() on this commit and pasted here as a
# literal, never typed as a placeholder. A later edit to any criterion moves this value, so a
# retuned yardstick shows in the diff. Its non-vacuity leg is
# test_the_criteria_digest_pins_the_pre_registered_criteria in
# tests/test_demo0_runtime_gap_matrix.py (see GAP_STATUS_RULE_ARMS above for why this is prose
# rather than a single-line marker).
RUNTIME_GAP_CRITERIA_DIGEST: Final[str] = (
    "1c3947e5c642d2a3c64b64715991514f13fdee1580e6acd2026a2ab1514138d6"
)

# ---------------------------------------------------------------------------------------------
# E. The two section 10 reconciliations, as data (D18-09, D18-10).
# ---------------------------------------------------------------------------------------------

# D18-09: the gap-list mismatch (three vs four vs three), recorded as data alongside this module's
# own SECTION_TEN_GAPS declarations.
GAP_LIST_RECONCILIATION: Final[dict[str, object]] = {
    "statement": (
        "handoff.md line 24 (quoted verbatim inside the tracked D8 record at "
        f"{D8_RECORD_PATH}:36-38) names three gaps; ROADMAP Phase 6 success criterion 3 names "
        f"four, a strict decomposition of those three ({D8_RECORD_PATH}:40-51); spec section 10 "
        "names three. Section 10's three are not handoff.md's three: section 10 has no "
        "GET-only-evidence item, and it carries a mixed-typed-source item that neither other "
        "list carries."
    ),
    "counts": {
        "handoff_md_line_24": 3,
        "roadmap_phase_6_criterion_3": 4,
        "spec_section_10": 3,
    },
    "handoff_md_citation": f"{D8_RECORD_PATH}:36-38",
    "roadmap_decomposition_citation": f"{D8_RECORD_PATH}:40-51",
    "spec_citation": f"{SPEC_FILENAME}:{SPEC_SECTION_TEN_LINES}",
    "spec_has_no_get_only_evidence_item": True,
    "spec_has_mixed_typed_source_item_absent_from_other_lists": True,
    "per_gap_mismatch": (
        {
            "gap_number": 1,
            "phrase": "authorization-aware GitHub App launcher",
            "nearest_d8_gap": "dedicated_launcher",
            "mismatch": (
                "D8 asked whether a dedicated launcher exists; section 10 asks whether it is "
                "authorization-aware. The launcher is network-incapable and issues no token, so "
                "D8's evidence does not answer 'validates authorization before token issuance'."
            ),
        },
        {
            "gap_number": 2,
            "phrase": "mixed typed-source representation",
            "nearest_d8_gap": None,
            "mismatch": (
                "no D8 gap is about mixed typed sources; ctrl039_dual_source_binding and "
                "get_only_evidence are adjacent but answer different questions. The yardstick "
                "has a hole exactly where the question is hardest."
            ),
        },
        {
            "gap_number": 3,
            "phrase": "complete fail-closed blocked-run persistence",
            "nearest_d8_gap": "sealed_blocked_record_persistence",
            "mismatch": (
                "the D8 disposition is itself 'explicitly still open', split into a shipped "
                "capability half and an unperformed scope-judgement half (D4-15) -- the closest "
                "match of the three, and still not a RESOLVED answer."
            ),
        },
    ),
}

# D18-10: the representation-versus-support wording divergence, recorded as data.
WORDING_RECONCILIATION: Final[dict[str, object]] = {
    "statement": (
        "spec section 10 says 'mixed typed-source representation'; .planning/REQUIREMENTS.md, "
        ".planning/ROADMAP.md, .planning/PROJECT.md and 'LLM Prompt -- Execute EMS-Hayes DEMO-0 "
        "from hayes-verify.md' all say 'mixed typed-source support' instead. The spec's wording "
        "governs (REQUIREMENTS.md's own source-authority table); the divergence is recorded so a "
        "later reader does not treat the requirement's phrasing as the criterion."
    ),
    "spec_word": "representation",
    "requirement_documents_word": "support",
    "spec_citation": f"{SPEC_FILENAME}:241",
    "requirement_citations": (
        ".planning/REQUIREMENTS.md:105",
        ".planning/ROADMAP.md:797",
        ".planning/PROJECT.md:47",
        "LLM Prompt — Execute EMS-Hayes DEMO-0 from hayes-verify.md:179",
    ),
    "governing_word": "representation",
}
