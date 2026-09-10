"""The four-state publication classifier AUTH-02 rests on (D15-06, D15-07, D15-09, D15-11).

AUTH-02's literal first sentence is that published, candidate and activated authority must be
*"distinguishable and never conflated."* `UNRESOLVED` is a **deliberate fourth state added to a
three-state requirement** -- a cited source path fitting none of `PUBLISHED` / `CANDIDATE` /
`ACTIVATED` (a read failure, a genuinely missing path, a `.gitignore`d path) is not silently read
as `CANDIDATE`; conflating "unknown" with "candidate" is exactly what D15-11 exists to prevent.
The precedent for this shape is plan `13-02`'s enforcement-kind classifier,
`tests/test_governance_coverage_phase_seven_security.py::_block_enforcement_kind` /
`_row_enforcement_kind` (lines 723-822): a pure function taking already-resolved facts as
parameters (never re-deriving them from a live read), a strict precedence order stated in its own
docstring, and every branch that could plausibly guess instead returning the fail-closed state.

This module is pure: no `subprocess`, no filesystem read, no import of plan `15-01`'s git reader
module. Every fact this module's functions act on arrives as a parameter -- the facts are
*produced* by that reader's own `path_git_state` function, never called from inside this module,
so a synthetic test caller can drive every branch without a live git read.

`tests/test_demo0_source_classifier.py` names the gate for each control:
`::test_every_decision_table_row_lands_in_its_own_classification_and_reason`,
`::test_draft_naming_beats_the_git_clean_rule`,
`::test_the_draft_matcher_demotes_the_real_ems_collision_by_name`,
`::test_the_draft_matcher_does_not_fire_on_unrelated_names`,
`::test_a_read_failure_and_a_missing_path_are_both_unresolved_with_distinct_reasons`,
`::test_a_gitignored_path_is_unresolved_not_candidate`,
`::test_the_two_live_tracked_and_modified_ems_registries_classify_candidate`,
`::test_the_two_untracked_ems_onboarding_files_classify_candidate`,
`::test_the_activated_partition_is_empty_over_the_real_source_ledger`,
`::test_the_classifier_can_reach_activated_given_a_published_activation_record`.
"""

from __future__ import annotations

import re
from typing import Final

# The four closed classification states (D15-06/D15-07/D15-09/D15-11).
PUBLISHED: Final[str] = "PUBLISHED"
CANDIDATE: Final[str] = "CANDIDATE"
ACTIVATED: Final[str] = "ACTIVATED"
UNRESOLVED: Final[str] = "UNRESOLVED"

SOURCE_CLASSIFICATIONS: Final[frozenset[str]] = frozenset(
    {PUBLISHED, CANDIDATE, ACTIVATED, UNRESOLVED}
)

# The eight closed reason codes, one or more per classification, so a recorded row always carries
# both "which of the four states" and "which of the table's branches produced it."
SOURCE_READ_FAILED: Final[str] = "SOURCE_READ_FAILED"
SOURCE_PATH_ABSENT: Final[str] = "SOURCE_PATH_ABSENT"
SOURCE_PATH_GITIGNORED: Final[str] = "SOURCE_PATH_GITIGNORED"
SOURCE_DRAFT_NAMED: Final[str] = "SOURCE_DRAFT_NAMED"
SOURCE_UNTRACKED: Final[str] = "SOURCE_UNTRACKED"
SOURCE_TRACKED_BUT_MODIFIED: Final[str] = "SOURCE_TRACKED_BUT_MODIFIED"
SOURCE_COMMITTED_AND_CLEAN: Final[str] = "SOURCE_COMMITTED_AND_CLEAN"
SOURCE_ACTIVATED_BY_PUBLISHED_RECORD: Final[str] = "SOURCE_ACTIVATED_BY_PUBLISHED_RECORD"

CLASSIFICATION_REASONS: Final[frozenset[str]] = frozenset(
    {
        SOURCE_READ_FAILED,
        SOURCE_PATH_ABSENT,
        SOURCE_PATH_GITIGNORED,
        SOURCE_DRAFT_NAMED,
        SOURCE_UNTRACKED,
        SOURCE_TRACKED_BUT_MODIFIED,
        SOURCE_COMMITTED_AND_CLEAN,
        SOURCE_ACTIVATED_BY_PUBLISHED_RECORD,
    }
)

