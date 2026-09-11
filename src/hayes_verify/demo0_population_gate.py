"""The fail-closed 80-control population gate AUTH-03 requires (D15-05, D15-08, D15-17).

AUTH-03 says no matrix is produced unless the authoritative EMS population is exactly 80 unique
IDs, `EMS-CTRL-001` through `EMS-CTRL-080`, with both `MISSING_CONTROL_IDS` and
`DUPLICATE_CONTROL_IDS` empty. CTRL-01 requires the six validation assertions
(`EXPECTED_CONTROL_COUNT`, `DISCOVERED_CONTROL_COUNT`, `UNIQUE_CONTROL_IDS`,
`EMS_CTRL_001_PRESENT`, `EMS_CTRL_080_PRESENT`, and the two empty ID lists) to be *computed and
emitted, not asserted in prose* -- `evaluate_population` is where that computation happens.

**Nine refusal arms, fixed precedence, first match wins:**

1. `POPULATION_CATALOG_MALFORMED` -- the parsed catalog is not a dict, `controls` is present but
   not a list, or one or more catalog entries carry no usable string `control_id` (CR-03: an entry
   that is not a dict, or whose `control_id` is absent, `None`, non-string, empty, or
   whitespace-only after `.strip()`, contributes nothing to the ID set and is named by index in the
   detail rather than silently dropped).
2. `POPULATION_CONTROLS_KEY_ABSENT` -- the `controls` key is missing entirely. **Field absence.**
3. `POPULATION_CONTROLS_LIST_EMPTY` -- `controls` is a list of length 0. **Field emptiness.**
   Rows 2 and 3 are separate branches, never collapsed into one malformed catch-all, because
   D15-08 makes field-absence and field-emptiness distinct mutation operators.
4. `POPULATION_DUPLICATE_IDS` -- one or more control IDs appear more than once.
5. `POPULATION_ENDPOINT_MISSING` -- `EMS-CTRL-001` or `EMS-CTRL-080` is absent from the unique ID
   set. Sits above rows 6-7 so that dropping an endpoint ID reports the endpoint arm rather than
   the short arm.
6. `POPULATION_SHORT` -- unique ID count is below 80.
7. `POPULATION_LONG` -- unique ID count is above 80.
8. `POPULATION_ID_SET_MISMATCH` -- the unique ID set is not exactly `EXPECTED_CONTROL_IDS` (CR-02):
   one or more expected IDs are missing, or the set contains an ID outside
   `EMS-CTRL-001`..`EMS-CTRL-080` -- including a substituted or non-canonical ID that keeps the
   unique count at 80, which rows 6-7 alone cannot catch. Sits after rows 6-7 so a genuinely short
   or long population is still reported as SHORT/LONG (PM-01 must stay SHORT), and before row 9
   because this is AUTH-03's own membership requirement, not a corroboration check.
9. `POPULATION_CORROBORATOR_DISAGREEMENT` -- fires on any of five independent disagreements, each
   named individually in the detail text when it fires: (a) the catalog's ID set does not equal
   the corroborator's own *usable* ID set; (b) the corroborator's self-declared `scope_count`
   disagrees with the catalog-derived unique count; (c) that `scope_count` is not readable as a
   plain `int` at all (WR-03: an absent, `None`, non-numeric-string, `float`, or `bool`
   `scope_count` is itself treated as a disagreement, never as a silently-skipped leg);
   (d) the corroborator carries one or more entries the gate cannot use -- a non-dict entry, or a
   `control_id` that is absent, non-string, or empty/whitespace-only after `.strip()`, named by
   index (GC-WR-05, CR-03's sibling: `_corroborator_control_ids` used to skip such entries
   silently, letting an 84-entry corroborator with three unusable entries and a duplicate read as
   agreement -- `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused`
   proves it no longer does, and `PM-09` legs `e`/`f` kill it by mutation); (e) the corroborator's
   own ID set carries a duplicate, named by ID (GC-WR-05: `frozenset` used to collapse a
   duplicated corroborator ID into apparent agreement). A sixth detail line, (f) the
   corroborator's own entry count disagreeing with its own declared `scope_count`, is retained
   below for its detail text, but GC2-IN-01 proved it is subsumed by construction: the entry
   count equals the unique usable IDs, plus duplicate extras, plus unusable entries, so (f) can
   never fire while (a)-(e) are all silent. `test_the_entry_count_shape_never_fires_alone` proves
   this over a deterministic grid;
   `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` and
   `test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees` pin each shape's
   own exact `BLOCKING_REASON` text (GC2-WR-02).
   **D15-17**: corroborator disagreement is its own named refusal arm with its own exact
   `BLOCKING_REASON` and its own mutant (`PM-09`, plan `15-05`, widened by gap-closure plan
   `15-19`), not shared text on the malformed-catalog reason.

The nine reason codes are declared individually, each equal to its own name, then assembled into
`POPULATION_BLOCKING_REASONS` in precedence order -- `evaluate_population` selects the first fired
arm by iterating that tuple, never a hand-written `if` sequence that could silently reorder.

**Purity.** `evaluate_population` and `extract_control_ids` take already-parsed Python objects and
perform no file read, no subprocess call, and no reference to the git reader. Two functions in
this module ARE impure: `load_population_sources`, kept deliberately separate so the plan `15-05`
mutation harness never spawns an external process while attacking the gate (15-RESEARCH.md Common
Pitfalls, Pitfall 4); and, since gap-closure plan `15-18` (GC-WR-01), `evaluate_authoritative_
population` itself -- it now performs its own `load_population_sources` call rather than accepting
a caller-supplied `sources` dict, because a caller-supplied dict could carry a `read_mode` label
unbound from any read the gate itself performed (see that function's own docstring).

`tests/test_demo0_population_gate.py` names the gate for each control:
`::test_the_real_catalog_passes_the_population_gate`,
`::test_the_derived_count_agrees_with_an_independent_corroborator_declaration`,
`::test_the_two_population_sources_agree_on_the_exact_id_set`,
`::test_the_blocking_reasons_are_distinct_codes_one_per_arm`,
`::test_the_refusal_precedence_order_is_fixed_and_reported_deterministically`,
`::test_a_blob_read_and_a_working_tree_read_are_both_available_and_the_blob_is_the_authority`,
`::test_a_substituted_id_is_refused_even_at_eighty_unique` (CR-02),
`::test_an_entry_without_a_usable_control_id_is_refused_as_malformed` (CR-03),
`::test_an_unreadable_scope_count_is_a_corroborator_disagreement` (WR-03),
`::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` (GC-WR-05,
gap-closure plan 15-19),
`::test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog`,
`::test_a_non_blob_population_read_is_never_authority` (CR-05, gap-closure plan 15-16; rewritten
to assert refusal by gap-closure plan 15-18, GC-WR-01),
`::test_the_authority_gate_accepts_no_population_content_from_its_caller`,
`::test_a_malformed_or_absent_commit_is_refused_before_any_read`,
`::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised` (the latter three
added by gap-closure plan 15-18, GC-WR-01).
`tests/test_demo0_population_gate_mutation_kills.py` drives each of the nine refusal arms above by
mutation over the real sources at the resolved EMS commit, and checks each declared mutant's
reason code and message text against the gate's own `BLOCKING_REASON` -- never against text a
killer test wrote itself (CR-04). The check that this harness genuinely fails when the gate
cannot refuse is that same file's own
`test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse`.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Final

import yaml

# ---------------------------------------------------------------------------------------------
# Declared constants
# ---------------------------------------------------------------------------------------------

EXPECTED_CONTROL_COUNT: Final[int] = 80

# Built from EXPECTED_CONTROL_COUNT by comprehension, never as an 80-line literal, so the two
# values cannot drift from each other.
EXPECTED_CONTROL_IDS: Final[tuple[str, ...]] = tuple(
    f"EMS-CTRL-{n:03d}" for n in range(1, EXPECTED_CONTROL_COUNT + 1)
)

DEMO_0_STATUS_READY: Final[str] = "READY_FOR_SPECIFICATION"
DEMO_0_STATUS_BLOCKED: Final[str] = "BLOCKED"

# The nine refusal reason codes, each declared individually equal to its own name, so a recorded
# BLOCKING_REASON is self-describing without a lookup table.
POPULATION_CATALOG_MALFORMED: Final[str] = "POPULATION_CATALOG_MALFORMED"
POPULATION_CONTROLS_KEY_ABSENT: Final[str] = "POPULATION_CONTROLS_KEY_ABSENT"
POPULATION_CONTROLS_LIST_EMPTY: Final[str] = "POPULATION_CONTROLS_LIST_EMPTY"
POPULATION_DUPLICATE_IDS: Final[str] = "POPULATION_DUPLICATE_IDS"
POPULATION_ENDPOINT_MISSING: Final[str] = "POPULATION_ENDPOINT_MISSING"
POPULATION_SHORT: Final[str] = "POPULATION_SHORT"
POPULATION_LONG: Final[str] = "POPULATION_LONG"
# CR-02: membership against EXPECTED_CONTROL_IDS itself, not merely the count (SHORT/LONG) or the
# corroborator's agreement (CORROBORATOR_DISAGREEMENT below) -- a substituted or non-canonical ID
# that keeps the unique count at 80 passes both of those unless this arm exists.
POPULATION_ID_SET_MISMATCH: Final[str] = "POPULATION_ID_SET_MISMATCH"
POPULATION_CORROBORATOR_DISAGREEMENT: Final[str] = "POPULATION_CORROBORATOR_DISAGREEMENT"

# Assembled from the nine constants above, in the plan's declared precedence order. This tuple's
# ORDER IS THE PRECEDENCE ORDER: evaluate_population iterates it top to bottom and reports the
# first arm that fires. Do not reorder without re-reading the module docstring's own table.
POPULATION_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    POPULATION_CATALOG_MALFORMED,
    POPULATION_CONTROLS_KEY_ABSENT,
    POPULATION_CONTROLS_LIST_EMPTY,
    POPULATION_DUPLICATE_IDS,
    POPULATION_ENDPOINT_MISSING,
    POPULATION_SHORT,
    POPULATION_LONG,
    POPULATION_ID_SET_MISMATCH,
    POPULATION_CORROBORATOR_DISAGREEMENT,
)

# load_population_sources's own named load-error reasons -- a parse failure is a named
# load_error, never a silently-empty dict (D15-11: an unparseable source is UNRESOLVED-class,
# never quietly demoted).
LOAD_CATALOG_UNREADABLE: Final[str] = "LOAD_CATALOG_UNREADABLE"
LOAD_CATALOG_PARSE_FAILED: Final[str] = "LOAD_CATALOG_PARSE_FAILED"
LOAD_CORROBORATOR_UNREADABLE: Final[str] = "LOAD_CORROBORATOR_UNREADABLE"
LOAD_CORROBORATOR_PARSE_FAILED: Final[str] = "LOAD_CORROBORATOR_PARSE_FAILED"

# IN-02: the one read-mode vocabulary, declared once here and used by the loader below, the
# record's source ledger, and the schema's `read_mode` enum/const -- never a second, incompatible
# upper-cased spelling re-declared at a call site. `READ_MODE_BLOB` is the bytes read from the
# committed blob at a resolved commit (D15-01's authority read); `READ_MODE_WORKING_TREE` is
# D15-01's own CANDIDATE read of the working tree -- the vocabulary names *where the bytes came
# from*, not a publication classification (that is `demo0_source_classifier`'s separate four-state
# vocabulary, PUBLISHED / CANDIDATE / ACTIVATED / UNRESOLVED, which shares the word CANDIDATE but
# is a different axis entirely).
READ_MODE_BLOB: Final[str] = "blob"
READ_MODE_WORKING_TREE: Final[str] = "working_tree"

# CR-05: the population gate has no authority at all when there is no resolved EMS commit, or when
# the sources it was handed were not read from the blob. Deliberately **not** added to
# `POPULATION_BLOCKING_REASONS` below -- it is not one of `evaluate_population`'s nine refusal
# arms; it is `evaluate_authoritative_population`'s own precondition, checked before
# `evaluate_population` is ever called.
POPULATION_AUTHORITY_UNRESOLVED: Final[str] = "POPULATION_AUTHORITY_UNRESOLVED"

# GC-WR-01: the same full-40-hex-object-name shape `demo0_git_reader._require_object_name` emits
# and the schema's `resolved_commit` pattern (`^[0-9a-f]{40}$`) requires -- a `commit` that does
# not match this can never be a resolved EMS commit, so no read is ever attempted for it.
_FULL_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def extract_control_ids(parsed: object) -> tuple[tuple[str, ...], str | None, tuple[int, ...]]:
    """Extract the ordered (with duplicates) tuple of `control_id` strings from a parsed catalog
    object, plus a structural refusal reason when the shape itself is unusable.

    Returns `(ids, structural_reason, invalid_entry_indices)`. `structural_reason` is one of
    `POPULATION_CATALOG_MALFORMED`, `POPULATION_CONTROLS_KEY_ABSENT`,
    `POPULATION_CONTROLS_LIST_EMPTY`, or `None` when the structure is usable. The three structural
    conditions are checked in this fixed order: not a dict -> malformed; `"controls"` not in the
    dict -> key absent; `controls` present but not a list -> malformed; `controls == []` -> list
    empty.

    A module-level function, not an inner helper of `evaluate_population`: plan `15-05`'s
    `apply_mutant` swaps module attributes with `setattr`, so anything the mutation harness needs
    to attack must be reachable as a module attribute (15-PATTERNS.md, citing how
    `checkpoint_gate` exposes `_fenced_line_mask` the same way).

    A control entry that is not a dict, or whose `control_id` is missing, not a string, or a
    string that is empty or whitespace-only after `.strip()` (CR-03), contributes nothing to
    `ids` but must never crash this function -- its index is collected into
    `invalid_entry_indices` instead, so a caller can name exactly which entries were unusable
    without extract_control_ids raising past its own boundary.
    """
    if not isinstance(parsed, dict):
        return (), POPULATION_CATALOG_MALFORMED, ()

    if "controls" not in parsed:
        return (), POPULATION_CONTROLS_KEY_ABSENT, ()

    controls = parsed["controls"]
    if not isinstance(controls, list):
        return (), POPULATION_CATALOG_MALFORMED, ()

    if len(controls) == 0:
        return (), POPULATION_CONTROLS_LIST_EMPTY, ()

    ids: list[str] = []
    invalid_entry_indices: list[int] = []
    for index, entry in enumerate(controls):
        control_id = entry.get("control_id") if isinstance(entry, dict) else None
        if isinstance(control_id, str) and control_id.strip() != "":
            ids.append(control_id)
        else:
            invalid_entry_indices.append(index)

    return tuple(ids), None, tuple(invalid_entry_indices)


def _corroborator_control_ids(parsed: object) -> tuple[tuple[str, ...], tuple[int, ...]]:
    """The corroborator's own `control_id`s, plus the indices of entries the gate cannot use --
    the exact usability rule `extract_control_ids` applies to the catalog (GC-WR-05, CR-03's
    sibling). Tolerant of a malformed corroborator (returns `((), ())` rather than raising): only
    the catalog's structural state is a named refusal arm (rows 1-3 above); a malformed
    corroborator is caught structurally by row 9 (`POPULATION_CORROBORATOR_DISAGREEMENT`),
    regardless of *why* its ID set differs from the catalog's.

    Returns `(ids, invalid_indices)`. `ids` keeps duplicates, in order -- callers that need the
    unique set take `frozenset(ids)` themselves, the same shape `extract_control_ids` uses for the
    catalog. An entry that is not a dict, or whose `control_id` is not a non-empty string after
    `.strip()`, contributes nothing to `ids` but must never crash this function -- its index is
    collected into `invalid_indices` instead, so a caller can name exactly which corroborator
    entries were unusable rather than silently treating an absent or malformed `control_id` as
    agreement."""
    if not isinstance(parsed, dict):
        return (), ()
    controls = parsed.get("controls")
    if not isinstance(controls, list):
        return (), ()
    ids: list[str] = []
    invalid_indices: list[int] = []
    for index, entry in enumerate(controls):
        control_id = entry.get("control_id") if isinstance(entry, dict) else None
        if isinstance(control_id, str) and control_id.strip() != "":
            ids.append(control_id)
        else:
            invalid_indices.append(index)
    return tuple(ids), tuple(invalid_indices)


def _corroborator_declared_count(parsed: object) -> int | None:
    """The corroborator's own self-declared `scope_count`, when it is readable as a plain `int`
    (excluding `bool`, which is an `int` subclass in Python), else `None`. This is D15-05's
    declared-count-vs-derived-count comparison: `CORROBORATOR_DECLARED_COUNT` is read directly
    from `wave2d/scope.json`'s own field, never re-derived from the catalog it is meant to
    corroborate -- a comparison that re-read the same file on both sides could never fail
    (15-RESEARCH.md's plan `13-13` WR-01 shape)."""
    if not isinstance(parsed, dict):
        return None
    value = parsed.get("scope_count")
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    return None


def evaluate_population(catalog: object, corroborator: object) -> dict:
    """The pure fail-closed population gate. No file read, no `subprocess`, no reference to the
    git reader -- every fact this function acts on is a parameter.

    Returns exactly these eleven fields:

    `DEMO_0_STATUS`, `BLOCKING_REASON`, `EXPECTED_CONTROL_COUNT`, `DISCOVERED_CONTROL_COUNT`,
    `UNIQUE_CONTROL_IDS`, `EMS_CTRL_001_PRESENT`, `EMS_CTRL_080_PRESENT`, `MISSING_CONTROL_IDS`,
    `DUPLICATE_CONTROL_IDS` -- the nine CTRL-01 fields -- plus `CORROBORATOR_DECLARED_COUNT` and
    `VALIDATED_CONTROL_IDS`.

    `DISCOVERED_CONTROL_COUNT` is `len(ids)` including duplicates; `UNIQUE_CONTROL_IDS` is
    `len(set(ids))`. Keeping both is what lets a duplicated ID be distinguishable from a dropped
    ID at the field level, not only in the message. `MISSING_CONTROL_IDS` is
    `sorted(set(EXPECTED_CONTROL_IDS) - set(ids))`; `DUPLICATE_CONTROL_IDS` is the sorted list of
    IDs appearing more than once. `CORROBORATOR_DECLARED_COUNT` is the corroborator's own
    `scope_count` when readable, else `None`. `VALIDATED_CONTROL_IDS` is the sorted 80-ID tuple on
    the positive path, else an empty tuple -- Phase 16 reads this field, not the boolean status.

    `BLOCKING_REASON` defaults to `None` and is set only on refusal, as the fired reason code
    followed by specifics (named missing/duplicate IDs, the named missing endpoint, the observed
    count, or the symmetric difference between the catalog and corroborator ID sets) -- a reader
    can tell one refusal from another by reading the string alone.

    Every arm's `(fired, detail)` is computed first; the first arm that fires, in
    `POPULATION_BLOCKING_REASONS`'s declared order, is the one reported -- sourcing the order from
    that constant rather than a hand-written `if` sequence that could silently reorder.
    """
    ids, structural_reason, invalid_entry_indices = extract_control_ids(catalog)
    unique_id_set = frozenset(ids)
    discovered_count = len(ids)
    unique_count = len(unique_id_set)

    id_counts = Counter(ids)
    duplicate_ids = sorted(value for value, count in id_counts.items() if count > 1)
    missing_control_ids = sorted(frozenset(EXPECTED_CONTROL_IDS) - unique_id_set)
    # CR-02: membership, not just count -- a substituted or non-canonical ID keeps unique_count at
    # 80 (SHORT/LONG do not fire) and can keep the corroborator's own ID set in exact agreement
    # (arm 9 does not fire either), so only a direct comparison against EXPECTED_CONTROL_IDS
    # catches it.
    unexpected_ids = sorted(unique_id_set - frozenset(EXPECTED_CONTROL_IDS))

    ems_ctrl_001_present = "EMS-CTRL-001" in unique_id_set
    ems_ctrl_080_present = "EMS-CTRL-080" in unique_id_set
    missing_endpoints = [
        cid for cid in ("EMS-CTRL-001", "EMS-CTRL-080") if cid not in unique_id_set
    ]

    corroborator_ids, corroborator_invalid_indices = _corroborator_control_ids(corroborator)
    corroborator_id_set = frozenset(corroborator_ids)
    corroborator_declared_count = _corroborator_declared_count(corroborator)
    symmetric_difference = sorted(unique_id_set ^ corroborator_id_set)

    corroborator_id_counts = Counter(corroborator_ids)
    corroborator_duplicate_ids = sorted(
        value for value, count in corroborator_id_counts.items() if count > 1
    )
    corroborator_entry_count = (
        len(corroborator["controls"])
        if isinstance(corroborator, dict) and isinstance(corroborator.get("controls"), list)
        else None
    )

    # Arm 9 fires on ANY of five independent disagreements: the (usable) ID sets differ; the
    # corroborator's own self-declared scope_count (D15-05's "declared-count-vs-derived-count
    # comparison for free") disagrees with the catalog-derived unique count; that scope_count is
    # not readable as a plain int at all (WR-03) -- an absent, None, non-numeric-string, float, or
    # bool scope_count must disagree, never silently switch the leg off; the corroborator carries
    # one or more entries the gate cannot use (GC-WR-05, CR-03's sibling -- a non-dict entry, or a
    # control_id that is absent, non-string, or empty/whitespace-only, must be named by index, not
    # silently dropped from the ID-set comparison); or the corroborator's own ID set carries a
    # duplicate (GC-WR-05 -- frozenset must never be allowed to collapse a duplicate into apparent
    # agreement). A sixth detail line -- the corroborator's own entry count disagreeing with its
    # own declared scope_count -- is computed below and retained for its detail text, but
    # GC2-IN-01 proved it is subsumed by construction: entry count = unique usable IDs +
    # duplicate extras + unusable entries, so it can never fire while the five shapes above are
    # all silent (test_the_entry_count_shape_never_fires_alone, a deterministic grid proof).
    # D15-05's own sentence ("disagreement ... is DEMO_0_STATUS = BLOCKED with an exact reason")
    # stays true for all five independent shapes plus the subsumed sixth detail line, under the
    # one reason code, per D15-17.
    ids_disagree = unique_id_set != corroborator_id_set
    declared_count_unreadable = corroborator_declared_count is None
    declared_count_disagrees = (
        corroborator_declared_count is not None and corroborator_declared_count != unique_count
    )
    corroborator_has_unusable_entries = bool(corroborator_invalid_indices)
    corroborator_has_duplicates = bool(corroborator_duplicate_ids)
    corroborator_entry_count_disagrees = (
        corroborator_declared_count is not None
        and corroborator_entry_count is not None
        and corroborator_entry_count != corroborator_declared_count
    )
    corroborator_disagreement_fired = (
        ids_disagree
        or declared_count_unreadable
        or declared_count_disagrees
        or corroborator_has_unusable_entries
        or corroborator_has_duplicates
        or corroborator_entry_count_disagrees
    )

    # WR-03's detail names the raw observed value, not just "None" -- "key absent" is
    # distinguishable from a genuinely-present None/"" /float/bool value in the message.
    if not isinstance(corroborator, dict) or "scope_count" not in corroborator:
        raw_scope_count_repr = "key absent"
    else:
        raw_scope_count_repr = repr(corroborator["scope_count"])

    disagreement_details: list[str] = []
    if ids_disagree:
        disagreement_details.append(f"ID sets differ, symmetric difference: {symmetric_difference}")
    if declared_count_unreadable:
        disagreement_details.append(
            f"corroborator declares no readable scope_count (observed: {raw_scope_count_repr})"
        )
    elif declared_count_disagrees:
        disagreement_details.append(
            f"declared scope_count {corroborator_declared_count} disagrees with derived unique "
            f"count {unique_count}"
        )
    # GC-WR-05: three more independently-checked shapes, each appended to the same list so the
    # BLOCKING_REASON names every disagreement the gate actually found, not only the first.
    if corroborator_has_unusable_entries:
        disagreement_details.append(
            "corroborator entries without a usable string control_id at indices "
            f"{list(corroborator_invalid_indices)}"
        )
    if corroborator_has_duplicates:
        disagreement_details.append(
            f"duplicate corroborator control IDs: {corroborator_duplicate_ids}"
        )
    if corroborator_entry_count_disagrees:
        disagreement_details.append(
            f"corroborator carries {corroborator_entry_count} entries but declares scope_count "
            f"{corroborator_declared_count}"
        )
    corroborator_disagreement_detail = (
        "catalog/corroborator disagreement -- " + "; ".join(disagreement_details)
        if disagreement_details
        else "catalog and corroborator agree"
    )

    # CR-03: a catalog entry without a usable string control_id must not be silently dropped.
    # extract_control_ids already names such entries by index in invalid_entry_indices; this arm
    # is the fold that stops the only caller from discarding that result. The structural reason
    # (not a dict / controls not a list) keeps its own detail text; invalid entries get their own,
    # naming the indices so a reader can find exactly which rows are unusable.
    if structural_reason == POPULATION_CATALOG_MALFORMED:
        malformed_fired = True
        malformed_detail = (
            "the parsed catalog is not a dict, or its 'controls' value is present but not a list"
        )
    elif invalid_entry_indices:
        malformed_fired = True
        malformed_detail = (
            "catalog entries without a usable string control_id at indices "
            f"{list(invalid_entry_indices)}"
        )
    else:
        malformed_fired = False
        malformed_detail = (
            "the parsed catalog is not a dict, or its 'controls' value is present but not a list"
        )

    # Every arm's (fired, detail) computed up front; precedence selection below iterates
    # POPULATION_BLOCKING_REASONS, never a hand-written if/elif chain.
    arms: dict[str, tuple[bool, str]] = {
        POPULATION_CATALOG_MALFORMED: (
            malformed_fired,
            malformed_detail,
        ),
        POPULATION_CONTROLS_KEY_ABSENT: (
            structural_reason == POPULATION_CONTROLS_KEY_ABSENT,
            "the 'controls' key is missing entirely from the parsed catalog",
        ),
        POPULATION_CONTROLS_LIST_EMPTY: (
            structural_reason == POPULATION_CONTROLS_LIST_EMPTY,
            "the 'controls' list is present but has length 0",
        ),
        POPULATION_DUPLICATE_IDS: (
            bool(duplicate_ids),
            f"duplicate control IDs: {duplicate_ids}",
        ),
        POPULATION_ENDPOINT_MISSING: (
            not (ems_ctrl_001_present and ems_ctrl_080_present),
            f"missing endpoint ID(s): {missing_endpoints}",
        ),
        POPULATION_SHORT: (
            unique_count < EXPECTED_CONTROL_COUNT,
            f"observed unique count {unique_count} is short of {EXPECTED_CONTROL_COUNT}",
        ),
        POPULATION_LONG: (
            unique_count > EXPECTED_CONTROL_COUNT,
            f"observed unique count {unique_count} exceeds {EXPECTED_CONTROL_COUNT}",
        ),
        POPULATION_ID_SET_MISMATCH: (
            bool(missing_control_ids) or bool(unexpected_ids),
            f"missing: {missing_control_ids}; unexpected: {unexpected_ids}",
        ),
        POPULATION_CORROBORATOR_DISAGREEMENT: (
            corroborator_disagreement_fired,
            corroborator_disagreement_detail,
        ),
    }

    blocking_reason: str | None = None
    for reason_code in POPULATION_BLOCKING_REASONS:
        fired, detail = arms[reason_code]
        if fired:
            blocking_reason = f"{reason_code}: {detail}"
            break

    status = DEMO_0_STATUS_BLOCKED if blocking_reason is not None else DEMO_0_STATUS_READY
    validated_control_ids = tuple(sorted(unique_id_set)) if status == DEMO_0_STATUS_READY else ()

    return {
        "DEMO_0_STATUS": status,
        "BLOCKING_REASON": blocking_reason,
        "EXPECTED_CONTROL_COUNT": EXPECTED_CONTROL_COUNT,
        "DISCOVERED_CONTROL_COUNT": discovered_count,
        "UNIQUE_CONTROL_IDS": unique_count,
        "EMS_CTRL_001_PRESENT": ems_ctrl_001_present,
        "EMS_CTRL_080_PRESENT": ems_ctrl_080_present,
        "MISSING_CONTROL_IDS": missing_control_ids,
        "DUPLICATE_CONTROL_IDS": duplicate_ids,
        "CORROBORATOR_DECLARED_COUNT": corroborator_declared_count,
        "VALIDATED_CONTROL_IDS": validated_control_ids,
    }


def evaluate_authoritative_population(*, ems_repository_root: Path, commit: object) -> dict:
    """GC-WR-01 (residual of CR-05): the authority gate `evaluate_population` alone does not
    enforce -- a population result may be `DEMO_0_STATUS_READY` only when it was computed from
    sources genuinely read from the committed blob at a resolved EMS commit (D15-01). Before this
    plan, this function accepted a caller-supplied `sources` dict and trusted its own `read_mode`
    label -- so working-tree content relabelled `read_mode: "blob"` reached `READY_FOR_
    SPECIFICATION` at any non-`None` commit, including a malformed one, because the label was
    never bound to any read the gate itself performed. **This function now accepts no population
    content at all.** It validates `commit` as a full 40-hex object name, then performs its own
    `load_population_sources` call -- so no caller, public or otherwise, can hand it a relabelled
    or provenance-less dict. See the trust boundary note below for the one seam this cannot close.

    Every blocked shape below reuses `evaluate_population(None, None)`'s own field values for
    every count and list -- never an invented, measured-looking value -- and adds `read_mode`/
    `load_error` so a reader can always see where the population content (or its absence) came
    from.

    Checked in this order, first match wins:

    1. `commit` is not a `str`, or does not `fullmatch` `_FULL_COMMIT_RE` -- there is no resolved
       EMS commit shape to read a blob at, so **no read is ever attempted**. `BLOCKING_REASON` is
       `POPULATION_AUTHORITY_UNRESOLVED: no resolved EMS commit (observed {commit!r})`; `read_mode`
       and `load_error` are both `None`.
    2. Otherwise, `sources = load_population_sources(ems_repository_root=ems_repository_root,
       commit=commit)` -- a module-global call, so the mutation harness's `apply_mutant` seam
       (which swaps this same module attribute) still reaches it.
    3. `sources` is not a `dict`, or is missing any of `catalog`, `corroborator`, `load_error`,
       `read_mode` -- refused by name, never a `KeyError` raised past this function's own
       boundary (the pre-fix defect: an absent key used to crash here instead of refusing).
    4. `sources["read_mode"] != READ_MODE_BLOB` -- a backstop, since the real loader with a
       non-`None` commit always reads the blob; population content may have been read (D15-01's
       CANDIDATE/working-tree read is a real, available leg), but a non-blob read is never
       authority. `BLOCKING_REASON` names the read mode actually observed.
    5. `sources["load_error"]` is set -- WR-15: the blob read itself failed. `BLOCKING_REASON` is
       set to `load_error` verbatim (never `POPULATION_CATALOG_MALFORMED`, which
       `evaluate_population(None, None)` would otherwise report for the same `catalog: None`
       shape) -- the named load failure must survive into the record, not be silently overwritten.
    6. Otherwise -- the sources are a genuine blob read with no load error, so this delegates
       to `evaluate_population(sources["catalog"], sources["corroborator"])`, carrying
       `read_mode`/`load_error` through from `sources` unchanged.

    **Trust boundary, stated plainly (GC-WR-01's own disclosure).** A caller who monkeypatches
    this module's own attributes -- `demo0_population_gate.load_population_sources` -- is outside
    the public contract this function enforces. The mutation harness
    (`tests/test_demo0_population_gate_mutation_kills.py`) relies on exactly that seam
    (`apply_mutant` swaps `g.load_population_sources`), and Python offers no in-process isolation
    against it. This function closes the *public-contract* bypass GC-WR-01 measured; it does not
    claim to defend against in-process instrumentation.

    Named tests: `tests/test_demo0_population_gate.py::
    test_a_non_blob_population_read_is_never_authority` (rewritten to assert refusal),
    `::test_the_authority_gate_accepts_no_population_content_from_its_caller` (the signature pin),
    `::test_a_malformed_or_absent_commit_is_refused_before_any_read` (arm 1),
    `::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised` (arms 3-4).
    """
    blocked_template = evaluate_population(None, None)

    if not isinstance(commit, str) or not _FULL_COMMIT_RE.fullmatch(commit):
        result = dict(blocked_template)
        result["BLOCKING_REASON"] = (
            f"{POPULATION_AUTHORITY_UNRESOLVED}: no resolved EMS commit (observed {commit!r})"
        )
        result["read_mode"] = None
        result["load_error"] = None
        return result

    sources = load_population_sources(ems_repository_root=ems_repository_root, commit=commit)

    if not isinstance(sources, dict):
        result = dict(blocked_template)
        result["BLOCKING_REASON"] = (
            f"{POPULATION_AUTHORITY_UNRESOLVED}: loader result is not a dict (observed "
            f"{type(sources).__name__})"
        )
        result["read_mode"] = None
        result["load_error"] = None
        return result

    missing_keys = sorted(
        key for key in ("catalog", "corroborator", "load_error", "read_mode") if key not in sources
    )
    if missing_keys:
        result = dict(blocked_template)
        result["BLOCKING_REASON"] = (
            f"{POPULATION_AUTHORITY_UNRESOLVED}: loader result missing {missing_keys}"
        )
        result["read_mode"] = sources.get("read_mode")
        result["load_error"] = sources.get("load_error")
        return result

    observed_read_mode = sources["read_mode"]
    if observed_read_mode != READ_MODE_BLOB:
        result = dict(blocked_template)
        result["BLOCKING_REASON"] = (
            f"{POPULATION_AUTHORITY_UNRESOLVED}: observed read_mode {observed_read_mode!r}, "
            f"required {READ_MODE_BLOB!r}"
        )
        result["read_mode"] = observed_read_mode
        result["load_error"] = sources["load_error"]
        return result

    if sources["load_error"] is not None:
        result = dict(blocked_template)
        result["BLOCKING_REASON"] = sources["load_error"]
        result["read_mode"] = sources["read_mode"]
        result["load_error"] = sources["load_error"]
        return result

    result = dict(evaluate_population(sources["catalog"], sources["corroborator"]))
    result["read_mode"] = sources["read_mode"]
    result["load_error"] = sources["load_error"]
    return result


def load_population_sources(*, ems_repository_root: Path, commit: str | None = None) -> dict:
    """The only impure function in this module, deliberately separate from `evaluate_population`
    so plan `15-05`'s mutation harness never spawns an external process while attacking the gate
    (15-RESEARCH.md Common Pitfalls, Pitfall 4).

    Reads `registry/control_catalog.yaml` via `yaml.safe_load` and `registry/wave2d/scope.json`
    via `json.loads`. When `commit` is given, reads the **blob** at that commit through the git
    reader's `read_blob_bytes_at` -- D15-01's blob-is-authority rule, labelled `READ_MODE_BLOB`;
    when `commit` is `None`, reads the working-tree files and labels the result
    `READ_MODE_WORKING_TREE` in the returned dict's `read_mode` field -- D15-01's own CANDIDATE
    read, available to a caller but never itself authority (see `evaluate_authoritative_population`
    above, IN-02: this is the one `read_mode` vocabulary, used here, by the record's source ledger,
    and by the schema).

    Returns `{"catalog", "corroborator", "read_mode", "catalog_path", "corroborator_path",
    "load_error"}`, with `load_error` defaulting to `None`. A parse failure -- or, at a pinned
    commit, an unreadable blob -- is a named `load_error`, never a silently-empty dict: an
    unparseable source is `UNRESOLVED`-class per D15-11, never quietly demoted.

    The git reader is imported locally, inside this function's own body, rather than at module
    scope -- so it is reachable only from here, never from the pure `evaluate_population` /
    `extract_control_ids` path above.
    """
    catalog_path = "registry/control_catalog.yaml"
    corroborator_path = "registry/wave2d/scope.json"
    result: dict = {
        "catalog": None,
        "corroborator": None,
        "read_mode": None,
        "catalog_path": catalog_path,
        "corroborator_path": corroborator_path,
        "load_error": None,
    }

    if commit is not None:
        from hayes_verify.demo0_git_reader import read_blob_bytes_at

        result["read_mode"] = READ_MODE_BLOB

        catalog_bytes = read_blob_bytes_at(
            commit, catalog_path, repository_root=ems_repository_root
        )
        if catalog_bytes is None:
            result["load_error"] = f"{LOAD_CATALOG_UNREADABLE}: {commit}:{catalog_path}"
            return result
        try:
            result["catalog"] = yaml.safe_load(catalog_bytes)
        except yaml.YAMLError as exc:
            result["load_error"] = f"{LOAD_CATALOG_PARSE_FAILED}: {exc}"
            return result

        corroborator_bytes = read_blob_bytes_at(
            commit, corroborator_path, repository_root=ems_repository_root
        )
        if corroborator_bytes is None:
            result["load_error"] = f"{LOAD_CORROBORATOR_UNREADABLE}: {commit}:{corroborator_path}"
            return result
        try:
            result["corroborator"] = json.loads(corroborator_bytes)
        except json.JSONDecodeError as exc:
            result["load_error"] = f"{LOAD_CORROBORATOR_PARSE_FAILED}: {exc}"
            return result

        return result

    result["read_mode"] = READ_MODE_WORKING_TREE
    catalog_full_path = Path(ems_repository_root) / catalog_path
    corroborator_full_path = Path(ems_repository_root) / corroborator_path

    try:
        with catalog_full_path.open("r", encoding="utf-8") as fh:
            result["catalog"] = yaml.safe_load(fh)
    except OSError as exc:
        result["load_error"] = f"{LOAD_CATALOG_UNREADABLE}: {exc}"
        return result
    except yaml.YAMLError as exc:
        result["load_error"] = f"{LOAD_CATALOG_PARSE_FAILED}: {exc}"
        return result

    try:
        with corroborator_full_path.open("r", encoding="utf-8") as fh:
            result["corroborator"] = json.loads(fh.read())
    except OSError as exc:
        result["load_error"] = f"{LOAD_CORROBORATOR_UNREADABLE}: {exc}"
        return result
    except json.JSONDecodeError as exc:
        result["load_error"] = f"{LOAD_CORROBORATOR_PARSE_FAILED}: {exc}"
        return result

    return result
