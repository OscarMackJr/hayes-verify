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
this module's own rule-interpretation branch -- never interpreted by convention.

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
from pathlib import Path
from typing import Final

from hayes_verify import demo0_source_classifier as classifier
from hayes_verify import demo1a_git_reader as reader

# The registry path this plan cites, measured against the developer-confirmed EMS pin.
EMS_APPLICABILITY_AUTHORITY_PATH: Final[str] = (
    "registry/archive_assessment_applicability_authority.json"
)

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
# carries it. EMS has published no populated `not_applicable_rule`; a real one arriving later,
# under this token or any other, is refused as unrecognised rather than interpreted by
# convention -- see `resolve_control_applicability`'s rule-interpretation branch below.
RECOGNISED_NOT_APPLICABLE_RULE_KIND: Final[str] = "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"

# This plan's five resolution/refusal codes, in first-match-wins precedence order (D22-04). The
# tuple is closed: plan 22-02 extends it to its full membership, and no member is declared before
# a leg of this plan observes it.
EMS_SOURCE_REFUSED_AS_AUTHORITY: Final[str] = "EMS_SOURCE_REFUSED_AS_AUTHORITY"
EMS_NOT_APPLICABLE_RULE_ABSENT: Final[str] = "EMS_NOT_APPLICABLE_RULE_ABSENT"
TARGET_CLASSIFICATION_UNKNOWN: Final[str] = "TARGET_CLASSIFICATION_UNKNOWN"
RESOLVED_NOT_APPLICABLE: Final[str] = "RESOLVED_NOT_APPLICABLE"
RESOLVED_APPLICABLE: Final[str] = "RESOLVED_APPLICABLE"
RESOLUTION_CODES: Final[tuple[str, ...]] = (
    EMS_SOURCE_REFUSED_AS_AUTHORITY,
    EMS_NOT_APPLICABLE_RULE_ABSENT,
    TARGET_CLASSIFICATION_UNKNOWN,
    RESOLVED_NOT_APPLICABLE,
    RESOLVED_APPLICABLE,
)

_COMMIT_SHA_RE: Final[re.Pattern[str]] = re.compile(reader.OBJECT_NAME_PATTERN)


class ApplicabilityPreconditionError(ValueError):
    """Raised when a caller's own argument -- `ems_commit` or `ems_repository_root` -- does not
    resolve, modelled on `demo1a_profile_consumption_gate.ProfileConsumptionPreconditionError`.

    A caller argument that does not resolve raises; a resolvable input whose content refuses
    (an unadmitted source, an absent rule, an unknown target fact) returns one of
    `RESOLUTION_CODES` instead. The two must stay distinguishable: a caller whose pin is simply
    wrong should not be told the same thing as one whose pin correctly resolved to a genuine
    refusal.
    """


def classify_ems_source_at_pin(
    path: str, *, ems_commit: str, ems_repository_root: Path
) -> dict:
    """The D22-01 adapter: map "present as a blob in the pinned tree / absent / unreadable" onto
    `classify_source`'s six booleans and call it, unmodified.

    `exists` is membership in the blob map at `ems_commit`; `tracked` equals `exists`
    (tautological at a fixed commit); `modified` and `ignored` are `False` by construction, because
    no working copy is ever read here and `.gitignore` does not apply to committed content;
    `draft_named` is the classifier's own `is_draft_named`; `read_failed` is `True` only when the
    pinned commit's root cannot be confirmed or an underlying git read raises. Returns the
    classifier's own dict plus the resolved blob id (`None` when the path is absent or the read
    failed).
    """
    read_failed = False
    blobs: dict[str, tuple[str, str]] = {}
    try:
        if not reader.repository_root_confirmed(repository_root=ems_repository_root):
            read_failed = True
        else:
            blobs = reader.walk_blobs(ems_commit, repository_root=ems_repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError):
        read_failed = True

    if read_failed:
        result = classifier.classify_source(
            exists=False,
            tracked=False,
            modified=False,
            ignored=False,
            draft_named=False,
            read_failed=True,
        )
        return {**result, "blob": None}

    exists = path in blobs
    result = classifier.classify_source(
        exists=exists,
        tracked=exists,
        modified=False,
        ignored=False,
        draft_named=classifier.is_draft_named(path),
        read_failed=False,
    )
    blob = blobs[path][1] if exists else None
    return {**result, "blob": blob}


def _resolution_record(
    control_id: str,
    *,
    applicability: str,
    code: str,
    citations: list[dict[str, str]],
    unresolved_reason: object,
    required_authority: object,
) -> dict:
    return {
        "control_id": control_id,
        "applicability": applicability,
        "code": code,
        "applicability_rule_citations": citations,
        "ems_unresolved_reason": unresolved_reason,
        "ems_required_non_repository_authority": required_authority,
    }


def _matching_control_entry(document: object, control_id: str) -> dict | None:
    controls = document.get("controls") if isinstance(document, dict) else None
    if not isinstance(controls, list):
        return None
    for candidate in controls:
        if isinstance(candidate, dict) and candidate.get("control_id") == control_id:
            return candidate
    return None


