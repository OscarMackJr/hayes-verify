"""The first EMS applicability resolver in this tree (APPLIC-01/02/03), deriving repository
classification and effective applicability for one EMS control from the committed objects of a
developer-confirmed EMS commit.

**D22-01: no DEMO-1A module reads the second repository's working tree.** Every fact this module
derives comes from `demo1a_git_reader`'s existing four-verb allowlist (`walk_blobs`,
`read_blob_bytes`, `read_commit`, `repository_root_confirmed`), pointed at a caller-supplied
`ems_repository_root` and `ems_commit`. This module carries no `subprocess` call of its own and
widens no allowlist.

**`hayes_verify.demo0_source_classifier`'s `classify_source` and
`eligibility_authority_admission` are called unmodified.** This module is the D22-01 adapter --
the input producer for that existing classifier, never a second classifier of its own (ROADMAP
Phase 22 criterion 1). Every one of the four classification tokens, the eight classification
reason codes and the five admission codes this module's functions touch is reached by attribute
on the imported classifier module; none is restated here as a string literal.

**At the developer-confirmed EMS pin, every one of the 80 real EMS control entries is
schema-locked to a terminal unresolved result.** EMS's own
`schemas/archive_assessment_applicability_authority.schema.json` pins
`default_applicability_result` to a `const` and `not_applicable_rule` to `type: null` for the
entire population, so the honest output of this resolver over the real committed data is
`APPLICABILITY_UNRESOLVED` for every control, every time. That is not a defect this module works
around; it is the developer's own D22-07 ruling ("Build it; unresolved is the honest result"),
obtained through the orchestrator's own `AskUserQuestion` on 2026-09-18 and recorded verbatim in
`22-CONTEXT.md`. No later reader of this module should mistake a uniform unresolved result over
real data for a resolver that ignores its input -- `RECOGNISED_NOT_APPLICABLE_RULE_KIND` below
exists precisely so that claim is falsifiable.

**`RECOGNISED_NOT_APPLICABLE_RULE_KIND` names a Hayes-declared hypothetical shape, not an EMS
one.** Nothing in this repository has ever seen a populated `not_applicable_rule` -- every one of
the 80 real entries carries `null`. This constant is the developer's own D22-08 ruling
("Throwaway fixture proving reachability") made executable: the shape a synthetic reachability
fixture uses to prove this resolver's resolving branches are genuinely reachable, never a claim
about what EMS itself has published. A real EMS rule arriving in a future commit with a different
`rule_kind`, or with this exact `rule_kind` but unfamiliar structure, is refused as unrecognised by
this module's own rule-interpretation branch -- never interpreted by convention. Since plan 22-06
(22-REVIEW.md CR-02) that sentence is enforced: a recognised rule carries exactly the keys
`rule_kind` and `when`, and
`tests/test_demo1a_applicability_resolution.py::test_an_unrecognised_rule_shape_refuses_rather_
than_guessing` holds seven extra-key variants to the refusal. Since plan 22-10
(22-REVIEW-GAPCLOSURE.md GC-CR-01) that exact-key-set guarantee holds against a repeated member
name too, because the reader refuses any document repeating one before a key set is compared.

**`RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` names a Hayes-declared hypothetical shape too, not an
EMS one** (plan 22-06, 22-REVIEW.md CR-01). Every one of the 80 real entries carries a `null`
`not_applicable_authority`, and EMS's own schema pins that field to `type: null`, so EMS has
published no authority shape for this module to admit. A non-null authority is recognised only as
a mapping of exactly `authority_kind` and `authority_ref`, whose kind is exactly this constant and
whose ref is a non-empty, stripped, printable string. It exists so D22-08's synthetic fixture can
reach `NOT_APPLICABLE`. Every other non-null value -- any bare string, however plausible, `false`,
`0`, `[]`, `{}` -- refuses `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`, never interpreted by
convention, until a developer rules on a real EMS shape.

**What this module never does.** No write, no network call, no subprocess of its own, no read of
`../ems`'s working tree, no new JSON Schema. Every git read runs through
`hayes_verify.demo1a_git_reader`'s four-verb allowlist, unmodified and unwidened.

Reproduction (never a bare interpreter, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_applicability_resolution.py
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable
from pathlib import Path
from typing import Final

from hayes_verify import demo0_source_classifier as classifier
from hayes_verify import demo1a_git_reader as reader

# The registry path this plan cites, measured against the developer-confirmed EMS pin.
EMS_APPLICABILITY_AUTHORITY_PATH: Final[str] = (
    "registry/archive_assessment_applicability_authority.json"
)

# EMS's control catalog, declared here only so that it can be refused as applicability authority.
# EMS's own authority document declares this path in `source_lineage.catalog_reference` with
# `required_for_deterministic_compilation: false`, so EMS itself does not require it for this
# decision. On 2026-09-18 its declared lineage sha256 was measured not to match the catalog blob at
# the confirmed pin. It also matches no catalog blob anywhere in the pin's reachable ancestry: 17
# commits, one distinct catalog blob. `../ems` is read-only, so that mismatch is recorded here, not
# repaired. No code path in this module reads this path:
# `tests/test_demo1a_applicability_resolution.py::test_the_control_catalog_is_never_read_as_
# applicability_authority` proves it by `ast` and by behaviour, and
# `::test_the_declared_catalog_lineage_is_recorded_as_measured` records both digests.
EMS_CONTROL_CATALOG_PATH: Final[str] = "registry/control_catalog.yaml"

# The EMS commit the developer confirmed at `21-DECISION-RECORD.md` section D1. Declared here
# rather than read from the Phase 15 constant (D22-02): the two currently agree, but nothing in
# this module depends on that agreement -- `tests/test_demo1a_applicability_resolution.py`
# asserts the equality itself, against the ruling record's own committed text.
CONFIRMED_EMS_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"

# The three applicability tokens EMS's own document declares, in the order it lists them.
APPLICABILITY_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
NOT_APPLICABLE: Final[str] = "NOT_APPLICABLE"
APPLICABLE: Final[str] = "APPLICABLE"
EXPECTED_APPLICABILITY_VOCABULARY: Final[tuple[str, ...]] = (
    APPLICABLE,
    NOT_APPLICABLE,
    APPLICABILITY_UNRESOLVED,
)

# EMS's own three-state classification vocabulary for a target's classification facts.
CLASSIFICATION_KNOWN_TRUE: Final[str] = "KNOWN_TRUE"
CLASSIFICATION_KNOWN_FALSE: Final[str] = "KNOWN_FALSE"
CLASSIFICATION_UNKNOWN: Final[str] = "UNKNOWN"
EXPECTED_CLASSIFICATION_STATES: Final[tuple[str, ...]] = (
    CLASSIFICATION_KNOWN_TRUE,
    CLASSIFICATION_KNOWN_FALSE,
    CLASSIFICATION_UNKNOWN,
)
_KNOWN_CLASSIFICATION_STATES: Final[frozenset[str]] = frozenset(
    {CLASSIFICATION_KNOWN_TRUE, CLASSIFICATION_KNOWN_FALSE}
)

# The Hayes-declared hypothetical not-applicable rule shape (D22-08). The `HAYES_HYPOTHETICAL_`
# prefix is load-bearing: it makes the shape's provenance unmistakable in any record that ever
# carries it, and every resolving record carries it, in `resolution_basis` (plan 22-11, GC-WR-04).
# EMS has published no populated `not_applicable_rule`; a real one arriving later,
# under this token or any other, is refused as unrecognised rather than interpreted by
# convention -- see `resolve_control_applicability`'s rule-interpretation branch below.
RECOGNISED_NOT_APPLICABLE_RULE_KIND: Final[str] = "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"

# The Hayes-declared hypothetical not-applicable authority shape (plan 22-06, CR-01), declared
# beside the rule kind and for the same reason. The `HAYES_HYPOTHETICAL_` prefix is load-bearing: it
# makes the shape's provenance unmistakable in any record that ever carries it, and every resolving
# record carries it, in `resolution_basis` (plan 22-11, GC-WR-04). EMS has published no
# populated `not_applicable_authority`; a real one arriving later in any other shape is refused as
# unrecognised rather than interpreted by convention -- see `_not_applicable_authority_recognised`.
RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND: Final[str] = (
    "HAYES_HYPOTHETICAL_NOT_APPLICABLE_AUTHORITY_V1"
)

# The exact key sets of the two Hayes-declared hypothetical shapes (plan 22-06, CR-01 and CR-02):
# a key outside either set is never silently dropped; it makes the whole value unrecognised. A key
# given twice is never silently dropped either: `_parse_document` refuses any object repeating a
# member name, so a last-wins read can never pass one of these sets (plan 22-10, GC-CR-01).
_RECOGNISED_RULE_KEYS: Final[frozenset[str]] = frozenset({"rule_kind", "when"})
_RECOGNISED_AUTHORITY_KEYS: Final[frozenset[str]] = frozenset({"authority_kind", "authority_ref"})

# EMS's own `not_applicable_semantics` block, as measured at the confirmed pin on 2026-09-18:
# exactly these three flags, each exactly the boolean `True`.
EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS: Final[tuple[str, ...]] = (
    "absence_of_evidence_is_not_not_applicable",
    "requires_explicit_controlled_rule",
    "unknown_is_not_not_applicable",
)

# The two boolean flags EMS's own `classification_vocabulary` block declares alongside its
# `states`, as measured at the confirmed pin on 2026-09-18; each must be exactly `True`.
EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS: Final[tuple[str, ...]] = (
    "unknown_is_not_false",
    "unknown_is_not_not_applicable",
)

# The exact key set of EMS's own `classification_vocabulary`, as measured at the confirmed pin on
# 2026-09-18 (plan 22-06, WR-07): `fields`, `states` and the two flags, built from the flag tuple
# rather than retyped. A fifth key -- a new EMS flag changing how unknown facts are read -- refuses.
_CLASSIFICATION_VOCABULARY_KEYS: Final[frozenset[str]] = frozenset(
    {"fields", "states", *EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS}
)

# This plan's resolution/refusal codes, in first-match-wins precedence order (D22-04). Order is
# load-bearing: a document failing more than one check is reported for the first this tuple names.
# The reader works outward in: can this source be trusted (EMS_SOURCE_REFUSED_AS_AUTHORITY), can it
# be read at all (EMS_SOURCE_DOCUMENT_UNREADABLE), does it still declare the semantics this module
# was built against -- its applicability vocabulary (EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED), its
# not-applicable semantics (EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED) and its classification
# vocabulary (EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED), checked before any control entry is
# interpreted because every later check reads an entry through them -- is this control in it
# (EMS_CONTROL_ENTRY_ABSENT), is the element in hand a mapping with a usable id
# (EMS_CONTROL_ENTRY_MALFORMED), is it the only entry carrying that id
# (EMS_CONTROL_ENTRY_AMBIGUOUS), does the entry declare the unresolved default EMS's own semantics
# require (EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED), is there a rule
# (EMS_NOT_APPLICABLE_RULE_ABSENT), is the rule one this module recognises
# (EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED), is there authority to apply it
# (EMS_NOT_APPLICABLE_AUTHORITY_ABSENT), and is it in the one shape this module recognises
# (EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED), is every fact the rule names known about the target
# (TARGET_CLASSIFICATION_UNKNOWN) -- so a document failing several checks at once is reported for
# the most fundamental failure rather than the most specific. The fourteen refusal members all
# carry the terminal `APPLICABILITY_UNRESOLVED`; only the last two members resolve. No member is
# declared that no named leg in `tests/test_demo1a_applicability_resolution.py` observes firing.
# Plan 22-05 added the malformed and ambiguous members (22-REVIEW.md CR-03, CR-04). The three
# entry-selection codes are mutually exclusive by construction -- absent is a property of a request
# that matched no well-formed entry, malformed of an element, and ambiguity is defined only among
# well-formed entries -- so their relative order is unobservable. Malformed precedes ambiguous
# because ambiguity cannot be evaluated for an element with no usable id. Plan 22-06 added the
# unrecognised-authority member (22-REVIEW.md CR-01) immediately after the absent one, mirroring the
# rule side's absent-then-unrecognised pair. Absent means `null` or no key, unrecognised means any
# non-null value outside the one recognised shape, so the two are mutually exclusive and their
# relative order is unobservable.
EMS_SOURCE_REFUSED_AS_AUTHORITY: Final[str] = "EMS_SOURCE_REFUSED_AS_AUTHORITY"
EMS_SOURCE_DOCUMENT_UNREADABLE: Final[str] = "EMS_SOURCE_DOCUMENT_UNREADABLE"
EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED: Final[str] = (
    "EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED"
)
EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED: Final[str] = (
    "EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED"
)
EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED: Final[str] = (
    "EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED"
)
EMS_CONTROL_ENTRY_ABSENT: Final[str] = "EMS_CONTROL_ENTRY_ABSENT"
EMS_CONTROL_ENTRY_MALFORMED: Final[str] = "EMS_CONTROL_ENTRY_MALFORMED"
EMS_CONTROL_ENTRY_AMBIGUOUS: Final[str] = "EMS_CONTROL_ENTRY_AMBIGUOUS"
EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED: Final[str] = (
    "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED"
)
EMS_NOT_APPLICABLE_RULE_ABSENT: Final[str] = "EMS_NOT_APPLICABLE_RULE_ABSENT"
EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED: Final[str] = (
    "EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED"
)
EMS_NOT_APPLICABLE_AUTHORITY_ABSENT: Final[str] = "EMS_NOT_APPLICABLE_AUTHORITY_ABSENT"
EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED: Final[str] = (
    "EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED"
)
TARGET_CLASSIFICATION_UNKNOWN: Final[str] = "TARGET_CLASSIFICATION_UNKNOWN"
RESOLVED_NOT_APPLICABLE: Final[str] = "RESOLVED_NOT_APPLICABLE"
RESOLVED_APPLICABLE: Final[str] = "RESOLVED_APPLICABLE"
RESOLUTION_CODES: Final[tuple[str, ...]] = (
    EMS_SOURCE_REFUSED_AS_AUTHORITY,
    EMS_SOURCE_DOCUMENT_UNREADABLE,
    EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,
    EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED,
    EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED,
    EMS_CONTROL_ENTRY_ABSENT,
    EMS_CONTROL_ENTRY_MALFORMED,
    EMS_CONTROL_ENTRY_AMBIGUOUS,
    EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED,
    EMS_NOT_APPLICABLE_RULE_ABSENT,
    EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED,
    EMS_NOT_APPLICABLE_AUTHORITY_ABSENT,
    EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED,
    TARGET_CLASSIFICATION_UNKNOWN,
    RESOLVED_NOT_APPLICABLE,
    RESOLVED_APPLICABLE,
)

# The cited/uncited partition `uncited_resolutions` checks against (D22-06). Only the unread half
# is named: the member decided before the source is admitted, when nothing has been read. The read
# half is derived from `RESOLUTION_CODES` rather than written out a second time, so a member added
# to the tuple later falls into the half that must cite, never outside both
# (`::test_the_uncited_partition_is_derived_from_the_declared_code_tuple`).
SOURCE_UNREAD_CODES: Final[frozenset[str]] = frozenset({EMS_SOURCE_REFUSED_AS_AUTHORITY})
SOURCE_READ_CODES: Final[frozenset[str]] = frozenset(RESOLUTION_CODES) - SOURCE_UNREAD_CODES

# Every declared capability control of this module paired with the test that gates it, so a
# control named in a docstring and wired nowhere fails a test instead of surviving a review
# (CLAUDE.md § Threat models; the `demo1a_git_reader.CAPABILITY_CONTROL_GATES` precedent). Each
# control name must be a real attribute of this module; each gate name must be a real top-level
# `def` in `tests/test_demo1a_applicability_resolution.py`, checked by `ast` rather than by
# substring search: `::test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("applicability_refusal", "test_the_refusal_precedence_is_first_match_wins"),
    (
        "ems_semantics_problems",
        "test_the_real_pinned_document_passes_every_declared_semantics_check",
    ),
    (
        "RECOGNISED_NOT_APPLICABLE_RULE_KIND",
        "test_an_unrecognised_rule_shape_refuses_rather_than_guessing",
    ),
    (
        "ApplicabilityPreconditionError",
        "test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing",
    ),
    ("RESOLUTION_CODES", "test_every_declared_resolution_code_is_observed_by_a_named_leg"),
    (
        "resolve_every_control",
        "test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal",
    ),
    # Plan 22-11 (GC-WR-01, T-22-101): re-pointed to the leg that reads the kind.
    (
        "RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND",
        "test_the_authority_kind_clause_is_load_bearing",
    ),
    (
        "uncited_resolutions",
        "test_a_citation_that_is_not_the_authority_shape_is_reported_uncited",
    ),
)

_COMMIT_SHA_RE: Final[re.Pattern[str]] = re.compile(reader.OBJECT_NAME_PATTERN)

# The exact key set of one applicability-rule citation, D21-02's shape (plan 22-08, WR-02).
_CITATION_KEYS: Final[frozenset[str]] = frozenset({"ems_commit", "path", "blob"})

# The two git tree-entry modes of a regular file, plain and executable (plan 22-07, WR-05). Declared
# here because `demo1a_git_reader` exports only `TREE_MODE`. A symlink (`120000`) or a gitlink
# (`160000`) at the authority path is not what a checkout of the pinned commit holds there, so it
# is classified exactly as an absent path and never read (`_regular_file_entry`).
_REGULAR_FILE_MODES: Final[frozenset[str]] = frozenset({"100644", "100755"})

# What parsing the authority blob may raise that means "these bytes are not a readable document"
# (plan 22-07, WR-03). `UnicodeDecodeError` and `json.JSONDecodeError` are both `ValueError`
# subclasses, so this tuple still catches them; `RecursionError` is a nesting depth past the
# parser's recursion limit. A module attribute, so a load-bearing leg can narrow it in memory.
# `_NonInteroperableJsonError` (plan 22-10) is a `ValueError` subclass, so it is already caught.
_DOCUMENT_PARSE_FAILURES: Final[tuple[type[Exception], ...]] = (ValueError, RecursionError)


class _NonInteroperableJsonError(ValueError):
    """The authority bytes parse only under a lenient reader (plan 22-10, 22-REVIEW-GAPCLOSURE.md
    GC-CR-01 and round-1 IN-02): an object repeats a member name, or the text carries `NaN`,
    `Infinity` or `-Infinity`. A strict reader and a lenient one would read different documents,
    so the bytes have no single reading. Private; caught by `_DOCUMENT_PARSE_FAILURES`."""


def _refuse_duplicate_members(pairs: list[tuple[str, object]]) -> dict:
    """`json.loads`'s `object_pairs_hook` (plan 22-10, GC-CR-01): the object's members as a `dict`,
    raising `_NonInteroperableJsonError` naming the member the first time a name repeats. Called
    for every object at every depth, so no repetition anywhere is read last-wins."""
    document: dict = {}
    for name, value in pairs:
        if name in document:
            raise _NonInteroperableJsonError(f"member {name!r} is repeated in one object")
        document[name] = value
    return document


def _refuse_non_standard_constant(name: str) -> object:
    """`json.loads`'s `parse_constant` (plan 22-10, round-1 IN-02's second half, under GC-CR-01):
    always raises `_NonInteroperableJsonError` naming the token, because RFC 8259 JSON has no
    `NaN`, `Infinity` or `-Infinity`."""
    raise _NonInteroperableJsonError(f"non-standard JSON constant {name!r}")


# What `_parse_document` returns for bytes that are not a readable document (plan 22-10,
# GC-IN-01). A private sentinel, never `None`: the bytes `null` parse to `None`, which is an
# ordinary non-mapping document, read and refused exactly as `{}` and `42` are.
_UNREADABLE_DOCUMENT: Final[object] = object()


class ApplicabilityPreconditionError(ValueError):
    """Raised when a caller's own argument -- `ems_commit` or `ems_repository_root`, a requested
    `control_id` that is not a non-empty string (plan 22-05, CR-04), or a `target_classification`
    that is not `None` or a mapping from string field names to one of
    `EXPECTED_CLASSIFICATION_STATES` (plan 22-07, WR-03) -- does not resolve, modelled on
    `demo1a_profile_consumption_gate.ProfileConsumptionPreconditionError`. Also raised, chained
    `from` the underlying `demo1a_git_reader.GitReadError`, when a git read fails at a pin that did
    resolve -- a tree or blob object missing below a root and commit the precondition already
    confirmed (plan 22-07, WR-04): that is the repository failing to be read, not EMS content.

    A caller argument that does not resolve raises; a resolvable input whose content refuses
    (an unadmitted source, an absent rule, an unknown target fact) returns one of
    `RESOLUTION_CODES` instead. The two must stay distinguishable: a caller whose pin is simply
    wrong should not be told the same thing as one whose pin correctly resolved to a genuine
    refusal.
    """


def classify_ems_source_at_pin(
    path: str, *, ems_commit: str, ems_repository_root: Path
) -> dict:
    """The D22-01 adapter: map "present as a regular-file blob in the pinned tree / absent /
    unreadable" onto `classify_source`'s six booleans and call it, unmodified.

    `exists` is membership in the blob map at `ems_commit` **as a regular file** -- tree-entry mode
    `100644` or `100755` (`_regular_file_entry`, plan 22-07, WR-05). A symlink (`120000`) or a
    gitlink (`160000`) at `path` is not what a checkout of that commit holds there, so it is
    classified exactly as an absent path and its object is never read. `tracked` equals `exists`
    (tautological at a fixed commit); `modified` and `ignored` are `False` by construction, because
    no working copy is ever read here and `.gitignore` does not apply to committed content;
    `draft_named` is the classifier's own `is_draft_named`; `read_failed` is `True` only when the
    pinned commit's root cannot be confirmed or an underlying git read raises. Returns the
    classifier's own dict plus the resolved blob id (`None` when the path is absent, is not a
    regular file, or the read failed).
    """
    result, _failure = _classify_ems_source_with_failure(
        path, ems_commit=ems_commit, ems_repository_root=ems_repository_root
    )
    return result


def _regular_file_entry(mode: str) -> bool:
    """A tree entry of `mode` is a regular file, plain or executable (plan 22-07, WR-05)."""
    return mode in _REGULAR_FILE_MODES


def _classify_ems_source_with_failure(
    path: str, *, ems_commit: str, ems_repository_root: Path
) -> tuple[dict, Exception | None]:
    """`classify_ems_source_at_pin`'s whole body, also returning the git exception that set
    `read_failed` (or `None`), so `_read_admitted_authority` can chain its raise to the underlying
    failure (plan 22-07, WR-04) while the public adapter keeps its documented dict contract."""
    read_failed = False
    failure: Exception | None = None
    blobs: dict[str, tuple[str, str]] = {}
    try:
        if not reader.repository_root_confirmed(repository_root=ems_repository_root):
            read_failed = True
        else:
            blobs = reader.walk_blobs(ems_commit, repository_root=ems_repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError) as exc:
        read_failed = True
        failure = exc

    if read_failed:
        result = classifier.classify_source(
            exists=False,
            tracked=False,
            modified=False,
            ignored=False,
            draft_named=False,
            read_failed=True,
        )
        return {**result, "blob": None}, failure

    exists = path in blobs and _regular_file_entry(blobs[path][0])
    result = classifier.classify_source(
        exists=exists,
        tracked=exists,
        modified=False,
        ignored=False,
        draft_named=classifier.is_draft_named(path),
        read_failed=False,
    )
    blob = blobs[path][1] if exists else None
    return {**result, "blob": blob}, None


def _resolution_record(
    control_id: str | None,
    *,
    applicability: str,
    code: str,
    citations: list[dict[str, str]],
    unresolved_reason: object,
    required_authority: object,
    basis: dict[str, object] | None,
) -> dict:
    """One record. `basis` is required, with no default, so a builder that forgets it raises
    rather than silently recording `None` (plan 22-11, GC-WR-04)."""
    return {
        "control_id": control_id,
        "applicability": applicability,
        "code": code,
        "applicability_rule_citations": citations,
        "ems_unresolved_reason": unresolved_reason,
        "ems_required_non_repository_authority": required_authority,
        "resolution_basis": basis,
    }


def _is_control_id(value: object) -> bool:
    """A usable control id: a `str` that is not empty. `None`, `1`, `True`, `1.0`, a list or a
    mapping is not one, so Python's `1 == 1.0 == True` can never make two ids match (CR-04)."""
    return isinstance(value, str) and value != ""


