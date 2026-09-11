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

Plan `15-11` closed 15-REVIEW.md's CR-06 (an activation record for another path, or a
self-attested one, could reach `ACTIVATED`) and pinned D15-19's placement ruling, gated by:
`::test_an_activation_record_for_another_path_never_activates_this_one`,
`::test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record`,
`::test_a_self_attested_activation_record_is_not_published_authority`,
`::test_activation_precedence_matches_the_recorded_d15_19_ruling`.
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

# Matches "_draft", ".draft" or "-draft" (WR-10), including a plural suffix ("s") and a
# "v"-plus-digits version suffix ("v2") (GC-WR-06), as a whole path-segment-or-suffix token
# immediately before the final extension, a directory boundary, or the end of the basename --
# never a bare substring. 15-RESEARCH.md § Decision-by-Decision Guidance #6, hand-checked against
# both named cases at research time. GC-WR-06 measured the pre-fix pattern missing `_draft2`,
# `_drafts`, `_draftv2` and `.DRAFT.` forms -- each requiring `draft` to be followed immediately
# by `_`/`.`/`-`/end-of-string, which a trailing digit, plural `s`, or `v`-plus-digits is not. The
# three accepted suffix forms are, in the order the regex tries them: a plural `s` (`drafts?`), a
# `v`-plus-digits version marker (`(?:v\d+)?`), or neither -- followed by a negative lookahead
# refusing a further lowercase letter, so `drafting`/`draftsman`/`overdraft`/`redraft` still never
# match. This plan pins the decision that a bare trailing `v` with no digits (`draftv`) is NOT
# itself a version suffix -- `policy_draftv.json` is a named negative in
# tests/test_demo0_source_classifier.py, in
# ::test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms, which is what
# `is_draft_named` below is exercised through, alongside
# ::test_the_draft_matcher_demotes_the_real_ems_collision_by_name,
# ::test_the_draft_matcher_does_not_fire_on_unrelated_names, and
# ::test_the_draft_matcher_catches_hyphenated_draft_forms.
_DRAFT_NAME_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:^|[_.\-/])drafts?(?:v\d+)?(?![a-z])", re.IGNORECASE
)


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


def is_repository_relative_path(path: object) -> bool:
    """GC-WR-02 (pure layer): a pure copy of `demo0_git_reader._path_is_repository_relative` as
    left by plan `15-20`'s GC-IN-01 NUL-byte refusal. This module keeps no dependency on the
    reader module at all (no `subprocess`, no filesystem read, per this module's own top-level
    docstring), so the check is duplicated here rather than called across the module boundary.
    Refuses a `path` that is empty, not a `str`, absolute (a POSIX leading `/` or `\\`, a Windows
    drive anchor, or a UNC root), escapes the repository root via a `..` segment, or carries a NUL
    byte -- checked before `published_activation_record` will ever trust an
    `activation_record_path` as confined to the repository it is claimed to belong to.

    The drift guard proving this copy has not diverged from the reader's own function is, in
    `tests/test_demo0_source_classifier.py`,
    `test_the_classifier_and_reader_agree_on_repository_relative_paths`; it cannot be a pre-fix
    behavioural RED (the function does not exist before this plan), so its RED observation is the
    neutralised control recorded in `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-21`."""
    if not isinstance(path, str) or not path:
        return False
    if "\x00" in path:
        return False
    if path[0] in ("/", "\\"):
        return False
    if re.match(r"^[A-Za-z]:", path):
        return False
    segments = re.split(r"[\\/]", path)
    return ".." not in segments


# GC2-WR-01: a segment matching the short-name shape, a tilde followed immediately by a digit --
# this platform resolves an 8.3 short name (e.g. `RECORD~1`) to the same file as its long form.
_SHORT_NAME_SEGMENT_RE: Final[re.Pattern[str]] = re.compile(r"~\d")


