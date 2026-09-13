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

import argparse
import ast
import dataclasses
import hashlib
import io
import json
import os
import re
import sys
import tokenize
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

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

# ---------------------------------------------------------------------------------------------
# Plan 18-04 additions begin here. Everything above this line is byte-unchanged from plan 18-03's
# pre-registration commit (override 16) -- read, never edited. Everything below derives from this
# repository's own code, schemas, tests and git state, never from a hand-typed literal and never
# from the D8 record's own disposition values (D18-09).
# ---------------------------------------------------------------------------------------------

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
SCHEMA_PATH: Final[Path] = _REPOSITORY_ROOT / "schemas" / "demo0_runtime_gap_matrix.schema.json"
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_runtime_gap_matrix.json"
)

EXIT_MATRIX_INVALID: Final[int] = 3
EXIT_MATRIX_REFUSED: Final[int] = 6

ROADMAP_DOCUMENT_PATH: Final[str] = (
    "EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md"
)

# D18-16: the two roadmap-named AA4 candidate contracts, absent from this working tree at plan
# time (measured 2026-09-12; re-checked by plan 18-07 immediately before phase close, per
# override 17 -- this is a point-in-time measurement, not a standing fact).
_ABSENT_CANDIDATE_CONTRACT_PATHS: Final[tuple[str, ...]] = (
    (
        "contracts/authority_candidates/aa4/"
        "aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json"
    ),
    (
        "contracts/authority_candidates/aa4/"
        "aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json"
    ),
)
_ABSENT_CANDIDATE_MEASURED_AT: Final[str] = "2026-09-12"
_ABSENT_CANDIDATE_COMMIT_IDENTIFIER: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
_ABSENT_CANDIDATE_NAMED_IN_REF: Final[str] = f"{ROADMAP_DOCUMENT_PATH}:102"

_G3_C1_TEST_REF: Final[str] = (
    "tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four"
)
_D4_15_CHECKPOINT_TEST_REF: Final[str] = (
    "tests/test_d8_closure_checkpoint_d4_15.py::"
    "test_the_real_phase_six_summary_records_no_ruling_on_this_judgement"
)

# WR-03: plan 18-03's own pre-registration commit for RUNTIME_GAP_CRITERIA, GAP_STATUS_RULE,
# GAP_STATUS_RULE_ARMS, GAP_STATUSES and RUNTIME_GAP_CRITERIA_DIGEST -- a frozen constant, never
# derived at build time (the module family's own subprocess allowlist admits `cat-file`, not
# `log`, and a build-time derivation would make the artifact depend on git history being
# present). Its resolved git blob and the current working file's own five declarations are
# compared byte for byte by
# tests/test_demo0_runtime_gap_matrix.py::test_the_pre_registration_commit_carries_the_frozen_
# yardstick_byte_for_byte (added by plan 18-09's Task 2), the phase's own frozen-yardstick check.
CRITERIA_PRE_REGISTRATION_COMMIT: Final[str] = "c548e0769c9b41b248b9d8ca5d4caabdc72bc8aa"

# The keys a returned dict literal in aa4_github_app_launcher.py would have to carry to be read as
# producing a credential or token value (G1-C2). None of these is a governance code, a boolean, or
# a diagnostic label -- each names the value itself, never a fact about the value.
_CREDENTIAL_VALUE_KEY_TOKENS: Final[frozenset[str]] = frozenset(
    {
        "credential",
        "token",
        "access_token",
        "secret",
        "private_key",
        "credential_value",
        "token_value",
    }
)


class RuntimeGapMatrixInvalidError(ValueError):
    """Raised when the built record fails schema validation or its own semantic self-checks."""


class RuntimeGapMatrixRefusedError(ValueError):
    """Raised when an evidence-role citation is not admitted authority (D18-13), or another input
    this module declines to proceed past is encountered."""


# ---------------------------------------------------------------------------------------------
# A. Role-typed citations (D18-13, D18-14). Plan 18-03's own `CITATION_KINDS`/`CITATION_ROLES`
# (above) already cover the spec/named_in shape its own SECTION_TEN_GAPS declarations use, and are
# not edited here (override 16). The `evidence` role and the `test`/`artifact_path` citation kinds
# are new module-level vocabulary, declared as their own constants and unioned onto the existing
# tuples rather than editing them in place.
# ---------------------------------------------------------------------------------------------

EVIDENCE_ROLE: Final[str] = "evidence"
GAP_MATRIX_CITATION_ROLES: Final[tuple[str, ...]] = CITATION_ROLES + (EVIDENCE_ROLE,)

TEST_CITATION_KIND: Final[str] = "test"
ARTIFACT_PATH_CITATION_KIND: Final[str] = "artifact_path"
GAP_MATRIX_CITATION_KINDS: Final[tuple[str, ...]] = CITATION_KINDS + (
    TEST_CITATION_KIND,
    ARTIFACT_PATH_CITATION_KIND,
)

TEST_CITATION_PATTERN: Final[str] = r"^tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+$"
SOURCE_LINE_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./ \-]+:[0-9]+(-[0-9]+)?$"
ARTIFACT_PATH_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./ \-]+\.[A-Za-z0-9]+$"


def _citation_pattern_for(kind: str) -> str:
    if kind == TEST_CITATION_KIND:
        return TEST_CITATION_PATTERN
    if kind in ("source_line", "spec_section"):
        return SOURCE_LINE_CITATION_PATTERN
    if kind == ARTIFACT_PATH_CITATION_KIND:
        return ARTIFACT_PATH_CITATION_PATTERN
    raise RuntimeGapMatrixInvalidError(f"unknown citation kind: {kind!r}")


def _citation_path_for(kind: str, ref: str) -> str:
    """The file-path half of `ref`, for classification -- never for line-level assertions."""
    if kind == TEST_CITATION_KIND:
        path, _, _ = ref.partition("::")
        return path
    if kind in ("source_line", "spec_section"):
        path, _, _ = ref.rpartition(":")
        return path if path else ref
    return ref


def _classify_repository_path(path: str, *, repository_root: Path) -> dict:
    """`{"path", "classification", "reason", "authority_admitted"}` for `path`, routed through
    `demo0_git_reader.path_git_state` and `demo0_source_classifier` exactly as every other cited
    source in this phase is classified -- never re-derived."""
    git_state = path_git_state(path, repository_root=repository_root)
    classification = classify_from_git_state(path, git_state)
    admission = eligibility_authority_admission(classification["classification"], source_path=path)
    return {
        "path": path,
        "classification": classification["classification"],
        "reason": classification["reason"],
        "authority_admitted": bool(admission["admitted"]),
    }


