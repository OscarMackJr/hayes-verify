"""REUSE-01: the fourteen spec section 9 AA4 components declared, discovered independently,
classified by publication, and derived into one of six reuse states by a pinned precedence
predicate -- never written by hand (D18-01, D18-02, D18-03, D18-04, D18-05, D18-06, D18-07,
D18-08, D18-14).

This module extends `hayes_verify.demo0_component_discovery`'s declare/discover/pin shape with a
new, independent fourteen-row table (D18-01). It never edits that module, never edits
`hayes_verify.demo0_source_classifier` or `hayes_verify.demo0_git_reader`, and never touches any
`aa4_*` module, `aa4_*` schema, or `generated/aa4/` record -- it only reads them.

Reuse context (D18-05): every classification below is relative to an external-codebase demo
against an *unfrozen* target, per spec section 12's user journey. Anything hard-bound to the
frozen AA4 target, its source set, or its measured thirteen-key evidence-record cardinality
(`aa4_fixture_evidence_provider.py:138`) is `GENERALIZE` at best (D18-06). A module whose value is
its design -- a Protocol seam, a verb allowlist, a capability-by-absence shape -- is
`REFERENCE_PATTERN_ONLY`, never conflated with the strictly stronger `REUSE_AS_IS` (D18-06).

D18-07's derived precedence predicate, `derive_component_reuse_state`, is the only place any of
the six states is assigned; no caller of `build_component_reuse_matrix` ever writes a
classification as a literal, and `_semantic_contradictions` refuses a record whose stored
classification disagrees with the predicate re-applied to that row's own recorded inputs.

D18-14: reuse-row citations may carry any publication classification (`PUBLISHED` / `CANDIDATE` /
`ACTIVATED` / `UNRESOLVED`), provided the classification is always carried on the citation itself
-- this is the allowlist REUSE-02's own runtime-gap matrix (a different module) applies, not this
one. A `CANDIDATE` citation feeding `superseded_by` is refused outright (D18-08): a candidate can
never supersede a published artifact.

Discovery-token hazard (this phase's own single most likely regression): this module's own source,
schema and generated artifact must never carry, as a contiguous literal, Phase 15 component 3's
onboarding-applicability source token or the row-13 "live evaluator" search token in un-split form
(Phase 15 component 9). The row-13 signature below builds that token from two string fragments at
module load time and binds it to a private constant, never spelling it out directly -- see
`_ROW_THIRTEEN_SEARCH_TOKEN`.
`tests/test_demo0_component_reuse_matrix.py::
test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery` is the enforcing
check (CLAUDE.md's rule that a mitigation must name what enforces it).

No-contact proof: this module's import closure carries none of the network-capable modules this
phase's test suite already names, and reaches `subprocess` only through the already-allowlisted
`hayes_verify.demo0_git_reader` (via `hayes_verify.demo0_source_classifier`'s callers, never
directly). Every run of this module's own test file loads `-p tests.aa4_suite_netblock`.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_component_reuse_matrix
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_component_discovery import (
    ABSENT,
    SIGNATURE_AMBIGUOUS,
    UNRESOLVED,
    ComponentDeclaration,
    Signature,
    discover_component,
)
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

MODULE_DOTTED_NAME: Final[str] = "hayes_verify.demo0_component_reuse_matrix"

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
SCHEMA_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "schemas" / "demo0_component_reuse_matrix.schema.json"
)
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_component_reuse_matrix.json"
)

# ---------------------------------------------------------------------------------------------
# A. Constants -- the closed vocabularies, spec section 9's own six states in the spec's order.
# ---------------------------------------------------------------------------------------------

REUSE_AS_IS: Final[str] = "REUSE_AS_IS"
GENERALIZE: Final[str] = "GENERALIZE"
REFERENCE_PATTERN_ONLY: Final[str] = "REFERENCE_PATTERN_ONLY"
SUPERSEDED: Final[str] = "SUPERSEDED"
BLOCKED_PENDING_AUTHORITY: Final[str] = "BLOCKED_PENDING_AUTHORITY"
NOT_RELEVANT_TO_DEMO: Final[str] = "NOT_RELEVANT_TO_DEMO"

REUSE_STATES: Final[tuple[str, ...]] = (
    REUSE_AS_IS,
    GENERALIZE,
    REFERENCE_PATTERN_ONLY,
    SUPERSEDED,
    BLOCKED_PENDING_AUTHORITY,
    NOT_RELEVANT_TO_DEMO,
)

# D18-05: the reuse target, recorded once at the artifact root, never per row. The eleven journey
# steps are spec section 12's own list, Select Target through Human Disposition -- the twelfth
# step, Export, is deliberately excluded (D18-05's own "eleven ... from Select Target through
# Human Disposition").
REUSE_CONTEXT: Final[dict[str, object]] = {
    "statement": "an external-codebase demo against an unfrozen target, per spec section 12",
    "journey_steps": (
        "Select Target",
        "Freeze Revision",
        "Classify",
        "Determine Applicability",
        "Determine Machine Support",
        "Review Assessment Plan",
        "Run",
        "Collect",
        "Evaluate",
        "Review Results",
        "Human Disposition",
    ),
    "consequence": (
        "anything hard-bound to the frozen AA4 target, its source set, or its thirteen-key "
        "evidence-record cardinality is GENERALIZE at best"
    ),
}

# D18-03: a row's carrier is inside the AA4 governed surface, or it is not -- the field itself,
# never an absence, is the evidence.
AA4_SURFACE_PREFIXES: Final[tuple[str, ...]] = (
    "src/hayes_verify/aa4_",
    "schemas/aa4_",
    "generated/aa4/",
    "tests/test_aa4_",
)

# The literals that mark a carrier as hard-bound to the frozen AA4 target (D18-06's consequence).
# The fourth entry is the "thirteen-record cardinality token", confirmed in the tree rather than
# invented: `aa4_fixture_evidence_provider.py:138` names the fixture evidence record's own shape
# "one thirteen-key, contracts-shaped evidence record" -- "thirteen-key" is the exact phrase, not a
# bare digit, so this token cannot fire on an unrelated number anywhere else in a carrier.
FROZEN_TARGET_TOKENS: Final[tuple[str, ...]] = (
    "CTRL-039",
    "REPO-001",
    "AA4-BLUTO-ONE-RUN-002",
    "thirteen-key",
)

# D18-07's seven-arm precedence order, evaluated top to bottom, first match wins.
SUPERSEDED_BY_PUBLISHED: Final[str] = "SUPERSEDED_BY_PUBLISHED"
AUTHORITY_BLOCKED: Final[str] = "AUTHORITY_BLOCKED"
OUTSIDE_REUSE_CONTEXT: Final[str] = "OUTSIDE_REUSE_CONTEXT"
NO_CARRIER_IN_TREE: Final[str] = "NO_CARRIER_IN_TREE"
DESIGN_VALUE_ONLY: Final[str] = "DESIGN_VALUE_ONLY"
HARD_BOUND_TO_FROZEN_TARGET: Final[str] = "HARD_BOUND_TO_FROZEN_TARGET"
UNMODIFIED_AGAINST_NON_AA4_TARGET: Final[str] = "UNMODIFIED_AGAINST_NON_AA4_TARGET"

PRECEDENCE_ARMS: Final[tuple[str, ...]] = (
    SUPERSEDED_BY_PUBLISHED,
    AUTHORITY_BLOCKED,
    OUTSIDE_REUSE_CONTEXT,
    NO_CARRIER_IN_TREE,
    DESIGN_VALUE_ONLY,
    HARD_BOUND_TO_FROZEN_TARGET,
    UNMODIFIED_AGAINST_NON_AA4_TARGET,
)

# D18-13's three citation dimensions, extended with D18-14's carried-classification rule. Every
# reuse-row citation may carry any classification; only REUSE-02's own gap-status matrix (a
# different module) allowlists `evidence` to PUBLISHED.
CITATION_KINDS: Final[tuple[str, ...]] = ("test", "source_line", "artifact_path")
CITATION_ROLES: Final[tuple[str, ...]] = ("evidence", "criteria_source", "named_in")

# Copied verbatim from demo0_execution_path_reconciliation.py:190-192 (the plan's own instruction).
TEST_CITATION_PATTERN: Final[str] = r"^tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+$"
SOURCE_LINE_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./-]+:[0-9]+(-[0-9]+)?$"
# A bare repository-relative POSIX path -- no colon, so it can never be confused with a
# `path:line` source-line citation, and no backslash or drive letter.
ARTIFACT_PATH_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./-]+$"

# D18-04: section 9's own "At minimum reconcile" permits additions this phase declines to make.
SECTION_NINE_AT_MINIMUM_RECONCILIATION: Final[dict[str, object]] = {
    "spec_citation": (
        "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md section 9"
    ),
    "statement": (
        "section 9 lists its fourteen components as 'At minimum reconcile', which permits "
        "additions beyond the fourteen named. This phase declines every such addition: the "
        "Phase 7 stream adapters, the portfolio certification layer, and the D8 closure record "
        "itself are all deliberately not given their own row."
    ),
    "row_count_is_deliberate": True,
    "row_count": 14,
    "reconciliation": (
        "ROADMAP SC1's 'all fourteen' and section 9's own 'at minimum' are reconciled by taking "
        "the narrower reading: exactly fourteen rows, no more (D18-04)."
    ),
}

EXIT_MATRIX_INVALID: Final[int] = 3
EXIT_MATRIX_REFUSED: Final[int] = 6


class ComponentReuseMatrixInvalidError(ValueError):
    """Raised when the built record fails schema validation or its own semantic self-checks."""


class ComponentReuseMatrixRefusedError(ValueError):
    """Raised when an input precondition the module declines to proceed past is hit: an empty
    citation list, a non-admitted `superseded_by`, or a row with no carrier and no authority
    blocker (D18-07's arm 4 -- none of the six states is derivable for that shape)."""


# ---------------------------------------------------------------------------------------------
# B. The fourteen declarations (D18-01, D18-02, D18-03, D18-04).
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ReuseComponentDeclaration:
    spec_item: int
    spec_phrase: str
    discovery: ComponentDeclaration
    governing_authority_path: str | None
    reuse_context_relevant: bool
    design_value_only: bool
    superseded_by: str | None
    citations: tuple[dict[str, str], ...]
    notes: str


# The private, fragment-assembled row-13 search token (18-01: split so this file's own source
# never carries Phase 15 component 9's literal content token). The first fragment ends in an
# underscore; the second begins with "evaluat" -- exactly the plan's own instruction.
_ROW_THIRTEEN_SEARCH_TOKEN: Final[str] = "live_" + "evaluat"

DECLARED_REUSE_COMPONENTS: Final[tuple[ReuseComponentDeclaration, ...]] = (
    ReuseComponentDeclaration(
        spec_item=1,
        spec_phrase="target binding",
        discovery=ComponentDeclaration(
            spec_item=1,
            spec_phrase="target binding",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="reconstruct_frozen_target_binding"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_live_runtime.py",),
            folded_into=None,
            notes=(
                "Anchored to reconstruct_frozen_target_binding, distinct from runtime binding's "
                "build_ctrl039_runtime_binding -- both land on aa4_live_runtime.py (D18-02)."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_live_runtime.py",
             "role": "evidence"},
            {"kind": "artifact_path", "ref": "schemas/aa4_ctrl039_target_binding.json",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08); a real published successor names none.",
    ),
    ReuseComponentDeclaration(
        spec_item=2,
        spec_phrase="reviewer authority",
        discovery=ComponentDeclaration(
            spec_item=2,
            spec_phrase="reviewer authority",
            signature_kind="filename",
            signature=Signature(
                filename_glob="aa4_release_approver_authority.schema.json",
                filename_dirs=("schemas",),
            ),
            cardinality="one",
            declared_paths=("schemas/aa4_release_approver_authority.schema.json",),
            folded_into=None,
            notes="Anchored to the schema file itself, distinct from any other row's carrier.",
        ),
        governing_authority_path=(
            "generated/aa4/d2-reviewer-authority-preparation/"
            "ems_aa4_release_approver_authority_1.0.0.candidate.json"
        ),
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "schemas/aa4_release_approver_authority.schema.json",
             "role": "evidence"},
            {"kind": "artifact_path",
             "ref": (
                 "generated/aa4/d2-reviewer-authority-preparation/"
                 "ems_aa4_release_approver_authority_1.0.0.candidate.json"
             ),
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=3,
        spec_phrase="evidence acquisition contract",
        discovery=ComponentDeclaration(
            spec_item=3,
            spec_phrase="evidence acquisition contract",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="acquire_governed_evidence"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_real_evidence.py",),
            folded_into=None,
            notes="Anchored to acquire_governed_evidence, unique to aa4_real_evidence.py.",
        ),
        governing_authority_path="schemas/aa4_one_run_authorization.json",
        reuse_context_relevant=True,
        design_value_only=True,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_real_evidence.py",
             "role": "evidence"},
            {"kind": "artifact_path", "ref": "schemas/aa4_one_run_authorization.json",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=4,
        spec_phrase="GitHub read-only client",
        discovery=ComponentDeclaration(
            spec_item=4,
            spec_phrase="GitHub read-only client",
            signature_kind="source_token",
            signature=Signature(
                token='["gh", *args]',
                # Self-exclusion (the same discipline demo0_component_discovery.py's own
                # _python_files applies to itself): this module's own source necessarily
                # contains the literal search token above, since it is the Signature argument
                # naming it. Without this exclusion the search matches this file too, exactly
                # as demo0_component_discovery.py's docstring records happening to component 9
                # before its own self-exclusion existed.
                exclude_paths=("src/hayes_verify/demo0_component_reuse_matrix.py",),
            ),
            cardinality="set",
            declared_paths=(
                "src/hayes_verify/evaluator_families/github_branch_policy.py",
                "src/hayes_verify/evaluator_families/github_security_monitoring.py",
                "src/hayes_verify/pilots/github_collectors.py",
            ),
            folded_into=None,
            notes=(
                "The only three gh-CLI shells in the tree (D18-03's live case). Default "
                "token_dirs=('src/hayes_verify',) already reaches both subpackages -- never "
                "narrowed."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path",
             "ref": "src/hayes_verify/pilots/github_collectors.py", "role": "evidence"},
            {"kind": "artifact_path",
             "ref": "src/hayes_verify/evaluator_families/github_branch_policy.py",
             "role": "evidence"},
            {"kind": "artifact_path",
             "ref": "src/hayes_verify/evaluator_families/github_security_monitoring.py",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=5,
        spec_phrase="GitHub App launcher",
        discovery=ComponentDeclaration(
            spec_item=5,
            spec_phrase="GitHub App launcher",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="build_github_app_binding"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_github_app_launcher.py",),
            folded_into=None,
            notes="Anchored to build_github_app_binding, unique to this module.",
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=True,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_github_app_launcher.py",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=6,
        spec_phrase="typed evidence sources",
        discovery=ComponentDeclaration(
            spec_item=6,
            spec_phrase="typed evidence sources",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="FixtureEvidenceSource"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_fixture_evidence_provider.py",),
            folded_into=None,
            notes=(
                "Anchored to FixtureEvidenceSource, one of several typed source classes this "
                "module defines (FixtureEvidenceSource, GovernedProvenanceSource, "
                "CommittedAuthorizationSource, FixtureAuthorizationSource)."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=True,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path",
             "ref": "src/hayes_verify/aa4_fixture_evidence_provider.py", "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=7,
        spec_phrase="frozen local Git-object evidence",
        discovery=ComponentDeclaration(
            spec_item=7,
            spec_phrase="frozen local Git-object evidence",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="GitObjectSnapshotProvider"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_git_object_provider.py",),
            folded_into=None,
            notes="Anchored to GitObjectSnapshotProvider, unique to this module.",
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=True,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_git_object_provider.py",
             "role": "evidence"},
        ),
        notes=(
            "D18-08: the hardened git-reader pattern was copied and scoped three times "
            "(aa4_git_object_provider.py -> stream_git_object_provider.py -> "
            "demo0_git_reader.py); copy-and-scope is not supersession, so no component is "
            "superseded."
        ),
    ),
    ReuseComponentDeclaration(
        spec_item=8,
        spec_phrase="runtime binding",
        discovery=ComponentDeclaration(
            spec_item=8,
            spec_phrase="runtime binding",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="build_ctrl039_runtime_binding"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_live_runtime.py",),
            folded_into=None,
            notes=(
                "Anchored to build_ctrl039_runtime_binding, distinct from target binding's "
                "reconstruct_frozen_target_binding -- both land on aa4_live_runtime.py (D18-02)."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_live_runtime.py",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=9,
        spec_phrase="governed result contract",
        discovery=ComponentDeclaration(
            spec_item=9,
            spec_phrase="governed result contract",
            signature_kind="schema_id",
            signature=Signature(
                schema_id="https://hayes-verify.local/schemas/aa4_governed_result.schema.json",
                schema_dirs=("schemas", "contracts/schemas"),
            ),
            cardinality="one",
            declared_paths=("schemas/aa4_governed_result.schema.json",),
            folded_into=None,
            notes="Anchored to the schema's own $id, unique to this file.",
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "schemas/aa4_governed_result.schema.json",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=10,
        spec_phrase="one-run authorization",
        discovery=ComponentDeclaration(
            spec_item=10,
            spec_phrase="one-run authorization",
            signature_kind="schema_id",
            signature=Signature(
                schema_id=(
                    "https://hayes-verify.local/schemas/aa4_one_run_authorization.schema.json"
                ),
                schema_dirs=("schemas", "contracts/schemas"),
            ),
            cardinality="one",
            declared_paths=("schemas/aa4_one_run_authorization.schema.json",),
            folded_into=None,
            notes="Anchored to the schema's own $id, unique to this file.",
        ),
        governing_authority_path="schemas/aa4_one_run_authorization.json",
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "schemas/aa4_one_run_authorization.schema.json",
             "role": "evidence"},
            {"kind": "artifact_path", "ref": "schemas/aa4_one_run_authorization.json",
             "role": "evidence"},
        ),
        notes=(
            "governing_authority_path is the instance record itself: AA4-BLUTO-ONE-RUN-002 is "
            "expired with granted_to null, read from the file rather than asserted (D18-07)."
        ),
    ),
    ReuseComponentDeclaration(
        spec_item=11,
        spec_phrase="run-consumption semantics",
        discovery=ComponentDeclaration(
            spec_item=11,
            spec_phrase="run-consumption semantics",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="classify_upstream_envelope"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_run_orchestration.py",),
            folded_into=None,
            notes="Anchored to classify_upstream_envelope, unique to this module.",
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=True,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_run_orchestration.py",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=12,
        spec_phrase="blocked-run persistence",
        discovery=ComponentDeclaration(
            spec_item=12,
            spec_phrase="blocked-run persistence",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="SealedRecordValidator"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_run_record_sink.py",),
            folded_into=None,
            notes=(
                "Anchored to SealedRecordValidator (the sealed-record writer side), distinct "
                "from evidence/result persistence's record_sha256 -- both land on "
                "aa4_run_record_sink.py (D18-02)."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_run_record_sink.py",
             "role": "evidence"},
            {"kind": "artifact_path", "ref": "schemas/aa4_sealed_run_record.schema.json",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
    ReuseComponentDeclaration(
        spec_item=13,
        spec_phrase="live evaluator",
        discovery=ComponentDeclaration(
            spec_item=13,
            spec_phrase="live evaluator",
            signature_kind="module_symbol",
            signature=Signature(
                broad_filename_glob=f"*{_ROW_THIRTEEN_SEARCH_TOKEN}*",
                content_tokens=(_ROW_THIRTEEN_SEARCH_TOKEN,),
                scoped_content_glob="aa4_*.py",
                scoped_content_token="evaluator",
            ),
            cardinality="one",
            # Deliberately empty: this phase does not know, and does not guess, what filename a
            # not-yet-built module would carry -- naming a candidate filename here would also
            # reintroduce the very content token this row's signature exists to avoid spelling
            # out. Discovery reports ABSENT from the broad glob/content search alone.
            declared_paths=(),
            folded_into=None,
            notes=(
                "Reproduces Phase 15 component 9's search (demo0_component_discovery.py) "
                "without placing its literal content token in this file -- the token is built "
                "from two fragments at module load time and bound to _ROW_THIRTEEN_SEARCH_TOKEN "
                "(plan 18-01). This split exists to keep Phase 15 component 9 at absent."
            ),
        ),
        governing_authority_path="schemas/aa4_one_run_authorization.json",
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "schemas/aa4_one_run_authorization.json",
             "role": "evidence"},
        ),
        notes=(
            "Genuinely absent (Phase 15, 15-COMPONENT-INVENTORY.md section 1, four independent "
            "legs). A concept with no carrier at all is gated on the same one-run authorization "
            "every live AA4 capability needs -- expired, granted_to null -- rather than left to "
            "reach D18-07's no-carrier refusal arm on a row this phase already knows is absent. "
            "No component is superseded (D18-08)."
        ),
    ),
    ReuseComponentDeclaration(
        spec_item=14,
        spec_phrase="evidence/result persistence",
        discovery=ComponentDeclaration(
            spec_item=14,
            spec_phrase="evidence/result persistence",
            signature_kind="module_symbol",
            signature=Signature(defines_symbol="record_sha256"),
            cardinality="one",
            declared_paths=("src/hayes_verify/aa4_run_record_sink.py",),
            folded_into=None,
            notes=(
                "Anchored to record_sha256 (the serializer/digest side), distinct from "
                "blocked-run persistence's SealedRecordValidator -- both land on "
                "aa4_run_record_sink.py (D18-02)."
            ),
        ),
        governing_authority_path=None,
        reuse_context_relevant=True,
        design_value_only=False,
        superseded_by=None,
        citations=(
            {"kind": "artifact_path", "ref": "src/hayes_verify/aa4_run_record_sink.py",
             "role": "evidence"},
        ),
        notes="No component is superseded (D18-08).",
    ),
)

assert len(DECLARED_REUSE_COMPONENTS) == 14, (
    f"DECLARED_REUSE_COMPONENTS lost or gained an entry -- found "
    f"{len(DECLARED_REUSE_COMPONENTS)}, expected exactly 14 (spec section 9's own count, D18-04)"
)
assert tuple(d.spec_item for d in DECLARED_REUSE_COMPONENTS) == tuple(range(1, 15)), (
    "DECLARED_REUSE_COMPONENTS' spec_item values are not exactly 1..14 in order"
)


# ---------------------------------------------------------------------------------------------
# C. Discovery and per-row facts.
# ---------------------------------------------------------------------------------------------


def discover_reuse_components(*, repository_root: Path) -> dict:
    """Maps each of the fourteen declarations through `discover_component` independently, in
    `spec_item` order. Never compares a declaration to its own first discovery run (that would
    prove nothing) -- each declaration's `declared_paths` was typed out by hand above."""
    components = [
        discover_component(declaration.discovery, repository_root=repository_root)
        for declaration in DECLARED_REUSE_COMPONENTS
    ]
    return {"components": components}


def _classify_path(path: str, *, repository_root: Path) -> dict:
    git_state = path_git_state(path, repository_root=repository_root)
    return classify_from_git_state(path, git_state)


def _classified_citation(ref: str, *, kind: str, role: str, repository_root: Path) -> dict:
    """`{"kind", "ref", "role", "classification", "authority_admitted"}`. Raises Refused when
    `kind`/`role` are outside their tuples or `ref` fails its kind's own pattern. D18-14: any
    classification may be carried -- the classification field is mandatory, never omitted."""
    if kind not in CITATION_KINDS:
        raise ComponentReuseMatrixRefusedError(
            f"citation kind {kind!r} is not one of {CITATION_KINDS}"
        )
    if role not in CITATION_ROLES:
        raise ComponentReuseMatrixRefusedError(
            f"citation role {role!r} is not one of {CITATION_ROLES}"
        )

    if kind == "test":
        if re.match(TEST_CITATION_PATTERN, ref) is None:
            raise ComponentReuseMatrixRefusedError(
                f"test citation ref {ref!r} does not match {TEST_CITATION_PATTERN!r}"
            )
        classify_target = ref.split("::", 1)[0]
    elif kind == "source_line":
        if re.match(SOURCE_LINE_CITATION_PATTERN, ref) is None:
            raise ComponentReuseMatrixRefusedError(
                f"source_line citation ref {ref!r} does not match "
                f"{SOURCE_LINE_CITATION_PATTERN!r}"
            )
        classify_target = ref.split(":", 1)[0]
    else:
        if re.match(ARTIFACT_PATH_CITATION_PATTERN, ref) is None:
            raise ComponentReuseMatrixRefusedError(
                f"artifact_path citation ref {ref!r} does not match "
                f"{ARTIFACT_PATH_CITATION_PATTERN!r}"
            )
        classify_target = ref

    classification_info = _classify_path(classify_target, repository_root=repository_root)
    classification = classification_info["classification"]
    admission = eligibility_authority_admission(classification, source_path=classify_target)
    return {
        "kind": kind,
        "ref": ref,
        "role": role,
        "classification": classification,
        "authority_admitted": bool(admission["admitted"]),
    }


def frozen_binding_facts(path: str, *, repository_root: Path) -> tuple[dict, ...]:
    """Decodes `path` as UTF-8 and returns one sorted `{"token", "line"}` record per
    `FROZEN_TARGET_TOKENS` occurrence. A binary, undecodable, or unreadable carrier returns an
    empty tuple rather than raising -- absence of a measurable binding is not itself a binding."""
    full_path = repository_root / path
    try:
        text = full_path.read_text(encoding="utf-8")
    except (OSError, ValueError):
        return ()

    facts: list[dict] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for token in FROZEN_TARGET_TOKENS:
            if token in line:
                facts.append({"token": token, "line": line_number})
    return tuple(sorted(facts, key=lambda fact: (fact["token"], fact["line"])))


def carrier_facts(
    discovered_paths: tuple[str, ...] | list[str], *, repository_root: Path
) -> tuple[dict, ...]:
    """Closes CR-02: returns one `{"path", "classification", "authority_admitted",
    "aa4_governed_surface"}` dict per discovered path, sorted by `path` -- every declared carrier
    of a `cardinality="set"` row is made visible here, never only `discovered_paths[0]`."""
    facts: list[dict] = []
    for path in sorted(discovered_paths):
        classification_info = _classify_path(path, repository_root=repository_root)
        classification = classification_info["classification"]
        admission = eligibility_authority_admission(classification, source_path=path)
        facts.append(
            {
                "path": path,
                "classification": classification,
                "authority_admitted": bool(admission["admitted"]),
                "aa4_governed_surface": path.startswith(AA4_SURFACE_PREFIXES),
            }
        )
    return tuple(facts)


def frozen_binding_facts_over_set(
    discovered_paths: tuple[str, ...] | list[str], *, repository_root: Path
) -> tuple[dict, ...]:
    """Closes CR-02: the union of `frozen_binding_facts` over every discovered path, each fact
    extended with its own `"path"`, sorted by `(path, token, line)`. Calls the module-global
    `frozen_binding_facts` by its bare name so the name resolves through the module globals on
    every call -- mutant `M18-13` swaps exactly that global and must keep biting through this
    union."""
    facts: list[dict] = []
    for path in discovered_paths:
        for fact in frozen_binding_facts(path, repository_root=repository_root):
            facts.append({**fact, "path": path})
    return tuple(sorted(facts, key=lambda fact: (fact["path"], fact["token"], fact["line"])))


def aggregate_carrier_inputs(facts: tuple[dict, ...], frozen_facts: tuple[dict, ...]) -> dict:
    """Closes CR-02: a pure function of its two arguments (no filesystem or git access) computing
    the four governance aggregates over an entire declared carrier set. `carrier_authority_admitted`
    is the conjunction over `facts` (vacuously `True` with no carrier); `aa4_governed_surface` is
    the disjunction; `hard_bound_to_frozen_target` is `True` when `frozen_facts` is non-empty, from
    any carrier; `carrier_classification` is the classification of the first carrier, in sorted
    `path` order, whose `authority_admitted` is `False` -- or the first carrier's classification if
    every carrier is admitted, or `None` with no carrier at all."""
    if not facts:
        return {
            "carrier_classification": None,
            "carrier_authority_admitted": True,
            "aa4_governed_surface": False,
            "hard_bound_to_frozen_target": bool(frozen_facts),
        }
    ordered = sorted(facts, key=lambda fact: fact["path"])
    carrier_authority_admitted = all(fact["authority_admitted"] for fact in ordered)
    aa4_governed_surface = any(fact["aa4_governed_surface"] for fact in ordered)
    hard_bound_to_frozen_target = bool(frozen_facts)
    non_admitted = [fact for fact in ordered if not fact["authority_admitted"]]
    carrier_classification = (
        non_admitted[0]["classification"] if non_admitted else ordered[0]["classification"]
    )
    return {
        "carrier_classification": carrier_classification,
        "carrier_authority_admitted": carrier_authority_admitted,
        "aa4_governed_surface": aa4_governed_surface,
        "hard_bound_to_frozen_target": hard_bound_to_frozen_target,
    }


def _governing_authority_admitted(path: str | None, *, repository_root: Path) -> bool:
    """`True` when `path` is `None` (no separate governing authority declared -- vacuous pass).
    Otherwise the path's own classification must be admitted authority, AND -- when the path
    parses as a JSON object carrying both `status` and `granted_to` keys -- `status` must equal
    `"active"` and `granted_to` must not be `None`, read from the file rather than asserted
    (D18-07: this is what makes AA4-BLUTO-ONE-RUN-002's expiry and null `granted_to` actually
    block, rather than only its git-tracked-and-clean PUBLISHED classification)."""
    if path is None:
        return True

    classification_info = _classify_path(path, repository_root=repository_root)
    admission = eligibility_authority_admission(
        classification_info["classification"], source_path=path
    )
    if not admission["admitted"]:
        return False

    try:
        parsed = json.loads((repository_root / path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return True

    is_authorization_record = (
        isinstance(parsed, dict) and "status" in parsed and "granted_to" in parsed
    )
    return not (
        is_authorization_record
        and (parsed.get("status") != "active" or parsed.get("granted_to") is None)
    )


def row_inputs(
    declaration: ReuseComponentDeclaration, discovery_row: dict, *, repository_root: Path
) -> dict:
    """Assembles D18-07's predicate inputs. Every input is derived except `reuse_context_relevant`
    and `design_value_only`, which are the two irreducibly-declared readings (D18-06's judgement of
    what an artifact's value actually is).

    `carrier_path` is retained only as the representative anchor for
    `derive_component_reuse_state`'s no-carrier refusal arm (D18-07 arm 4) -- no governance value
    is derived from it. Closes CR-02: every governance-relevant fact (`carrier_classification`,
    `carrier_authority_admitted`, `aa4_governed_surface`, `hard_bound_to_frozen_target`) is derived
    from every declared carrier via `carrier_facts`/`frozen_binding_facts_over_set`/
    `aggregate_carrier_inputs`, never from `discovered_paths[0]` alone."""
    discovered_paths = discovery_row["discovered_paths"]
    carrier_path = discovered_paths[0] if discovered_paths else None

    facts = carrier_facts(discovered_paths, repository_root=repository_root)
    frozen = frozen_binding_facts_over_set(discovered_paths, repository_root=repository_root)
    aggregated = aggregate_carrier_inputs(facts, frozen)

    governing_authority_admitted = _governing_authority_admitted(
        declaration.governing_authority_path, repository_root=repository_root
    )

    if declaration.superseded_by is None:
        superseded_by_admitted = None
    else:
        superseded_by_admitted = _governing_authority_admitted(
            declaration.superseded_by, repository_root=repository_root
        )

    return {
        "discovery_status": discovery_row["status"],
        "carrier_path": carrier_path,
        "carrier_facts": facts,
        "aa4_governed_surface": aggregated["aa4_governed_surface"],
        "carrier_classification": aggregated["carrier_classification"],
        "carrier_authority_admitted": aggregated["carrier_authority_admitted"],
        "governing_authority_admitted": governing_authority_admitted,
        "superseded_by": declaration.superseded_by,
        "superseded_by_admitted": superseded_by_admitted,
        "hard_bound_to_frozen_target": aggregated["hard_bound_to_frozen_target"],
        "reuse_context_relevant": declaration.reuse_context_relevant,
        "design_value_only": declaration.design_value_only,
    }


# ---------------------------------------------------------------------------------------------
# D. The derived predicate (D18-06, D18-07, D18-08).
# ---------------------------------------------------------------------------------------------


def derive_component_reuse_state(inputs: dict) -> dict:
    """Evaluates `PRECEDENCE_ARMS` top to bottom, first match wins. Never assigns a literal
    outside this function -- every caller reads its return value."""
    superseded_by = inputs.get("superseded_by")
    if superseded_by is not None:
        if inputs.get("superseded_by_admitted"):
            return {
                "classification": SUPERSEDED,
                "arm": SUPERSEDED_BY_PUBLISHED,
                "rationale": f"superseded_by={superseded_by!r} classifies admitted authority",
            }
        raise ComponentReuseMatrixRefusedError(
            f"superseded_by={superseded_by!r} is not admitted authority -- a CANDIDATE or "
            "UNRESOLVED source can never supersede a published artifact (D18-08)"
        )

    if not inputs["carrier_authority_admitted"] or not inputs["governing_authority_admitted"]:
        return {
            "classification": BLOCKED_PENDING_AUTHORITY,
            "arm": AUTHORITY_BLOCKED,
            "rationale": (
                f"carrier_authority_admitted={inputs['carrier_authority_admitted']!r}, "
                f"governing_authority_admitted={inputs['governing_authority_admitted']!r} -- a "
                "component nobody may lawfully use outranks any favourable technical state"
            ),
        }

    if not inputs["reuse_context_relevant"]:
        return {
            "classification": NOT_RELEVANT_TO_DEMO,
            "arm": OUTSIDE_REUSE_CONTEXT,
            "rationale": "reuse_context_relevant is False",
        }

    if (
        inputs["discovery_status"] in (ABSENT, UNRESOLVED, SIGNATURE_AMBIGUOUS)
        or inputs["carrier_path"] is None
    ):
        raise ComponentReuseMatrixRefusedError(
            f"discovery_status={inputs['discovery_status']!r} with carrier_path="
            f"{inputs['carrier_path']!r} -- none of the six states is derivable for a concept "
            "with no carrier and no authority blocker (D18-07 arm 4; spec section 17 forbids "
            "choosing one)"
        )

    if inputs["design_value_only"]:
        return {
            "classification": REFERENCE_PATTERN_ONLY,
            "arm": DESIGN_VALUE_ONLY,
            "rationale": "design_value_only is True -- the artifact's value is its design",
        }

    if inputs["hard_bound_to_frozen_target"]:
        return {
            "classification": GENERALIZE,
            "arm": HARD_BOUND_TO_FROZEN_TARGET,
            "rationale": "hard_bound_to_frozen_target is True (a FROZEN_TARGET_TOKENS hit)",
        }

    return {
        "classification": REUSE_AS_IS,
        "arm": UNMODIFIED_AGAINST_NON_AA4_TARGET,
        "rationale": (
            "no authority block, reuse-context relevant, a real carrier, not design-value-only, "
            "not hard-bound to the frozen target"
        ),
    }


# ---------------------------------------------------------------------------------------------
# E. Assembly, validation and the writer.
# ---------------------------------------------------------------------------------------------


def build_component_reuse_matrix(*, repository_root: Path) -> dict:
    discovery_result = discover_reuse_components(repository_root=repository_root)
    discovery_by_item = {row["spec_item"]: row for row in discovery_result["components"]}

    components: list[dict] = []
    for declaration in DECLARED_REUSE_COMPONENTS:
        discovery_row = discovery_by_item[declaration.spec_item]
        inputs = row_inputs(declaration, discovery_row, repository_root=repository_root)
        derived = derive_component_reuse_state(inputs)

        citations = sorted(
            (
                _classified_citation(
                    citation["ref"],
                    kind=citation["kind"],
                    role=citation["role"],
                    repository_root=repository_root,
                )
                for citation in declaration.citations
            ),
            key=lambda citation: (citation["role"], citation["kind"], citation["ref"]),
        )
        if not citations:
            raise ComponentReuseMatrixRefusedError(
                f"spec_item {declaration.spec_item} ({declaration.spec_phrase}) carries no "
                "citations -- a classification with no cited evidence is not permitted (REUSE-01)"
            )

        frozen_facts = frozen_binding_facts_over_set(
            discovery_row["discovered_paths"], repository_root=repository_root
        )

        components.append(
            {
                "spec_item": declaration.spec_item,
                "spec_phrase": declaration.spec_phrase,
                "discovery_status": discovery_row["status"],
                "declared_paths": list(discovery_row["declared_paths"]),
                "discovered_paths": sorted(discovery_row["discovered_paths"]),
                "search_error": discovery_row["search_error"],
                "aa4_governed_surface": inputs["aa4_governed_surface"],
                "carrier_classification": inputs["carrier_classification"],
                "carrier_authority_admitted": inputs["carrier_authority_admitted"],
                "governing_authority_admitted": inputs["governing_authority_admitted"],
                "carrier_facts": [dict(fact) for fact in inputs["carrier_facts"]],
                "frozen_binding_facts": [dict(fact) for fact in frozen_facts],
                "superseded_by": declaration.superseded_by,
                "superseded_by_admitted": inputs["superseded_by_admitted"],
                "reuse_context_relevant": inputs["reuse_context_relevant"],
                "design_value_only": inputs["design_value_only"],
                "classification": derived["classification"],
                "precedence_arm": derived["arm"],
                "rationale": derived["rationale"],
                "citations": citations,
                "notes": declaration.notes,
            }
        )

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_by": MODULE_DOTTED_NAME,
        "reuse_context": {
            "statement": REUSE_CONTEXT["statement"],
            "journey_steps": list(REUSE_CONTEXT["journey_steps"]),
            "consequence": REUSE_CONTEXT["consequence"],
        },
        "section_nine_at_minimum_reconciliation": dict(SECTION_NINE_AT_MINIMUM_RECONCILIATION),
        "state_vocabulary": list(REUSE_STATES),
        "precedence_arms": list(PRECEDENCE_ARMS),
        "component_count": len(components),
        "components": components,
    }


def _semantic_contradictions(record: dict) -> list[str]:
    """Runs entirely off `record`'s own data -- never re-reads the tree. One string per
    contradiction found."""
    problems: list[str] = []
    components = record.get("components") or []

    if record.get("component_count") != len(components):
        problems.append("component_count does not equal len(components)")

    spec_items = [component.get("spec_item") for component in components]
    if spec_items != list(range(1, 15)):
        problems.append(f"spec_item sequence is not exactly 1..14: {spec_items!r}")

    phrases = [component.get("spec_phrase") for component in components]
    if len(set(phrases)) != len(phrases):
        problems.append("duplicate spec_phrase across components")

    for component in components:
        spec_item = component.get("spec_item")
        classification = component.get("classification")
        arm = component.get("precedence_arm")

        if classification not in REUSE_STATES:
            problems.append(
                f"spec_item {spec_item}: classification {classification!r} outside REUSE_STATES"
            )
        if arm not in PRECEDENCE_ARMS:
            problems.append(
                f"spec_item {spec_item}: precedence_arm {arm!r} outside PRECEDENCE_ARMS"
            )

        citations = component.get("citations") or []
        for citation in citations:
            if "classification" not in citation:
                problems.append(
                    f"spec_item {spec_item}: a citation is missing its classification field"
                )

        discovered_paths = component.get("discovered_paths") or []
        carrier_path = discovered_paths[0] if discovered_paths else None
        carrier_facts_list = component.get("carrier_facts") or []
        frozen_facts = component.get("frozen_binding_facts") or []
        # CR-02: re-derive the two set-aggregated scalars from the row's own recorded
        # carrier_facts, never trust the stored scalar itself -- that is exactly what makes this
        # a contradiction CHECK rather than a re-assertion of the same possibly-wrong value.
        recomputed_carrier_authority_admitted = (
            all(fact.get("authority_admitted") for fact in carrier_facts_list)
            if carrier_facts_list
            else True
        )
        recomputed_aa4_governed_surface = any(
            fact.get("aa4_governed_surface") for fact in carrier_facts_list
        )
        # GC-WR-01: re-derive carrier_classification too, mirroring aggregate_carrier_inputs's
        # own rule exactly (lines 809-816 above) -- the first non-admitted carrier's
        # classification in sorted path order, else the first carrier's classification, else
        # None with no carrier at all. Previously only the two aggregates above were re-checked,
        # leaving this field free to drift from its own recorded carrier_facts undetected.
        ordered_carrier_facts = sorted(
            carrier_facts_list, key=lambda fact: fact.get("path") or ""
        )
        non_admitted_carrier_facts = [
            fact for fact in ordered_carrier_facts if not fact.get("authority_admitted")
        ]
        recomputed_carrier_classification = (
            non_admitted_carrier_facts[0].get("classification")
            if non_admitted_carrier_facts
            else (
                ordered_carrier_facts[0].get("classification")
                if ordered_carrier_facts
                else None
            )
        )
        recompute_inputs = {
            "discovery_status": component.get("discovery_status"),
            "carrier_path": carrier_path,
            "carrier_authority_admitted": recomputed_carrier_authority_admitted,
            "governing_authority_admitted": component.get("governing_authority_admitted"),
            "superseded_by": component.get("superseded_by"),
            "superseded_by_admitted": component.get("superseded_by_admitted"),
            "reuse_context_relevant": component.get("reuse_context_relevant"),
            "design_value_only": component.get("design_value_only"),
            "hard_bound_to_frozen_target": bool(frozen_facts),
        }
        try:
            recomputed = derive_component_reuse_state(recompute_inputs)
        except ComponentReuseMatrixRefusedError as exc:
            problems.append(f"spec_item {spec_item}: re-derivation refused -- {exc}")
            continue
        if recomputed["classification"] != classification or recomputed["arm"] != arm:
            problems.append(
                f"spec_item {spec_item}: stored classification/arm "
                f"({classification!r}/{arm!r}) differs from re-derivation "
                f"({recomputed['classification']!r}/{recomputed['arm']!r})"
            )

        if classification == SUPERSEDED:
            superseded_by = component.get("superseded_by")
            matching = [c for c in citations if c.get("ref") == superseded_by]
            if not any(c.get("authority_admitted") for c in matching):
                problems.append(
                    f"spec_item {spec_item}: SUPERSEDED row's superseded_by citation is not "
                    "admitted"
                )

        if component.get("carrier_authority_admitted") != recomputed_carrier_authority_admitted:
            problems.append(
                f"spec_item {spec_item}: carrier_authority_admitted "
                f"{component.get('carrier_authority_admitted')!r} does not equal the conjunction "
                f"over carrier_facts ({recomputed_carrier_authority_admitted!r})"
            )
        if component.get("aa4_governed_surface") != recomputed_aa4_governed_surface:
            problems.append(
                f"spec_item {spec_item}: aa4_governed_surface "
                f"{component.get('aa4_governed_surface')!r} does not equal the disjunction over "
                f"carrier_facts ({recomputed_aa4_governed_surface!r})"
            )
        if component.get("carrier_classification") != recomputed_carrier_classification:
            problems.append(
                f"spec_item {spec_item}: carrier_classification "
                f"{component.get('carrier_classification')!r} does not equal the aggregation "
                f"rule applied to carrier_facts ({recomputed_carrier_classification!r})"
            )
        carrier_fact_paths = [fact.get("path") for fact in carrier_facts_list]
        if carrier_fact_paths != sorted(discovered_paths):
            problems.append(
                f"spec_item {spec_item}: carrier_facts paths {carrier_fact_paths!r} do not equal "
                f"sorted(discovered_paths) {sorted(discovered_paths)!r}"
            )
        for fact in frozen_facts:
            if fact.get("path") not in discovered_paths:
                problems.append(
                    f"spec_item {spec_item}: frozen_binding_facts entry {fact!r} names a path "
                    "not in discovered_paths"
                )

    return problems


def write_component_reuse_matrix(record: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure -- the three-guard shape every writer in this module
    family uses (copied verbatim from `demo0_external_target_criteria.write_external_target_
    criteria`)."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ComponentReuseMatrixInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise ComponentReuseMatrixInvalidError(contradictions[0])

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
# CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Builds and writes the component reuse matrix artifact to `--output` (default
    `DEFAULT_OUTPUT_PATH`). Returns `EXIT_MATRIX_REFUSED` (6) on a refused precondition,
    `EXIT_MATRIX_INVALID` (3) on schema/semantic failure, else 0. Reproduction (never a bare
    `python`, T-1-28) is always via
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_component_reuse_matrix`."""
    parser = argparse.ArgumentParser(
        description="Build the AA4 component reuse matrix artifact (REUSE-01)."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Component reuse matrix output path (default: DEFAULT_OUTPUT_PATH).",
    )
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH

    try:
        record = build_component_reuse_matrix(repository_root=_REPOSITORY_ROOT)
    except ComponentReuseMatrixRefusedError as exc:
        print(f"ComponentReuseMatrixRefusedError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_REFUSED
    try:
        write_component_reuse_matrix(record, output_path=output_path)
    except ComponentReuseMatrixInvalidError as exc:
        print(f"ComponentReuseMatrixInvalidError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