def is_canonical_repository_path(path: object) -> bool:
    """GC2-WR-01: a path is canonical only when there is exactly one way this platform's
    filesystem and git both resolve it -- refuse, never normalise (developer ruling 2026-09-10,
    verbatim "Refuse, don't normalise (Recommended)", `.planning/STATE.md` section Decisions,
    entry "Round-3 planner choices confirmed"). Refuses `path` when any of these hold:

    - `not is_repository_relative_path(path)` -- non-`str`, empty, NUL-carrying, a leading `/` or
      `\\`, a drive anchor, or a `..` segment;
    - a backslash appears anywhere -- this platform accepts it as a path separator, so a
      backslash-spelled path resolves to the same file as its forward-slash form;
    - a colon appears anywhere -- a colon-suffixed segment is this platform's own NTFS alternate
      data stream syntax, naming the same underlying file;
    - `path.split("/")` has an empty segment -- refuses a leading, trailing, or doubled separator;
    - a segment is exactly `.` or `..` -- refuses a leading dot-slash and an interior dot segment
      (`..` is already refused by `is_repository_relative_path` above; re-checked here so this
      predicate is self-contained);
    - a segment ends in `.` or a space -- this platform silently strips both from the name it
      actually opens, so the stored spelling and the trimmed one name the same file;
    - a segment matches the short-name shape, a tilde followed by a digit
      (`_SHORT_NAME_SEGMENT_RE`) -- this platform resolves an 8.3 short name to the same file as
      its long form.

    Canonical form is refuse, not normalise: this function never rewrites a path, only answers
    whether the one given is already in the one true spelling. Rewriting would reintroduce git's
    own relative-path resolution as an input to a security-relevant decision -- exactly the shape
    that left the reader-backed resolver's leading-dot-slash leg vulnerable before this plan.
    Pinned by
    `tests/test_demo0_source_classifier.py::test_the_canonical_repository_path_predicate_is_pinned`.
    """
    if not is_repository_relative_path(path):
        return False
    if "\\" in path:
        return False
    if ":" in path:
        return False
    segments = path.split("/")
    if any(segment == "" for segment in segments):
        return False
    if any(segment in (".", "..") for segment in segments):
        return False
    if any(segment.endswith((".", " ")) for segment in segments):
        return False
    return not any(_SHORT_NAME_SEGMENT_RE.search(segment) for segment in segments)


def activation_record_path_is_admissible(
    activation_record_path: object, *, source_path: object
) -> bool:
    """GC2-WR-01: the one predicate both `published_activation_record` (below, this module) and
    `demo0_authority_record.classify_source_with_activation_record` (the reader-backed resolver)
    call, so the two layers cannot drift apart from each other (T-15-403) -- neither layer keeps
    its own copy of this rule. `True` only when **both** of these hold:

    - `is_canonical_repository_path(activation_record_path)` and
      `is_canonical_repository_path(source_path)` -- both paths must already be in canonical form
      (refuse, never normalise); a non-canonical spelling of *either* path is refused outright,
      per the developer ruling's "canonicalise both paths";
    - `activation_record_path.casefold() != source_path.casefold()` -- the two paths must not name
      the same file once letter case is ignored, because this platform resolves paths
      case-insensitively. A record naming itself, in any letter case, can never be its own
      activation authority (T-15-333).

    A `False` from either `is_canonical_repository_path` call short-circuits before the casefold
    comparison ever runs, so a non-`str` or otherwise malformed path is refused here exactly as
    `is_repository_relative_path` already refused it before this plan."""
    if not is_canonical_repository_path(activation_record_path):
        return False
    if not is_canonical_repository_path(source_path):
        return False
    return activation_record_path.casefold() != source_path.casefold()