# Matches "_draft" or ".draft" as a whole path-segment-or-suffix token immediately before the
# final extension, a directory boundary, or the end of the basename -- never a bare substring.
# 15-RESEARCH.md § Decision-by-Decision Guidance #6, hand-verified against both named cases.
_DRAFT_NAME_RE: Final[re.Pattern[str]] = re.compile(r"(?:^|[_./])draft(?:[_.]|$)", re.IGNORECASE)


def is_draft_named(path: str) -> bool:
    """D15-07: draft-naming demotes a tracked, clean file to `CANDIDATE`, overriding the git-clean
    rule. AUTH-02's literal wording names only `_draft`; D15-07 requires `.draft` too, because the
    one live collision in `../ems` -- `config/license_compliance_policy.draft.yaml` -- is a
    `.draft.` form. A matcher written to AUTH-02's literal `_draft`-only wording would miss that
    file silently, which is exactly the failure D15-07 exists to prevent.

    Matches on the basename only (the final path segment), so a directory segment named `draft/`
    can never demote every file beneath it -- only the file's own name is inspected."""
    basename = path.rsplit("/", 1)[-1]
    return bool(_DRAFT_NAME_RE.search(basename))


def published_activation_record(record: dict | None) -> bool:
    """D15-09's definition of `ACTIVATED` -- *"a source whose authority has been activated by a
    published activation record"* -- made executable. `True` only when `record` is a `dict`
    carrying **all** of: a truthy `activation_record_path`, `record_classification == PUBLISHED`,
    and a truthy `activated_source_path`. A `record_classification` of anything other than
    `PUBLISHED` (in particular `CANDIDATE`) must return `False` here: crediting a candidate-sourced
    activation record would treat a `CANDIDATE` source as published authority, the precise
    inversion AUTH-02 exists to forbid, committed inside the definition of the vocabulary that
    forbids it (15-RESEARCH.md Pitfall 3; D15-09)."""
    if not isinstance(record, dict):
        return False
    return (
        bool(record.get("activation_record_path"))
        and record.get("record_classification") == PUBLISHED
        and bool(record.get("activated_source_path"))
    )