def _test_is_collectable(test_file: Path, test_name: str) -> bool:
    """`True` when `test_file` parses and declares a top-level (module-body) function named
    `test_name` -- the structural stand-in for "pytest would collect this node id", derived by
    `ast`, never by actually invoking pytest from inside this module (this module family never
    shells out to run tests; a citation only asserts the named test exists and is reachable).
    Searches `tree.body` only (WR-04): a same-named function nested inside another function, or
    defined as a method of a class, is deliberately not collectable -- pytest would never collect
    it as `path::test_name`, and `ast.walk` previously over-matched both cases."""
    if not test_file.is_file():
        return False
    try:
        tree = ast.parse(test_file.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return False
    return any(
        isinstance(node, ast.FunctionDef) and node.name == test_name for node in tree.body
    )


def evidence_citation(ref: str, *, kind: str, repository_root: Path) -> dict:
    """D18-13's own required check: routes `ref` through classification and admission and raises
    `RuntimeGapMatrixRefusedError` -- naming the ref, its classification and its reason -- when the
    classification is not admitted authority. Says nothing about any filename: it refuses any
    non-admitted source, structurally, whatever its name (this is what makes the September roadmap
    refusal survive the file being renamed). A `test`-kind ref additionally requires the named test
    to be collectable (see `_test_is_collectable`)."""
    if kind not in GAP_MATRIX_CITATION_KINDS:
        raise RuntimeGapMatrixInvalidError(f"unknown citation kind for evidence_citation: {kind!r}")
    pattern = _citation_pattern_for(kind)
    if not re.fullmatch(pattern, ref):
        raise RuntimeGapMatrixInvalidError(
            f"evidence citation ref does not match its own kind's pattern: {ref!r}"
        )
    path = _citation_path_for(kind, ref)
    classified = _classify_repository_path(path, repository_root=repository_root)
    if not classified["authority_admitted"]:
        raise RuntimeGapMatrixRefusedError(
            f"evidence-role citation refused: {ref!r} classifies "
            f"{classified['classification']} ({classified['reason']}); not admitted authority"
        )
    if kind == TEST_CITATION_KIND:
        _, _, test_name = ref.partition("::")
        if not _test_is_collectable(repository_root / path, test_name):
            raise RuntimeGapMatrixRefusedError(
                f"evidence-role test citation refused: {ref!r} names no top-level test function "
                f"{test_name!r} in {path}"
            )
    return {
        "kind": kind,
        "ref": ref,
        "role": EVIDENCE_ROLE,
        "classification": classified["classification"],
        "authority_admitted": True,
    }


def criteria_source_citation(ref: str, *, repository_root: Path) -> dict:
    """Carries the classification but never refuses -- the untracked governing spec (and any other
    genuinely-cited criteria source) may supply criteria without being treated as evidence
    (D18-13)."""
    if re.fullmatch(SOURCE_LINE_CITATION_PATTERN, ref):
        kind = "source_line"
    elif re.fullmatch(ARTIFACT_PATH_CITATION_PATTERN, ref):
        kind = ARTIFACT_PATH_CITATION_KIND
    else:
        raise RuntimeGapMatrixInvalidError(
            f"criteria_source citation ref matches neither pattern: {ref!r}"
        )
    path = _citation_path_for(kind, ref)
    classified = _classify_repository_path(path, repository_root=repository_root)
    return {
        "kind": kind,
        "ref": ref,
        "role": "criteria_source",
        "classification": classified["classification"],
        "authority_admitted": classified["authority_admitted"],
    }


def named_in_citation(ref: str, *, repository_root: Path) -> dict:
    """Carries the classification but never refuses, and records only that a gap or artifact was
    named somewhere -- the only role in which the September roadmap may appear (D18-13)."""
    if re.fullmatch(SOURCE_LINE_CITATION_PATTERN, ref):
        kind = "source_line"
    elif re.fullmatch(ARTIFACT_PATH_CITATION_PATTERN, ref):
        kind = ARTIFACT_PATH_CITATION_KIND
    else:
        raise RuntimeGapMatrixInvalidError(
            f"named_in citation ref matches neither pattern: {ref!r}"
        )
    path = _citation_path_for(kind, ref)
    classified = _classify_repository_path(path, repository_root=repository_root)
    return {
        "kind": kind,
        "ref": ref,
        "role": "named_in",
        "classification": classified["classification"],
        "authority_admitted": classified["authority_admitted"],
    }


# ---------------------------------------------------------------------------------------------
# B. The fact extractors -- one per declared criterion, named exactly by that criterion's
# `fact_name` (RUNTIME_GAP_CRITERIA above, plan 18-03, read and never edited).
# ---------------------------------------------------------------------------------------------


def _strip_leading_columns(text: str, columns: int) -> str:
    """`text` with up to `columns` leading space/tab characters removed from every line -- used
    only to retry parsing a nested definition's own source segment, whose first line's leading
    indentation `ast.get_source_segment` already strips but whose body lines keep their original,
    deeper column offsets."""
    if columns <= 0:
        return text
    stripped_lines: list[str] = []
    for line in text.splitlines(keepends=True):
        removed = 0
        index = 0
        while index < len(line) and removed < columns and line[index] in (" ", "\t"):
            index += 1
            removed += 1
        stripped_lines.append(line[index:])
    return "".join(stripped_lines)


def _docstring_start_positions(tree: ast.AST) -> frozenset[tuple[int, int]]:
    """`(lineno, col_offset)` of every docstring expression in `tree` -- the leading bare string
    statement of `tree` itself (when `tree` is a function/class/module) and of every nested
    function or class inside it. Used to recognise a docstring's own `STRING` token so it can be
    dropped alongside comments (WR-01)."""
    positions: set[tuple[int, int]] = set()
    candidates: list[ast.AST] = [tree]
    candidates.extend(
        node
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    )
    for candidate in candidates:
        body = getattr(candidate, "body", None)
        if not body or not isinstance(body[0], ast.Expr):
            continue
        value = body[0].value
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
            positions.add((value.lineno, value.col_offset))
    return frozenset(positions)


def _function_code_text_excluding_comments_and_docstrings(source: str, node: ast.AST) -> str:
    """The source segment spanned by `node`, with every `#`-comment token AND every docstring's
    own `STRING` token dropped -- so a code comment or a docstring merely *mentioning* a word (for
    example, disclaiming it) can never be read as the code *doing* the thing the word names
    (WR-01: a docstring is a `STRING` token, not a `COMMENT` token, so the prior comment-only strip
    never covered it). A string literal used as a value, never as a docstring, is kept -- it is
    code.

    Tries to parse the segment at its own indentation first (works for a module-level function,
    whose segment is itself a complete mini-module). If that fails -- a nested definition's
    segment, whose first line's leading indentation is stripped by `ast.get_source_segment` but
    whose body lines keep their original, deeper columns -- retries after removing up to the
    node's own `col_offset` leading whitespace columns from every line. If it still does not
    parse, falls back to dropping only comment tokens (today's weaker guarantee, kept rather than
    raising) over the original, unstripped segment."""
    segment = ast.get_source_segment(source, node) or ""
    if not segment:
        return ""

    working_text = segment
    parsed_tree: ast.AST | None = None
    try:
        parsed_tree = ast.parse(segment)
    except SyntaxError:
        stripped = _strip_leading_columns(segment, getattr(node, "col_offset", 0))
        try:
            parsed_tree = ast.parse(stripped)
            working_text = stripped
        except SyntaxError:
            parsed_tree = None

    docstring_positions: frozenset[tuple[int, int]] = (
        _docstring_start_positions(parsed_tree) if parsed_tree is not None else frozenset()
    )

    pieces: list[str] = []
    try:
        for token in tokenize.generate_tokens(io.StringIO(working_text).readline):
            if token.type == tokenize.COMMENT:
                continue
            if token.type == tokenize.STRING and token.start in docstring_positions:
                continue
            pieces.append(token.string)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return segment
    return " ".join(pieces)


def launcher_validates_authorization_before_credential(*, repository_root: Path) -> dict:
    """G1-C1. Walks every function in `aa4_github_app_launcher.py` via `ast`, looking for a
    function body that mentions both an authorization-family token and a credential/token
    concept -- the structural signature of a path that would consult an authorization record
    before producing a credential. Comment AND docstring text are excluded first
    (`_function_code_text_excluding_comments_and_docstrings`, WR-01): a code comment OR a
    docstring stating a path is NOT an authorization check must never be read as evidence that it
    is one -- the guarantee now covers both, not comments alone. An empty hit set is
    `NOT_SATISFIED`, never dropped."""
    module_path = repository_root / "src" / "hayes_verify" / "aa4_github_app_launcher.py"
    source = module_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            body_source = _function_code_text_excluding_comments_and_docstrings(
                source, node
            ).lower()
            if "authoriz" in body_source and (
                "credential" in body_source or "token" in body_source
            ):
                hits.append(node.name)
    citation = evidence_citation(
        "src/hayes_verify/aa4_github_app_launcher.py",
        kind=ARTIFACT_PATH_CITATION_KIND,
        repository_root=repository_root,
    )
    if hits:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"functions referencing both an authorization-family token and a credential/token "
                f"concept: {sorted(set(hits))}"
            ),
            "citations": (citation,),
            "facts": {"functions_with_both_tokens": sorted(set(hits))},
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            "walked every function in aa4_github_app_launcher.py via ast; no function body "
            "contains both an authorization-family token and a credential/token concept -- the "
            "module's own CredentialProvider seam supplies availability only "
            "(available/failure_code), never an authorization record for any path to consult"
        ),
        "citations": (citation,),
        "facts": {"functions_with_both_tokens": []},
    }


def _returned_credential_value_keys(source: str) -> tuple[str, ...]:
    """G1-C2's structural extractor (WR-02): for each function in `source`, resolves a bare
    `return <name>` back to any dict literal ASSIGNED to that name inside the same function, as
    well as any dict literal returned directly, and returns the sorted tuple of distinct
    credential/token-shaped keys (matched case-insensitively against
    `_CREDENTIAL_VALUE_KEY_TOKENS`) found in either. Widens the prior "only a `Dict` literal
    appearing directly in a `Return` node" scan, which missed a credential dict built in a local
    variable and returned by name."""
    tree = ast.parse(source)
    offending: set[str] = set()
    for func in ast.walk(tree):
        if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        returned_names: set[str] = set()
        candidate_dicts: list[ast.Dict] = []
        for node in ast.walk(func):
            if isinstance(node, ast.Return) and node.value is not None:
                if isinstance(node.value, ast.Name):
                    returned_names.add(node.value.id)
                elif isinstance(node.value, ast.Dict):
                    candidate_dicts.append(node.value)
        if returned_names:
            for node in ast.walk(func):
                if not (isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict)):
                    continue
                if any(
                    isinstance(target, ast.Name) and target.id in returned_names
                    for target in node.targets
                ):
                    candidate_dicts.append(node.value)
        for literal in candidate_dicts:
            for key in literal.keys:
                if (
                    isinstance(key, ast.Constant)
                    and isinstance(key.value, str)
                    and key.value.lower() in _CREDENTIAL_VALUE_KEY_TOKENS
                ):
                    offending.add(key.value)
    return tuple(sorted(offending))


