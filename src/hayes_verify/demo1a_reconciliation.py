"""Builds the DEMO-1A read-only reconciliation record for public `origin/main` (RECON-01).

**What it builds.** One row for every path the net tree diff
`c10105fd7f..ee9aa25545` adds or modifies -- 289 of them, sorted by path as a case-sensitive POSIX
string (D20-01, D20-02). Each row carries the change kind, the origin blob, this branch's blob
where the path is tracked, a derived presence class (D20-03, D20-17), a group label derived from a
tracked data file, a derived authority basis with the artifact's own status text recorded verbatim
and labelled non-authoritative (D20-05), and -- where a judgement slice judges it -- a judged
technical state whose final state is computed by `derive_final_state` and by nothing else.

**What it never does.**

- It never writes anywhere but its own output path, and it writes that through a temporary file
  plus `os.replace`.
- It never reads a working-tree file at a population path as classification input. 48 of the 289
  paths have untracked Wave 2D twins on disk, 10 of them with different content, and
  `aa4_live_runtime.py` is 52 lines on `origin/main` and 809 lines here. Every classified byte
  comes from `ee9aa25545:<path>` through `demo1a_git_reader`'s `cat-file` (D20-08).
- It never hashes, digests, copies or persists anything about an untracked twin. A twin's bytes
  are compared in memory, once, to decide one enum value, and are then discarded; `branch_blob` is
  null for every untracked row (D20-08, D20-17).
- It never modifies, moves, stages or deletes any working-tree file (T-1-11).
- It imports no network module, and it reaches `subprocess` only through
  `hayes_verify.demo1a_git_reader` -- it imports `subprocess` nowhere itself (D20-14).
- It records no developer review. `judgement_review_state` is a schema const reading
  `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`, and no code path can write anything else.
- It never re-opens or re-states DEMO-0. `build_demo0_scope_limitation` copies two component
  statuses out of DEMO-0's own committed authority record and places each beside the origin/main
  counterpart this record classifies, so the disclosure is about coverage rather than about
  DEMO-0's findings; `disclosure_statement_problems` refuses a statement that reads as anything
  else, and `describes` and `acceptance_reopened` are schema consts (start ruling Q8, D20-16).
- It never accepts a judgement its own origin blob contradicts, a citation that does not resolve,
  or a text claiming a ruling nobody gave. `judgement_consistency_refusals` refuses a `reuse`
  judgement of a `.py` blob carrying a first-party or `subprocess` import (D20-04, D20-11),
  `citation_resolution_problems` re-reads every cited `commit:path` and compares blobs, and
  `ruling_claim_hits` sweeps all five places this record carries agent-authored prose -- every
  rationale, every authority dependency reason, and all three authored narrative statements
  (`read_only_proof.statement`, `capability_figures.statement`,
  `demo0_scope_limitation.statement`) -- all three before the writer puts anything on disk.
  Alongside it, `narrative_disclaimer_problems` requires each of those three statements to say in
  its own words that it is agent-authored and that no developer review has taken place, so a
  statement cannot go quiet about its authorship merely by deleting a sentence (T-20-19).

**The presence class is decided by normalised comparison, not by raw bytes (D20-17).** This
repository runs `core.autocrlf=true`, so an untracked twin checked out from identical content has
CRLF line endings on disk while its committed blob has LF. A raw comparison mislabels 24 of the 48
untracked rows (14 same / 34 diff instead of 38 / 10). `normalise_line_endings` is applied to the
working bytes before they are compared with the origin blob's bytes, which is the developer's
ruling of 2026-09-15 and reproduces the measured counts exactly.

**Reproduction.** `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation`, or
`--summary-only` to build and check without writing. Never a bare `python` (T-1-28): a sibling
worktree shadows `hayes_verify` on the system interpreter.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo1a_adoption_manifest import (
    ADOPTION_ENFORCING_TESTS,
    MANIFEST_RELATIVE_PATH,
    check_adoption_provenance,
    load_manifest,
)
from hayes_verify.demo1a_git_reader import (
    diff_tree_blobs,
    read_blob_bytes,
    repository_root_confirmed,
    walk_blobs,
)
from hayes_verify.demo1a_readonly_proof import (
    LAYER_COVERAGE,
    UNPROVABLE_BY_THESE_LAYERS,
    build_read_only_proof,
)

# ---------------------------------------------------------------------------------------------
# A. Pins.
# ---------------------------------------------------------------------------------------------

# Public origin/main. Addressed by SHA everywhere, never by ref name: a fetch moves the ref, and
# D20-13 requires the read to be immutable against that (the ref pin itself is plan 20-03's).
ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
# The merge base of this branch and origin/main: the population's base side.
MERGE_BASE_COMMIT: Final[str] = "c10105fd7f86c09882089fe1b98e28a910d6f544"
# "This branch" for tracked-blob comparison, pinned so a later commit that touches no population
# path cannot move the record. Untracked twins are measured in the working tree at build time.
BRANCH_MEASUREMENT_COMMIT: Final[str] = "c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# WR-02: the group rules, the narrative and the judgements directory are the authored inputs a
# build reads; the record and the markdown are the outputs it writes. Both dicts are resolved from
# a *given* repository root rather than hardcoded against REPOSITORY_ROOT, so a build's authored
# text always comes from the same tree as the git objects `build_record` reads through
# `repository_root_confirmed` -- never one tree's objects paired with another tree's prose.
AUTHORED_INPUT_RELATIVE_PATHS: Final[dict[str, str]] = {
    "group_rules": "docs/demo1a/DEMO_1A_POPULATION_GROUPS.json",
    "narrative": "docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json",
    "judgements_dir": "docs/demo1a/judgements",
}
DEFAULT_OUTPUT_RELATIVE_PATHS: Final[dict[str, str]] = {
    "record": "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json",
    "markdown": "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md",
}


def authored_input_paths(repository_root: Path) -> dict[str, Path]:
    """The group rules, the narrative and the judgements directory, joined onto the given
    repository root. Equals the module constants below when `repository_root == REPOSITORY_ROOT`
    -- every build this repository takes -- because those constants are themselves defined as
    calls to this function (T-20-120)."""
    root = Path(repository_root)
    return {name: root / relative for name, relative in AUTHORED_INPUT_RELATIVE_PATHS.items()}


def default_output_paths(repository_root: Path) -> dict[str, Path]:
    """The record and markdown output paths, joined onto the given repository root. Same
    drift-proofing as `authored_input_paths`: `main`'s two output defaults are resolved through
    this function after `--repository-root` is parsed, never through the module constants
    directly."""
    root = Path(repository_root)
    return {name: root / relative for name, relative in DEFAULT_OUTPUT_RELATIVE_PATHS.items()}


_AUTHORED_INPUTS_HERE: Final[dict[str, Path]] = authored_input_paths(REPOSITORY_ROOT)
_DEFAULT_OUTPUTS_HERE: Final[dict[str, Path]] = default_output_paths(REPOSITORY_ROOT)

RECORD_PATH: Final[Path] = _DEFAULT_OUTPUTS_HERE["record"]
# The rendering Phase 21's contracts review actually reads. Written by the same command that
# writes the record, from the record's own bytes, so the two cannot be produced at different times
# from different inputs.
MARKDOWN_PATH: Final[Path] = _DEFAULT_OUTPUTS_HERE["markdown"]
MARKDOWN_RECORD_SOURCE: Final[str] = "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json"
JUDGEMENTS_DIR: Final[Path] = _AUTHORED_INPUTS_HERE["judgements_dir"]
GROUP_RULES_PATH: Final[Path] = _AUTHORED_INPUTS_HERE["group_rules"]
# Deliberately NOT resolved from `repository_root` (T-20-123): the two JSON schemas are a property
# of the shipped code, not of the tree being measured, so they stay resolved from this module
# wherever `repository_root` points. `demo1a_adoption_manifest`'s own schema path follows the same
# rule, unchanged by this plan.
SCHEMA_PATH: Final[Path] = (
    REPOSITORY_ROOT / "schemas" / "demo1a_reconciliation_record.schema.json"
)
NARRATIVE_PATH: Final[Path] = _AUTHORED_INPUTS_HERE["narrative"]

# The authored blocks this module will read. A slug the narrative carries but this tuple does not
# declare is refused rather than ignored: an unread block in a tracked narrative file reads to a
# human exactly like a disclosure that is in force.
DEMO0_SCOPE_NARRATIVE_SLUG: Final[str] = "demo0-scope-limitation"

NARRATIVE_BLOCK_SLUGS: Final[tuple[str, ...]] = (
    "capability-figures",
    DEMO0_SCOPE_NARRATIVE_SLUG,
    "read-only-proof-limits",
)

# A floor, not a target. An empty or one-line limits statement is how a disclosure stops
# disclosing anything while still being present in the record.
NARRATIVE_MINIMUM_LENGTH: Final[int] = 80

# The charter every rationale cites, read at the branch measurement commit.
CHARTER_SOURCE_PATH: Final[str] = ".planning/v4.0-MILESTONE-START-RULINGS.md"

PRESENCE_CLASSES: Final[tuple[str, ...]] = (
    "ABSENT",
    "TRACKED_DIFF",
    "TRACKED_SAME",
    "UNTRACKED_SAME",
    "UNTRACKED_DIFF",
)

# The four states a judgement may assign. The fifth is final-only: nobody judges a row blocked.
TECHNICAL_STATES: Final[tuple[str, ...]] = ("reuse", "adapt", "reference-only", "not-relevant")
BLOCKED_PENDING_AUTHORITY: Final[str] = "blocked-pending-authority"
FINAL_STATES: Final[tuple[str, ...]] = (*TECHNICAL_STATES, BLOCKED_PENDING_AUTHORITY)

NONE_BY_RULE: Final[str] = "NONE_BY_RULE"
AUTHORITY_BASES: Final[tuple[str, ...]] = (
    "AUTHORITY_CANDIDATE_RECORD",
    "ORIGIN_MAIN_AUTHORITY_RECORD",
    "BINDING_RECORD",
    "ORIGIN_MAIN_CERTIFICATION",
    "CANDIDATE_OR_DRAFT_REGISTRY",
    NONE_BY_RULE,
)

# Ordered, first match wins. Every path under contracts/authorities/ resolves
# ORIGIN_MAIN_AUTHORITY_RECORD whatever its own status text says: published on origin/main is not
# published on this branch, and an artifact's self-described status is never read as authority.
AUTHORITY_BASIS_RULES: Final[tuple[tuple[str, str], ...]] = (
    ("AUTHORITY_CANDIDATE_RECORD", "contracts/authority_candidates/"),
    ("ORIGIN_MAIN_AUTHORITY_RECORD", "contracts/authorities/"),
    ("BINDING_RECORD", "contracts/bindings/"),
    ("ORIGIN_MAIN_CERTIFICATION", "certifications/"),
)

REGISTRY_STATUS_FIELDS: Final[tuple[str, ...]] = ("status", "registry_state", "candidate_state")
CANDIDATE_MARKERS: Final[tuple[str, ...]] = ("CANDIDATE", "DRAFT")

# ---------------------------------------------------------------------------------------------
# The capability figures (D20-10). Paths, not figures: every number is read from the blob that
# carries it, and `test_no_capability_figure_is_typed_into_the_builder` walks this module with
# `ast` to assert that neither count nor the baseline version appears here as a literal.
# ---------------------------------------------------------------------------------------------

ONBOARDING_INVENTORY_PATH: Final[str] = (
    "generated/onboarding/new_repository_onboarding_capability_inventory.json"
)
DEMO0_SUMMARY_PATH: Final[str] = "generated/demo/demo_0_summary.json"

# The registry path is derived from the baseline version the inventory itself names, so a record
# built against a different baseline cites the registry that baseline actually used.
ORIGIN_REGISTRY_PATH_PREFIX: Final[str] = "registry/wave2d_evaluator_registry_v"

ONBOARDING_SUPPORT_DEFINITION: Final[str] = "ONBOARDING_INVENTORY_OWN_DEFINITION"
DEMO0_SUPPORT_DEFINITION: Final[str] = "DEMO_0_TEN_CONDITION_ELIGIBILITY"
ORIGIN_FIGURE_AUTHORITY: Final[str] = "NON_AUTHORITATIVE"

# The relationship is a const, and it is where the negation lives. The authored statement may not
# use a correction-worded stem at all -- not even to deny one -- because "this does not correct
# DEMO-0" still puts the two records in exactly that relation for anyone skimming the sentence.
CAPABILITY_RELATIONSHIP: Final[str] = "RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION"

ADOPTION_SET_EMPTY: Final[str] = "EMPTY_ENFORCED"
ADOPTION_SET_POPULATED: Final[str] = "POPULATED_VERIFIED"

CAPABILITY_FIGURES_PREMISE_CHANGED: Final[str] = "CAPABILITY_FIGURES_PREMISE_CHANGED"
CAPABILITY_STATEMENT_CORRECTION_WORDED: Final[str] = "CAPABILITY_STATEMENT_CORRECTION_WORDED"
CAPABILITY_STATEMENT_MISSING_PHRASE: Final[str] = "CAPABILITY_STATEMENT_MISSING_PHRASE"

# Stems rather than whole words, matched case-insensitively at a word start, so "corrects",
# "superseded" and "replacement" are each caught by one entry. Proven non-vacuous term by term by
# `tests/test_demo1a_capability_figures.py`'s
# `test_the_correction_guard_fires_on_an_injected_correction`.
CORRECTION_TERMS: Final[tuple[str, ...]] = (
    "correct",
    "supersed",
    "replac",
    "overrid",
    "overturn",
    "revis",
    "amend",
    "invalidat",
    "wrong",
    "mistak",
    "inaccura",
    "instead of",
    "update",
)
_CORRECTION_REGEXES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(r"\b" + re.escape(term), re.IGNORECASE) for term in CORRECTION_TERMS
)

# The guard is two-sided. A statement could avoid every stem above by saying nothing at all, so
# these are the phrases it must carry: the non-authority label and the difference in definition.
REQUIRED_CAPABILITY_PHRASES: Final[tuple[str, ...]] = (
    "non-authoritative",
    "different definition",
)

# ---------------------------------------------------------------------------------------------
# The DEMO-0 scope limitation (D20-16, start ruling Q8). DEMO-0 reconciled this branch's tree
# only, so two of its component statuses describe this branch while origin/main carries a
# counterpart for each. Nothing about either component is typed here: the statuses are read from
# DEMO-0's own committed authority record, and the counterparts are found among the rows by group
# and path shape. `tests/test_demo1a_demo0_byte_unchanged.py`'s
# `test_no_scope_status_is_typed_into_the_builder` walks this module with `ast` and asserts it
# carries neither status, neither spec phrase and neither counterpart path as a constant.
# ---------------------------------------------------------------------------------------------

DEMO0_AUTHORITY_RECORD_PATH: Final[str] = "generated/demo/demo_0_authority_record.json"

# The two components whose coverage is disclosed, by DEMO-0's own spec-item numbering.
DEMO0_SCOPE_SPEC_ITEMS: Final[tuple[int, ...]] = (3, 9)

# Where each component's origin/main counterpart is found among the rows: `(prefix, suffix)`,
# never a path. A literal naming either origin path would be this module asserting the answer it
# claims to have discovered, and exactly one row must match each rule.
#
# The group is deliberately NOT part of the match, and that is a correction. An earlier form of
# this rule also required `row["group"]`, which coupled a row's *identity* to a *derived* label --
# and D20-02 is explicit that a group is descriptive metadata that never replaces a row. Plan
# 20-02's mutant `M20-12` collapses `derive_group` to the default for every path; under it the
# group-bearing rule matched zero rows, this builder refused, and `build_record` raised before
# `killer_group_counts` could assert, so the mutant stopped being killed by its named control. A
# path is the artifact's own identity in the origin tree and no mutation of this module's
# derivations can move it. Pinned by
# `tests/test_demo1a_demo0_byte_unchanged.py`'s
# `::test_the_scope_limitation_does_not_depend_on_the_derived_group`.
# Each suffix is the SHORTEST one that still matches exactly one row, and that is a hard
# constraint rather than a stylistic one. A longer suffix spelling either module's full stem would
# embed a Phase 15 discovery signature in this module's own source text. That is not hypothetical:
# it was tried here and measurably reclassified DEMO-0's component 9 from `absent` to `moved` in
# live discovery, because `demo0_component_discovery` reads module source text. Forbidden by
# `tests/test_demo1a_reconciliation.py`'s
# `::test_no_demo1a_module_carries_a_phase_fifteen_signature_token`, and caught by
# `::test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery`.
# Neither literal below is to be lengthened; if a future row makes one ambiguous, the refusal below
# fires and the rule must be re-derived without reintroducing a signature token.
DEMO0_SCOPE_COUNTERPART_RULES: Final[dict[int, tuple[str, str]]] = {
    3: ("src/", "_applicability.py"),
    9: ("src/", "_evaluator.py"),
}

DEMO0_SCOPE_DESCRIBES: Final[str] = "THIS_BRANCH_TREE_ONLY"

# The check backing the block's claim that DEMO-0's artifacts are unchanged. Resolved against the
# test file by `::test_the_named_byte_check_is_defined`, so a rename cannot leave this record
# citing a gate that no longer exists -- the exact failure CLAUDE.md's threat-model rule names.
DEMO0_BYTE_UNCHANGED_CHECK: Final[str] = (
    "tests/test_demo1a_demo0_byte_unchanged.py::"
    "test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob"
)

# The three phrases that make the statement a disclosure of scope rather than a remark.
DISCLOSURE_REQUIRED_PHRASES: Final[tuple[str, ...]] = (
    "this branch",
    "scope limitation",
    "not re-opened",
)

# Stems, matched case-insensitively at a word start, so one entry catches a whole family. The
# hyphenated "re-opened" the statement is REQUIRED to carry does not match the unhyphenated
# "reopen" stem -- which is precisely what lets the guard forbid the act while requiring the
# sentence that denies it. Proven non-vacuous term by term by
# `::test_the_disclosure_guard_fires_on_an_injected_reopening`.
DISCLOSURE_FORBIDDEN_TERMS: Final[tuple[str, ...]] = (
    "correct",
    "incorrect",
    "erroneous",
    "wrong",
    "invalidat",
    "overturn",
    "revok",
    "retract",
    "reopen",
    "supersed",
    "mistak",
)
_DISCLOSURE_FORBIDDEN_REGEXES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(r"\b" + re.escape(term), re.IGNORECASE)
    for term in DISCLOSURE_FORBIDDEN_TERMS
)

DEMO0_SCOPE_STATEMENT_REOPENING_WORDED: Final[str] = "DEMO0_SCOPE_STATEMENT_REOPENING_WORDED"
DEMO0_SCOPE_STATEMENT_MISSING_PHRASE: Final[str] = "DEMO0_SCOPE_STATEMENT_MISSING_PHRASE"

# The order is the precedence order: an authority override outranks a favourable technical state.
PRECEDENCE_ARMS: Final[tuple[str, ...]] = ("AUTHORITY_OVERRIDE", "TECHNICAL_STATE_STANDS")

# The two mechanical facts of an origin `.py` blob that contradict a `reuse` judgement (D20-04).
CONSISTENCY_REFUSAL_CODES: Final[tuple[str, ...]] = (
    "REUSE_REQUIRES_IMPORT_REWRITE",
    "REUSE_WITH_SUBPROCESS_IMPORT",
)

# CR-01, U-01: raised by `build_record` and `write_record` before any git read, when the given
# `repository_root` is not what `demo1a_git_reader.repository_root_confirmed` reports as git's own
# toplevel for that path. A caller-supplied root that is not this repository -- or a subdirectory
# of it, or a `tmp_path` the fixed test `--basetemp` places inside it -- would otherwise produce a
# record about a tree nobody audited.
REPOSITORY_ROOT_UNCONFIRMED: Final[str] = "REPOSITORY_ROOT_UNCONFIRMED"

# Case-insensitive claims that a developer ruled, approved or reviewed something. An agent may
# prepare a recommendation; it may not rule, and it may not record a ruling that was not given
# (CLAUDE.md, Human checkpoints). Proven non-vacuous by
# `tests/test_demo1a_reconciliation.py::test_the_ruling_claim_sweep_fires_on_an_injected_claim`.
RULING_CLAIM_PATTERNS: Final[tuple[str, ...]] = (
    r"\bapproved by\b",
    r"\b(developer|human|reviewer)\s+(approved|accepted|ruled|reviewed|confirmed|signed)\b",
    r"\bruled\b",
    r"\bsigned[- ]off\b",
    r"\bratified\b",
    r"\breviewed and (approved|accepted)\b",
)
_RULING_CLAIM_REGEXES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(pattern, re.IGNORECASE) for pattern in RULING_CLAIM_PATTERNS
)

# The judgement fields the sweep reads, one per row.
RULING_CLAIM_FIELDS: Final[tuple[str, ...]] = ("rationale", "authority_dependency_reason")

# The free text an agent authors *outside* the rows -- the only other place in this record where
# prose is written rather than derived. Each of these three is rendered verbatim into sections 3,
# 4 and 5 of `DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md`, which is the text a Phase 21 contracts
# review actually reads, so a claim reaching one of them reaches that review. Until plan 20-11 the
# sweep read the rows and nothing else while T-20-19 claimed it covered "agent-authored text";
# the widening is additive, and `RULING_CLAIM_FIELDS` is unchanged by it. Pinned `==` against an
# independent copy in `tests/test_demo1a_reconciliation.py`, by
# `::test_the_sweep_locations_are_the_five_declared_places_text_is_authored`, so a location
# dropped from this tuple fails rather than narrowing the sweep silently.
NARRATIVE_STATEMENT_LOCATIONS: Final[tuple[tuple[str, str], ...]] = (
    ("read_only_proof", "statement"),
    ("capability_figures", "statement"),
    ("demo0_scope_limitation", "statement"),
)

# The record pins `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` as a schema
# const, but the three narrative statements are the prose a human reads, and prose that stops
# saying who wrote it reads exactly like prose somebody reviewed. All three carry the phrase
# today; this makes carrying it a requirement of the shipped builder rather than a habit of
# whoever authored them. Proven non-vacuous block by block by
# `::test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase`.
NARRATIVE_DISCLAIMER_PHRASE: Final[str] = "no developer review"
NARRATIVE_DISCLAIMER_MISSING: Final[str] = "NARRATIVE_DISCLAIMER_MISSING"

# RECON-01's five named groups. Every other path still gets a row (D20-01).
NAMED_GROUPS: Final[tuple[str, ...]] = (
    "onboarding-module",
    "onboarding-test-or-schema",
    "evaluator-registry-or-family",
    "aa4-live-evaluator",
    "aa4-authority-record",
)

# ---------------------------------------------------------------------------------------------
# The markdown rendering (D20-02). One rendered row per population path, in seven declared
# sections. Every figure is read from the record; nothing here is typed and nothing re-derived.
# ---------------------------------------------------------------------------------------------

MARKDOWN_TITLE: Final[str] = "# DEMO-1A reconciliation of origin/main"

MARKDOWN_SECTION_TITLES: Final[tuple[str, ...]] = (
    "1. Scope and pinned commits",
    "2. Population and derived counts",
    "3. Read-only proof and its limits",
    "4. Capability figures side by side",
    "5. DEMO-0 scope limitation",
    "6. Adoption gate",
    "7. Rows by group",
)

# RECON-01's five named groups in their own order, then the three catch-all groups. Every row's
# group must appear here: a row whose group this tuple omitted would match no subsection and
# vanish from the rendering, which is precisely what D20-02's one-row-per-path rule forbids, so
# `render_record_markdown` raises rather than dropping it.
GROUP_RENDER_ORDER: Final[tuple[str, ...]] = (
    *NAMED_GROUPS,
    "generated-output",
    "script",
    "other",
)

MARKDOWN_ROW_COLUMNS: Final[tuple[str, ...]] = (
    "path",
    "change",
    "presence",
    "authority basis",
    "technical",
    "final",
    "charter clause",
    "rationale",
    "origin blob",
)

MARKDOWN_BLOB_PREFIX_LENGTH: Final[int] = 10
MARKDOWN_UNJUDGED: Final[str] = "unjudged"
MARKDOWN_NOT_APPLICABLE: Final[str] = "-"

# git's blob modes a population entry may carry. A symlink (120000) or a gitlink (160000) would be
# a different kind of artifact and is refused rather than classified as a file.
SUPPORTED_BLOB_MODES: Final[tuple[str, ...]] = ("100644", "100755")

# Verbatim fragments of the developer's DEMO-1 description (the charter). Each quote is asserted
# to appear verbatim in the charter paragraph by a named test.
CHARTER_CLAUSES: Final[tuple[tuple[str, str], ...]] = (
    (
        "immutable-target-contract",
        "an immutable target contract binding repository identity to an exact commit SHA",
    ),
    (
        "classification-and-applicability",
        "EMS repository classification and applicability resolution",
    ),
    (
        "supported-control-profile",
        "a versioned supported-control profile derived from DEMO-0",
    ),
    (
        "read-only-acquisition-with-provenance",
        "read-only acquisition of repository and approved platform evidence with provenance",
    ),
    (
        "deterministic-collectors-and-evaluators",
        "deterministic execution of the corresponding Hayes collectors and evaluators",
    ),
    (
        "fail-closed-handling",
        "fail-closed handling of missing, unsupported, conflicting, or insufficient evidence",
    ),
    ("assessment-package", "persistence of a complete assessment package"),
    (
        "single-entry-point-json-replay",
        (
            "a single stable orchestration entry point with machine-readable JSON output and "
            "deterministic replay"
        ),
    ),
    ("excluded-ui", "UI implementation"),
    ("excluded-evidence-promotion", "evidence promotion"),
    ("excluded-target-mutation", "target-repository mutation"),
    ("excluded-unsupported-control-inference", "unsupported-control inference"),
    ("excluded-compliance-certification", "compliance certification"),
    (
        "acceptance-traceability",
        "every machine conclusion traceable to authoritative EMS semantics and retained evidence",
    ),
)

EXIT_RECORD_INVALID: Final[int] = 3
EXIT_RECORD_REFUSED: Final[int] = 6


class ReconciliationRefusedError(ValueError):
    """Raised when an input cannot be used at all: a population with deletions, an unsupported
    entry mode, an invalid or contradictory judgement slice, a missing charter source."""


class ReconciliationInvalidError(ValueError):
    """Raised when a built record fails its own checks: schema invalid, or a stored value that
    disagrees with the derivation that owns it."""


# ---------------------------------------------------------------------------------------------
# B. The population.
# ---------------------------------------------------------------------------------------------


def enumerate_population(*, repository_root: Path) -> tuple[dict, ...]:
    """The net tree diff from the merge base to origin/main, one entry per path, sorted by path.

    Refuses rather than classifies anything it was not designed for: a deleted path, an entry mode
    outside `SUPPORTED_BLOB_MODES`, or an empty diff (which would mean the two pinned commits no
    longer describe what the record says they do).
    """
    differences = diff_tree_blobs(
        MERGE_BASE_COMMIT, ORIGIN_MAIN_COMMIT, repository_root=repository_root
    )
    if not differences:
        raise ReconciliationRefusedError(
            f"POPULATION_EMPTY: {MERGE_BASE_COMMIT}..{ORIGIN_MAIN_COMMIT} differ in no path"
        )
    entries: list[dict] = []
    for path in sorted(differences):
        difference = differences[path]
        if difference["status"] == "DELETED":
            raise ReconciliationRefusedError(f"POPULATION_HAS_DELETIONS: {path}")
        if difference["mode"] not in SUPPORTED_BLOB_MODES:
            raise ReconciliationRefusedError(
                f"POPULATION_MODE_UNSUPPORTED: {path} carries mode {difference['mode']}"
            )
        entries.append(
            {
                "path": path,
                "change": difference["status"],
                "origin_blob": difference["target_blob"],
                "base_blob": difference["base_blob"],
            }
        )
    return tuple(entries)


# ---------------------------------------------------------------------------------------------
# C. The derived presence class (D20-03, D20-17).
# ---------------------------------------------------------------------------------------------


def normalise_line_endings(data: bytes) -> bytes:
    """CRLF to LF. Its own named function so a mutation can turn exactly this rule off and be
    killed by the pinned presence counts (plan 20-02's M20-11)."""
    return data.replace(b"\r\n", b"\n")


def derive_presence_class(
    path: str,
    origin_blob: str,
    *,
    branch_blobs: dict[str, tuple[str, str]],
    workspace_root: Path,
    read_blob: Callable[[str], bytes],
) -> dict:
    """Return `{"presence_class", "branch_blob"}` for one population path.

    Tracked at the branch measurement commit: blob ids decide, and the branch blob is recorded.
    Otherwise, a working file whose CRLF-to-LF normalised bytes equal the origin blob's bytes is
    UNTRACKED_SAME and one that differs is UNTRACKED_DIFF -- compared in memory only, never
    hashed, returned or stored, with `branch_blob` null either way (D20-08). Otherwise ABSENT.
    """
    tracked = branch_blobs.get(path)
    if tracked is not None:
        branch_blob = tracked[1]
        same = branch_blob == origin_blob
        return {
            "presence_class": "TRACKED_SAME" if same else "TRACKED_DIFF",
            "branch_blob": branch_blob,
        }
    working_file = Path(workspace_root) / path
    if working_file.is_file():
        same = normalise_line_endings(working_file.read_bytes()) == read_blob(origin_blob)
        return {
            "presence_class": "UNTRACKED_SAME" if same else "UNTRACKED_DIFF",
            "branch_blob": None,
        }
    return {"presence_class": "ABSENT", "branch_blob": None}


# ---------------------------------------------------------------------------------------------
# D. Groups, read from tracked data rather than typed into this module (override 7).
# ---------------------------------------------------------------------------------------------


def _validator_for(definition: str) -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return Draft202012Validator(
        {
            "$schema": schema["$schema"],
            "$ref": f"#/$defs/{definition}",
            "$defs": schema["$defs"],
        }
    )


def _first_error(validator: Draft202012Validator, instance: object) -> str | None:
    errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
    if not errors:
        return None
    return f"{errors[0].json_path}: {errors[0].message}"


def load_group_rules(path: Path) -> dict:
    """Load and validate the ordered group rules. No population path is typed into this module:
    one group's own path carries a Phase 15 discovery token, and naming it here would silently
    reclassify a DEMO-0 component."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ReconciliationRefusedError(f"GROUP_RULES_UNREADABLE: {path.name}: {exc}") from exc
    problem = _first_error(_validator_for("population_group_rules"), data)
    if problem is not None:
        raise ReconciliationRefusedError(f"GROUP_RULES_INVALID: {path.name}: {problem}")
    return data


def load_narrative(path: Path) -> dict:
    """Load the authored narrative and return `{slug: block}`.

    Refuses with `NARRATIVE_INVALID` on a missing file, unparseable JSON, a slug this module does
    not declare, a declared slug the file omits, or a block shorter than
    `NARRATIVE_MINIMUM_LENGTH`. The schema's `$defs.narrative` already encodes the last three; the
    explicit checks below are a second opinion on the same rules, so a future schema edit that
    relaxed one of them would not silently relax the loader too.
    """
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ReconciliationRefusedError(f"NARRATIVE_INVALID: {path.name}: {exc}") from exc
    problem = _first_error(_validator_for("narrative"), data)
    if problem is not None:
        raise ReconciliationRefusedError(f"NARRATIVE_INVALID: {path.name}: {problem}")
    blocks = data["blocks"]
    unknown = sorted(set(blocks) - set(NARRATIVE_BLOCK_SLUGS))
    if unknown:
        raise ReconciliationRefusedError(
            f"NARRATIVE_INVALID: {path.name}: undeclared block slug(s) {unknown}"
        )
    for slug in NARRATIVE_BLOCK_SLUGS:
        block = blocks.get(slug)
        if not isinstance(block, str):
            raise ReconciliationRefusedError(
                f"NARRATIVE_INVALID: {path.name}: missing block {slug!r}"
            )
        if len(block) < NARRATIVE_MINIMUM_LENGTH:
            raise ReconciliationRefusedError(
                f"NARRATIVE_INVALID: {path.name}: block {slug!r} is {len(block)} characters, "
                f"{NARRATIVE_MINIMUM_LENGTH} required"
            )
    return dict(blocks)


# U-03, review WR-06: raised by `derive_group` for a `prefix_suffix` rule whose `suffix` is not
# a non-empty string. The pinned `group_counts` and mutant M20-12 catch the *effect* of an inert
# rule -- every path that should have matched it silently falling through to a later rule or to
# the default group -- but neither fires at the point the rule itself breaks. A derivation read
# from tracked data (override 7) must not have a silent no-op mode: this refusal catches the
# cause, at load time for whatever population reaches the malformed rule, rather than leaving the
# effect to be caught downstream or not at all. Enforced by
# `tests/test_demo1a_reconciliation.py`:
# `::test_a_prefix_suffix_group_rule_without_a_suffix_is_refused` and, as the regression leg
# proving the well-formed derivation is unchanged,
# `::test_the_group_derivation_is_unchanged_for_every_well_formed_rule`.
GROUP_RULE_SUFFIX_MISSING: Final[str] = "GROUP_RULE_SUFFIX_MISSING"


def derive_group(path: str, rules: dict) -> str:
    """First match in file order wins; otherwise the declared default group.

    A `prefix_suffix` rule whose `suffix` is not a non-empty string is refused rather than
    silently skipped: the previous `isinstance` guard let such a rule fall through with no
    refusal and no diagnostic (U-03, review WR-06). Only a well-formed rule proceeds to the
    prefix-and-suffix match.
    """
    for rule in rules["rules"]:
        match = rule["match"]
        value = rule["value"]
        if match == "prefix" and path.startswith(value):
            return rule["group"]
        if match == "exact" and path == value:
            return rule["group"]
        if match == "prefix_suffix":
            suffix = rule["suffix"]
            if not isinstance(suffix, str) or not suffix:
                raise ReconciliationRefusedError(f"{GROUP_RULE_SUFFIX_MISSING}: {rule!r}")
            if path.startswith(value) and path.endswith(suffix):
                return rule["group"]
    return rules["default_group"]


def _group_vocabulary(rules: dict) -> tuple[str, ...]:
    groups: list[str] = []
    for rule in rules["rules"]:
        if rule["group"] not in groups:
            groups.append(rule["group"])
    if rules["default_group"] not in groups:
        groups.append(rules["default_group"])
    return tuple(groups)


# ---------------------------------------------------------------------------------------------
# E. The authority basis, and the artifact's own status text (D20-05).
# ---------------------------------------------------------------------------------------------


def derive_authority_basis(path: str, origin_record: dict | None) -> str:
    """Ordered prefix rules first, then the registry candidate/draft rule, else NONE_BY_RULE.

    `origin_record` is the origin blob parsed as JSON, or None for a non-JSON or unparseable blob.
    Its status text is an input to this classification only for a `registry/` JSON path, and it is
    never treated as authority this branch holds.
    """
    for basis, prefix in AUTHORITY_BASIS_RULES:
        if path.startswith(prefix):
            return basis
    if path.startswith("registry/") and path.endswith(".json") and isinstance(origin_record, dict):
        for field in REGISTRY_STATUS_FIELDS:
            value = origin_record.get(field)
            if isinstance(value, str) and any(marker in value for marker in CANDIDATE_MARKERS):
                return "CANDIDATE_OR_DRAFT_REGISTRY"
    return NONE_BY_RULE


def origin_status_fields(origin_record: dict | None) -> dict:
    """The artifact's own status text, verbatim, for whichever of the three fields it carries."""
    if not isinstance(origin_record, dict):
        return {}
    fields: dict[str, str] = {}
    for field in REGISTRY_STATUS_FIELDS:
        value = origin_record.get(field)
        if isinstance(value, str):
            fields[field] = value
    return fields


def _needs_origin_record(path: str) -> bool:
    """Only the rows whose basis or status text can depend on the blob's own JSON are parsed --
    the rest are classified by path alone, and their blobs are never read."""
    if any(path.startswith(prefix) for _basis, prefix in AUTHORITY_BASIS_RULES):
        return True
    return path.startswith("registry/") and path.endswith(".json")


# U-02, review WR-03: raised by `_origin_record` in place of the two swallowing `except` clauses
# and the trailing non-object fallthrough it used to have. Same argument as
# `demo1a_adoption_manifest.AdoptionManifestRefusedError`'s docstring: a check that cannot start
# must refuse rather than report an empty result, because an empty result reads as a finding.
# Without this refusal an unreadable or unparseable blob reached `derive_authority_basis` as
# `None`, fell through to `NONE_BY_RULE`, and the row was then not authority-blocked -- so a
# `reuse` or `adapt` judgement of an artifact nobody could read would stand (T-20-134). Enforced
# by `tests/test_demo1a_reconciliation.py`, by
# `::test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority` (decode failure,
# OS failure, unparseable JSON bytes) and
# `::test_an_origin_blob_that_is_not_a_json_object_is_refused`.
ORIGIN_RECORD_UNREADABLE: Final[str] = "ORIGIN_RECORD_UNREADABLE"
ORIGIN_RECORD_NOT_AN_OBJECT: Final[str] = "ORIGIN_RECORD_NOT_AN_OBJECT"


def _origin_record(
    path: str, origin_blob: str, *, read_blob: Callable[[str], bytes]
) -> dict | None:
    """The origin blob parsed as JSON, for the rows whose basis or status text can depend on it.

    The `_needs_origin_record` gate is unchanged -- the set of blobs read is never widened by this
    refusal, proven by `tests/test_demo1a_reconciliation.py`, in the test
    `test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read`
    (T-20-135). Once a blob is read, though, it must be readable and must parse to a JSON object:
    an undecodable or unparseable blob, or one that parses to something other than an object, is
    refused rather than treated as "no authority" (U-02, review WR-03).
    """
    if not _needs_origin_record(path):
        return None
    try:
        data = read_blob(origin_blob).decode("utf-8-sig")
    except (UnicodeDecodeError, OSError) as exc:
        raise ReconciliationRefusedError(f"{ORIGIN_RECORD_UNREADABLE}: {path}: {exc}") from exc
    try:
        parsed = json.loads(data)
    except json.JSONDecodeError as exc:
        raise ReconciliationRefusedError(f"{ORIGIN_RECORD_UNREADABLE}: {path}: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ReconciliationRefusedError(f"{ORIGIN_RECORD_NOT_AN_OBJECT}: {path}")
    return parsed


# ---------------------------------------------------------------------------------------------
# F. Judgements (D20-07).
# ---------------------------------------------------------------------------------------------

_JUDGEMENT_KEYS: Final[tuple[str, ...]] = (
    "path",
    "technical_state",
    "rationale",
    "charter_clause",
    "charter_relation",
    "depends_on_unheld_authority",
    "authority_dependency_reason",
    "citations",
)


def _normalised_judgement(judgement: dict) -> dict:
    """The judgement in schema key order, with its citations sorted by (role, commit, path)."""
    ordered = {key: judgement[key] for key in _JUDGEMENT_KEYS}
    ordered["citations"] = sorted(
        (dict(citation) for citation in judgement["citations"]),
        key=lambda citation: (citation["role"], citation["commit"], citation["path"]),
    )
    return ordered


def load_judgements(*, judgements_dir: Path, population_paths: set[str]) -> dict[str, dict]:
    """Load every `*.json` slice in sorted filename order. A missing directory is an empty mapping.

    Refuses an invalid slice, a judgement for a path outside the population, and a path judged in
    two slices -- naming the slice filename and the path in every message.
    """
    directory = Path(judgements_dir)
    judgements: dict[str, dict] = {}
    if not directory.is_dir():
        return judgements
    validator = _validator_for("judgement_slice")
    source: dict[str, str] = {}
    for slice_path in sorted(directory.glob("*.json"), key=lambda candidate: candidate.name):
        try:
            data = json.loads(slice_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ReconciliationRefusedError(
                f"JUDGEMENT_SLICE_INVALID: {slice_path.name}: {exc}"
            ) from exc
        problem = _first_error(validator, data)
        if problem is not None:
            raise ReconciliationRefusedError(
                f"JUDGEMENT_SLICE_INVALID: {slice_path.name}: {problem}"
            )
        for judgement in data["judgements"]:
            path = judgement["path"]
            if path not in population_paths:
                raise ReconciliationRefusedError(
                    f"JUDGEMENT_FOR_PATH_OUTSIDE_POPULATION: {slice_path.name}: {path}"
                )
            if path in judgements:
                raise ReconciliationRefusedError(
                    f"PATH_JUDGED_TWICE: {path} in {source[path]} and {slice_path.name}"
                )
            judgements[path] = judgement
            source[path] = slice_path.name
    return judgements


# ---------------------------------------------------------------------------------------------
# F2. What the origin blob's own imports say about a `reuse` judgement (D20-04, D20-11).
# ---------------------------------------------------------------------------------------------


def python_import_facts(origin_bytes: bytes) -> dict:
    """Return `{"first_party", "subprocess"}` for one origin blob's Python source.

    Pure, and it takes bytes rather than a path on purpose: the bytes classified must be the
    committed blob's, never the working-tree twin's at the same path (D20-08). `ast.walk` reaches
    every nesting depth, so a function-local `import subprocess` counts exactly as a module-level
    one does.

    `first_party` is true for an import of top-level `hayes_verify` and for any relative import
    (`level > 0`): an adopted copy lands at a new `demo1a_` path (D20-11), so either has to be
    rewritten, and D20-04 counts an import rewrite as an edit.
    """
    try:
        tree = ast.parse(origin_bytes)
    except (SyntaxError, ValueError) as exc:
        raise ReconciliationRefusedError(f"ORIGIN_PYTHON_UNPARSEABLE: {exc}") from exc
    first_party = False
    subprocess_import = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                first_party = first_party or top == "hayes_verify"
                subprocess_import = subprocess_import or top == "subprocess"
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                first_party = True
                continue
            if node.module is None:
                continue
            top = node.module.split(".")[0]
            first_party = first_party or top == "hayes_verify"
            subprocess_import = subprocess_import or top == "subprocess"
    return {"first_party": first_party, "subprocess": subprocess_import}


def judgement_consistency_refusals(path: str, judgement: dict, origin_bytes: bytes) -> list[str]:
    """The origin blob's mechanical facts that contradict a `reuse` judgement of it.

    Applies only when the path ends `.py` and the judged technical state is `reuse`. Returns
    `"<CODE>: <path>"` for each fact that holds. An empty list means the blob's imports do not
    rule `reuse` out -- never that `reuse` is right, which is a judgement no test can settle
    (D20-07). D20-04's own example makes removing a `subprocess` call an `adapt`.
    """
    if not path.endswith(".py") or judgement.get("technical_state") != "reuse":
        return []
    try:
        facts = python_import_facts(origin_bytes)
    except ReconciliationRefusedError as exc:
        raise ReconciliationRefusedError(f"{exc}: {path}") from exc
    problems: list[str] = []
    if facts["first_party"]:
        problems.append(f"{CONSISTENCY_REFUSAL_CODES[0]}: {path}")
    if facts["subprocess"]:
        problems.append(f"{CONSISTENCY_REFUSAL_CODES[1]}: {path}")
    return problems


# ---------------------------------------------------------------------------------------------
# G. The derived final state (D20-05, D20-07). Nothing else assigns one.
# ---------------------------------------------------------------------------------------------


def derive_final_state(technical_state: str, authority_blocked: bool) -> dict:
    """The only place a final state is assigned.

    An authority-blocked row whose judged technical state is `reuse` or `adapt` takes
    `blocked-pending-authority` under AUTHORITY_OVERRIDE -- a component nobody may lawfully use
    outranks a favourable technical state. Every other row keeps its technical state under
    TECHNICAL_STATE_STANDS, so `reference-only` and `not-relevant` stay reachable for a blocked
    artifact: a blocked authority record can still be cited as a design reference.
    """
    if technical_state not in TECHNICAL_STATES:
        raise ReconciliationInvalidError(
            f"technical_state {technical_state!r} is not one of {list(TECHNICAL_STATES)!r}"
        )
    if authority_blocked and technical_state in ("reuse", "adapt"):
        return {"final_state": BLOCKED_PENDING_AUTHORITY, "precedence_arm": PRECEDENCE_ARMS[0]}
    return {"final_state": technical_state, "precedence_arm": PRECEDENCE_ARMS[1]}


def derive_authority_blocked(authority_basis: str, judgement: dict) -> bool:
    """The two authority inputs, read here and nowhere else in `build_record`.

    A row is blocked when its derived basis is anything but `NONE_BY_RULE` -- a rule about the
    path, never the artifact's own status text -- or when the judgement itself declares a
    dependency on an authority this branch does not hold. It is its own function precisely so
    plan 20-02's M20-15 and M20-16 can turn each input off independently and be killed.
    """
    return authority_basis != NONE_BY_RULE or bool(judgement["depends_on_unheld_authority"])


# ---------------------------------------------------------------------------------------------
# G2. The capability figures (D20-10) and the adoption gate (RECON-03).
# ---------------------------------------------------------------------------------------------


def capability_statement_problems(text: str) -> list[str]:
    """Everything wrong with the authored capability statement, as sorted problem strings.

    Two halves. A correction-worded stem may not appear at all, even in negation: the negation of
    that relation lives in the `relationship` const, not in prose a reader skims. And the two
    phrases that carry the statement's actual content must be present, so a statement cannot pass
    the first half by saying nothing.
    """
    problems: list[str] = []
    for term, regex in zip(CORRECTION_TERMS, _CORRECTION_REGEXES, strict=True):
        if regex.search(text):
            problems.append(f"{CAPABILITY_STATEMENT_CORRECTION_WORDED}: {term}")
    lowered = text.lower()
    for phrase in REQUIRED_CAPABILITY_PHRASES:
        if phrase.lower() not in lowered:
            problems.append(f"{CAPABILITY_STATEMENT_MISSING_PHRASE}: {phrase}")
    return sorted(problems)


def capability_premise_problems(registry_status_fields: dict) -> list[str]:
    """The origin figures are labelled non-authoritative *because* the registry behind them is
    candidate-state. This is the check that the premise still holds.

    An empty list means some status value still carries a `CANDIDATE_MARKERS` marker. If none
    does, the label has stopped being the right one for the stated reason, and the builder refuses
    rather than carrying a justification forward that its own source no longer supports.
    """
    values = [value for value in registry_status_fields.values() if isinstance(value, str)]
    if any(marker in value for value in values for marker in CANDIDATE_MARKERS):
        return []
    return [f"{CAPABILITY_FIGURES_PREMISE_CHANGED}: {sorted(registry_status_fields.items())}"]


def _json_blob(blob: str, *, repository_root: Path) -> dict:
    """One committed blob, parsed as a JSON object. Read through the git reader, never from disk:
    both figure sources have paths that exist in the working tree too."""
    data = read_blob_bytes(blob, repository_root=Path(repository_root)).decode("utf-8-sig")
    parsed = json.loads(data)
    if not isinstance(parsed, dict):
        raise ReconciliationRefusedError(f"CAPABILITY_SOURCE_NOT_AN_OBJECT: {blob}")
    return parsed


def _required_int(record: dict, key: str, *, path: str) -> int:
    """A figure that must really be an integer. A missing or string-typed count would otherwise
    land in the record as whatever the source happened to carry."""
    value = record.get(key)
    if not isinstance(value, int) or isinstance(value, bool):
        raise ReconciliationRefusedError(
            f"CAPABILITY_FIGURE_NOT_AN_INTEGER: {path}:{key} is {value!r}"
        )
    return value


def build_capability_figures(
    *,
    repository_root: Path,
    origin_blobs: dict,
    branch_blobs: dict,
    narrative: dict,
) -> dict:
    """origin/main's onboarding figures beside DEMO-0's, each under its own definition of support.

    Nothing is typed. Both counts and the baseline version come from origin's own inventory blob,
    the registry path is derived from the version that inventory names, and DEMO-0's two figures
    come from its committed summary at the branch measurement commit -- recorded, never re-derived
    and never re-opened (start ruling Q8).

    Both sources are addressed by blob id and read through `demo1a_git_reader`. That matters here
    for the same reason it matters for every row: both paths also exist in this working tree, and
    resolving either against disk would classify the wrong bytes (D20-08).
    """
    root = Path(repository_root)

    inventory_blob = _cited_blob(origin_blobs.get(ONBOARDING_INVENTORY_PATH))
    if inventory_blob is None:
        raise ReconciliationRefusedError(
            f"CAPABILITY_SOURCE_ABSENT: {ORIGIN_MAIN_COMMIT}:{ONBOARDING_INVENTORY_PATH}"
        )
    inventory = _json_blob(inventory_blob, repository_root=root)
    supported = _required_int(
        inventory, "supported_control_count", path=ONBOARDING_INVENTORY_PATH
    )
    unsupported = _required_int(
        inventory, "unsupported_control_count", path=ONBOARDING_INVENTORY_PATH
    )
    version = inventory.get("baseline_registry_version")
    if not isinstance(version, str) or not version:
        raise ReconciliationRefusedError(
            f"CAPABILITY_BASELINE_VERSION_MISSING: {ONBOARDING_INVENTORY_PATH}"
        )

    registry_path = f"{ORIGIN_REGISTRY_PATH_PREFIX}{version.replace('.', '_')}.json"
    registry_blob = _cited_blob(origin_blobs.get(registry_path))
    if registry_blob is None:
        raise ReconciliationRefusedError(
            f"CAPABILITY_SOURCE_ABSENT: {ORIGIN_MAIN_COMMIT}:{registry_path}"
        )
    registry_status = origin_status_fields(_json_blob(registry_blob, repository_root=root))
    premise = capability_premise_problems(registry_status)
    if premise:
        raise ReconciliationRefusedError(premise[0])

    demo0_blob = _cited_blob(branch_blobs.get(DEMO0_SUMMARY_PATH))
    if demo0_blob is None:
        raise ReconciliationRefusedError(
            f"CAPABILITY_SOURCE_ABSENT: {BRANCH_MEASUREMENT_COMMIT}:{DEMO0_SUMMARY_PATH}"
        )
    demo0 = _json_blob(demo0_blob, repository_root=root)
    population_count = _required_int(demo0, "control_population", path=DEMO0_SUMMARY_PATH)
    eligible_count = _required_int(demo0, "demo_eligible_count", path=DEMO0_SUMMARY_PATH)

    return {
        "onboarding_figures": {
            "supported_control_count": supported,
            "unsupported_control_count": unsupported,
            "baseline_registry_version": version,
            "authority": ORIGIN_FIGURE_AUTHORITY,
            "support_definition": ONBOARDING_SUPPORT_DEFINITION,
            "registry_path": registry_path,
            "registry_status_fields": registry_status,
            "inventory_citation": {
                "role": "origin-dependency",
                "commit": ORIGIN_MAIN_COMMIT,
                "path": ONBOARDING_INVENTORY_PATH,
                "blob": inventory_blob,
            },
            "registry_citation": {
                "role": "origin-dependency",
                "commit": ORIGIN_MAIN_COMMIT,
                "path": registry_path,
                "blob": registry_blob,
            },
        },
        "demo0_figures": {
            "control_population": population_count,
            "demo_eligible_count": eligible_count,
            "support_definition": DEMO0_SUPPORT_DEFINITION,
            "citation": {
                "role": "branch-counterpart",
                "commit": BRANCH_MEASUREMENT_COMMIT,
                "path": DEMO0_SUMMARY_PATH,
                "blob": demo0_blob,
            },
        },
        "relationship": CAPABILITY_RELATIONSHIP,
        "statement": narrative["capability-figures"],
    }


def disclosure_statement_problems(text: str) -> list[str]:
    """Everything wrong with the authored DEMO-0 scope-limitation statement, as sorted strings.

    Two halves, the same shape as `capability_statement_problems`. A re-opening stem may not
    appear at all: this record's position on whether the 2026-09-15 acceptance was re-opened
    lives in the `acceptance_reopened` const, not in prose a reader skims. And the three phrases
    that make the text a disclosure of *scope* must be present, so a statement cannot satisfy the
    first half by saying nothing at all.
    """
    problems: list[str] = []
    for term, regex in zip(
        DISCLOSURE_FORBIDDEN_TERMS, _DISCLOSURE_FORBIDDEN_REGEXES, strict=True
    ):
        if regex.search(text):
            problems.append(f"{DEMO0_SCOPE_STATEMENT_REOPENING_WORDED}: {term}")
    lowered = text.lower()
    for phrase in DISCLOSURE_REQUIRED_PHRASES:
        if phrase.lower() not in lowered:
            problems.append(f"{DEMO0_SCOPE_STATEMENT_MISSING_PHRASE}: {phrase}")
    return sorted(problems)


def build_demo0_scope_limitation(
    *,
    repository_root: Path,
    branch_blobs: dict,
    rows: list[dict],
    narrative: dict,
) -> dict:
    """DEMO-0's two component statuses, each beside the origin/main counterpart this record
    classifies, with what they describe and whether the acceptance was re-opened carried as consts.

    The statuses come from DEMO-0's own committed authority record, read at the branch
    measurement commit through the git reader -- never from the working-tree copy at the same
    path, which is the rule every row already follows (D20-08). Nothing is typed: a status
    carried here as a literal would agree with DEMO-0's record only until that record said
    something else, and then it would disagree silently.

    Each counterpart is found among the rows by group and path shape. Exactly one row must match
    each rule; anything else raises `DEMO0_SCOPE_COUNTERPART_UNRESOLVED` rather than disclosing a
    counterpart that may not be the one meant.
    """
    root = Path(repository_root)
    blob = _cited_blob(branch_blobs.get(DEMO0_AUTHORITY_RECORD_PATH))
    if blob is None:
        raise ReconciliationRefusedError(
            f"DEMO0_SCOPE_SOURCE_ABSENT: "
            f"{BRANCH_MEASUREMENT_COMMIT}:{DEMO0_AUTHORITY_RECORD_PATH}"
        )
    inventory = _json_blob(blob, repository_root=root).get("component_inventory")
    if not isinstance(inventory, list):
        raise ReconciliationRefusedError(
            f"DEMO0_SCOPE_INVENTORY_UNREADABLE: {DEMO0_AUTHORITY_RECORD_PATH}"
        )
    by_item = {
        component["spec_item"]: component
        for component in inventory
        if isinstance(component, dict) and isinstance(component.get("spec_item"), int)
    }

    component_statuses: list[dict] = []
    for spec_item in DEMO0_SCOPE_SPEC_ITEMS:
        component = by_item.get(spec_item)
        if component is None:
            raise ReconciliationRefusedError(
                f"DEMO0_SCOPE_COMPONENT_UNRESOLVED: spec item {spec_item}"
            )
        phrase = component.get("spec_phrase")
        status = component.get("status")
        if not isinstance(phrase, str) or not phrase.strip():
            raise ReconciliationRefusedError(
                f"DEMO0_SCOPE_PHRASE_UNREADABLE: spec item {spec_item}"
            )
        if not isinstance(status, str) or not status.strip():
            raise ReconciliationRefusedError(
                f"DEMO0_SCOPE_STATUS_UNREADABLE: spec item {spec_item}"
            )
        component_statuses.append(
            {"spec_item": spec_item, "spec_phrase": phrase, "status": status}
        )

    counterparts: list[dict] = []
    for spec_item in DEMO0_SCOPE_SPEC_ITEMS:
        prefix, suffix = DEMO0_SCOPE_COUNTERPART_RULES[spec_item]
        matched = [
            row
            for row in rows
            if row["path"].startswith(prefix) and row["path"].endswith(suffix)
        ]
        if len(matched) != 1:
            raise ReconciliationRefusedError(
                f"DEMO0_SCOPE_COUNTERPART_UNRESOLVED: spec item {spec_item} matched "
                f"{len(matched)} rows"
            )
        row = matched[0]
        counterparts.append(
            {
                "spec_item": spec_item,
                "path": row["path"],
                "group": row["group"],
                "citation": {
                    "role": "origin-dependency",
                    "commit": ORIGIN_MAIN_COMMIT,
                    "path": row["path"],
                    "blob": row["origin_blob"],
                },
            }
        )

    return {
        "describes": DEMO0_SCOPE_DESCRIBES,
        "acceptance_reopened": False,
        "component_statuses": component_statuses,
        "origin_main_counterparts": counterparts,
        "authority_record_citation": {
            "role": "branch-counterpart",
            "commit": BRANCH_MEASUREMENT_COMMIT,
            "path": DEMO0_AUTHORITY_RECORD_PATH,
            "blob": blob,
        },
        "demo0_artifacts_byte_unchanged_check": DEMO0_BYTE_UNCHANGED_CHECK,
        "statement": narrative[DEMO0_SCOPE_NARRATIVE_SLUG],
    }


def build_adoption_gate(*, repository_root: Path, rows: list[dict]) -> dict:
    """RECON-03's adoption gate, run over this repository at build time.

    The record carries the adoption set's size, the gate's verdict and the tests that enforce it
    together, so a reader gets the checks beside the claim. `EMPTY_ENFORCED` does not mean nothing
    was checked: it means the empty set passed every check a populated set would face.
    """
    root = Path(repository_root)
    manifest = load_manifest(root / MANIFEST_RELATIVE_PATH)
    problems = check_adoption_provenance(
        repository_root=root,
        workspace_root=root,
        manifest=manifest,
        origin_blob_ids=frozenset(row["origin_blob"] for row in rows),
        final_states={
            row["path"]: (None if row["outcome"] is None else row["outcome"]["final_state"])
            for row in rows
        },
        normalise=normalise_line_endings,
        # The widened scan (plan 20-12, D20-19) exempts every population path from being hashed
        # or read for classification (D20-08, D20-18). Built from the same `rows` that produce
        # `origin_blob_ids` above, so the exemption and the record can never describe two
        # different populations.
        population_paths=frozenset(row["path"] for row in rows),
    )
    entry_count = len(manifest["entries"])
    return {
        "manifest_path": MANIFEST_RELATIVE_PATH,
        "entry_count": entry_count,
        "problems": problems,
        "adoption_set_state": (
            ADOPTION_SET_EMPTY if entry_count == 0 else ADOPTION_SET_POPULATED
        ),
        "enforcing_tests": list(ADOPTION_ENFORCING_TESTS),
    }


# ---------------------------------------------------------------------------------------------
# H. Assembly.
# ---------------------------------------------------------------------------------------------


def _tally(values: list[str], vocabulary: tuple[str, ...]) -> dict:
    counts = {key: 0 for key in vocabulary}
    for value in values:
        counts[value] += 1
    return counts


def build_record(
    *,
    repository_root: Path,
    judgements_dir: Path | None = None,
    workspace_root: Path | None = None,
) -> dict:
    """Assemble the record. Every mechanical field is derived here; only the technical state is
    read from an authored judgement slice."""
    repository_root = Path(repository_root)
    # CR-01, U-01: the confinement check is the first statement, before any tree walk. A root git
    # does not report as its own toplevel is refused here rather than producing a record about a
    # tree nobody audited.
    if not repository_root_confirmed(repository_root=repository_root):
        raise ReconciliationRefusedError(
            f"{REPOSITORY_ROOT_UNCONFIRMED}: git does not report {repository_root} as its toplevel"
        )
    authored_inputs = authored_input_paths(repository_root)
    judgements_dir = (
        authored_inputs["judgements_dir"] if judgements_dir is None else Path(judgements_dir)
    )
    workspace_root = repository_root if workspace_root is None else Path(workspace_root)

    population = enumerate_population(repository_root=repository_root)
    rules = load_group_rules(authored_inputs["group_rules"])
    groups = _group_vocabulary(rules)
    branch_blobs = walk_blobs(BRANCH_MEASUREMENT_COMMIT, repository_root=repository_root)

    def read_blob(blob: str) -> bytes:
        return read_blob_bytes(blob, repository_root=repository_root)

    charter_entry = branch_blobs.get(CHARTER_SOURCE_PATH)
    if charter_entry is None:
        raise ReconciliationRefusedError(
            f"CHARTER_SOURCE_ABSENT: {CHARTER_SOURCE_PATH} is not tracked at "
            f"{BRANCH_MEASUREMENT_COMMIT}"
        )
    judgements = load_judgements(
        judgements_dir=judgements_dir,
        population_paths={entry["path"] for entry in population},
    )

    rows: list[dict] = []
    refusals: list[str] = []
    for entry in population:
        path = entry["path"]
        origin_blob = entry["origin_blob"]
        presence = derive_presence_class(
            path,
            origin_blob,
            branch_blobs=branch_blobs,
            workspace_root=workspace_root,
            read_blob=read_blob,
        )
        origin_record = _origin_record(path, origin_blob, read_blob=read_blob)
        basis = derive_authority_basis(path, origin_record)
        judgement = judgements.get(path)
        stored_judgement: dict | None = None
        outcome: dict | None = None
        if judgement is not None:
            stored_judgement = _normalised_judgement(judgement)
            if path.endswith(".py"):
                # The origin blob's bytes, read through the git reader -- never the twin on disk.
                refusals.extend(
                    judgement_consistency_refusals(
                        path, stored_judgement, read_blob(origin_blob)
                    )
                )
            authority_blocked = derive_authority_blocked(basis, stored_judgement)
            derived = derive_final_state(stored_judgement["technical_state"], authority_blocked)
            outcome = {
                "authority_blocked": authority_blocked,
                "final_state": derived["final_state"],
                "precedence_arm": derived["precedence_arm"],
            }
        rows.append(
            {
                "path": path,
                "group": derive_group(path, rules),
                "change": entry["change"],
                "origin_blob": origin_blob,
                "base_blob": entry["base_blob"],
                "presence_class": presence["presence_class"],
                "branch_blob": presence["branch_blob"],
                "authority_basis": basis,
                "origin_status_fields": (
                    origin_status_fields(origin_record) if basis != NONE_BY_RULE else {}
                ),
                "origin_status_authority": "NON_AUTHORITATIVE",
                "classified_artifact_citation": {
                    "role": "classified-artifact",
                    "commit": ORIGIN_MAIN_COMMIT,
                    "path": path,
                    "blob": origin_blob,
                },
                "judgement": stored_judgement,
                "outcome": outcome,
            }
        )

    if refusals:
        raise ReconciliationRefusedError(
            "JUDGEMENT_CONTRADICTS_ORIGIN_BLOB: " + "; ".join(sorted(refusals))
        )

    # RECON-02's three evidence layers, measured against this repository at build time, with the
    # authored limits statement riding alongside them. The two travel together on purpose: a
    # reader who gets the coverage must also get the disclosure of what it does not cover (D20-15).
    narrative = load_narrative(authored_inputs["narrative"])
    read_only_proof = build_read_only_proof(
        repository_root=repository_root,
        origin_commit=ORIGIN_MAIN_COMMIT,
        merge_base_commit=MERGE_BASE_COMMIT,
    )
    read_only_proof["statement"] = narrative["read-only-proof-limits"]

    # RECON-03. The capability figures are read from the blobs that carry them -- origin's own
    # onboarding inventory and DEMO-0's committed summary -- and the adoption gate is run over
    # this repository, so the record states the adoption set's size and its verdict together.
    # `origin_blobs` is the population's own path-to-blob map rather than a second full tree
    # walk: both figure sources are population paths, and reusing the map the rows were built
    # from keeps the figures addressed by exactly the blobs this record already classifies.
    capability_figures = build_capability_figures(
        repository_root=repository_root,
        origin_blobs={entry["path"]: entry["origin_blob"] for entry in population},
        branch_blobs=branch_blobs,
        narrative=narrative,
    )
    # RECON-04's disclosure half. Built from the rows, so the origin/main counterparts it names
    # are the very rows this record classifies rather than a second, independent lookup that
    # could name different bytes.
    demo0_scope_limitation = build_demo0_scope_limitation(
        repository_root=repository_root,
        branch_blobs=branch_blobs,
        rows=rows,
        narrative=narrative,
    )
    adoption_gate = build_adoption_gate(repository_root=repository_root, rows=rows)

    unjudged = sorted(row["path"] for row in rows if row["judgement"] is None)
    judged_states = [row["outcome"]["final_state"] for row in rows if row["outcome"] is not None]
    return {
        "schema_version": "1.0.0",
        "generated_by": "hayes_verify.demo1a_reconciliation",
        "origin_main_commit": ORIGIN_MAIN_COMMIT,
        "merge_base_commit": MERGE_BASE_COMMIT,
        "branch_measurement_commit": BRANCH_MEASUREMENT_COMMIT,
        "charter_source_citation": {
            "role": "charter-source",
            "commit": BRANCH_MEASUREMENT_COMMIT,
            "path": CHARTER_SOURCE_PATH,
            "blob": charter_entry[1],
        },
        "charter_clauses": [{"id": clause, "quote": quote} for clause, quote in CHARTER_CLAUSES],
        "population_count": len(rows),
        "change_counts": _tally([row["change"] for row in rows], ("ADDED", "MODIFIED")),
        "presence_class_counts": _tally(
            [row["presence_class"] for row in rows], PRESENCE_CLASSES
        ),
        "group_counts": _tally([row["group"] for row in rows], groups),
        "authority_basis_counts": _tally(
            [row["authority_basis"] for row in rows], AUTHORITY_BASES
        ),
        "final_state_counts": _tally(judged_states, FINAL_STATES),
        "judged_count": len(rows) - len(unjudged),
        "record_status": "INCOMPLETE_JUDGEMENT" if unjudged else "COMPLETE",
        "unjudged_paths": unjudged,
        "judgement_review_state": "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER",
        "read_only_proof": read_only_proof,
        "capability_figures": capability_figures,
        "demo0_scope_limitation": demo0_scope_limitation,
        "adoption_gate": adoption_gate,
        "rows": rows,
    }


# ---------------------------------------------------------------------------------------------
# I. The record's checks on itself.
# ---------------------------------------------------------------------------------------------


def pinned_blob_maps(*, repository_root: Path) -> dict[str, dict[str, tuple[str, str]]]:
    """The blob map of each commit a citation may address, walked once per caller.

    The schema already confines a citation's `commit` to these two; this resolves what the
    citation says is there against what is actually there.
    """
    return {
        commit: walk_blobs(commit, repository_root=repository_root)
        for commit in (ORIGIN_MAIN_COMMIT, BRANCH_MEASUREMENT_COMMIT)
    }


def _cited_blob(entry: object) -> str | None:
    """The blob id of one `walk_blobs` entry (`(mode, blob)`), tolerating a bare blob id."""
    if isinstance(entry, tuple):
        return entry[1]
    return entry if isinstance(entry, str) else None


def citation_resolution_problems(record: dict, *, blob_maps: dict[str, dict]) -> list[str]:
    """Every judgement citation must resolve to the blob it names.

    A citation naming a path its commit does not carry (`CITATION_PATH_ABSENT`) or a blob that is
    not the one there (`CITATION_BLOB_MISMATCH`) is evidence of nothing, and a record carrying one
    is not a cited record (D20-07, T-20-18). Returned sorted, one string per failure.
    """
    problems: list[str] = []
    for row in record["rows"]:
        judgement = row["judgement"]
        if judgement is None:
            continue
        for citation in judgement["citations"]:
            commit = citation["commit"]
            blobs = blob_maps.get(commit)
            if blobs is None:
                problems.append(f"CITATION_COMMIT_UNKNOWN: {row['path']}: {commit}")
                continue
            blob = _cited_blob(blobs.get(citation["path"]))
            if blob is None:
                problems.append(
                    f"CITATION_PATH_ABSENT: {row['path']}: {commit}:{citation['path']}"
                )
            elif blob != citation["blob"]:
                problems.append(
                    f"CITATION_BLOB_MISMATCH: {row['path']}: {commit}:{citation['path']}"
                )
    return sorted(problems)


def _ruling_claim_patterns_in(value: object) -> list[str]:
    """The patterns one free-text value matches, or nothing at all if it is not text."""
    if not isinstance(value, str):
        return []
    return [
        pattern
        for pattern, regex in zip(RULING_CLAIM_PATTERNS, _RULING_CLAIM_REGEXES, strict=True)
        if regex.search(value)
    ]


def ruling_claim_hits(record: dict) -> list[str]:
    """Every agent-authored text reading as a claim that a developer ruled, approved or reviewed.

    Five places, because five is how many places this record has where an agent writes prose
    rather than deriving a value: the two `RULING_CLAIM_FIELDS` of every row's judgement, and the
    three `NARRATIVE_STATEMENT_LOCATIONS` -- `read_only_proof.statement`,
    `capability_figures.statement` and `demo0_scope_limitation.statement`. A row hit returns
    `"<path>: <field>: <pattern>"` and a narrative hit `"<block>: <field>: <pattern>"`, sorted.

    An empty list is only meaningful beside the non-vacuity controls that observe this sweep
    firing on an injected claim at each of the five places: a sweep never seen firing proves
    nothing about a clean result. Until plan 20-11 the three narrative statements were swept by
    nothing while T-20-19 claimed this covered agent-authored text as such (CR-02).
    """
    hits: list[str] = []
    for row in record.get("rows", []):
        judgement = row.get("judgement")
        if not isinstance(judgement, dict):
            continue
        for field in RULING_CLAIM_FIELDS:
            for pattern in _ruling_claim_patterns_in(judgement.get(field)):
                hits.append(f"{row['path']}: {field}: {pattern}")
    for block, field in NARRATIVE_STATEMENT_LOCATIONS:
        section = record.get(block)
        if not isinstance(section, dict):
            continue
        for pattern in _ruling_claim_patterns_in(section.get(field)):
            hits.append(f"{block}: {field}: {pattern}")
    return sorted(hits)


def narrative_disclaimer_problems(record: dict) -> list[str]:
    """Every narrative statement that has stopped disclosing its own agent authorship.

    Returns `"NARRATIVE_DISCLAIMER_MISSING: <block>"` per offending block, sorted. The shape is
    `disclosure_statement_problems`': a sorted list of problem strings, empty when there is
    nothing wrong. The pairing with `ruling_claim_hits` is deliberate -- that one refuses a
    statement for claiming a review that did not happen, this one refuses a statement for going
    quiet about the fact that none did. A statement can fail the second while passing the first
    simply by deleting a sentence.
    """
    problems: list[str] = []
    for block, field in NARRATIVE_STATEMENT_LOCATIONS:
        section = record.get(block)
        value = section.get(field) if isinstance(section, dict) else None
        if not isinstance(value, str) or NARRATIVE_DISCLAIMER_PHRASE not in value.lower():
            problems.append(f"{NARRATIVE_DISCLAIMER_MISSING}: {block}")
    return sorted(problems)


def _semantic_contradictions(
    record: dict, *, population: tuple[dict, ...], blob_maps: dict[str, dict]
) -> list[str]:
    """Everything the schema cannot express: that each stored value still equals the derivation
    that owns it. Returns one string per failure, in a stable order."""
    problems: list[str] = []
    rows = record["rows"]

    measured = [
        {key: row[key] for key in ("path", "change", "origin_blob", "base_blob")} for row in rows
    ]
    if measured != [dict(entry) for entry in population]:
        problems.append(
            "rows do not equal the enumerated population on (path, change, origin_blob, base_blob)"
        )

    for row in rows:
        outcome = row["outcome"]
        judgement = row["judgement"]
        if (outcome is None) != (judgement is None):
            problems.append(f"{row['path']}: judgement and outcome disagree on presence")
            continue
        if outcome is None or judgement is None:
            continue
        derived = derive_final_state(judgement["technical_state"], outcome["authority_blocked"])
        if (
            outcome["final_state"] != derived["final_state"]
            or outcome["precedence_arm"] != derived["precedence_arm"]
        ):
            problems.append(
                f"{row['path']}: stored final state {outcome['final_state']!r}/"
                f"{outcome['precedence_arm']!r} disagrees with the predicate "
                f"{derived['final_state']!r}/{derived['precedence_arm']!r}"
            )
        expected_blocked = row["authority_basis"] != NONE_BY_RULE or bool(
            judgement["depends_on_unheld_authority"]
        )
        if outcome["authority_blocked"] != expected_blocked:
            problems.append(
                f"{row['path']}: authority_blocked {outcome['authority_blocked']!r} disagrees "
                f"with the basis and the judgement"
            )

    expected_counts = {
        "change_counts": _tally([row["change"] for row in rows], ("ADDED", "MODIFIED")),
        "presence_class_counts": _tally(
            [row["presence_class"] for row in rows], PRESENCE_CLASSES
        ),
        "group_counts": _tally(
            [row["group"] for row in rows], tuple(record["group_counts"].keys())
        ),
        "authority_basis_counts": _tally(
            [row["authority_basis"] for row in rows], AUTHORITY_BASES
        ),
        "final_state_counts": _tally(
            [row["outcome"]["final_state"] for row in rows if row["outcome"] is not None],
            FINAL_STATES,
        ),
    }
    for key, expected in expected_counts.items():
        if record[key] != expected:
            problems.append(f"{key} is not a tally of the rows")
    if record["population_count"] != len(rows):
        problems.append("population_count is not the row count")

    unjudged = sorted(row["path"] for row in rows if row["judgement"] is None)
    if record["unjudged_paths"] != unjudged:
        problems.append("unjudged_paths is not the set of rows with no judgement")
    if record["judged_count"] + len(unjudged) != record["population_count"]:
        problems.append("judged_count plus the unjudged count is not population_count")
    expected_status = "INCOMPLETE_JUDGEMENT" if unjudged else "COMPLETE"
    if record["record_status"] != expected_status:
        problems.append(f"record_status {record['record_status']!r} disagrees with unjudged_paths")

    for row in rows:
        citation = row["classified_artifact_citation"]
        expected_citation = {
            "role": "classified-artifact",
            "commit": record["origin_main_commit"],
            "path": row["path"],
            "blob": row["origin_blob"],
        }
        if citation != expected_citation:
            problems.append(f"{row['path']}: classified-artifact citation does not equal its row")
        judgement = row["judgement"]
        if judgement is None:
            continue
        if expected_citation not in judgement["citations"]:
            problems.append(
                f"{row['path']}: the judgement does not cite its own classified artifact"
            )
    # The read-only proof's two claims about itself: that it disclosed every case its own module
    # declares unprovable, and that each layer's coverage is the module's rather than a widened
    # copy written into the record. A record that quietly dropped a disclosure or broadened a
    # layer's claimed coverage would still be schema-valid, which is why these are checked here.
    proof = record["read_only_proof"]
    if tuple(proof["unprovable"]) != UNPROVABLE_BY_THESE_LAYERS:
        problems.append("read_only_proof.unprovable is not the module's own disclosure list")
    for layer in proof["layers"]:
        expected_covers = LAYER_COVERAGE.get(layer["layer"])
        if expected_covers is None or tuple(layer["covers"]) != expected_covers:
            problems.append(
                f"read_only_proof layer {layer['layer']!r}: covers does not equal LAYER_COVERAGE"
            )

    problems.extend(citation_resolution_problems(record, blob_maps=blob_maps))
    return problems


def summarize_record(record: dict) -> dict:
    """The measured figures, for comparison against the pre-registered ground truth."""
    return {
        "population_count": record["population_count"],
        "change_counts": record["change_counts"],
        "presence_class_counts": record["presence_class_counts"],
        "group_counts": record["group_counts"],
        "authority_basis_counts": record["authority_basis_counts"],
        "judged_count": record["judged_count"],
        "record_status": record["record_status"],
    }


def _check_record(
    record: dict, *, population: tuple[dict, ...], blob_maps: dict[str, dict]
) -> None:
    problem = _first_error(Draft202012Validator(json.loads(SCHEMA_PATH.read_text("utf-8"))), record)
    if problem is not None:
        raise ReconciliationInvalidError(problem)
    contradictions = _semantic_contradictions(
        record, population=population, blob_maps=blob_maps
    )
    if contradictions:
        raise ReconciliationInvalidError(contradictions[0])
    claims = ruling_claim_hits(record)
    if claims:
        raise ReconciliationInvalidError(f"RULING_CLAIM_IN_RECORD: {claims[0]}")
    disclaimer_problems = narrative_disclaimer_problems(record)
    if disclaimer_problems:
        raise ReconciliationInvalidError(
            f"NARRATIVE_DISCLAIMER_PROBLEM: {disclaimer_problems[0]}"
        )
    statement_problems = capability_statement_problems(
        record["capability_figures"]["statement"]
    )
    if statement_problems:
        raise ReconciliationInvalidError(
            f"CAPABILITY_STATEMENT_PROBLEM: {statement_problems[0]}"
        )
    disclosure_problems = disclosure_statement_problems(
        record["demo0_scope_limitation"]["statement"]
    )
    if disclosure_problems:
        raise ReconciliationInvalidError(
            f"DEMO0_SCOPE_STATEMENT_PROBLEM: {disclosure_problems[0]}"
        )
    gate_problems = record["adoption_gate"]["problems"]
    if gate_problems:
        raise ReconciliationInvalidError(f"ADOPTION_GATE_PROBLEM: {gate_problems[0]}")


def write_record(
    record: dict,
    *,
    output_path: Path,
    population: tuple[dict, ...],
    repository_root: Path | None = None,
) -> None:
    """Schema validation, then the semantic checks (including citation resolution), then the
    ruling-claim sweep, then an atomic write. A record that fails any check leaves neither the
    output nor its temporary file behind."""
    root = REPOSITORY_ROOT if repository_root is None else Path(repository_root)
    # CR-01, U-01: the same confinement check as `build_record`, applied after resolving the
    # writer's own default root, and still before any check or write.
    if not repository_root_confirmed(repository_root=root):
        raise ReconciliationRefusedError(
            f"{REPOSITORY_ROOT_UNCONFIRMED}: git does not report {root} as its toplevel"
        )
    _check_record(
        record, population=population, blob_maps=pinned_blob_maps(repository_root=root)
    )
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
# I2. The markdown rendering (D20-02).
# ---------------------------------------------------------------------------------------------


def _cell(value: object) -> str:
    """One table cell, made safe for a single markdown row.

    A rationale carrying a pipe would shift every later cell one column left, and one carrying a
    newline would split the row in two -- in both cases producing a table that still parses while
    attributing a rationale to the wrong path. The pipe is escaped and every newline flattened to
    a space, so a row is always exactly one line with exactly the declared column count.
    """
    text = "" if value is None else str(value)
    text = text.replace("\r\n", " ").replace("\r", " ").replace("\n", " ")
    return text.replace("|", "\\|").strip()


def _table(rows: list[tuple], header: tuple[str, ...]) -> list[str]:
    """A markdown table: the header, its separator, then one line per row."""
    lines = [
        "| " + " | ".join(_cell(name) for name in header) + " |",
        "|" + "|".join("---" for _ in header) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(_cell(value) for value in row) + " |")
    return lines


def _count_table(counts: dict, header: str) -> list[str]:
    """A tally rendered as two columns, in the record's own key order."""
    return _table([(name, value) for name, value in counts.items()], (header, "count"))


def _blob_prefix(value: str) -> str:
    return value[:MARKDOWN_BLOB_PREFIX_LENGTH]


def _citation_cell(citation: dict) -> str:
    """One citation as commit prefix, path and blob prefix -- the same triple every row carries."""
    return (
        f"`{_blob_prefix(citation['commit'])}:{citation['path']}` "
        f"blob `{_blob_prefix(citation['blob'])}`"
    )


def _flat_facts(facts: dict) -> list[tuple[str, object]]:
    """A layer's measured facts, flattened one level so a nested reflog entry renders as rows."""
    flat: list[tuple[str, object]] = []
    for name, value in facts.items():
        if isinstance(value, dict):
            flat.extend((f"{name}.{inner}", inner_value) for inner, inner_value in value.items())
        else:
            flat.append((name, value))
    return flat


def _heading(index: int) -> list[str]:
    return ["", f"## {MARKDOWN_SECTION_TITLES[index]}", ""]


def _row_cells(row: dict) -> tuple:
    """One population row's nine cells. An unjudged row renders `unjudged` rather than being
    omitted: a reader counting rows must see the whole population, not only the judged part."""
    judgement = row["judgement"]
    outcome = row["outcome"]
    return (
        row["path"],
        row["change"],
        row["presence_class"],
        row["authority_basis"],
        MARKDOWN_UNJUDGED if judgement is None else judgement["technical_state"],
        MARKDOWN_UNJUDGED if outcome is None else outcome["final_state"],
        MARKDOWN_NOT_APPLICABLE if judgement is None else judgement["charter_clause"],
        MARKDOWN_NOT_APPLICABLE if judgement is None else judgement["rationale"],
        _blob_prefix(row["origin_blob"]),
    )


def render_record_markdown(record: dict) -> str:
    """The record rendered as markdown. Pure: it reads the record and nothing else.

    No git call, no file read, no clock, no ambient state. Every figure comes from the record, so
    this rendering cannot report a number the record does not carry -- which is what lets
    `tests/test_demo1a_reconciliation_markdown.py`'s
    `::test_the_committed_markdown_equals_a_fresh_render` compare the tracked markdown against a
    fresh render of the tracked record and treat any difference as drift rather than as an
    authoring choice.

    Raises `ReconciliationInvalidError` if any row carries a group `GROUP_RENDER_ORDER` omits.
    """
    rows = record["rows"]
    unknown = sorted({row["group"] for row in rows} - set(GROUP_RENDER_ORDER))
    if unknown:
        raise ReconciliationInvalidError(f"MARKDOWN_GROUP_NOT_RENDERED: {unknown}")

    lines: list[str] = [
        MARKDOWN_TITLE,
        "",
        f"Rendered from `{MARKDOWN_RECORD_SOURCE}` by `{record['generated_by']}`. Every figure",
        "below is read from that record; nothing here is re-derived and nothing is typed.",
        "",
        f"Judgement review state: **{record['judgement_review_state']}**. The judgements in this",
        "document are agent-authored and carry no developer review.",
    ]

    lines += _heading(0)
    lines += _table(
        [
            ("origin/main commit", f"`{record['origin_main_commit']}`"),
            ("merge base commit", f"`{record['merge_base_commit']}`"),
            ("branch measurement commit", f"`{record['branch_measurement_commit']}`"),
            ("record status", record["record_status"]),
            ("charter source", _citation_cell(record["charter_source_citation"])),
        ],
        ("field", "value"),
    )

    lines += _heading(1)
    lines += [
        (
            f"Population: **{record['population_count']}** paths, one row each (D20-02). "
            f"Judged: **{record['judged_count']}**. "
            f"Unjudged: **{len(record['unjudged_paths'])}**."
        ),
        "",
        "### Change",
        "",
        *_count_table(record["change_counts"], "change"),
        "",
        "### Presence class",
        "",
        *_count_table(record["presence_class_counts"], "presence class"),
        "",
        "### Group",
        "",
        *_count_table(record["group_counts"], "group"),
        "",
        "### Authority basis",
        "",
        *_count_table(record["authority_basis_counts"], "authority basis"),
        "",
        "### Final state",
        "",
        *_count_table(record["final_state_counts"], "final state"),
    ]

    proof = record["read_only_proof"]
    lines += _heading(2)
    lines += [
        (
            f"All layers hold: **{proof['all_layers_hold']}**. "
            f"origin/main-only commits: **{proof['origin_only_commit_count']}**."
        ),
        "",
        *_table(
            [
                (
                    layer["layer"],
                    layer["holds"],
                    MARKDOWN_NOT_APPLICABLE if layer["reason"] is None else layer["reason"],
                    "; ".join(layer["covers"]),
                )
                for layer in proof["layers"]
            ],
            ("layer", "holds", "reason", "covers"),
        ),
        "",
        "### Measured facts",
        "",
        *_table(
            [
                (layer["layer"], name, value)
                for layer in proof["layers"]
                for name, value in _flat_facts(layer["facts"])
            ],
            ("layer", "fact", "value"),
        ),
        "",
        "### Not provable by any layer above",
        "",
        *_table([(case,) for case in proof["unprovable"]], ("case",)),
        "",
        proof["statement"],
    ]

    figures = record["capability_figures"]
    onboarding = figures["onboarding_figures"]
    demo0 = figures["demo0_figures"]
    lines += _heading(3)
    lines += [
        *_table(
            [
                ("supported controls", onboarding["supported_control_count"]),
                ("unsupported controls", onboarding["unsupported_control_count"]),
                ("baseline registry version", onboarding["baseline_registry_version"]),
                ("authority", onboarding["authority"]),
                ("support definition", onboarding["support_definition"]),
                ("registry path", f"`{onboarding['registry_path']}`"),
                (
                    "registry status",
                    "; ".join(
                        f"{name}: {value}"
                        for name, value in onboarding["registry_status_fields"].items()
                    ),
                ),
                ("inventory citation", _citation_cell(onboarding["inventory_citation"])),
                ("registry citation", _citation_cell(onboarding["registry_citation"])),
            ],
            ("origin/main onboarding inventory", "value"),
        ),
        "",
        *_table(
            [
                ("control population", demo0["control_population"]),
                ("demo eligible", demo0["demo_eligible_count"]),
                ("support definition", demo0["support_definition"]),
                ("citation", _citation_cell(demo0["citation"])),
            ],
            ("DEMO-0", "value"),
        ),
        "",
        f"Relationship: **{figures['relationship']}**.",
        "",
        figures["statement"],
    ]

    scope = record["demo0_scope_limitation"]
    lines += _heading(4)
    lines += [
        (
            f"Describes: **{scope['describes']}**. "
            f"Acceptance re-opened: **{scope['acceptance_reopened']}**."
        ),
        "",
        *_table(
            [
                (entry["spec_item"], entry["spec_phrase"], entry["status"])
                for entry in scope["component_statuses"]
            ],
            ("spec item", "component", "status DEMO-0 recorded"),
        ),
        "",
        *_table(
            [
                (
                    entry["spec_item"],
                    f"`{entry['path']}`",
                    entry["group"],
                    _citation_cell(entry["citation"]),
                )
                for entry in scope["origin_main_counterparts"]
            ],
            ("spec item", "origin/main counterpart", "group", "citation"),
        ),
        "",
        f"DEMO-0's authority record: {_citation_cell(scope['authority_record_citation'])}.",
        "",
        f"Byte-unchanged check: `{scope['demo0_artifacts_byte_unchanged_check']}`.",
        "",
        scope["statement"],
    ]

    gate = record["adoption_gate"]
    lines += _heading(5)
    lines += [
        *_table(
            [
                ("manifest", f"`{gate['manifest_path']}`"),
                ("entries", gate["entry_count"]),
                ("state", gate["adoption_set_state"]),
                ("problems", len(gate["problems"])),
            ],
            ("field", "value"),
        ),
        "",
        "### Enforcing checks",
        "",
        *_table([(f"`{name}`",) for name in gate["enforcing_tests"]], ("check",)),
    ]

    lines += _heading(6)
    by_group: dict[str, list[dict]] = {group: [] for group in GROUP_RENDER_ORDER}
    for row in rows:
        by_group[row["group"]].append(row)
    for group in GROUP_RENDER_ORDER:
        group_rows = by_group[group]
        lines += [f"### {group}", "", f"{len(group_rows)} rows.", ""]
        lines += _table([_row_cells(row) for row in group_rows], MARKDOWN_ROW_COLUMNS)
        lines.append("")

    return "\n".join(lines).rstrip("\n")


def write_markdown(text: str, *, output_path: Path) -> None:
    """UTF-8 bytes, LF newlines, exactly one trailing newline -- an atomic `.tmp` write plus
    `os.replace`, unlinking the temporary file on any failure.

    Copied in shape from `demo0_report.write_report`, the precedent this repository already uses
    for writing a rendered document, so a failed render leaves neither a partial output nor a
    stray temporary file behind.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text = text + "\n"
    data = text.encode("utf-8")
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("wb") as handle:
            handle.write(data)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# J. CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Build the reconciliation record and write it to `--output`. Reproduction is always
    `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation` (T-1-28)."""
    parser = argparse.ArgumentParser(
        description="Build the DEMO-1A origin/main reconciliation record (RECON-01)."
    )
    parser.add_argument("--repository-root", default=None, help="Repository root to read.")
    parser.add_argument("--output", default=None, help="Record output path.")
    parser.add_argument(
        "--markdown-output", default=None, help="Markdown rendering output path."
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="Build and check the record, print its measured counts, and write nothing.",
    )
    args = parser.parse_args(argv)
    repository_root = (
        Path(args.repository_root) if args.repository_root is not None else REPOSITORY_ROOT
    )
    # WR-02: the two output defaults are resolved from the parsed `repository_root`, not from the
    # module constants, so `--repository-root` and the output paths always describe one tree.
    default_outputs = default_output_paths(repository_root)
    output_path = Path(args.output) if args.output is not None else default_outputs["record"]
    markdown_path = (
        Path(args.markdown_output)
        if args.markdown_output is not None
        else default_outputs["markdown"]
    )

    try:
        # Enumerated a second time on purpose: the writer's row-versus-population check is only
        # worth running against an independent enumeration.
        population = enumerate_population(repository_root=repository_root)
        record = build_record(repository_root=repository_root)
    except ReconciliationRefusedError as exc:
        print(f"ReconciliationRefusedError: {exc}", file=sys.stderr)
        return EXIT_RECORD_REFUSED

    try:
        if args.summary_only:
            _check_record(
                record,
                population=population,
                blob_maps=pinned_blob_maps(repository_root=repository_root),
            )
        else:
            write_record(
                record,
                output_path=output_path,
                population=population,
                repository_root=repository_root,
            )
            # Rendered from the record's own bytes as just written, rather than from the in-memory
            # object: the markdown is then a rendering of exactly what is on disk, which is what
            # the committed-equals-a-fresh-render check compares against.
            written = json.loads(output_path.read_bytes().decode("utf-8"))
            write_markdown(render_record_markdown(written), output_path=markdown_path)
    except ReconciliationInvalidError as exc:
        print(f"ReconciliationInvalidError: {exc}", file=sys.stderr)
        return EXIT_RECORD_INVALID

    if args.summary_only:
        print(json.dumps(summarize_record(record), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