def classify_source(
    *,
    exists: bool,
    tracked: bool,
    modified: bool,
    ignored: bool,
    draft_named: bool,
    read_failed: bool,
    activation_record: dict | None = None,
) -> dict:
    """Classifies one cited source path into exactly one of `PUBLISHED` / `CANDIDATE` /
    `ACTIVATED` / `UNRESOLVED`, from six already-resolved facts plus an optional activation
    record. Takes its inputs as parameters, never re-derives them from a live read -- a synthetic
    test caller controls its own inputs entirely, exactly as `_block_enforcement_kind` takes
    `collected`/`declared` as parameters rather than re-deriving them (its own WR-08 note).

    Precedence order, applied top to bottom, first match wins:

    1. `read_failed` -- `UNRESOLVED` / `SOURCE_READ_FAILED`. Checked first, before even the
       `ACTIVATED` branch below: an unreadable source can never be recorded as anything else,
       including a spoofed activation. This is the Claude's-Discretion ruling that a read failure
       and a genuinely missing path must never collapse into one state, and that read-failure
       outranks absence.
    2. A valid `activation_record` (D15-09) -- `ACTIVATED` / `SOURCE_ACTIVATED_BY_PUBLISHED_RECORD`.
       Checked immediately after row 1, ahead of every git-derived row below, because an activation
       record is D15-09's own higher-order authority signal when it validly exists. No branch below
       this one can ever downgrade a validly activated source.
    3. `not exists` -- `UNRESOLVED` / `SOURCE_PATH_ABSENT`. D15-11: a cited path that does not
       exist at all, not merely untracked, is genuinely unclassifiable by the three-state
       vocabulary alone -- defaulting it to `CANDIDATE` would conflate "unknown" with "candidate".
    4. `ignored` -- `UNRESOLVED` / `SOURCE_PATH_GITIGNORED`. D15-11: a `.gitignore`d file is
       neither committed nor a normal untracked candidate.
    5. `draft_named` -- `CANDIDATE` / `SOURCE_DRAFT_NAMED`. **Sits above rows 6-7 deliberately**
       (D15-07): this is the only way `../ems/config/license_compliance_policy.draft.yaml` --
       tracked and clean, so `PUBLISHED` by git alone -- lands `CANDIDATE`. Draft-naming overrides
       the git-clean rule, not the reverse.
    6. `not tracked` -- `CANDIDATE` / `SOURCE_UNTRACKED`.
    7. `modified` -- `CANDIDATE` / `SOURCE_TRACKED_BUT_MODIFIED`. D15-01/D15-02's blob/tree
       divergence: the working-tree content is a candidate, never authority.
    8. Otherwise (`tracked`, not `modified`, not `ignored`, `exists`, not `draft_named`, not
       `read_failed`) -- `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN`. D15-06: a committed, clean
       object is `PUBLISHED`, exactly as AUTH-02 words it.

    Rows 6, 7 and 8 partition the remaining space with no gap between them, so there is no
    fall-through case left after row 8 in the precedence order above -- the trailing
    `raise AssertionError` is a structural backstop proving the table is exhaustive, not a
    reachable branch; it should never fire against any real caller.
    """
    facts = {
        "exists": exists,
        "tracked": tracked,
        "modified": modified,
        "ignored": ignored,
        "draft_named": draft_named,
        "read_failed": read_failed,
    }

    # Row 1 -- read failure outranks every other predicate, including the activation branch.
    if read_failed:
        return {"classification": UNRESOLVED, "reason": SOURCE_READ_FAILED, "facts": facts}

    # D15-09 -- a valid published activation record reaches ACTIVATED, checked right after the
    # read-failure guard so a spoofed or candidate-sourced record can never masquerade as one.
    if activation_record is not None and published_activation_record(activation_record):
        return {
            "classification": ACTIVATED,
            "reason": SOURCE_ACTIVATED_BY_PUBLISHED_RECORD,
            "facts": facts,
        }

    # Row 2 -- a cited path that genuinely does not exist.
    if not exists:
        return {"classification": UNRESOLVED, "reason": SOURCE_PATH_ABSENT, "facts": facts}

    # Row 3 -- a .gitignore'd path is neither committed nor a normal untracked candidate.
    if ignored:
        return {"classification": UNRESOLVED, "reason": SOURCE_PATH_GITIGNORED, "facts": facts}

    # Row 4 -- D15-07: draft-naming overrides the git-clean rule, so this sits above rows 5-7.
    if draft_named:
        return {"classification": CANDIDATE, "reason": SOURCE_DRAFT_NAMED, "facts": facts}

    # Row 5 -- untracked, whether draft-named or not (draft-naming is an independent reason to
    # land in CANDIDATE, not required -- row 4 already caught the draft-named case above).
    if not tracked:
        return {"classification": CANDIDATE, "reason": SOURCE_UNTRACKED, "facts": facts}

    # Row 6 -- tracked but modified: blob/tree divergence, working-tree content is a candidate.
    if modified:
        return {"classification": CANDIDATE, "reason": SOURCE_TRACKED_BUT_MODIFIED, "facts": facts}

    # Row 7 -- tracked, clean, exists, not ignored, not draft-named: the baseline positive case.
    if tracked and not modified:
        return {"classification": PUBLISHED, "reason": SOURCE_COMMITTED_AND_CLEAN, "facts": facts}

    # Structural backstop only -- rows 5, 6 and 7 above partition the remaining space
    # exhaustively, so no real caller can reach this line. An explicit raise rather than an
    # implicit `None` return, so a defect that somehow reaches here fails loudly.
    raise AssertionError("classify_source fell through its own decision table")


def classify_from_git_state(
    path: str, git_state: dict, *, activation_record: dict | None = None
) -> dict:
    """Thin adapter translating plan `15-01`'s `path_git_state`-shaped dict into
    `classify_source`'s six booleans, deriving `draft_named` from `is_draft_named(path)` and
    `read_failed` from `git_state["provider_error"] is not None`. Kept separate from
    `classify_source` itself so a synthetic test caller can drive the classifier directly without
    constructing a git-state dict at all."""
    return classify_source(
        exists=bool(git_state["exists"]),
        tracked=bool(git_state["tracked"]),
        modified=bool(git_state["modified"]),
        ignored=bool(git_state["ignored"]),
        draft_named=is_draft_named(path),
        read_failed=git_state["provider_error"] is not None,
        activation_record=activation_record,
    )


def eligibility_authority_admission(classification, *, source_path):
    # RED-OBSERVATION STAND-IN -- replaced by Task 2. Admits everything on purpose.
    return {"admitted": True, "refusal_reason": None}