def launcher_produces_a_credential_or_token(*, repository_root: Path) -> dict:
    """G1-C2. Resolves every dict literal returned anywhere in `aa4_github_app_launcher.py`,
    including one built in a local variable and returned by name (WR-02:
    `_returned_credential_value_keys`), looking for a key naming a credential or token value
    itself (never a governance code, a boolean, or a diagnostic label)."""
    module_path = repository_root / "src" / "hayes_verify" / "aa4_github_app_launcher.py"
    source = module_path.read_text(encoding="utf-8")
    offending_keys = list(_returned_credential_value_keys(source))
    citation = evidence_citation(
        "src/hayes_verify/aa4_github_app_launcher.py",
        kind=ARTIFACT_PATH_CITATION_KIND,
        repository_root=repository_root,
    )
    if offending_keys:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"a dict literal returned somewhere in the module carries a credential/token-"
                f"shaped key: {sorted(set(offending_keys))}"
            ),
            "citations": (citation,),
            "facts": {"offending_keys": sorted(set(offending_keys))},
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            "walked every dict literal returned anywhere in aa4_github_app_launcher.py via ast; "
            "no returned dict carries a key from {credential, token, access_token, secret, "
            "private_key, credential_value, token_value} -- the module's own CredentialProvider "
            "Protocol docstring states it 'must never return the secret value or its path'"
        ),
        "citations": (citation,),
        "facts": {"offending_keys": []},
    }


def consulted_authorization_record_is_admitted_authority(*, repository_root: Path) -> dict:
    """G1-C3. Classifies `schemas/aa4_one_run_authorization.json` -- the authorization record any
    validating launcher path would need to consult -- through `demo0_source_classifier` and reads
    its admission, never asserting it by a hand-typed boolean."""
    ref = "schemas/aa4_one_run_authorization.json"
    classified = _classify_repository_path(ref, repository_root=repository_root)
    if classified["authority_admitted"]:
        citation = evidence_citation(
            ref, kind=ARTIFACT_PATH_CITATION_KIND, repository_root=repository_root
        )
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"{ref} classifies {classified['classification']} ({classified['reason']}) and "
                "is admitted authority -- the record a validating launcher path would need to "
                "consult is genuine published authority, whether or not any such path exists "
                "(see G1-C1)"
            ),
            "citations": (citation,),
            "facts": classified,
        }
    # Not reachable over the tree measured for this plan (classified admitted=True above) --
    # kept honest rather than asserted unreachable, per this module's own empty-evidence rule. A
    # criteria_source-role citation is used here, never evidence_citation, because the very fact
    # under test is non-admission: citing it as admitted evidence would be circular.
    citation = criteria_source_citation(ref, repository_root=repository_root)
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            f"{ref} classifies {classified['classification']} ({classified['reason']}) and is "
            "not admitted authority"
        ),
        "citations": (citation,),
        "facts": classified,
    }


def _typed_source_classes(tree: ast.Module) -> tuple[str, ...]:
    """The module body's `NamedTuple`-based class names, in declaration order -- the single shared
    definition `representation_carries_two_or_more_typed_sources` (G2-C1) and
    `_combines_two_or_more_typed_sources` (G2-C3's own discovery step) both build from, so the two
    can never diverge on what counts as a typed source (the key_link this plan preserves)."""
    return tuple(
        node.name
        for node in tree.body
        if isinstance(node, ast.ClassDef)
        and any(
            (isinstance(base, ast.Name) and base.id == "NamedTuple")
            or (isinstance(base, ast.Attribute) and base.attr == "NamedTuple")
            for base in node.bases
        )
    )


def _module_top_level_functions(
    tree: ast.Module,
) -> dict[str, ast.FunctionDef | ast.AsyncFunctionDef]:
    """Top-level function definitions by name, for same-module callee return-annotation tracing."""
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _annotation_subtree_node_ids(func: ast.FunctionDef | ast.AsyncFunctionDef) -> frozenset[int]:
    """`id()` of every node inside `func`'s own parameter annotations, its return annotation, and
    every annotated-assignment annotation in its body -- excluded from a body-reference scan so a
    typed source named only in an annotation is never counted as combined (WR-05)."""
    excluded: set[int] = set()

    def _mark(annotation: ast.AST | None) -> None:
        if annotation is None:
            return
        for sub in ast.walk(annotation):
            excluded.add(id(sub))

    args = func.args
    annotated_args = (
        list(args.posonlyargs)
        + list(args.args)
        + list(args.kwonlyargs)
        + ([args.vararg] if args.vararg is not None else [])
        + ([args.kwarg] if args.kwarg is not None else [])
    )
    for arg in annotated_args:
        _mark(arg.annotation)
    _mark(func.returns)
    for node in ast.walk(func):
        if isinstance(node, ast.AnnAssign):
            _mark(node.annotation)
    return frozenset(excluded)


def _annotation_names_class(annotation: ast.AST | None, class_name: str) -> bool:
    """`True` when `class_name` appears as an `ast.Name` anywhere inside `annotation`."""
    if annotation is None:
        return False
    return any(
        isinstance(node, ast.Name) and node.id == class_name for node in ast.walk(annotation)
    )


def _used_call_result_node_ids(func: ast.FunctionDef | ast.AsyncFunctionDef) -> frozenset[int]:
    """`id()` of every `ast.Call` node inside `func` whose result is genuinely used (GC-WR-02): the
    value of an `ast.Assign`/`ast.AnnAssign`, an `ast.Return` value, a positional or keyword
    argument to another call, or an element of a `List`/`Tuple`/`Set`/`Dict` literal. A bare
    expression statement `helper()` whose result is discarded is never marked -- only the call
    node reachable from one of these specific "the value is held onto" positions is."""
    used: set[int] = set()

    def _mark_if_call(node: ast.AST | None) -> None:
        if isinstance(node, ast.Call):
            used.add(id(node))

    for node in ast.walk(func):
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.Return)):
            _mark_if_call(node.value)
        elif isinstance(node, ast.Call):
            for arg in node.args:
                _mark_if_call(arg)
            for keyword in node.keywords:
                _mark_if_call(keyword.value)
        elif isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            for elt in node.elts:
                _mark_if_call(elt)
        elif isinstance(node, ast.Dict):
            for value in node.values:
                _mark_if_call(value)
    return frozenset(used)


def _typed_sources_combined_in_function(
    func: ast.FunctionDef | ast.AsyncFunctionDef,
    typed_source_classes: tuple[str, ...],
    module_functions: dict[str, ast.FunctionDef | ast.AsyncFunctionDef],
) -> tuple[str, ...]:
    """The sorted tuple of `typed_source_classes` members `func` genuinely combines (WR-05): a
    class counts when it is referenced by an `ast.Name` inside `func` that is not part of an
    annotation subtree (every parameter annotation, the return annotation, and every
    annotated-assignment annotation are excluded), OR when `func` calls a same-module top-level
    function (`module_functions`) whose own return annotation names it AND whose call's result is
    genuinely used (GC-WR-02: the value of an assignment, a return, a call argument, or a
    container/keyword element -- `_used_call_result_node_ids`) -- one level of indirection, not a
    transitive closure. A parameter- or return-annotation-only mention is never counted, and a
    callee call whose result is invoked only for a side effect and discarded is never counted
    either: crediting a class merely because its accessor was *called*, without the caller ever
    holding or inspecting the returned value, would overcount "combines two or more typed
    sources"."""
    excluded_ids = _annotation_subtree_node_ids(func)
    body_names = {
        node.id
        for node in ast.walk(func)
        if isinstance(node, ast.Name) and id(node) not in excluded_ids
    }
    combined = {name for name in typed_source_classes if name in body_names}

    used_call_ids = _used_call_result_node_ids(func)
    called_names = {
        node.func.id
        for node in ast.walk(func)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and id(node) in used_call_ids
    }
    for callee_name in called_names:
        callee = module_functions.get(callee_name)
        if callee is None or callee.returns is None:
            continue
        for candidate in typed_source_classes:
            if candidate not in combined and _annotation_names_class(callee.returns, candidate):
                combined.add(candidate)
    return tuple(sorted(combined))


def representation_carries_two_or_more_typed_sources(*, repository_root: Path) -> dict:
    """G2-C1. Walks `aa4_live_runtime.py` via `ast` for two or more `NamedTuple`-based typed-
    source classes genuinely combined inside one function's body (`_typed_sources_combined_in_
    function`, WR-05) -- structural reference tracing that excludes annotation-only mentions and
    follows one level of same-module callee return-annotation indirection, never a whole-segment
    substring scan. The `reason` string is built from the measured `combined_in` list, never a
    hand-typed pair of names, so the prose and the facts cannot diverge (closes the section C6
    mismatch)."""
    module_path = repository_root / "src" / "hayes_verify" / "aa4_live_runtime.py"
    source = module_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    typed_source_classes = _typed_source_classes(tree)
    module_functions = _module_top_level_functions(tree)
    combiner = module_functions.get("build_ctrl039_runtime_binding")
    citation = evidence_citation(
        "src/hayes_verify/aa4_live_runtime.py",
        kind=ARTIFACT_PATH_CITATION_KIND,
        repository_root=repository_root,
    )
    combined_in = (
        _typed_sources_combined_in_function(combiner, typed_source_classes, module_functions)
        if combiner is not None
        else ()
    )
    if combiner is not None and len(combined_in) >= 2:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"build_ctrl039_runtime_binding combines {list(combined_in)} -- measured by "
                "structural reference tracing (body references excluding annotation subtrees, "
                "plus one level of same-module callee return-annotation tracing), never a "
                "whole-segment substring scan"
            ),
            "citations": (citation,),
            "facts": {
                "typed_source_classes": list(typed_source_classes),
                "combined_in": sorted(combined_in),
            },
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            "walked aa4_live_runtime.py via ast; found no function genuinely combining two or "
            "more NamedTuple-based typed-source classes in one returned record (structural "
            "reference tracing, never a whole-segment substring scan)"
        ),
        "citations": (citation,),
        "facts": {
            "typed_source_classes": list(typed_source_classes),
            "combined_in": sorted(combined_in),
        },
    }