def _control_entry_well_formed(entry: object) -> bool:
    """A mapping whose `control_id` satisfies `_is_control_id` -- the only kind of element of
    `controls` that identifies one control (CR-04)."""
    return isinstance(entry, dict) and _is_control_id(entry.get("control_id"))


def _control_id_shared(entry: object, document: object) -> bool:
    """True when two or more well-formed elements of the document's `controls` carry `entry`'s own
    `control_id`, so that id cannot say which entry it names (CR-03). Every candidate is read
    through `.get` behind an `isinstance` guard, so a neutralised well-formedness predicate yields
    a wrong answer here rather than an exception."""
    controls = document.get("controls") if isinstance(document, dict) else None
    if not isinstance(controls, list):
        return False
    own = entry.get("control_id") if isinstance(entry, dict) else None
    carriers = sum(
        1
        for candidate in controls
        if _control_entry_well_formed(candidate)
        and isinstance(candidate, dict)
        and candidate.get("control_id") == own
    )
    return carriers >= 2


def _enumerable_controls(document: object) -> list | None:
    """The document's `controls` list when the document is a mapping and `controls` is a non-empty
    list; `None` when there is no population to enumerate (CR-05)."""
    if not isinstance(document, dict):
        return None
    controls = document.get("controls")
    if isinstance(controls, list) and controls:
        return controls
    return None