def published_activation_record(
    record: dict | None, *, source_path: str, record_git_state: dict | None
) -> bool:
    """D15-09's definition of `ACTIVATED` -- *"a source whose authority has been activated by a
    published activation record"* -- made executable, closing 15-REVIEW.md's CR-06 and, at this
    pure layer, GC-WR-02. `True` only when **all** of these hold:

    - `record` is a `dict`;
    - `record.get("activated_source_path") == source_path`, an exact string match against the
      non-empty path actually being classified (T-15-121: a record naming a different path can
      never activate this one);
    - `record.get("activation_record_path")` is a non-empty `str`;
    - `activation_record_path_is_admissible(activation_record_path, source_path=source_path)`
      (T-15-334/T-15-333, GC2-WR-01, replacing this function's former separate repository-relative
      and raw-equality checks): both the record's own path and `source_path` must already be in
      canonical form -- confined to the repository (never `..`-escaping, absolute, drive-anchored,
      a UNC root, or NUL-carrying, T-15-334), with no backslash, no colon, no empty/`.`/`..`
      segment, no segment ending in `.` or a space, and no short-name segment -- and, compared
      with `str.casefold()` because this platform resolves paths case-insensitively, the two paths
      must not name the same file (T-15-333): a record cannot name itself, in any spelling or
      letter case, as the source it activates -- a file cannot be its own activation authority.
      Refuse, not normalise: a non-canonical spelling is refused outright, never rewritten first
      (developer ruling 2026-09-10, verbatim "Refuse, don't normalise (Recommended)",
      `.planning/STATE.md` section Decisions, entry "Round-3 planner choices confirmed").
    - `record_git_state` is a `dict`;
    - `record_git_state.get("path") == activation_record_path` (T-15-335, GC-WR-02): the supplied
      git state must have been measured for the record's own path, never a state that carries no
      `"path"` at all or a different path's -- otherwise a caller could bind any PUBLISHED-shaped
      state to any record path it likes, regardless of what that state actually described.
    - `classify_from_git_state(record["activation_record_path"], record_git_state)` -- called with
      no activation arguments, so it cannot itself recurse into `ACTIVATED` -- returns `PUBLISHED`.

    The record's own self-declared `record_classification` is **never** read here (T-15-122):
    whether the record is published is a git fact about the record's own path, derived exactly the
    same way any other source's publication is derived (D15-06), never a self-attestation inside
    the record's own content. A record with no `record_classification` key at all is judged solely
    on its measured own-path git state; a record that declares `record_classification: PUBLISHED`
    but whose own path is untracked, absent, or unreadable is judged `False` all the same.

    **What this predicate cannot prove (GC-WR-02, T-15-337, accepted residual).** This module is
    pure by design (this module's own docstring): `record` and `record_git_state` are whatever the
    caller supplies. The three refusals above bind the record's content, its claimed path, and its
    git state to each other and to the repository -- but this function cannot itself prove that
    `record` was actually read from `activation_record_path`'s own committed blob, or that
    `record_git_state` actually came from `demo0_git_reader.path_git_state(activation_record_path)`
    rather than a caller-fabricated dict that merely happens to carry the right `"path"` value.
    That provenance binding belongs to an impure caller,
    `demo0_authority_record.classify_source_with_activation_record`: it obtains the git state
    from `path_git_state(activation_record_path)` and the record content from
    `read_blob_bytes_at` at the resolved HEAD commit, closing this residual at the reader-backed
    layer (GC-WR-02, T-15-337, gap-closure plan `15-22`). The AST guard pinning it, and this
    module's own internal forwarding, as the only call sites that may ever supply these facts is
    named `test_only_the_reader_backed_resolver_supplies_activation_facts` in
    `tests/test_demo0_authority_record.py`. D15-19 caps the harm of this residual at relabelling
    a genuinely `PUBLISHED` row `ACTIVATED` -- it can never resurrect a `CANDIDATE` or
    `UNRESOLVED` row (`classify_source`'s own row 7 placement, re-verified in this plan)."""
    if not isinstance(record, dict):
        return False
    if not isinstance(source_path, str) or source_path == "":
        return False
    if record.get("activated_source_path") != source_path:
        return False
    activation_record_path = record.get("activation_record_path")
    if not isinstance(activation_record_path, str) or activation_record_path == "":
        return False
    if not activation_record_path_is_admissible(activation_record_path, source_path=source_path):
        return False
    if not isinstance(record_git_state, dict):
        return False
    if record_git_state.get("path") != activation_record_path:
        return False
    own_state = classify_from_git_state(activation_record_path, record_git_state)
    return own_state["classification"] == PUBLISHED