# G2-C2's declared data (WR-05): the two distinct output keys this criterion requires, checked
# structurally as constant dict-literal keys inside the combining function, never as free text
# anywhere in the file.
_G2_C2_REQUIRED_OUTPUT_KEYS: Final[tuple[str, str]] = ("binding", "live_source")


def _exact_type_guarded_typed_sources(
    tree: ast.Module, typed_source_classes: tuple[str, ...]
) -> tuple[str, ...]:
    """The sorted tuple of `typed_source_classes` members compared by exact type identity
    somewhere in `tree` (WR-05): an `ast.Compare` with a single `Is` operator whose left side is a
    call to `type` and whose single comparator is an `ast.Name` naming a typed source. `is not`
    comparisons do not count -- only the exact-identity affirmative guard does."""
    guarded: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Compare):
            continue
        if len(node.ops) != 1 or not isinstance(node.ops[0], ast.Is):
            continue
        left = node.left
        if not (
            isinstance(left, ast.Call)
            and isinstance(left.func, ast.Name)
            and left.func.id == "type"
        ):
            continue
        if len(node.comparators) != 1:
            continue
        comparator = node.comparators[0]
        if isinstance(comparator, ast.Name) and comparator.id in typed_source_classes:
            guarded.add(comparator.id)
    return tuple(sorted(guarded))


def _combiner_output_keys(func: ast.FunctionDef | ast.AsyncFunctionDef) -> frozenset[str]:
    """The frozenset of constant string keys of every dict literal inside `func` (WR-05) --
    structural, never a free substring scan over the whole file."""
    keys: set[str] = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Dict):
            for key in node.keys:
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    keys.add(key.value)
    return frozenset(keys)


def representation_distinguishes_sources_by_type(*, repository_root: Path) -> dict:
    """G2-C2. Checks whether the representation `representation_carries_two_or_more_typed_
    sources` found keeps its typed sources distinguishable -- an exact-type guard
    (`_exact_type_guarded_typed_sources`) per combined typed source, and both declared output keys
    (`_G2_C2_REQUIRED_OUTPUT_KEYS`) present as constant dict-literal keys inside the combiner
    (`_combiner_output_keys`) -- rather than collapsing them into one untyped value. Both checks
    are structural (WR-05), never a whole-file substring presence check."""
    module_path = repository_root / "src" / "hayes_verify" / "aa4_live_runtime.py"
    source = module_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    citation = evidence_citation(
        "src/hayes_verify/aa4_live_runtime.py",
        kind=ARTIFACT_PATH_CITATION_KIND,
        repository_root=repository_root,
    )
    typed_source_classes = _typed_source_classes(tree)
    module_functions = _module_top_level_functions(tree)
    combiner = module_functions.get("build_ctrl039_runtime_binding")
    combined_in = (
        _typed_sources_combined_in_function(combiner, typed_source_classes, module_functions)
        if combiner is not None
        else ()
    )
    guarded = _exact_type_guarded_typed_sources(tree, typed_source_classes)
    guards_present = combiner is not None and all(name in guarded for name in combined_in)
    combiner_output_keys = _combiner_output_keys(combiner) if combiner is not None else frozenset()
    separate_keys_present = combiner is not None and all(
        key in combiner_output_keys for key in _G2_C2_REQUIRED_OUTPUT_KEYS
    )
    facts = {"guards_present": guards_present, "separate_keys_present": separate_keys_present}
    if guards_present and separate_keys_present:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"every typed source G2-C1 found combined ({sorted(combined_in)}) is guarded by "
                "an exact-type identity comparison (`type(value) is <TypedSource>`) somewhere in "
                f"the module, and the combining function's own dict literals carry both declared "
                f"output keys {list(_G2_C2_REQUIRED_OUTPUT_KEYS)} as distinct constant keys -- "
                "checked structurally, never asserted by free text"
            ),
            "citations": (citation,),
            "facts": facts,
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            "no exact-type guard and distinct-output-key pair was found separating the combined "
            "typed sources (checked structurally, never a whole-file substring presence check)"
        ),
        "citations": (citation,),
        "facts": facts,
    }