def _matching_control_entry(document: object, control_id: str) -> dict | None:
    """The first well-formed element whose `control_id` equals the requested one, or `None`. Only
    the first is returned; whether it is the only one is `_control_id_shared`'s question."""
    controls = document.get("controls") if isinstance(document, dict) else None
    if not isinstance(controls, list):
        return None
    for candidate in controls:
        if (
            isinstance(candidate, dict)
            and _control_entry_well_formed(candidate)
            and candidate.get("control_id") == control_id
        ):
            return candidate
    return None


def _is_printable_token(value: object) -> bool:
    """A `str` that is non-empty, equal to its own `strip()` and printable -- the one predicate for
    an authority ref, a rule's field name and a declared classification field name alike (plan
    22-06). The empty string, a name with surrounding whitespace, and a name carrying a newline or
    a NUL are not tokens."""
    return (
        isinstance(value, str) and value != "" and value == value.strip() and value.isprintable()
    )


def _rule_keys_recognised(rule: object) -> bool:
    """The rule mapping carries exactly `_RECOGNISED_RULE_KEYS` (plan 22-06, CR-02): an `unless`, a
    `match` or any other extra key is never silently dropped."""
    return isinstance(rule, dict) and set(rule) == _RECOGNISED_RULE_KEYS


def _rule_kind_recognised(rule: object) -> bool:
    """The rule's `rule_kind` is a `str` exactly equal to `RECOGNISED_NOT_APPLICABLE_RULE_KIND`."""
    if not isinstance(rule, dict):
        return False
    kind = rule.get("rule_kind")
    return isinstance(kind, str) and kind == RECOGNISED_NOT_APPLICABLE_RULE_KIND