def resolve_control_applicability(
    control_id: str,
    *,
    ems_commit: str,
    ems_repository_root: Path,
    target_classification: dict[str, str] | None = None,
) -> dict:
    """Resolve one EMS control's applicability against the committed objects of `ems_commit`.

    Raises `ApplicabilityPreconditionError` when `ems_commit` is not a 40-lowercase-hex string,
    when `ems_repository_root` does not resolve as its own confirmed git toplevel, or when reading
    the commit object itself raises -- these are the caller's own arguments failing, not a
    refusal. Otherwise walks `RESOLUTION_CODES` in precedence order, first match wins, and returns
    a record carrying `control_id`, `applicability`, `code`, `applicability_rule_citations`,
    `ems_unresolved_reason` and `ems_required_non_repository_authority`.

    `target_classification` is an optional mapping from a prerequisite field name to one of
    `EXPECTED_CLASSIFICATION_STATES`. `None` means nothing is known about the target, and a field
    named by a rule but absent from the mapping is treated exactly as `CLASSIFICATION_UNKNOWN` --
    never as `CLASSIFICATION_KNOWN_FALSE`. That is EMS's own `unknown_is_not_false`, documented as
    EMS's rule rather than this module's preference.

    Rule interpretation is kept deliberately small. A `null` `not_applicable_rule` refuses with
    `EMS_NOT_APPLICABLE_RULE_ABSENT`. A non-null rule whose `rule_kind` is not
    `RECOGNISED_NOT_APPLICABLE_RULE_KIND`, or that carries no non-empty `when` mapping, is out of
    scope for this plan and handled by plan 22-02; for now it is refused the same way, reusing
    `EMS_NOT_APPLICABLE_RULE_ABSENT` rather than declaring that sibling code before a leg of this
    plan observes it. A recognised rule's `when` mapping names, for each prerequisite field, the
    classification state that field must hold. If any named field is unknown or absent from
    `target_classification`, the result refuses with `TARGET_CLASSIFICATION_UNKNOWN`. If every
    named field is known and every one matches, the result is `RESOLVED_NOT_APPLICABLE`. If every
    named field is known and at least one does not match, the result is `RESOLVED_APPLICABLE`.

    The terminal applicability for every refusal member of `RESOLUTION_CODES` is this module's own
    `APPLICABILITY_UNRESOLVED` constant, never a value read out of the EMS document -- so a
    document declaring a different default can never make a refusal read as an applicable or
    not-applicable answer (APPLIC-02).

    A refusal reached before the source was admitted as authority carries an empty citation list,
    because nothing was read. Every path that actually read the admitted source's bytes carries
    exactly one citation, naming `ems_commit`, `EMS_APPLICABILITY_AUTHORITY_PATH` and the resolved
    blob id (APPLIC-03).
    """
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

    source = classify_ems_source_at_pin(
        EMS_APPLICABILITY_AUTHORITY_PATH,
        ems_commit=ems_commit,
        ems_repository_root=ems_repository_root,
    )
    admission = classifier.eligibility_authority_admission(
        source["classification"], source_path=EMS_APPLICABILITY_AUTHORITY_PATH
    )
    if not admission["admitted"]:
        return _resolution_record(
            control_id,
            applicability=APPLICABILITY_UNRESOLVED,
            code=EMS_SOURCE_REFUSED_AS_AUTHORITY,
            citations=[],
            unresolved_reason=None,
            required_authority=None,
        )

    blob = source["blob"]
    citation = {"ems_commit": ems_commit, "path": EMS_APPLICABILITY_AUTHORITY_PATH, "blob": blob}

    raw = reader.read_blob_bytes(blob, repository_root=ems_repository_root)
    try:
        document = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        document = None

    entry = _matching_control_entry(document, control_id)
    unresolved_reason = entry.get("unresolved_reason") if entry is not None else None
    required_authority = entry.get("not_applicable_authority") if entry is not None else None
    rule = entry.get("not_applicable_rule") if entry is not None else None

    when = None
    if isinstance(rule, dict) and rule.get("rule_kind") == RECOGNISED_NOT_APPLICABLE_RULE_KIND:
        candidate_when = rule.get("when")
        if isinstance(candidate_when, dict) and candidate_when:
            when = candidate_when

    if when is None:
        return _resolution_record(
            control_id,
            applicability=APPLICABILITY_UNRESOLVED,
            code=EMS_NOT_APPLICABLE_RULE_ABSENT,
            citations=[citation],
            unresolved_reason=unresolved_reason,
            required_authority=required_authority,
        )

    supplied = target_classification if isinstance(target_classification, dict) else {}
    any_unknown = False
    any_mismatch = False
    for field, expected_state in when.items():
        actual_state = supplied.get(field, CLASSIFICATION_UNKNOWN)
        if actual_state not in _KNOWN_CLASSIFICATION_STATES:
            any_unknown = True
            break
        if actual_state != expected_state:
            any_mismatch = True

    if any_unknown:
        return _resolution_record(
            control_id,
            applicability=APPLICABILITY_UNRESOLVED,
            code=TARGET_CLASSIFICATION_UNKNOWN,
            citations=[citation],
            unresolved_reason=unresolved_reason,
            required_authority=required_authority,
        )

    if any_mismatch:
        return _resolution_record(
            control_id,
            applicability=APPLICABLE,
            code=RESOLVED_APPLICABLE,
            citations=[citation],
            unresolved_reason=unresolved_reason,
            required_authority=required_authority,
        )

    return _resolution_record(
        control_id,
        applicability=NOT_APPLICABLE,
        code=RESOLVED_NOT_APPLICABLE,
        citations=[citation],
        unresolved_reason=unresolved_reason,
        required_authority=required_authority,
    )