def _combines_two_or_more_typed_sources(source: str) -> tuple[bool, tuple[str, ...]]:
    """`(found, combined_in)` for a single file's own source text: whether that file's module
    body declares two or more `NamedTuple`-based classes AND has a top-level function in that
    same body genuinely combining two or more of them (`_typed_sources_combined_in_function`) --
    exactly `representation_carries_two_or_more_typed_sources`'s (G2-C1) own per-file structural
    test, reproduced here via the SAME two shared helpers so `_discover_representation_combiner_
    path` (G2-C3) asks the SAME question over every candidate file instead of inventing a second,
    possibly-diverging definition of "combines two or more typed sources". `source` that fails to
    parse reports not-found rather than raising, so one unrelated unparsable file never aborts a
    repository-wide walk."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False, ()
    typed_source_classes = _typed_source_classes(tree)
    if len(typed_source_classes) < 2:
        return False, ()
    module_functions = _module_top_level_functions(tree)
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        combined_in = _typed_sources_combined_in_function(
            node, typed_source_classes, module_functions
        )
        if len(combined_in) >= 2:
            return True, combined_in
    return False, ()


def _discover_representation_combiner_path(*, repository_root: Path) -> str | None:
    """G2-C3's own discovery step: walks every `.py` file under `src/hayes_verify` (via
    `_walk_repository_files`, `os.walk`, GC2-WR-03 -- never `rglob` or a `**` glob) in sorted
    order and returns the repository-root-relative POSIX path of the first file whose own module
    body genuinely combines two or more `NamedTuple`-based typed-source classes
    (`_combines_two_or_more_typed_sources`) -- the real carrier G2-C1/G2-C2 examine, discovered
    fresh here rather than threaded through as a hand-typed literal, so a combiner that moved (or
    never existed) changes what this function classifies. Returns `None` when no file under the
    walked surface qualifies."""
    root = Path(repository_root)
    base = root / "src" / "hayes_verify"
    for rel in _walk_repository_files(base):
        if not rel.endswith(".py"):
            continue
        full_path = base / rel
        try:
            source = full_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        found, _combined_in = _combines_two_or_more_typed_sources(source)
        if found:
            return f"src/hayes_verify/{rel}"
    return None


# Used only as the citation target of representation_reachable_from_aa4_governed_surface's
# no-combiner-discovered branch (never the answer to "reachable" -- that value always comes from
# _discover_representation_combiner_path's own return, never this constant).
_G2_C3_NO_COMBINER_FALLBACK_CITATION_PATH: Final[str] = "src/hayes_verify/aa4_live_runtime.py"


def representation_reachable_from_aa4_governed_surface(*, repository_root: Path) -> dict:
    """G2-C3. Discovers which file (if any) under `src/hayes_verify` genuinely combines two or
    more NamedTuple-based typed-source classes (`_discover_representation_combiner_path` -- the
    same structural question G2-C1/G2-C2 answer for the one file they check, asked here over the
    whole surface) and classifies THAT discovered path against `AA4_SURFACE_PREFIXES`, never a
    hand-typed literal. A combiner discovered outside the AA4 surface, or no combiner discovered
    anywhere, reports NOT_SATISFIED -- both branches are genuinely reachable from repository
    state, not merely declared."""
    module_rel_path = _discover_representation_combiner_path(repository_root=repository_root)
    if module_rel_path is None:
        # Kept honest rather than asserted unreachable, per this module's own empty-evidence rule
        # (see consulted_authorization_record_is_admitted_authority, G1-C3, for the same pattern).
        # A criteria_source-role citation on the historically-known carrier location is used here,
        # never evidence_citation -- there is no genuine evidence to cite when the fact itself is
        # "nothing was found".
        citation = criteria_source_citation(
            _G2_C3_NO_COMBINER_FALLBACK_CITATION_PATH, repository_root=repository_root
        )
        return {
            "outcome": "NOT_SATISFIED",
            "reason": (
                "walked every .py file under src/hayes_verify via ast; none combines two or more "
                "NamedTuple-based typed-source classes in one function -- there is no "
                "representation to classify as reachable from the AA4 governed surface"
            ),
            "citations": (citation,),
            "facts": {"path": None, "reachable": False},
        }
    citation = evidence_citation(
        module_rel_path, kind=ARTIFACT_PATH_CITATION_KIND, repository_root=repository_root
    )
    reachable = module_rel_path.startswith(AA4_SURFACE_PREFIXES)
    facts = {"path": module_rel_path, "reachable": reachable}
    if reachable:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"{module_rel_path} -- the file discovered to combine two or more typed-source "
                "classes into one representation -- matches an AA4 governed-surface prefix; the "
                "combining representation lives inside the AA4 surface, not only in a Phase 7 "
                "adapter outside it (contrast stream_adapter_aa4.py, which is outside this "
                "surface)"
            ),
            "citations": (citation,),
            "facts": facts,
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            f"{module_rel_path} -- the file discovered to combine two or more typed-source "
            "classes into one representation -- does not match any AA4 governed-surface prefix"
        ),
        "citations": (citation,),
        "facts": facts,
    }


def blocked_run_sealed_by_a_single_writer(*, repository_root: Path) -> dict:
    """G3-C1. Reads the named test's own source via `ast` and confirms it exists, is collectable,
    and asserts the single-writer set this criterion requires -- never re-running pytest from
    inside this module (no sibling `demo0_*` module does; a `test`-kind citation is a structural
    reference, not a live re-execution)."""
    citation = evidence_citation(
        _G3_C1_TEST_REF, kind=TEST_CITATION_KIND, repository_root=repository_root
    )
    test_path = repository_root / "tests" / "test_aa4_run_orchestration_purity.py"
    source = test_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    func = next(
        (
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and node.name == "test_sink_module_is_the_only_writer_in_phase_four"
        ),
        None,
    )
    func_source = ast.get_source_segment(source, func) if func is not None else None
    proves_single_writer = func_source is not None and (
        'offenders == {"src/hayes_verify/aa4_run_record_sink.py"}' in func_source
    )
    if proves_single_writer:
        return {
            "outcome": "SATISFIED",
            "reason": (
                f"{_G3_C1_TEST_REF} asserts offenders == "
                '{"src/hayes_verify/aa4_run_record_sink.py"} over every non-test .py file this '
                "phase owns -- a blocked run's sealed record is written by exactly one module"
            ),
            "citations": (citation,),
            "facts": {"proves_single_writer": True},
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": (
            f"{_G3_C1_TEST_REF} does not contain the single-writer assertion this criterion "
            "requires"
        ),
        "citations": (citation,),
        "facts": {"proves_single_writer": False},
    }


# WR-05 G3-C2's named structural target -- a module constant so the check reads as a named
# structural target rather than a free substring anywhere in a 1,300+ line file.
_SEALED_RECORD_SINK_CALLEE: Final[str] = "_call_record_sink"

# The not-reached gate-outcome literal `seal_blocked_run` assigns on its two NOT_REACHED branches.
_NOT_REACHED_GATE_OUTCOME_LITERAL: Final[str] = "NOT_REACHED"


def _branch_calls_sink(statements: list[ast.stmt]) -> bool:
    """`True` when a call to `_SEALED_RECORD_SINK_CALLEE` appears anywhere within `statements`
    (any depth) -- searched over the SPECIFIC branch statement list handed in, never the whole
    enclosing `if` statement (the coarser rule WR-05's own measurement records as wrong: it would
    find a sink call sitting only in a SIBLING branch and wrongly credit this one)."""
    return any(
        isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name)
        and sub.func.id == _SEALED_RECORD_SINK_CALLEE
        for stmt in statements
        for sub in ast.walk(stmt)
    )


def _is_not_reached_gate_outcome_assignment(stmt: ast.stmt) -> str | None:
    """The assigned variable name when `stmt` assigns the not-reached literal to a name ending in
    `_outcome_value`, else `None`."""
    if not isinstance(stmt, ast.Assign):
        return None
    if not (
        isinstance(stmt.value, ast.Constant)
        and stmt.value.value == _NOT_REACHED_GATE_OUTCOME_LITERAL
    ):
        return None
    for target in stmt.targets:
        if isinstance(target, ast.Name) and target.id.endswith("_outcome_value"):
            return target.id
    return None


def _walk_not_reached_branches(
    statements: list[ast.stmt],
    branch_list: list[ast.stmt] | None,
    branch_line: int | None,
    records: list[dict],
) -> None:
    """Recursively walks `statements`, tracking the innermost enclosing *branch statement list*
    (WR-05) -- the `body` or `orelse` of an `ast.If`/`ast.Try`, or an `ast.ExceptHandler` body.
    `None` means unconditional (no enclosing branch); a loop or `with` body does not start a new
    branch, it inherits the enclosing one. Records a not-reached gate-outcome assignment when its
    own innermost branch list contains no call to the sealed-record sink; an unconditional
    assignment (no enclosing branch) is skipped, never recorded."""
    for stmt in statements:
        assigned_name = _is_not_reached_gate_outcome_assignment(stmt)
        if (
            assigned_name is not None
            and branch_list is not None
            and not _branch_calls_sink(branch_list)
        ):
            records.append(
                {"variable": assigned_name, "line": stmt.lineno, "branch_line": branch_line}
            )
        if isinstance(stmt, ast.If):
            _walk_not_reached_branches(stmt.body, stmt.body, stmt.lineno, records)
            if stmt.orelse:
                _walk_not_reached_branches(stmt.orelse, stmt.orelse, stmt.lineno, records)
        elif isinstance(stmt, ast.Try):
            _walk_not_reached_branches(stmt.body, stmt.body, stmt.lineno, records)
            for handler in stmt.handlers:
                _walk_not_reached_branches(handler.body, handler.body, handler.lineno, records)
            if stmt.orelse:
                _walk_not_reached_branches(stmt.orelse, stmt.orelse, stmt.lineno, records)
            if stmt.finalbody:
                _walk_not_reached_branches(stmt.finalbody, stmt.finalbody, stmt.lineno, records)
        elif isinstance(stmt, (ast.For, ast.AsyncFor, ast.While)):
            _walk_not_reached_branches(stmt.body, branch_list, branch_line, records)
            if stmt.orelse:
                _walk_not_reached_branches(stmt.orelse, branch_list, branch_line, records)
        elif isinstance(stmt, (ast.With, ast.AsyncWith)):
            _walk_not_reached_branches(stmt.body, branch_list, branch_line, records)


def _unpersisted_blocked_run_paths(source: str) -> tuple[dict, ...]:
    """G3-C2's structural extractor (WR-05): every not-reached gate-outcome assignment in
    `seal_blocked_run` whose own innermost branch body never calls the sealed-record sink,
    replacing the prior whole-file substring/co-occurrence check
    (`'gate5_outcome_value = "NOT_REACHED"' in source and "sink_result" in source`) with real
    branch-structure tracing. Returns `()` when `seal_blocked_run` is absent (never raises)."""
    tree = ast.parse(source)
    func = next(
        (
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "seal_blocked_run"
        ),
        None,
    )
    if func is None:
        return ()
    records: list[dict] = []
    _walk_not_reached_branches(func.body, None, None, records)
    return tuple(sorted(records, key=lambda record: (record["line"], record["variable"])))


def blocked_run_persistence_is_fail_closed(*, repository_root: Path) -> dict:
    """G3-C2. Walks `aa4_run_orchestration.py`'s `seal_blocked_run` branch structure
    (`_unpersisted_blocked_run_paths`, WR-05) for a not-reached gate-outcome assignment whose own
    branch never calls the sealed-record sink -- a clock or provenance seam failure before any
    record is built, a schema-invalid record kept only in memory, or a sink write failure. Each
    such path is honestly reported in the returned envelope's gate_trail (never an inferred PASS),
    but this criterion asks whether persistence itself is unconditional, not whether failure is
    honestly reported."""
    module_path = repository_root / "src" / "hayes_verify" / "aa4_run_orchestration.py"
    source = module_path.read_text(encoding="utf-8")
    citation = evidence_citation(
        "src/hayes_verify/aa4_run_orchestration.py",
        kind=ARTIFACT_PATH_CITATION_KIND,
        repository_root=repository_root,
    )
    unpersisted_paths = _unpersisted_blocked_run_paths(source)
    unpersisted_paths_found = bool(unpersisted_paths)
    facts = {
        "unpersisted_paths_found": unpersisted_paths_found,
        "unpersisted_paths": [dict(record) for record in unpersisted_paths],
    }
    if unpersisted_paths_found:
        return {
            "outcome": "NOT_SATISFIED",
            "reason": (
                "seal_blocked_run has reachable NOT_REACHED gate-outcome assignments (a clock or "
                "provenance seam failure before any record is built; a schema-invalid record kept "
                "only in memory; a sink write failure) whose own branch body never calls the "
                "sealed-record sink -- persistence is honestly reported as not reached, but it is "
                "not unconditional (structural branch tracing, never a whole-file substring scan)"
            ),
            "citations": (citation,),
            "facts": facts,
        }
    return {
        "outcome": "SATISFIED",
        "reason": (
            "walked seal_blocked_run's branch structure via ast; every not-reached gate-outcome "
            "assignment's own branch body reaches the sealed-record sink"
        ),
        "citations": (citation,),
        "facts": facts,
    }


def blocked_run_persistence_scope_is_complete(*, repository_root: Path) -> dict:
    """G3-C3. Reads D4-15's scope ruling at its own record location for the literal `RULING NOT
    PERFORMED`, citing the D4-15 checkpoint test as evidence. Never decides the scope question
    itself; a `SATISFIED` outcome here would itself be an agent ruling on D4-15, which this
    function never produces."""
    citation = evidence_citation(
        _D4_15_CHECKPOINT_TEST_REF, kind=TEST_CITATION_KIND, repository_root=repository_root
    )
    record_path = repository_root / D4_15_RECORD_PATH
    text = record_path.read_text(encoding="utf-8")
    ruling_not_performed = "RULING NOT PERFORMED" in text
    facts = {"ruling_not_performed": ruling_not_performed}
    if ruling_not_performed:
        return {
            "outcome": "OPEN_PENDING_UNPERFORMED_RULING",
            "reason": (
                f"{D4_15_RECORD_PATH} carries the literal 'RULING NOT PERFORMED' -- D4-15's scope "
                "judgement on whether the declared persistence scope covers every blocked-run "
                "case section 10 contemplates has not been given by a developer; no agent may "
                "supply it"
            ),
            "citations": (citation,),
            "facts": facts,
        }
    return {
        "outcome": "NOT_SATISFIED",
        "reason": f"{D4_15_RECORD_PATH} no longer carries the literal 'RULING NOT PERFORMED'",
        "citations": (citation,),
        "facts": facts,
    }


# `_FACT_FUNCTIONS` is built by looking each declared criterion's `fact_name` up in the module's
# own globals -- a criterion naming a function that does not exist raises at import rather than
# silently skipping a criterion.
_FACT_FUNCTIONS: Final[dict[str, object]] = {
    criterion.criterion_id: globals()[criterion.fact_name] for criterion in RUNTIME_GAP_CRITERIA
}


# ---------------------------------------------------------------------------------------------
# C. Outcome vectors and derived status (D18-11 step 2, D18-12).
# ---------------------------------------------------------------------------------------------


def criterion_outcome(criterion: GapCriterion, *, repository_root: Path) -> dict:
    """Dispatches through `_FACT_FUNCTIONS` and refuses an outcome outside `CRITERION_OUTCOMES`."""
    func = _FACT_FUNCTIONS[criterion.criterion_id]
    result = func(repository_root=repository_root)
    if result["outcome"] not in CRITERION_OUTCOMES:
        raise RuntimeGapMatrixInvalidError(
            f"{criterion.criterion_id}'s fact function returned an outcome outside "
            f"CRITERION_OUTCOMES: {result['outcome']!r}"
        )
    return {
        "criterion_id": criterion.criterion_id,
        "gap_number": criterion.gap_number,
        "question": criterion.question,
        "outcome": result["outcome"],
        "reason": result["reason"],
        "citations": tuple(result["citations"]),
        "facts": result["facts"],
    }


def gap_outcome_vector(gap_number: int, *, repository_root: Path) -> tuple[dict, ...]:
    """One entry per criterion declared for `gap_number`, in declared id order. Criteria are
    looked up by `gap_number`, so a criterion belonging to another gap can never enter this
    vector -- raises if the built vector's length ever differs from the declared count."""
    declared = tuple(c for c in RUNTIME_GAP_CRITERIA if c.gap_number == gap_number)
    vector = tuple(criterion_outcome(c, repository_root=repository_root) for c in declared)
    if len(vector) != len(declared):
        raise RuntimeGapMatrixInvalidError(
            f"gap {gap_number}'s outcome vector length {len(vector)} does not equal its declared "
            f"criterion count {len(declared)} -- a vector shorter than its gap's declared "
            "criterion count is a refusal, never a status"
        )
    return vector


def derive_gap_status(vector, *, superseding_artifact: dict | None = None) -> dict:
    """Walks `GAP_STATUS_RULE` in its declared order, first match wins, and never assigns a
    status outside this function. `vector` is either a tuple of criterion-outcome dicts (each
    carrying `"outcome"`) or a bare tuple/list of outcome strings -- both call shapes are used
    inside this module (the former from `gap_outcome_vector`, the latter from
    `_semantic_contradictions`'s own re-derivation)."""
    outcomes = tuple(
        entry["outcome"] if isinstance(entry, dict) else entry for entry in vector
    )
    for arm in GAP_STATUS_RULE:
        name = arm["arm"]
        if name == "SUPERSEDED_BY_PUBLISHED":
            if superseding_artifact is None:
                continue
            if not superseding_artifact.get("authority_admitted"):
                raise RuntimeGapMatrixRefusedError(
                    "a superseding_artifact was supplied but is not admitted authority "
                    f"(classification={superseding_artifact.get('classification')!r})"
                )
            return {"status": arm["status"], "arm": name, "rationale": arm["predicate"]}
        if name == "RULING_OPEN_CAPS_AT_PARTIAL":
            if "OPEN_PENDING_UNPERFORMED_RULING" in outcomes:
                return {"status": arm["status"], "arm": name, "rationale": arm["predicate"]}
            continue
        if name == "ALL_SATISFIED":
            if outcomes and all(outcome == "SATISFIED" for outcome in outcomes):
                return {"status": arm["status"], "arm": name, "rationale": arm["predicate"]}
            continue
        if name == "NONE_SATISFIED":
            if not any(outcome == "SATISFIED" for outcome in outcomes):
                return {"status": arm["status"], "arm": name, "rationale": arm["predicate"]}
            continue
        if name == "SOME_SATISFIED":
            if (
                any(outcome == "SATISFIED" for outcome in outcomes)
                and any(outcome == "NOT_SATISFIED" for outcome in outcomes)
                and "OPEN_PENDING_UNPERFORMED_RULING" not in outcomes
            ):
                return {"status": arm["status"], "arm": name, "rationale": arm["predicate"]}
            continue
        raise RuntimeGapMatrixInvalidError(f"unrecognized GAP_STATUS_RULE arm: {name!r}")
    raise RuntimeGapMatrixInvalidError(
        f"no GAP_STATUS_RULE arm matched outcome vector {outcomes!r}"
    )


def unperformed_ruling_record(*, repository_root: Path) -> dict:
    """D18-12: gap 3's mandatory field, as data, never a derived boolean -- deriving it would
    itself be an agent ruling on D4-15."""
    citation = evidence_citation(
        _D4_15_CHECKPOINT_TEST_REF, kind=TEST_CITATION_KIND, repository_root=repository_root
    )
    return {
        "ruling_id": "D4-15",
        "record_path": D4_15_RECORD_PATH,
        "ruling_status": "NOT_PERFORMED",
        "re_presented_at": "Phase 6 GATE-02",
        "who_may_give_it": (
            "only a developer may give this ruling; no agent may author, infer, or record one"
        ),
        "evidence": citation,
    }


def capability_scope_split(*, repository_root: Path) -> dict:
    """D18-12: gap 3's capability/scope split, stated exactly as the published D8 record states
    it."""
    capability_citation = evidence_citation(
        _G3_C1_TEST_REF, kind=TEST_CITATION_KIND, repository_root=repository_root
    )
    return {
        "capability_half": {
            "statement": (
                "the sealed-record write capability is shipped and proved: a blocked run is "
                "persisted by exactly one writer module"
            ),
            "evidence": capability_citation,
        },
        "scope_half": {
            "statement": (
                "whether the declared persistence scope covers every blocked-run case section 10 "
                "contemplates is D4-15's judgement, and it has not been given"
            ),
            "ruling_id": "D4-15",
        },
    }


# ---------------------------------------------------------------------------------------------
# D. The absent candidate contracts (D18-16).
# ---------------------------------------------------------------------------------------------


def absent_candidate_contract_records(*, repository_root: Path) -> tuple[dict, ...]:
    """One record per roadmap-named contract path, each `UNRESOLVED` (D15-11: a cited path that
    does not exist), never fetched. `bearing_on_gaps` records that their absence is itself
    evidence bearing on section 10 gaps 1 and 2."""
    named_in = named_in_citation(_ABSENT_CANDIDATE_NAMED_IN_REF, repository_root=repository_root)
    records = []
    for path in _ABSENT_CANDIDATE_CONTRACT_PATHS:
        classified = _classify_repository_path(path, repository_root=repository_root)
        records.append(
            {
                "path": path,
                "classification": classified["classification"],
                "reason": classified["reason"],
                "named_in": named_in,
                "commit_identifier": _ABSENT_CANDIDATE_COMMIT_IDENTIFIER,
                "fetched": False,
                "not_fetched_reason": (
                    "D17-16's no-network import-closure allowlist, the TGT-01 no-contact check, "
                    "and CLAUDE.md's Scope section authorize no network contact of any kind in "
                    "this milestone"
                ),
                "bearing_on_gaps": [1, 2],
                "measured_at": _ABSENT_CANDIDATE_MEASURED_AT,
            }
        )
    return tuple(records)


# ---------------------------------------------------------------------------------------------
# D2. REUSE-03: the AA4 candidate surface (D18-15). Ruled 2026-09-12 -- see
# `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md`, section
# `## Developer ruling (verbatim)`. The developer's ruling was a selection between two
# orchestrator-presented options, recorded there as such, not as free prose: Q1 kept D18-15's
# named adversary (the gitignored
# `ems_aa4_release_approver_authority_1.0.0.candidate.json`, never substituted for the
# `schemas/` path); Q2 amended D18-15's invariant from "every member must classify `CANDIDATE`"
# to "no member is admitted as published authority" (`authority_admitted == False` for every
# member). This section implements the ruled, amended invariant -- never the original wording.
# ---------------------------------------------------------------------------------------------