def _rule_when_recognised(when: object) -> bool:
    """A non-empty mapping whose every key satisfies `_is_printable_token` and whose every value is
    a known state, `KNOWN_TRUE` or `KNOWN_FALSE` (plan 22-06, WR-01). `UNKNOWN` can never match a
    known target, so a rule keyed on it is unrecognised rather than a guaranteed `APPLICABLE`. Each
    value is tested as a `str` before membership, so no unhashable rule value can raise here."""
    if not isinstance(when, dict) or not when:
        return False
    return all(
        _is_printable_token(field)
        and isinstance(state, str)
        and state in _KNOWN_CLASSIFICATION_STATES
        for field, state in when.items()
    )


def _rule_fields_declared(when: object, document: object) -> bool:
    """Every field a rule's `when` names is declared in the document's own
    `classification_vocabulary.fields` (plan 22-06, WR-01): a rule may read only the facts EMS
    itself declares. The semantics gate has validated `fields` before any entry is interpreted."""
    vocabulary = document.get("classification_vocabulary") if isinstance(document, dict) else None
    fields = vocabulary.get("fields") if isinstance(vocabulary, dict) else None
    if not isinstance(fields, list) or not isinstance(when, dict):
        return False
    return all(field in fields for field in when)


def _recognised_rule_when(entry: dict) -> dict[str, str] | None:
    """The validated `when` mapping of a control entry's `not_applicable_rule`, or `None` when the
    rule is absent, unrecognised, or malformed (D22-08's never-guess rule). Recognised only as a
    mapping of exactly the keys `rule_kind` and `when` (`_rule_keys_recognised`), whose `rule_kind`
    is exactly `RECOGNISED_NOT_APPLICABLE_RULE_KIND` (`_rule_kind_recognised`) and whose `when` is
    a non-empty mapping from a printable field name to a known state (`_rule_when_recognised`) --
    any other mapping, any extra key, any string, any list, or a near-miss `rule_kind` spelling is
    unrecognised. Whether each named field is declared by the document is `_rule_fields_declared`'s
    question, asked next by `_entry_refusal`. Never a second recognised shape, never a fallback,
    never an attempt to infer intent."""
    rule = entry.get("not_applicable_rule")
    if not isinstance(rule, dict):
        return None
    if not _rule_keys_recognised(rule):
        return None
    if not _rule_kind_recognised(rule):
        return None
    when = rule.get("when")
    if not _rule_when_recognised(when):
        return None
    return when


def _not_applicable_authority_present(entry: dict) -> bool:
    """The entry carries a `not_applicable_authority` that is not `null`; an absent key counts as
    `null`."""
    return entry.get("not_applicable_authority") is not None


def _not_applicable_authority_recognised(authority: object) -> bool:
    """The authority is the one Hayes-declared hypothetical shape (plan 22-06, CR-01): a mapping of
    exactly `authority_kind` and `authority_ref`, the kind exactly
    `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` and the ref a printable token. No bare value is ever
    authority -- `""`, `false`, `0`, `[]`, `{}` and the string `"null"` all refuse. Since plan
    22-11 (GC-WR-01) this is exactly the conjunction of `_authority_keys_recognised`,
    `_authority_kind_recognised` and `_authority_ref_recognised`, each looked up by name at call
    time, so a load-bearing leg can neutralise one clause in place."""
    return (
        _authority_keys_recognised(authority)
        and _authority_kind_recognised(authority)
        and _authority_ref_recognised(authority)
    )


def _authority_keys_recognised(authority: object) -> bool:
    """The authority is a mapping of exactly `_RECOGNISED_AUTHORITY_KEYS`: an extra key such as
    `scope` is never silently dropped (plan 22-11, GC-WR-01)."""
    return isinstance(authority, dict) and set(authority) == _RECOGNISED_AUTHORITY_KEYS


def _authority_kind_recognised(authority: object) -> bool:
    """The authority is a mapping whose `authority_kind` is a `str` exactly equal to
    `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` (plan 22-11, GC-WR-01)."""
    if not isinstance(authority, dict):
        return False
    kind = authority.get("authority_kind")
    return isinstance(kind, str) and kind == RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND


def _authority_ref_recognised(authority: object) -> bool:
    """The authority is a mapping whose `authority_ref` satisfies `_is_printable_token` (plan
    22-11, GC-WR-01)."""
    return isinstance(authority, dict) and _is_printable_token(authority.get("authority_ref"))


def _is_exactly_true(value: object) -> bool:
    """`True` only for the boolean `True` itself. A string, an integer or `None` standing in for
    one of EMS's declared boolean flags is unmeasured and fails, never coerced by Python's own
    truthiness rules -- the discipline of `demo0_source_classifier.classify_source`'s row 0, which
    treats any of its six facts that is not exactly a `bool` as a read failure rather than a
    guess."""
    return type(value) is bool and value is True


def _applicability_vocabulary_recognised(document: object) -> bool:
    """The document's own top-level `applicability_vocabulary` is exactly
    `EXPECTED_APPLICABILITY_VOCABULARY`, as a list, in that order."""
    if not isinstance(document, dict):
        return False
    vocabulary = document.get("applicability_vocabulary")
    return isinstance(vocabulary, list) and vocabulary == list(EXPECTED_APPLICABILITY_VOCABULARY)


def _not_applicable_semantics_recognised(document: object) -> bool:
    """The document's own `not_applicable_semantics` is a mapping of exactly
    `EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS`, each exactly the boolean `True`."""
    if not isinstance(document, dict):
        return False
    semantics = document.get("not_applicable_semantics")
    if not isinstance(semantics, dict):
        return False
    if set(semantics) != set(EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS):
        return False
    return all(
        _is_exactly_true(semantics[flag]) for flag in EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS
    )


def _classification_vocabulary_keys_recognised(vocabulary: object) -> bool:
    """The `classification_vocabulary` mapping carries exactly `_CLASSIFICATION_VOCABULARY_KEYS`
    (plan 22-06, WR-07) -- the exact-key-set discipline `_not_applicable_semantics_recognised`
    already applies."""
    return isinstance(vocabulary, dict) and set(vocabulary) == _CLASSIFICATION_VOCABULARY_KEYS


def _classification_fields_recognised(fields: object) -> bool:
    """`fields` is a non-empty, duplicate-free list of `_is_printable_token` names (plan 22-06,
    WR-07). It is validated as well formed, never pinned to the measured names: this module uses
    it only to decide which names a rule may read."""
    if not isinstance(fields, list) or not fields:
        return False
    if not all(_is_printable_token(field) for field in fields):
        return False
    return len(set(fields)) == len(fields)


def _classification_vocabulary_recognised(document: object) -> bool:
    """The document's own `classification_vocabulary` is a mapping of exactly
    `_CLASSIFICATION_VOCABULARY_KEYS`, whose `states` are exactly `EXPECTED_CLASSIFICATION_STATES`,
    as a list, in that order, whose `fields` is a well-formed list of declared field names, and
    whose `EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS` are each exactly the boolean `True`. Since
    plan 22-06 (WR-01, WR-07) `fields` is interpreted: it is the set of names a recognised rule's
    `when` may read (`_rule_fields_declared`). It is still not a second channel for classification
    facts -- those come only from the caller's `target_classification` (D22-07)."""
    if not isinstance(document, dict):
        return False
    vocabulary = document.get("classification_vocabulary")
    if not isinstance(vocabulary, dict):
        return False
    if not _classification_vocabulary_keys_recognised(vocabulary):
        return False
    states = vocabulary.get("states")
    if not isinstance(states, list) or states != list(EXPECTED_CLASSIFICATION_STATES):
        return False
    if not _classification_fields_recognised(vocabulary.get("fields")):
        return False
    return all(
        _is_exactly_true(vocabulary.get(flag)) for flag in EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS
    )