def classify_source(
    *,
    exists: bool,
    tracked: bool,
    modified: bool,
    ignored: bool,
    draft_named: bool,
    read_failed: bool,
    activation_record: dict | None = None,
    source_path: str | None = None,
    activation_record_git_state: dict | None = None,
) -> dict:
    """Classifies one cited source path into exactly one of `PUBLISHED` / `CANDIDATE` /
    `ACTIVATED` / `UNRESOLVED`, from six already-resolved facts plus an optional activation
    record. Takes its inputs as parameters, never re-derives them from a live read -- a synthetic
    test caller controls its own inputs entirely, exactly as `_block_enforcement_kind` takes
    `collected`/`declared` as parameters rather than re-deriving them (its own WR-08 note).

    Precedence order, applied top to bottom, first match wins (D15-19, `15-CONTEXT.md`, closing
    15-REVIEW.md's CR-06):

    0. **Any of the six facts is not exactly a `bool`** -- `UNRESOLVED` / `SOURCE_READ_FAILED`
       (GC-WR-07 residual of WR-01: `classify_source` is public, and this docstring invites
       direct synthetic callers, not only the `classify_from_git_state` adapter WR-01 already
       closed). An unmeasured fact -- `None`, `0`/`1`, or a string standing in for a boolean -- is
       a read failure, never a guess, and never coerced by Python's own truthiness rules: a bare
       `if read_failed:` at row 1 would read `read_failed=None` as `False` and a bare `if not
       exists:` at row 2 would read `exists=None` as `not None == True`, landing the wrong reason
       (`SOURCE_PATH_ABSENT` instead of `SOURCE_READ_FAILED`). Checked ahead of every other row,
       including row 1 itself, so a non-bool `read_failed` cannot fall through its own truthiness
       check. Named, in `tests/test_demo0_source_classifier.py`, by
       `test_an_unmeasured_git_fact_is_a_read_failure_not_published` (extended for GC-WR-07).
    1. `read_failed` -- `UNRESOLVED` / `SOURCE_READ_FAILED`. Checked first: an unreadable source
       can never be recorded as anything else, including a spoofed or genuinely valid activation.
       This is the Claude's-Discretion ruling that a read failure and a genuinely missing path must
       never collapse into one state, and that read-failure outranks absence.
    2. `not exists` -- `UNRESOLVED` / `SOURCE_PATH_ABSENT`. D15-11: a cited path that does not
       exist at all, not merely untracked, is genuinely unclassifiable by the three-state
       vocabulary alone -- defaulting it to `CANDIDATE` would conflate "unknown" with "candidate".
       An activation record can never resurrect an absent path (T-15-123).
    3. `ignored` -- `UNRESOLVED` / `SOURCE_PATH_GITIGNORED`. D15-11: a `.gitignore`d file is
       neither committed nor a normal untracked candidate. An activation record can never resurrect
       an ignored path (T-15-123).
    4. `draft_named` -- `CANDIDATE` / `SOURCE_DRAFT_NAMED`. **Sits above rows 5-6 deliberately**
       (D15-07): this is the only way `../ems/config/license_compliance_policy.draft.yaml` --
       tracked and clean, so `PUBLISHED` by git alone -- lands `CANDIDATE`. Draft-naming overrides
       the git-clean rule, not the reverse. D15-19 rules that an activation record can never raise
       a draft-named source past this row.
    5. `not tracked` -- `CANDIDATE` / `SOURCE_UNTRACKED`. D15-19: an activation record can never
       raise an untracked source past this row.
    6. `modified` -- `CANDIDATE` / `SOURCE_TRACKED_BUT_MODIFIED`. D15-01/D15-02's blob/tree
       divergence: the working-tree content is a candidate, never authority. D15-19: an activation
       record can never raise a modified source past this row.
    7. Otherwise (`tracked`, not `modified`, not `ignored`, `exists`, not `draft_named`, not
       `read_failed`) -- the source would classify `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN`
       (D15-06) on git facts alone. **This is the only point D15-19 permits an activation record to
       change the outcome**: if `activation_record`, `source_path` and
       `activation_record_git_state` are all supplied and
       `published_activation_record(activation_record, source_path=source_path,
       record_git_state=activation_record_git_state)` is `True`, the result is `ACTIVATED` /
       `SOURCE_ACTIVATED_BY_PUBLISHED_RECORD` instead of `PUBLISHED`. Any missing input among the
       three falls through to `PUBLISHED` unchanged (fail closed) -- a caller that never asks about
       activation, such as every other row above, can never be silently activated by omission.

    Rows 5, 6 and 7 partition the remaining space with no gap between them, so there is no
    fall-through case left after row 7 in the precedence order above -- the trailing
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

    # Row 0 -- GC-WR-07: an unmeasured fact (not exactly a bool -- None, 0/1, a string) is a read
    # failure, never a guess. Checked ahead of row 1 itself so a non-bool read_failed (e.g. None,
    # which Python's own truthiness reads as falsy) cannot fall through row 1's `if read_failed:`
    # check. facts carries the raw, unmeasured values unchanged, so the recorded row shows what
    # was actually unmeasured rather than a coerced substitute.
    if not all(isinstance(value, bool) for value in facts.values()):
        return {"classification": UNRESOLVED, "reason": SOURCE_READ_FAILED, "facts": facts}

    # Row 1 -- read failure outranks every other predicate, including the activation branch.
    if read_failed:
        return {"classification": UNRESOLVED, "reason": SOURCE_READ_FAILED, "facts": facts}

    # Row 2 -- a cited path that genuinely does not exist. D15-19: no activation record can
    # resurrect it.
    if not exists:
        return {"classification": UNRESOLVED, "reason": SOURCE_PATH_ABSENT, "facts": facts}

    # Row 3 -- a .gitignore'd path is neither committed nor a normal untracked candidate. D15-19:
    # no activation record can resurrect it.
    if ignored:
        return {"classification": UNRESOLVED, "reason": SOURCE_PATH_GITIGNORED, "facts": facts}

    # Row 4 -- D15-07: draft-naming overrides the git-clean rule, so this sits above rows 5-6.
    # D15-19: no activation record can raise a draft-named source past this row.
    if draft_named:
        return {"classification": CANDIDATE, "reason": SOURCE_DRAFT_NAMED, "facts": facts}

    # Row 5 -- untracked, whether draft-named or not (draft-naming is an independent reason to
    # land in CANDIDATE, not required -- row 4 already caught the draft-named case above). D15-19:
    # no activation record can raise an untracked source past this row.
    if not tracked:
        return {"classification": CANDIDATE, "reason": SOURCE_UNTRACKED, "facts": facts}

    # Row 6 -- tracked but modified: blob/tree divergence, working-tree content is a candidate.
    # D15-19: no activation record can raise a modified source past this row.
    if modified:
        return {"classification": CANDIDATE, "reason": SOURCE_TRACKED_BUT_MODIFIED, "facts": facts}

    # Row 7 -- tracked, clean, exists, not ignored, not draft-named: the baseline positive case,
    # PUBLISHED by git alone. D15-19: this is the only row an activation record may promote, and
    # only to ACTIVATED, never to a different row. published_activation_record itself derives
    # "published" from the record's own measured git state, never its self-declared
    # record_classification (D15-06, T-15-122), and requires an exact activated_source_path match
    # against this call's own source_path (T-15-121).
    if tracked and not modified:
        if (
            activation_record is not None
            and source_path is not None
            and activation_record_git_state is not None
            and published_activation_record(
                activation_record,
                source_path=source_path,
                record_git_state=activation_record_git_state,
            )
        ):
            return {
                "classification": ACTIVATED,
                "reason": SOURCE_ACTIVATED_BY_PUBLISHED_RECORD,
                "facts": facts,
            }
        return {"classification": PUBLISHED, "reason": SOURCE_COMMITTED_AND_CLEAN, "facts": facts}

    # Structural backstop only -- rows 5, 6 and 7 above partition the remaining space
    # exhaustively, so no real caller can reach this line. An explicit raise rather than an
    # implicit `None` return, so a defect that somehow reaches here fails loudly.
    raise AssertionError("classify_source fell through its own decision table")


def classify_from_git_state(
    path: str,
    git_state: dict,
    *,
    activation_record: dict | None = None,
    activation_record_git_state: dict | None = None,
) -> dict:
    """Thin adapter translating plan `15-01`'s `path_git_state`-shaped dict into
    `classify_source`'s six booleans, deriving `draft_named` from `is_draft_named(path)`. Kept
    separate from `classify_source` itself so a synthetic test caller can drive the classifier
    directly without constructing a git-state dict at all. Passes `path` through as
    `classify_source`'s `source_path`, so an activation record's `activated_source_path` is always
    matched against the exact path this call is classifying (T-15-121).

    WR-01: an unmeasured git fact is a read failure, never a clean one. `read_failed` is `True`
    whenever any of `exists`/`tracked`/`modified`/`ignored`/`provider_error` is absent from
    `git_state`, whenever any of the first four is not exactly a `bool` (in particular, `None`
    never silently coerces to `False`), or whenever `provider_error` is not `None` -- never a
    `KeyError` escaping to the caller, and never a truthy or falsy guess standing in for an
    unmeasured fact. `classify_source`'s own row 1 (`read_failed`) dominates every other row, so
    the four facts are passed through as `False` placeholders whenever `read_failed` is `True`;
    their value is never consulted by `classify_source` in that case."""
    required_keys = ("exists", "tracked", "modified", "ignored", "provider_error")
    missing_key = any(key not in git_state for key in required_keys)

    fact_keys = ("exists", "tracked", "modified", "ignored")
    non_bool_fact = any(
        key in git_state and not isinstance(git_state[key], bool) for key in fact_keys
    )

    provider_error_set = "provider_error" in git_state and git_state["provider_error"] is not None

    read_failed = missing_key or non_bool_fact or provider_error_set

    if read_failed:
        exists = tracked = modified = ignored = False
    else:
        exists = git_state["exists"]
        tracked = git_state["tracked"]
        modified = git_state["modified"]
        ignored = git_state["ignored"]

    return classify_source(
        exists=exists,
        tracked=tracked,
        modified=modified,
        ignored=ignored,
        draft_named=is_draft_named(path),
        read_failed=read_failed,
        activation_record=activation_record,
        source_path=path,
        activation_record_git_state=activation_record_git_state,
    )


# AUTH-02's admissible set: only a classification that is git-committed authority (PUBLISHED) or
# validly activated (ACTIVATED, D15-09) may raise a row to demo_eligible = true. Declared once as
# a module-level constant so eligibility_authority_admission reads its admissible membership from
# here rather than repeating the literal set inline -- a repeated literal is how the two halves of
# a rule silently diverge (plan 12-11's _selects_e501 composition, plan 13-13's WR-01 finding,
# both this repository's own records of that failure). Read, not repeated, is
# tests/test_demo0_source_classifier.py::
# test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant's own subject.
ADMISSIBLE_AUTHORITY_CLASSIFICATIONS: Final[frozenset[str]] = frozenset({PUBLISHED, ACTIVATED})

# Five refusal/admission reason codes, one per arm of eligibility_authority_admission's precedence
# order, each equal to its own name so a recorded reason is self-describing without a lookup.
AUTHORITY_REFUSED_UNNAMED_SOURCE: Final[str] = "AUTHORITY_REFUSED_UNNAMED_SOURCE"
AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION: Final[str] = "AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION"
AUTHORITY_REFUSED_CANDIDATE_SOURCE: Final[str] = "AUTHORITY_REFUSED_CANDIDATE_SOURCE"
AUTHORITY_REFUSED_UNRESOLVED_SOURCE: Final[str] = "AUTHORITY_REFUSED_UNRESOLVED_SOURCE"
AUTHORITY_ADMITTED: Final[str] = "AUTHORITY_ADMITTED"


def eligibility_authority_admission(classification: object, *, source_path: object) -> dict:
    """The gate a row builder must pass a source's publication classification through before that
    source may raise any row to `demo_eligible = true` -- Phase 16's row builder (CTRL-03)
    consumes this function; it does not reimplement it.

    Five arms, in precedence order, first match wins:

    1. `source_path` is not a non-empty, non-whitespace-only `str` -- refused,
       `AUTHORITY_REFUSED_UNNAMED_SOURCE` (WR-02). Checked first, ahead of even the classification
       arms below: AUTH-02 requires every refusal to name its path, so a call that cannot name a
       path is itself refused rather than silently admitted (an empty `source_path` was previously
       admissible) or made to construct a misleading `refusal_reason` from a non-`str` value.
    2. `classification` is not a `str`, or is not in `SOURCE_CLASSIFICATIONS` -- refused,
       `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION`. The type check comes strictly before the
       membership check (WR-02): an unhashable `classification` (e.g. a `list`) must never reach
       `in SOURCE_CLASSIFICATIONS`, which would raise `TypeError` instead of refusing. Follows
       `_block_enforcement_kind`'s own discipline (plan `13-02`) that a compound or unknown input
       refuses rather than guesses or raises.
    3. `classification == CANDIDATE` -- refused, `AUTHORITY_REFUSED_CANDIDATE_SOURCE`. AUTH-02's
       central claim: a candidate source can never be the authority that raises eligibility.
    4. `classification == UNRESOLVED` -- refused, `AUTHORITY_REFUSED_UNRESOLVED_SOURCE`. D15-11: an
       unresolved source is refused too, with its own distinct reason from the candidate arm above
       -- conflating the two would violate D15-11's own stated reason for existing.
    5. `classification in ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` (`PUBLISHED` or `ACTIVATED`) --
       admitted, `refusal_reason=None`. `ACTIVATED` is admissible in principle but unoccupied
       today over the real source ledger (plan `15-02`'s
       `test_the_activated_partition_is_empty_over_the_real_source_ledger`).

    Under the declared `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` constant, `SOURCE_CLASSIFICATIONS`
    minus `CANDIDATE` minus `UNRESOLVED` is always exactly `{PUBLISHED, ACTIVATED}`, so no real
    caller reaches past arm 5. A fail-closed sixth branch refuses (reusing
    `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION`) rather than admits or raises if that invariant is
    ever broken -- reached deliberately by
    `test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`, which
    monkeypatches the constant to `frozenset()` and requires `PUBLISHED` to still be refused,
    proving admission is read from the declared constant rather than a duplicated inline literal.

    Every refusal's `refusal_reason` string contains `source_path` -- AUTH-02's requirement that a
    refusal names its path, and D15-02/D15-11's requirement that a `blocking_reason` names the
    path -- built as the reason code followed by the path, so both the code and the path are
    greppable in a recorded row. Arm 1's own refusal names `source_path` via `!r`, since a `None`
    or non-`str` `source_path` has no meaningful plain rendering.
    """
    if not isinstance(source_path, str) or source_path.strip() == "":
        return {
            "admitted": False,
            "refusal_reason": f"{AUTHORITY_REFUSED_UNNAMED_SOURCE}: {source_path!r}",
            "classification": classification,
            "source_path": source_path,
        }

    if not isinstance(classification, str) or classification not in SOURCE_CLASSIFICATIONS:
        return {
            "admitted": False,
            "refusal_reason": f"{AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION}: {source_path}",
            "classification": classification,
            "source_path": source_path,
        }

    if classification == CANDIDATE:
        return {
            "admitted": False,
            "refusal_reason": f"{AUTHORITY_REFUSED_CANDIDATE_SOURCE}: {source_path}",
            "classification": classification,
            "source_path": source_path,
        }

    if classification == UNRESOLVED:
        return {
            "admitted": False,
            "refusal_reason": f"{AUTHORITY_REFUSED_UNRESOLVED_SOURCE}: {source_path}",
            "classification": classification,
            "source_path": source_path,
        }

    if classification in ADMISSIBLE_AUTHORITY_CLASSIFICATIONS:
        return {
            "admitted": True,
            "refusal_reason": None,
            "classification": classification,
            "source_path": source_path,
        }

    # Fail-closed default, not a structural backstop: under the declared
    # ADMISSIBLE_AUTHORITY_CLASSIFICATIONS constant, SOURCE_CLASSIFICATIONS minus CANDIDATE minus
    # UNRESOLVED is always {PUBLISHED, ACTIVATED}, so no real caller reaches this line -- but a
    # narrowed admissible set (test_the_admission_gate_reads_its_admissible_set_from_the_declared_
    # constant monkeypatches it to empty) reaches it deliberately, and must refuse rather than
    # raise or fall through to admission. Reuses AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION: from
    # this gate's perspective a recognised-but-not-currently-admissible classification is refused
    # the same way an unrecognised one is.
    return {
        "admitted": False,
        "refusal_reason": f"{AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION}: {source_path}",
        "classification": classification,
        "source_path": source_path,
    }