# The same four AA4-governed-surface prefixes `demo0_component_reuse_matrix.AA4_SURFACE_PREFIXES`
# declares (D18-03) -- bound here as its own constant rather than imported, so this module's own
# frozen wave-3 declarations above stay untouched and this module's import surface stays exactly
# what plan 18-04 left it (no new cross-module import).
AA4_SURFACE_PREFIXES: Final[tuple[str, ...]] = (
    "src/hayes_verify/aa4_",
    "schemas/aa4_",
    "generated/aa4/",
    "tests/test_aa4_",
)

# Hand-typed from the checkpoint record's own measurement (Task 1, 2026-09-12), sorted -- never
# populated from a call to `derive_aa4_candidate_surface` itself, because a pin that compares a
# derivation to itself carries no signal -- a drifted derivation would silently agree with a
# drifted declaration. The two roadmap-named absent contracts (`_ABSENT_CANDIDATE_CONTRACT_
# PATHS`, D18-16) are members of this same surface.
DECLARED_AA4_CANDIDATE_SURFACE: Final[tuple[str, ...]] = (
    (
        "contracts/authority_candidates/aa4/"
        "aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json"
    ),
    (
        "contracts/authority_candidates/aa4/"
        "aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json"
    ),
    (
        "generated/aa4/d2-reviewer-authority-preparation/"
        "aa4_d1_reviewer_identity_and_access_verification.json"
    ),
    (
        "generated/aa4/d2-reviewer-authority-preparation/"
        "ems_aa4_release_approver_authority_1.0.0.candidate.json"
    ),
    "schemas/aa4_release_approver_authority.schema.json",
)