def _control_default_applicability_recognised(entry: object) -> bool:
    """A control entry's `default_applicability_result` is exactly `APPLICABILITY_UNRESOLVED`."""
    if not isinstance(entry, dict):
        return False
    default = entry.get("default_applicability_result")
    return isinstance(default, str) and default == APPLICABILITY_UNRESOLVED


def ems_semantics_problems(document: object) -> list[str]:
    """The refusal codes the document's own three declared semantics blocks trip, in
    `RESOLUTION_CODES` order -- an empty list when all three are exactly what this module was built
    against. Pure, and consulted by `applicability_refusal` before any control entry is looked up.

    **These three blocks are declared by the EMS data, not by EMS's own JSON Schema.** At the
    confirmed pin, `schemas/archive_assessment_applicability_authority.schema.json` constrains
    none of `applicability_vocabulary`, `not_applicable_semantics` or `classification_vocabulary`,
    and sets no `additionalProperties` anywhere, so a future EMS commit could change or drop any of
    them without any schema change at all. Verifying them here at read time is what turns that
    from a silent change in what this resolver means into a named refusal:
    `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`, `EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED` or
    `EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED`. Where EMS declares a boolean flag, only the
    boolean `True` itself is accepted -- `classify_source`'s row-0 discipline (see
    `_is_exactly_true`)."""
    problems: list[str] = []
    if not _applicability_vocabulary_recognised(document):
        problems.append(EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED)
    if not _not_applicable_semantics_recognised(document):
        problems.append(EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED)
    if not _classification_vocabulary_recognised(document):
        problems.append(EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED)
    return problems


def applicability_refusal(
    entry: dict | None, *, document: object, target_classification: dict[str, str] | None
) -> str | None:
    """The pure precedence walk (D22-04), first match wins, mirroring
    `demo1a_profile_consumption_gate.profile_consumption_refusal`'s shape. Returns the first
    matching member of `RESOLUTION_CODES` from `EMS_SOURCE_DOCUMENT_UNREADABLE` onward --
    `EMS_SOURCE_REFUSED_AS_AUTHORITY` is decided in `resolve_control_applicability` before this
    function is ever called, because that decision needs no parsed document. Returns `None` only
    when `entry` genuinely resolves to `NOT_APPLICABLE` or `APPLICABLE`;
    `resolve_control_applicability` does the final match to tell those two apart, calling
    `_recognised_rule_when` a second time rather than this function returning which one.

    Kept pure and free of any git or file read, so a load-bearing leg can neutralise one check in
    an in-memory copy without ever touching a committed file (T-22-23).

    `ems_semantics_problems` is consulted after the unreadable-document check and before the
    entry-absent check, so no control entry is ever interpreted through semantics the document no
    longer declares. **The default-applicability refusal** follows the entry-absent check: an
    entry resolves past it only when its `default_applicability_result` is exactly
    `APPLICABILITY_UNRESOLVED`; any other value -- including EMS's own `NOT_APPLICABLE` and
    `APPLICABLE` tokens, `null`, or absence -- refuses
    `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`. The reason is EMS's own:
    `not_applicable_semantics.requires_explicit_controlled_rule` is `true`, so a not-applicable
    outcome must come from an explicit rule and never from a declared default. That is the
    structural reason APPLIC-02 holds even against a document declaring something else.

    **Plan 22-05 added two checks between the entry-absent and default checks** (22-REVIEW.md
    CR-03, CR-04). An `entry` that is not a mapping whose `control_id` is a non-empty string
    refuses `EMS_CONTROL_ENTRY_MALFORMED`; an entry whose `control_id` two or more well-formed
    elements of the document carry refuses `EMS_CONTROL_ENTRY_AMBIGUOUS`. An `entry` of `None`
    means the request matched no entry, never an element: the sweep resolves the element in hand
    through `_document_refusal` and `_entry_refusal` directly, so a JSON `null` element is
    malformed, not absent. This function is exactly those two halves with absence between them, so
    a leg neutralising any predicate reaches both entry points.
    """
    code = _document_refusal(document)
    if code is not None:
        return code

    if not _control_entry_present(entry):
        return EMS_CONTROL_ENTRY_ABSENT

    return _entry_refusal(
        entry, document=document, target_classification=target_classification
    )


def _document_readable(document: object) -> bool:
    """The document parsed: anything but the private `_UNREADABLE_DOCUMENT` sentinel, which
    `_parse_document` returns for a blob that could not be decoded or parsed, or that parses only
    under a lenient reader (plan 22-08, WR-06 -- factored out of `_document_refusal` so a
    load-bearing leg can neutralise the check in the module itself). Tested by identity with that
    sentinel since plan 22-10 (GC-IN-01): a parsed `None`, from the bytes `null`, is readable."""
    return document is not _UNREADABLE_DOCUMENT


def _control_entry_present(entry: object) -> bool:
    """The request matched an entry: anything but `None` (plan 22-08, WR-06 -- factored out of
    `applicability_refusal`). A JSON `null` element in hand is malformed, not absent; see
    `applicability_refusal`."""
    return entry is not None


def _not_applicable_rule_present(entry: dict) -> bool:
    """The entry carries a `not_applicable_rule` that is not `null`; an absent key counts as
    `null` (plan 22-08, WR-06 -- factored out of `_entry_refusal`)."""
    return entry.get("not_applicable_rule") is not None


def _document_refusal(document: object) -> str | None:
    """The document half of the precedence walk: `EMS_SOURCE_DOCUMENT_UNREADABLE`, then the first
    code `ems_semantics_problems` reports; `None` when the document passes both."""
    if not _document_readable(document):
        return EMS_SOURCE_DOCUMENT_UNREADABLE

    semantics_problems = ems_semantics_problems(document)
    if semantics_problems:
        return semantics_problems[0]
    return None


def _entry_refusal(
    entry: object, *, document: object, target_classification: dict[str, str] | None
) -> str | None:
    """The entry half of the precedence walk, for an element already in hand: malformed, then
    ambiguous, then the default, rule, authority and target checks in `RESOLUTION_CODES` order.
    The declared-field check refuses under the rule-shape code, straight after rule recognition;
    authority is absent-then-unrecognised (plan 22-06). `None` only when the entry genuinely
    resolves."""
    if not _control_entry_well_formed(entry):
        return EMS_CONTROL_ENTRY_MALFORMED

    if _control_id_shared(entry, document):
        return EMS_CONTROL_ENTRY_AMBIGUOUS

    if not _control_default_applicability_recognised(entry):
        return EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED

    if not _not_applicable_rule_present(entry):
        return EMS_NOT_APPLICABLE_RULE_ABSENT

    when = _recognised_rule_when(entry)
    if when is None:
        return EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED

    # Plan 22-06 (WR-01): a rule may read only field names the document itself declares.
    if not _rule_fields_declared(when, document):
        return EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED

    if not _not_applicable_authority_present(entry):
        return EMS_NOT_APPLICABLE_AUTHORITY_ABSENT

    # Plan 22-06 (CR-01): a non-null authority outside the one recognised shape never applies a
    # rule, whatever the target -- so this precedes the target check.
    if not _not_applicable_authority_recognised(entry.get("not_applicable_authority")):
        return EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED

    supplied = target_classification if isinstance(target_classification, dict) else {}
    for field in when:
        actual_state = supplied.get(field, CLASSIFICATION_UNKNOWN)
        if not _target_fact_known(actual_state):
            return TARGET_CLASSIFICATION_UNKNOWN

    return None


def _target_fact_known(state: object) -> bool:
    """A target fact is known only when it is a `str` equal to `KNOWN_TRUE` or `KNOWN_FALSE` (plan
    22-07, WR-03). Tested as a `str` before set membership, so the pure walk, called directly with
    arbitrary input, reads an unhashable value as not known rather than raising `TypeError`."""
    return isinstance(state, str) and state in _KNOWN_CLASSIFICATION_STATES


def _target_classification_well_formed(value: object) -> bool:
    """`None`, or a `dict` whose every key is a `str` and whose every value is a `str` in
    `EXPECTED_CLASSIFICATION_STATES` -- the only `target_classification` the entry points accept
    (plan 22-07, WR-03). `UNKNOWN` is a well-formed value; `"MAYBE"`, `0`, `None`, a list or a
    mapping as a value, a non-string key, or a whole target that is not a mapping is not."""
    if value is None:
        return True
    if not isinstance(value, dict):
        return False
    return all(
        isinstance(field, str)
        and isinstance(state, str)
        and state in EXPECTED_CLASSIFICATION_STATES
        for field, state in value.items()
    )


def _require_valid_target_classification(target_classification: object) -> None:
    """Raise `ApplicabilityPreconditionError` naming the offending key or value when
    `target_classification` is not well formed (`_target_classification_well_formed`) -- the
    caller's own argument failing, never a refusal and never a bare `TypeError` (plan 22-07,
    WR-03). Decided by that predicate alone, so neutralising it lets a malformed target through."""
    if _target_classification_well_formed(target_classification):
        return
    if not isinstance(target_classification, dict):
        detail = f"is a {type(target_classification).__name__}, not a mapping"
    else:
        detail = next(
            (
                f"maps {field!r} to {state!r}"
                for field, state in target_classification.items()
                if not (
                    isinstance(field, str)
                    and isinstance(state, str)
                    and state in EXPECTED_CLASSIFICATION_STATES
                )
            ),
            "is not well formed",
        )
    raise ApplicabilityPreconditionError(
        f"target_classification {detail}; expected None or a mapping from str field names to one"
        f" of {EXPECTED_CLASSIFICATION_STATES!r}"
    )


def resolve_control_applicability(
    control_id: str,
    *,
    ems_commit: str,
    ems_repository_root: Path,
    target_classification: dict[str, str] | None = None,
) -> dict:
    """Resolve one EMS control's applicability against the committed objects of `ems_commit`.

    **Raises** `ApplicabilityPreconditionError`, in this order and always before any refusal code
    is decided:
    - when `control_id` is not a non-empty string -- checked first, before any git read, so
      `None`, `""`, `1`, `True`, `1.0`, a list or a mapping can never match an id-less, null-id or
      numerically equal entry (plan 22-05, CR-04);
    - when `target_classification` is not `None` or a mapping from `str` field names to one of
      `EXPECTED_CLASSIFICATION_STATES` -- checked next, also before any git read (plan 22-07,
      WR-03);
    - when `ems_commit` is not a 40-lowercase-hex string, when `ems_repository_root` does not
      resolve as its own confirmed git toplevel, or when reading the commit object itself raises;
    - when, at that resolved pin, walking the tree or reading the authority blob fails -- a tree or
      blob object missing below a confirmed root and commit -- chained `from` the underlying
      `demo1a_git_reader.GitReadError` (plan 22-07, WR-04).
    These are the caller's own arguments failing, or the repository failing to be read -- not a
    refusal. Otherwise walks `RESOLUTION_CODES` in precedence order, first match wins, and returns
    a record carrying `control_id`, `applicability`, `code`, `applicability_rule_citations`,
    `ems_unresolved_reason`, `ems_required_non_repository_authority` and `resolution_basis`.
    `resolution_basis` is `None` on every refusal, because no rule was applied; on a
    `RESOLVED_NOT_APPLICABLE` or `RESOLVED_APPLICABLE` record it is a mapping of exactly
    `rule_kind`, `authority_kind` and `authority_ref`, read from the entry just recognised, so a
    consumer can tell an answer granted by the Hayes-declared hypothetical shapes from one granted
    by EMS. It sits beside the three-key D22-06 citation rather than inside it, because the shipped
    `$defs.applicability_rule_citation` admits no other key (plan 22-11, GC-WR-04).

    `target_classification` is an optional mapping from a prerequisite field name to one of
    `EXPECTED_CLASSIFICATION_STATES`. `None` means nothing is known about the target, and a field
    named by a rule but absent from the mapping is treated exactly as `CLASSIFICATION_UNKNOWN` --
    never as `CLASSIFICATION_KNOWN_FALSE`. That is EMS's own `unknown_is_not_false`, documented as
    EMS's rule rather than this module's preference. **Since plan 22-07 this is enforced, a
    deliberate tightening (WR-03):** an integer, `null` or out-of-vocabulary value, a non-string
    key, or a whole target that is not a mapping used to fail closed as
    `TARGET_CLASSIFICATION_UNKNOWN` or be silently ignored, and a list or mapping value raised a
    bare `TypeError`; each now raises `ApplicabilityPreconditionError`, because a caller whose
    argument does not resolve is told so.

    The precedence walk from `EMS_SOURCE_DOCUMENT_UNREADABLE` onward is `applicability_refusal`
    (D22-04): a document that failed to decode or parse, or repeats a member name, or carries a
    non-standard constant, refuses `EMS_SOURCE_DOCUMENT_UNREADABLE` (plan 22-10, GC-CR-01);
    a document whose own declared semantics blocks are not the ones this module was built against
    refuses with the first code `ems_semantics_problems` reports; a document with no matching
    control entry refuses `EMS_CONTROL_ENTRY_ABSENT`; an entry whose declared default is anything
    but `APPLICABILITY_UNRESOLVED` refuses `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`; a
    `null` `not_applicable_rule` refuses `EMS_NOT_APPLICABLE_RULE_ABSENT`; a non-null rule this
    module does not recognise -- any shape other than a mapping of exactly the keys `rule_kind` and
    `when`, whose `rule_kind` is exactly `RECOGNISED_NOT_APPLICABLE_RULE_KIND` and whose `when` is
    a non-empty mapping from a field name declared in the document's own
    `classification_vocabulary.fields` to `KNOWN_TRUE` or `KNOWN_FALSE` -- refuses
    `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` rather than being interpreted by convention
    (D22-08's never-guess rule); a recognised rule with a `null` `not_applicable_authority` refuses
    `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT`, and one with any non-null authority other than a mapping
    of exactly `authority_kind` (exactly `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`) and
    `authority_ref` (a non-empty, stripped, printable string) refuses
    `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` (plan 22-06), each even when the target
    classification would otherwise resolve it. A recognised rule's `when` mapping names,
    for each prerequisite field, the classification state that field must hold. If any named field
    is unknown or absent from `target_classification`, the result refuses with
    `TARGET_CLASSIFICATION_UNKNOWN`. If every named field is known and every one matches, the
    result is `RESOLVED_NOT_APPLICABLE`. If every named field is known and at least one does not
    match, the result is `RESOLVED_APPLICABLE`.

    The terminal applicability for every refusal member of `RESOLUTION_CODES` is this module's own
    `APPLICABILITY_UNRESOLVED` constant, never a value read out of the EMS document -- so a
    document declaring a different default can never make a refusal read as an applicable or
    not-applicable answer (APPLIC-02).

    A refusal reached before the source was admitted as authority carries an empty citation list,
    because nothing was read. Every path that actually read the admitted source's bytes carries
    exactly one citation, naming `ems_commit`, `EMS_APPLICABILITY_AUTHORITY_PATH` and the resolved
    blob id (APPLIC-03).

    `ems_required_non_repository_authority` carries the entry's own
    `required_non_repository_authority` verbatim, or `None` when the entry omits it. It is a
    recorded EMS declaration, not a gate: no refusal is raised on its account.
    """
    if not _is_control_id(control_id):
        raise ApplicabilityPreconditionError(
            f"control_id {control_id!r} is not a non-empty string"
        )
    _require_valid_target_classification(target_classification)
    _require_resolvable_pin(ems_commit=ems_commit, ems_repository_root=ems_repository_root)
    admitted = _read_admitted_authority(
        ems_commit=ems_commit, ems_repository_root=ems_repository_root
    )
    if admitted is None:
        return _source_refused_record(control_id)
    document, citation = admitted
    return _resolve_from_document(
        control_id,
        document=document,
        citation=citation,
        target_classification=target_classification,
    )


def resolve_every_control(
    *,
    ems_commit: str,
    ems_repository_root: Path,
    target_classification: dict[str, str] | None = None,
) -> tuple[dict, ...]:
    """Resolve every control entry of the authority document at `ems_commit`, in the document's own
    order, from exactly one `walk_blobs` and one `read_blob_bytes` (T-22-31) -- the whole
    population the resolver will actually face (APPLIC-01/02).

    Each element of `controls` is resolved in hand by `_resolve_entry`, never looked up again by
    its id (plan 22-05, CR-03), so no record ever carries another entry's answer. For a well-formed
    element the record equals the one `resolve_control_applicability` returns for that element's
    `control_id`: both entry points share `_document_refusal`, `_entry_refusal` and
    `_entry_resolution_record`, and
    `tests/test_demo1a_applicability_resolution.py::test_the_sweep_and_the_single_control_entry_
    point_agree` asserts the two agree. A non-mapping element, or one whose `control_id` is not a
    non-empty string, still yields a record of its own -- `EMS_CONTROL_ENTRY_MALFORMED` with
    `control_id` `None` (CR-04) -- so no element silently vanishes from the count. Elements sharing
    one id each yield `EMS_CONTROL_ENTRY_AMBIGUOUS` under that id. Under a document-level refusal,
    a shared or id-less element passes nothing through, so the single call for a shared id equals
    every sweep record carrying it (plan 22-11, GC-WR-05).

    Raises `ApplicabilityPreconditionError` exactly as the single-control entry point does -- for a
    malformed `target_classification`, for the pin, and for a git read failing at a pin that
    resolved (plan 22-07, WR-03 and WR-04) -- there being no requested `control_id` to check.
    **The sweep is never empty** (CR-05): an empty tuple would read as nothing to resolve.
    When the source is refused before admission, the result is one `EMS_SOURCE_REFUSED_AS_AUTHORITY`
    record with `control_id` `None` and no citation, which `uncited_resolutions` correctly does not
    report, because nothing was read. When the source was read but holds no enumerable population
    -- the parsed document is not a mapping, or its `controls` is not a non-empty list -- the
    result is one population record: `control_id` `None`, the code the single-control entry point
    reports for the same document, terminal `APPLICABILITY_UNRESOLVED`, no passthrough, and
    exactly the one citation naming what was read, so `uncited_resolutions` reports it only if
    that citation is stripped. A count of resolved records is then zero, and a count of records is
    one.
    """
    _require_valid_target_classification(target_classification)
    _require_resolvable_pin(ems_commit=ems_commit, ems_repository_root=ems_repository_root)
    admitted = _read_admitted_authority(
        ems_commit=ems_commit, ems_repository_root=ems_repository_root
    )
    if admitted is None:
        return (_source_refused_record(None),)
    document, citation = admitted
    controls = _enumerable_controls(document)
    if controls is None:
        return (
            _population_refusal_record(
                document, citation=citation, target_classification=target_classification
            ),
        )
    return tuple(
        _resolve_entry(
            element,
            document=document,
            citation=citation,
            target_classification=target_classification,
        )
        for element in controls
    )