_CANDIDATE_SURFACE_MEASURED_AT: Final[str] = "2026-09-12"


def _reraise_walk_error(exc: OSError) -> None:
    """`os.walk`'s `onerror` callback: propagate rather than silently skip. `pathlib.rglob` on
    this platform swallows a `PermissionError` walking an unreadable subdirectory instead of
    raising it (GC2-WR-03, `demo0_component_discovery._reraise_walk_error`'s own documented
    finding) -- `os.walk` calls this callback instead of continuing past the failed directory, so
    the failure is never silently narrowed into an empty surface."""
    raise exc


def _walk_repository_files(base: Path) -> tuple[str, ...]:
    """Every file under `base`, repository-root-relative POSIX paths, sorted -- walked via
    `os.walk(base, onerror=_reraise_walk_error, followlinks=False)`, never `rglob` or a `**` glob
    (GC2-WR-03's structural gate, `test_no_demo0_module_expands_a_directory_with_rglob`).
    `followlinks=False` matches `rglob`'s own default of not following symlinked directories."""
    if not base.is_dir():
        return ()
    files: list[str] = []
    for dirpath, _dirnames, filenames in os.walk(
        base, onerror=_reraise_walk_error, followlinks=False
    ):
        dirpath_obj = Path(dirpath)
        files.extend((dirpath_obj / name).relative_to(base).as_posix() for name in filenames)
    return tuple(sorted(files))


def derive_aa4_candidate_surface(*, repository_root: Path) -> tuple[dict, ...]:
    """Enumerates every file under `AA4_SURFACE_PREFIXES`, plus every `*.candidate.json` under
    `generated/`, plus the two `_ABSENT_CANDIDATE_CONTRACT_PATHS` (D18-16), classifies each
    through `_classify_repository_path` (the same `demo0_git_reader.path_git_state` +
    `demo0_source_classifier` route every other citation in this module uses -- never a filename
    heuristic), and returns one record per path whose `authority_admitted` is `False`, sorted by
    path. A path admitted as authority is not a member -- membership is decided by the
    classifier's admission, never by a `*.candidate.json` filename (this phase's own Critical
    Finding: a filename convention is not a classification). Walks the tree via
    `_walk_repository_files` (`os.walk`, GC2-WR-03), never `rglob` or a `**` glob."""
    root = Path(repository_root)
    candidate_paths: set[str] = set()
    for rel in _walk_repository_files(root):
        if rel.startswith(AA4_SURFACE_PREFIXES):
            candidate_paths.add(rel)
        if rel.startswith("generated/") and rel.endswith(".candidate.json"):
            candidate_paths.add(rel)
    candidate_paths.update(_ABSENT_CANDIDATE_CONTRACT_PATHS)

    records: list[dict] = []
    for rel in sorted(candidate_paths):
        classified = _classify_repository_path(rel, repository_root=root)
        if classified["authority_admitted"]:
            continue
        records.append(
            {
                "path": rel,
                "classification": classified["classification"],
                "reason": classified["reason"],
                "authority_admitted": classified["authority_admitted"],
                "in_aa4_governed_surface": rel.startswith(AA4_SURFACE_PREFIXES),
            }
        )
    return tuple(records)


def candidate_surface_drift(
    derived_paths, declared_paths
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """`(missing, unexpected)` -- `declared - derived` and `derived - declared`, both sorted. The
    `test_portfolio_enforced_claim_gate._discovery_drift` shape (declare, discover, pin `==`, fail
    on drift both ways -- D15-15), reproduced over paths rather than module stems."""
    derived_set = frozenset(derived_paths)
    declared_set = frozenset(declared_paths)
    missing = tuple(sorted(declared_set - derived_set))
    unexpected = tuple(sorted(derived_set - declared_set))
    return (missing, unexpected)


# ---------------------------------------------------------------------------------------------
# E. Assembly, validation and the writer.
# ---------------------------------------------------------------------------------------------


def build_runtime_gap_matrix(*, repository_root: Path) -> dict:
    """Builds the full record, in its declared key order (see the module's own output contract in
    18-04-PLAN.md section E). Every status is `derive_gap_status`'s output over a measured
    outcome vector -- never a literal."""
    gaps: list[dict] = []
    criteria_disagreements: list[str] = []

    for gap in SECTION_TEN_GAPS:
        vector = gap_outcome_vector(gap.gap_number, repository_root=repository_root)
        derived = derive_gap_status(vector)
        criteria_out = [
            {
                "criterion_id": entry["criterion_id"],
                "question": entry["question"],
                "outcome": entry["outcome"],
                "reason": entry["reason"],
                "citations": sorted(
                    (dict(citation) for citation in entry["citations"]),
                    key=lambda citation: (citation["role"], citation["kind"], citation["ref"]),
                ),
                "facts": entry["facts"],
            }
            for entry in vector
        ]
        gap_record: dict = {
            "gap_number": gap.gap_number,
            "phrase": gap.phrase,
            "spec_citation": dict(gap.spec_citation),
            "named_in": sorted(
                (dict(citation) for citation in gap.named_in),
                key=lambda citation: (citation["role"], citation["kind"], citation["ref"]),
            ),
            "nearest_d8_gap": dict(gap.nearest_d8_gap) if gap.nearest_d8_gap is not None else None,
            "criteria": criteria_out,
            "status": derived["status"],
            "status_arm": derived["arm"],
            "rationale": derived["rationale"],
        }
        if gap.gap_number == 3:
            gap_record["unperformed_ruling"] = unperformed_ruling_record(
                repository_root=repository_root
            )
            gap_record["capability_scope_split"] = capability_scope_split(
                repository_root=repository_root
            )
            if derived["status"] != "PARTIALLY_RESOLVED":
                criteria_disagreements.append(
                    "gap 3's pre-registered criteria derived status "
                    f"{derived['status']!r} (arm {derived['arm']!r}), not the D18-12-expected "
                    "PARTIALLY_RESOLVED -- the criteria win over the expectation"
                )
        gaps.append(gap_record)

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_by": MODULE_DOTTED_NAME,
        "criteria_digest": criteria_digest(),
        "criteria_pre_registration_commit": CRITERIA_PRE_REGISTRATION_COMMIT,
        # A plain `dict(...)` copy leaves nested tuples in place (e.g. `per_gap_mismatch`,
        # `requirement_citations`); jsonschema's Draft202012Validator checks "array" via
        # `isinstance(instance, list)`, so a nested tuple fails validation even though `json.dump`
        # itself would happily serialize it. A json round-trip converts every nested tuple to a
        # list before validation, with no change to any string/number/bool leaf value.
        "gap_list_reconciliation": json.loads(json.dumps(GAP_LIST_RECONCILIATION)),
        "wording_reconciliation": json.loads(json.dumps(WORDING_RECONCILIATION)),
        "status_vocabulary": list(GAP_STATUSES),
        "criterion_outcomes": list(CRITERION_OUTCOMES),
        "status_rule_arms": list(GAP_STATUS_RULE_ARMS),
        "absent_candidate_contracts": [
            dict(record) for record in absent_candidate_contract_records(
                repository_root=repository_root
            )
        ],
        "aa4_candidate_surface": _build_aa4_candidate_surface_block(
            repository_root=repository_root
        ),
        "criteria_disagreements": criteria_disagreements,
        "gap_count": len(gaps),
        "gaps": gaps,
    }