def uncited_resolutions(records: Iterable[object]) -> tuple[object, ...]:
    """Every record that read an admitted source and yet carries no citation (D22-06, APPLIC-03).
    Returns an empty tuple when there is none. A pure function over records that are already
    built: it performs no git read. Since plan 22-05, `resolve_every_control` never returns an
    empty tuple (CR-05), so a consumer holding an empty sweep did not get it from this module.

    **The unread exemption requires both predicates (plan 22-10, 22-REVIEW-GAPCLOSURE.md GC-WR-02
    and GC-WR-03).** A record is exempt only when `_code_is_source_unread` holds for its `code` --
    a `str` in `SOURCE_UNREAD_CODES`, refused before its source was admitted, so nothing was read
    -- and `_is_unresolved_applicability` holds for its `applicability`: exactly
    `APPLICABILITY_UNRESOLVED`, the only shape `_source_refused_record` builds. Such a record
    correctly carries no citation and is not reported. Every other record must carry at least one
    citation: a code in `SOURCE_READ_CODES`, a code this module does not declare, and a code that
    is not a `str` at all -- a list or a mapping is treated as read and reported, never a
    `TypeError` aborting the audit. An unread code claiming `NOT_APPLICABLE`, `APPLICABLE`, `null`,
    an out-of-vocabulary value or no applicability is reported too. A non-mapping record is
    reported.

    **Every citation is inspected, not counted (plan 22-08, 22-REVIEW.md WR-02).** A read record is
    cited only when its citation field is a non-empty `list` and every element of it is
    `_citation_well_formed`: a mapping of exactly `ems_commit`, `path` and `blob`, the commit and
    blob each a 40-lowercase-hex object name, and the path exactly
    `EMS_APPLICABILITY_AUTHORITY_PATH`. One malformed element among valid ones reports the record.
    Pinning the path is stricter than the shipped `$defs.applicability_rule_citation`, which does
    not constrain it: a full-shape citation naming the control catalog validates there, yet the
    catalog is never applicability authority, so such a record read nothing it may cite. The check
    is made here directly, not through `demo1a_contracts`, so this module loads no schema;
    `::test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition`
    proves every list it accepts also validates against `$defs`.

    **This builds to D22-06's broader reading: cite whenever a source was actually read, whatever
    the terminal state.** The shipped package schema's `control_result` requires
    `applicability_rule_citations` to have `minItems: 1` only for a `NOT_APPLICABLE` outcome. This
    rule is a strict superset of that one, so nothing already shipped is invalidated by it. Since
    plan 22-10 (GC-WR-03) that claim holds: a zero-citation record claiming `NOT_APPLICABLE` is
    reported whatever its code, because the exemption requires `APPLICABILITY_UNRESOLVED`.

    **Left open (22-08's cited-unread-record observation).** A record carrying an unread code and
    `APPLICABILITY_UNRESOLVED` together with citations is not reported: it is over-cited, not
    uncited, so it is a different gate's question."""
    uncited: list[object] = []
    for record in records:
        if not isinstance(record, dict):
            uncited.append(record)
            continue
        if _code_is_source_unread(record.get("code")) and _is_unresolved_applicability(
            record.get("applicability")
        ):
            continue
        citations = record.get("applicability_rule_citations")
        if not isinstance(citations, list) or not citations:
            uncited.append(record)
            continue
        if not all(_citation_well_formed(citation) for citation in citations):
            uncited.append(record)
    return tuple(uncited)


def _citation_well_formed(citation: object) -> bool:
    """One citation names the admitted authority exactly (D22-06, plan 22-08 WR-02): a mapping of
    exactly `_CITATION_KEYS`, whose `ems_commit` and `blob` are strings fully matching
    `_COMMIT_SHA_RE` and whose `path` is exactly `EMS_APPLICABILITY_AUTHORITY_PATH`."""
    if not isinstance(citation, dict) or set(citation) != _CITATION_KEYS:
        return False
    commit = citation.get("ems_commit")
    blob = citation.get("blob")
    path = citation.get("path")
    return (
        isinstance(commit, str)
        and _COMMIT_SHA_RE.fullmatch(commit) is not None
        and isinstance(blob, str)
        and _COMMIT_SHA_RE.fullmatch(blob) is not None
        and isinstance(path, str)
        and path == EMS_APPLICABILITY_AUTHORITY_PATH
    )


def _code_is_source_unread(code: object) -> bool:
    """A record `code` names a refusal decided before the source was admitted: a `str` in
    `SOURCE_UNREAD_CODES` (plan 22-10, GC-WR-02). Tested as a `str` before membership, so a list or
    a mapping code is read as not unread rather than raising `TypeError: unhashable type`."""
    return isinstance(code, str) and code in SOURCE_UNREAD_CODES


def _is_unresolved_applicability(value: object) -> bool:
    """A record `applicability` is exactly `APPLICABILITY_UNRESOLVED` (plan 22-10, GC-WR-03) -- the
    only applicability an unread-source record may carry and still be exempt from citing."""
    return isinstance(value, str) and value == APPLICABILITY_UNRESOLVED


def _require_resolvable_pin(*, ems_commit: str, ems_repository_root: Path) -> None:
    """Raise `ApplicabilityPreconditionError` when the caller's own `ems_commit` or
    `ems_repository_root` does not resolve -- never a refusal code."""
    if not isinstance(ems_commit, str) or not _COMMIT_SHA_RE.fullmatch(ems_commit):
        raise ApplicabilityPreconditionError(
            f"ems_commit {ems_commit!r} is not a 40-lowercase-hex commit"
        )
    if not reader.repository_root_confirmed(repository_root=ems_repository_root):
        raise ApplicabilityPreconditionError(
            f"ems_repository_root {ems_repository_root!r} is not a confirmed git toplevel"
        )
    try:
        reader.read_commit(ems_commit, repository_root=ems_repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError) as exc:
        raise ApplicabilityPreconditionError(
            f"ems_commit {ems_commit!r} does not resolve in {ems_repository_root!r}"
        ) from exc


def _read_admitted_authority(
    *, ems_commit: str, ems_repository_root: Path
) -> tuple[object, dict[str, str]] | None:
    """Classify and admit the authority source at `ems_commit` (one `walk_blobs`), then read its
    bytes (one `read_blob_bytes`). Returns `None` only for a classifier refusal -- no regular-file
    blob at the path at the pin, so nothing was read -- and otherwise the parsed document (the
    private `_UNREADABLE_DOCUMENT` sentinel when the bytes are not a readable document,
    `_parse_document`; a parsed `None` is the JSON `null`, plan 22-10) with the one citation naming
    the commit, path and blob that was actually read.

    Called only after `_require_resolvable_pin` has confirmed the root and read the commit, so a
    classifier `SOURCE_READ_FAILED` here (`_source_read_failed`) or a failed blob read
    (`_read_source_bytes`) is the repository failing to be read at a pin that resolved: it raises
    `ApplicabilityPreconditionError` chained to the underlying git error, never a content refusal
    (plan 22-07, WR-04). That is why `EMS_SOURCE_REFUSED_AS_AUTHORITY` means only a classifier
    refusal, and why the refused record needs no classifier reason to be told apart from a read
    failure."""
    source, failure = _classify_ems_source_with_failure(
        EMS_APPLICABILITY_AUTHORITY_PATH,
        ems_commit=ems_commit,
        ems_repository_root=ems_repository_root,
    )
    if _source_read_failed(source):
        raise ApplicabilityPreconditionError(
            f"the tree at ems_commit {ems_commit!r} could not be read in"
            f" {ems_repository_root!r} although the commit resolved"
        ) from failure
    admission = classifier.eligibility_authority_admission(
        source["classification"], source_path=EMS_APPLICABILITY_AUTHORITY_PATH
    )
    if not admission["admitted"]:
        return None

    blob = source["blob"]
    citation = {"ems_commit": ems_commit, "path": EMS_APPLICABILITY_AUTHORITY_PATH, "blob": blob}

    raw = _read_source_bytes(blob, repository_root=ems_repository_root)
    return _parse_document(raw), citation


def _source_read_failed(source: dict) -> bool:
    """The classifier's own reason for `source` is its `SOURCE_READ_FAILED` row, reached by
    attribute and never restated as a literal (plan 22-07, WR-04; T-22-05's gate)."""
    return source.get("reason") == classifier.SOURCE_READ_FAILED


def _read_source_bytes(blob: str, *, repository_root: Path) -> bytes:
    """The admitted blob's bytes, through `reader.read_blob_bytes` looked up on the module at call
    time -- never a reference captured at import -- so every counting or recording spy on the
    reader still sees the read. A `GitReadError` or `MalformedObjectNameError` re-raises as
    `ApplicabilityPreconditionError` chained `from` the original (plan 22-07, WR-04)."""
    try:
        return reader.read_blob_bytes(blob, repository_root=repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError) as exc:
        raise ApplicabilityPreconditionError(
            f"blob {blob!r} could not be read in {repository_root!r} although the commit resolved"
        ) from exc


def _parse_document(raw: bytes) -> object:
    """The parsed JSON document, or the private `_UNREADABLE_DOCUMENT` sentinel when the bytes do
    not decode as UTF-8, do not parse, or nest past the parser's recursion limit -- any of
    `_DOCUMENT_PARSE_FAILURES`, looked up at call time (plan 22-07, WR-03). The sentinel becomes
    `EMS_SOURCE_DOCUMENT_UNREADABLE` downstream, cited, because the bytes were read.

    Since plan 22-10 (22-REVIEW-GAPCLOSURE.md GC-CR-01, round-1 IN-02) the reader is strict: a
    member name repeated in any object at any depth, or a `NaN`, `Infinity` or `-Infinity` token,
    makes the bytes unreadable, because a strict reader and a lenient one would read different
    documents. The bytes `null` parse to `None`, an ordinary non-mapping document, never the
    sentinel (GC-IN-01). `_refuse_duplicate_members` and `_refuse_non_standard_constant` are looked
    up here at call time, never bound as defaults or captured at import, so a leg can rebind
    either on the module."""
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_refuse_duplicate_members,
            parse_constant=_refuse_non_standard_constant,
        )
    except _DOCUMENT_PARSE_FAILURES:
        return _UNREADABLE_DOCUMENT


def _source_refused_record(control_id: str | None) -> dict:
    return _resolution_record(
        control_id,
        applicability=APPLICABILITY_UNRESOLVED,
        code=EMS_SOURCE_REFUSED_AS_AUTHORITY,
        citations=[],
        unresolved_reason=None,
        required_authority=None,
        basis=None,
    )


def _entry_attributable(entry: object, document: object) -> bool:
    """An entry's own declarations may be passed through only when it identifies exactly one
    control: it is well formed and no other well-formed element shares its `control_id` (plan
    22-11, GC-WR-05). A property of the element and the document, never of the walked code."""
    return _control_entry_well_formed(entry) and not _control_id_shared(entry, document)


def _resolution_basis(entry: dict) -> dict[str, object]:
    """The shapes a resolving record applied (plan 22-11, GC-WR-04): the entry's rule kind and its
    authority's kind and ref, each read through `.get` from the entry the walk just recognised, so
    both kinds are the `HAYES_HYPOTHETICAL_`-prefixed constants and the ref is the entry's own."""
    rule = entry.get("not_applicable_rule")
    authority = entry.get("not_applicable_authority")
    rule = rule if isinstance(rule, dict) else {}
    authority = authority if isinstance(authority, dict) else {}
    return {
        "rule_kind": rule.get("rule_kind"),
        "authority_kind": authority.get("authority_kind"),
        "authority_ref": authority.get("authority_ref"),
    }


def _population_refusal_record(
    document: object, *, citation: dict[str, str], target_classification: dict[str, str] | None
) -> dict:
    """The one record a sweep returns for an admitted, read document with no enumerable population
    (CR-05): the code the single-control entry point reports for the same document -- never `None`,
    because the walk stops at `EMS_CONTROL_ENTRY_ABSENT` at the latest -- with `control_id` `None`,
    terminal `APPLICABILITY_UNRESOLVED`, no passthrough and exactly the one citation (D22-06)."""
    return _resolution_record(
        None,
        applicability=APPLICABILITY_UNRESOLVED,
        code=applicability_refusal(
            None, document=document, target_classification=target_classification
        ),
        citations=[dict(citation)],
        unresolved_reason=None,
        required_authority=None,
        basis=None,
    )


def _resolve_entry(
    element: object,
    *,
    document: object,
    citation: dict[str, str],
    target_classification: dict[str, str] | None,
) -> dict:
    """The sweep's per-element record, built from the element in hand and never from a second
    lookup by id (CR-03): `_document_refusal`, then `_entry_refusal` -- never the absence step,
    because an element that exists cannot be absent. `control_id` is the element's own id when it
    is well formed, else `None`. Performs no git read."""
    code = _document_refusal(document)
    if code is None:
        code = _entry_refusal(
            element, document=document, target_classification=target_classification
        )
    control_id = (
        element.get("control_id")
        if isinstance(element, dict) and _control_entry_well_formed(element)
        else None
    )
    return _entry_resolution_record(
        element,
        code,
        control_id=control_id,
        document=document,
        citation=citation,
        target_classification=target_classification,
    )


def _resolve_from_document(
    control_id: str,
    *,
    document: object,
    citation: dict[str, str],
    target_classification: dict[str, str] | None,
) -> dict:
    """The single-control decision over an already-read document: from
    `EMS_SOURCE_DOCUMENT_UNREADABLE` onward, first match wins (D22-04), with the code taken from
    `applicability_refusal`. Performs no git read."""
    entry = _matching_control_entry(document, control_id)
    code = applicability_refusal(
        entry, document=document, target_classification=target_classification
    )
    return _entry_resolution_record(
        entry,
        code,
        control_id=control_id,
        document=document,
        citation=citation,
        target_classification=target_classification,
    )


def _entry_resolution_record(
    entry: object,
    code: str | None,
    *,
    control_id: str | None,
    document: object,
    citation: dict[str, str],
    target_classification: dict[str, str] | None,
) -> dict:
    """The record both entry points build for an entry and its walked code, so the single-control
    record for a found entry and that entry's sweep record come from the same code. A `code` of
    `None` means the entry genuinely resolves, and the record's `resolution_basis` names the shapes
    applied (`_resolution_basis`); every refusal carries `None` there. Passthrough is decided by
    the element and the document, never by the code (plan 22-11, GC-WR-05): it is `None` unless
    `_entry_attributable` holds -- the entry is well formed and no other well-formed element shares
    its id -- so 22-05's design decision 3 (a malformed or ambiguous element passes nothing
    through) holds under the four document-level codes as well. `document` is required."""
    attributable = isinstance(entry, dict) and _entry_attributable(entry, document)
    unresolved_reason = entry.get("unresolved_reason") if attributable else None
    required_authority = (
        entry.get("required_non_repository_authority") if attributable else None
    )

    if code is not None:
        return _resolution_record(
            control_id,
            applicability=APPLICABILITY_UNRESOLVED,
            code=code,
            citations=[dict(citation)],
            unresolved_reason=unresolved_reason,
            required_authority=required_authority,
            basis=None,
        )

    # `applicability_refusal` returned `None`: `entry` genuinely resolves. `when` was already
    # validated there; re-deriving it here (rather than threading it back through the return
    # value) is what keeps that function's contract a plain code-or-None, matching
    # `profile_consumption_refusal`'s shape.
    when = _recognised_rule_when(entry)  # type: ignore[arg-type]
    supplied = target_classification if isinstance(target_classification, dict) else {}
    any_mismatch = any(
        supplied.get(field, CLASSIFICATION_UNKNOWN) != expected_state
        for field, expected_state in when.items()
    )

    if any_mismatch:
        return _resolution_record(
            control_id,
            applicability=APPLICABLE,
            code=RESOLVED_APPLICABLE,
            citations=[dict(citation)],
            unresolved_reason=unresolved_reason,
            required_authority=required_authority,
            basis=_resolution_basis(entry),  # type: ignore[arg-type]
        )

    return _resolution_record(
        control_id,
        applicability=NOT_APPLICABLE,
        code=RESOLVED_NOT_APPLICABLE,
        citations=[dict(citation)],
        unresolved_reason=unresolved_reason,
        required_authority=required_authority,
        basis=_resolution_basis(entry),  # type: ignore[arg-type]
    )