def _build_aa4_candidate_surface_block(*, repository_root: Path) -> dict:
    """REUSE-03's own artifact block (D18-15, ruled). `members` carries the derived surface;
    `declared_surface` carries the hand-typed pin; `drift` carries `candidate_surface_drift`'s
    both-directions result -- non-empty in either direction is a semantic contradiction, checked
    in `_semantic_contradictions` below, never silently accepted here."""
    derived = derive_aa4_candidate_surface(repository_root=repository_root)
    missing, unexpected = candidate_surface_drift(
        tuple(member["path"] for member in derived), DECLARED_AA4_CANDIDATE_SURFACE
    )
    return {
        "members": [dict(member) for member in derived],
        "declared_surface": list(DECLARED_AA4_CANDIDATE_SURFACE),
        "drift": {"missing": list(missing), "unexpected": list(unexpected)},
        "measured_at": _CANDIDATE_SURFACE_MEASURED_AT,
    }


def _semantic_contradictions(record: dict) -> list[str]:
    """One string per contradiction, checked against the record's own recorded data -- never
    against a live re-derivation of anything this record itself does not already carry, except
    `derive_gap_status` re-applied to each gap's own recorded outcome vector."""
    problems: list[str] = []
    gaps = record.get("gaps") or []

    if record.get("gap_count") != len(gaps):
        problems.append("gap_count differs from len(gaps)")

    gap_numbers = [gap.get("gap_number") for gap in gaps]
    if gap_numbers != [1, 2, 3]:
        problems.append(f"gap_number sequence is not exactly [1, 2, 3]: {gap_numbers!r}")

    if record.get("criteria_digest") != RUNTIME_GAP_CRITERIA_DIGEST:
        problems.append("criteria_digest differs from RUNTIME_GAP_CRITERIA_DIGEST")

    declared_counts = {
        gap_number: sum(1 for c in RUNTIME_GAP_CRITERIA if c.gap_number == gap_number)
        for gap_number in (1, 2, 3)
    }

    for gap in gaps:
        gap_number = gap.get("gap_number")
        criteria = gap.get("criteria") or []
        if gap_number in declared_counts and len(criteria) != declared_counts[gap_number]:
            problems.append(
                f"gap {gap_number}'s criterion vector length {len(criteria)} differs from its "
                f"declared count {declared_counts.get(gap_number)}"
            )

        outcomes: list[object] = []
        for entry in criteria:
            outcome = entry.get("outcome")
            outcomes.append(outcome)
            if outcome not in CRITERION_OUTCOMES:
                problems.append(
                    f"gap {gap_number} criterion {entry.get('criterion_id')} has an outcome "
                    f"outside CRITERION_OUTCOMES: {outcome!r}"
                )
            for citation in entry.get("citations") or []:
                if citation.get("role") == EVIDENCE_ROLE and not citation.get(
                    "authority_admitted"
                ):
                    problems.append(
                        f"gap {gap_number} criterion {entry.get('criterion_id')} carries an "
                        "evidence-role citation that is not admitted authority"
                    )

        status = gap.get("status")
        status_arm = gap.get("status_arm")
        if status not in GAP_STATUSES:
            problems.append(f"gap {gap_number} status outside GAP_STATUSES: {status!r}")
        if status_arm not in GAP_STATUS_RULE_ARMS:
            problems.append(
                f"gap {gap_number} status_arm outside GAP_STATUS_RULE_ARMS: {status_arm!r}"
            )

        try:
            recomputed = derive_gap_status(tuple(outcomes))
        except (RuntimeGapMatrixInvalidError, RuntimeGapMatrixRefusedError):
            recomputed = None
        if recomputed is not None and (
            status != recomputed["status"] or status_arm != recomputed["arm"]
        ):
            problems.append(
                f"gap {gap_number}'s status/status_arm differs from derive_gap_status "
                "re-applied to its own recorded vector"
            )

        if "OPEN_PENDING_UNPERFORMED_RULING" in outcomes and status == "RESOLVED":
            problems.append(
                f"gap {gap_number} carries OPEN_PENDING_UNPERFORMED_RULING in its vector but its "
                "status is RESOLVED"
            )

        if gap_number == 3:
            unperformed_ruling = gap.get("unperformed_ruling")
            if not isinstance(unperformed_ruling, dict):
                problems.append("gap 3 is missing unperformed_ruling")
            elif unperformed_ruling.get("ruling_status") != "NOT_PERFORMED":
                problems.append("gap 3's unperformed_ruling.ruling_status is not NOT_PERFORMED")
            if not isinstance(gap.get("capability_scope_split"), dict):
                problems.append("gap 3 is missing capability_scope_split")

    absent_contracts = record.get("absent_candidate_contracts") or []
    if len(absent_contracts) != 2:
        problems.append(
            f"absent_candidate_contracts has {len(absent_contracts)} entries, expected 2"
        )
    for entry in absent_contracts:
        if entry.get("classification") != "UNRESOLVED":
            problems.append(
                f"absent candidate contract {entry.get('path')} classification is not UNRESOLVED"
            )
        if entry.get("fetched") is not False:
            problems.append(
                f"absent candidate contract {entry.get('path')} fetched is not False"
            )

    # REUSE-03 (D18-15, ruled): the candidate surface's own pin must not have drifted, no member
    # may be admitted authority, and no member may appear as an evidence-role citation ref
    # anywhere in this record -- an admitted evidence citation into `evidence_citation` already
    # refuses a non-admitted path at build time, so this is a defensive re-check over the
    # record's own recorded data, never a live re-derivation.
    surface = record.get("aa4_candidate_surface") or {}
    surface_members = surface.get("members") or []
    surface_drift = surface.get("drift") or {}
    if surface_drift.get("missing") or surface_drift.get("unexpected"):
        drift_missing = surface_drift.get("missing")
        drift_unexpected = surface_drift.get("unexpected")
        problems.append(
            "aa4_candidate_surface drift is non-empty: "
            f"missing={drift_missing!r} unexpected={drift_unexpected!r}"
        )

    member_paths: set = set()
    for member in surface_members:
        member_paths.add(member.get("path"))
        if member.get("authority_admitted") is not False:
            problems.append(
                f"aa4_candidate_surface member {member.get('path')!r} has authority_admitted "
                f"!= False: {member.get('authority_admitted')!r}"
            )

    for gap in gaps:
        gap_number = gap.get("gap_number")
        for entry in gap.get("criteria") or []:
            for citation in entry.get("citations") or []:
                if citation.get("role") != EVIDENCE_ROLE:
                    continue
                try:
                    cited_path = _citation_path_for(citation.get("kind"), citation.get("ref", ""))
                except RuntimeGapMatrixInvalidError:
                    continue
                if cited_path in member_paths:
                    problems.append(
                        f"gap {gap_number} criterion {entry.get('criterion_id')} cites AA4 "
                        f"candidate-surface member {cited_path!r} in an evidence role"
                    )

    return problems


def write_runtime_gap_matrix(record: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure -- the same three-guard shape every writer in this module
    family uses (`demo0_external_target_criteria.write_external_target_criteria`)."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise RuntimeGapMatrixInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise RuntimeGapMatrixInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# CLI entry point. This plan is the first to add one (plan 18-03's own status-free commit added
# no `main` and no module execution guard).
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Builds and writes the runtime-gap matrix artifact to `--output` (default `DEFAULT_OUTPUT_
    PATH`). Returns `EXIT_MATRIX_REFUSED` (6) if an evidence-role citation is refused,
    `EXIT_MATRIX_INVALID` (3) if the built record fails schema validation or its own semantic
    checks, else 0. Reproduction (never a bare `python`, T-1-28) is always via
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_runtime_gap_matrix`."""
    parser = argparse.ArgumentParser(
        description="Build the REUSE-02 runtime-gap matrix artifact."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Runtime-gap matrix artifact output path (default: DEFAULT_OUTPUT_PATH).",
    )
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH

    try:
        record = build_runtime_gap_matrix(repository_root=_REPOSITORY_ROOT)
    except RuntimeGapMatrixRefusedError as exc:
        print(f"RuntimeGapMatrixRefusedError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_REFUSED
    try:
        write_runtime_gap_matrix(record, output_path=output_path)
    except RuntimeGapMatrixInvalidError as exc:
        print(f"RuntimeGapMatrixInvalidError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
