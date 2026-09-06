"""The C++ (CPP3) stream adapter: a pure, capability-free decision module producing one portfolio
envelope for the CPP3 demonstration roadmap closeout review (D7-06).

This is the third and last Phase 7 adapter, and the one whose requirement (ADAPT-05) is easiest to
violate by accident: not implying evidence the demonstration deliberately did not retain. CPP3's
record cites seven objects as required evidence but states no `sha256` for any of them, so this
stream has no hash-integrity path at all -- unlike the Ruby adapter's cited-hash verification, there
is nothing here to verify a hash *against*, and declaring a hash-mismatch code anyway would be a
vocabulary describing a capability this stream does not have.

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_adapter_cpp3_import_closure_is_allowlisted`,
created by plan 07-07 Task 1. Task 1 of this plan (07-06) proves the same fact directly, once,
against this file.

This module reaches git only through the injected zero-argument `StreamSnapshotSeam` it declares
below. It never imports this phase's one deliberately impure sibling provider module, by name or
otherwise; `tests/test_stream_adapters_purity.py::test_the_adapters_do_not_import_the_provider`
is that claim's enforcing check.

No governance condition raises. Every outcome -- including a raising seam or a seam that returns
something other than a dict -- is a returned dict a downstream reader can capture (D-05).

**ADAPT-05's negative clause, made positive and bounded (D7-01).** The record itself declares
exactly which objects it treats as required evidence: the single field `review_git_blob_oid`, plus
one entry per key present in its own `required_evidence_commits` object. This adapter derives that
declared set from the parsed record at read time and compares it against the set of citations the
pinned manifest hands it through the injected seam. A divergence in *either* direction --  a
citation the record now declares that the manifest does not pin, or a citation the manifest pins
that the record no longer declares -- contributes `PORT_CPP3_CITATION_SET_DIVERGED` rather than
passing quietly. This is the executable form of "does not imply persistent control evidence the
demonstration deliberately did not retain": the layer cites exactly what the record declares, no
more and no fewer, so it can neither invent an evidence object nor drop one. The enforcing check is
`tests/test_stream_adapter_cpp3.py::test_the_citation_set_is_exactly_what_the_record_declares`
(created by Task 2 of this plan), observed red against a variant of this module that drops one of
the seven citations before being believed.

**D7-17: abbreviated citations are expanded, and ambiguity is its own code.** Six of CPP3's seven
citations are 10-character abbreviations; the injected seam has already expanded each to a full
object name and reported a `match_count`. This adapter classifies only: a `match_count` greater
than one contributes `PORT_CPP3_CITATION_AMBIGUOUS`, zero contributes `PORT_CPP3_CITATION_
UNRESOLVED`, and a `MALFORMED` resolution state contributes `PORT_CPP3_CITATION_MALFORMED`.
Refusing an abbreviated citation outright was rejected: it would block a certified closed stream
permanently over its own record format, which is re-adjudicating a closed result on a technicality.

**D7-13: this adapter never adjudicates CPP3's own numbers.** `active_controls`, `authorized_runs`,
`observed_runs`, `expected_records`, `observed_records`, `all_pass`, `failure_count`, and
`persistent_control_results` are transcribed intact inside `detail.transcribed_records`, never
compared to one another, never summed, never asserted internally consistent. Confirming a cited
object resolves is reference integrity and is in scope; forming a view about whether the record's
own numbers agree with one another is result adjudication and is not (D7-12/D7-13). The enforcing
check is `tests/test_stream_adapter_cpp3.py::test_the_adapter_does_not_assert_internal_
consistency` (created by Task 2 of this plan), driving a deliberately inconsistent aggregate through
this adapter and asserting the envelope still reads `RESOLVED`, carrying the inconsistency
unchanged.

**A personal identifier this module never restates.** The parsed record's own
`review_authorization.approver` field carries a personal identifier. Under D7-11 it is transcribed
verbatim at run time into `detail.transcribed_records`, which is correct -- that is what the record
says. What must never happen is that value being copied into this module's own source, in a
comment, in a docstring, or as a constant. `tests/test_stream_phase_governance.py::
test_no_phase_seven_file_carries_the_cpp3_approver_identifier` (created by Task 3 of this plan) is
the enforcing check, and it names this file as part of its own swept surface.
"""

from __future__ import annotations

from typing import Any, Final, NamedTuple, Protocol

MODULE_NAME: Final[str] = "stream_adapter_cpp3"
STREAM_ID: Final[str] = "cpp3"
SCHEMA_VERSION: Final[str] = "1.1.0"

# Pinned identically to schemas/stream_manifest.json's own "cpp3" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_cpp3.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_cpp3.py::test_module_constants_match_the_manifest_pinned_values
PINNED_COMMIT: Final[str] = "b51c050f639b1c8dfe9440296021b928f6f8aec6"

ARTIFACT_PATHS: Final[tuple[str, ...]] = (
    "generated/cpp-benchmark/cpp3/roadmap-closeout-review/cpp3_roadmap_closeout_review.json",
)

# The seven citations CPP3's own record declares as required evidence (D7-16): the single
# `review_git_blob_oid` field, plus one entry per key in `required_evidence_commits`, in the order
# that object's own keys appear in the record. `stated_sha256_field` is `None` for every one of
# them -- the record states no hash for anything it cites, so there is no hash-integrity path here
# at all (unlike the Ruby stream).
CITATIONS: Final[tuple[dict[str, str | None], ...]] = (
    {
        "cited_by_field": "review_git_blob_oid",
        "recorded_form": "1dec42d374b48f81c0922cf2eb05290f43fe4291",
        "object_type": "blob",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.controlled_evaluator_host_certification",
        "recorded_form": "19bf5b699a",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.controlled_evaluator_execution_certification",
        "recorded_form": "7f857e512d",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.demonstration_execution_authorization",
        "recorded_form": "4de18ccf11",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.demonstration_attestation",
        "recorded_form": "b26268e772",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.demonstration_certification",
        "recorded_form": "0a08693442",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "required_evidence_commits.demonstration_handoff_acceptance",
        "recorded_form": "a6e9f0fb2b",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
)


class StreamSnapshotSeam(Protocol):
    """Zero-argument beyond `self`. Everything the provider needs is bound at its own
    construction -- this module never constructs, imports, or names the provider."""

    def __call__(self) -> dict: ...


# Reason vocabulary (D7-07): exactly ten codes, every one PORT_CPP3_-prefixed, each value equal to
# its own name (D-16's convention, restated here for this phase's own namespace). Deliberately no
# hash-mismatch code -- CPP3's record states no hash for anything it cites, so declaring one would
# be a vocabulary describing a capability this stream does not have.
PORT_CPP3_PROVIDER_UNAVAILABLE: Final[str] = "PORT_CPP3_PROVIDER_UNAVAILABLE"
PORT_CPP3_PINNED_COMMIT_MALFORMED: Final[str] = "PORT_CPP3_PINNED_COMMIT_MALFORMED"
PORT_CPP3_PINNED_COMMIT_UNRESOLVED: Final[str] = "PORT_CPP3_PINNED_COMMIT_UNRESOLVED"
PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT: Final[str] = "PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT"
PORT_CPP3_RECORD_MALFORMED: Final[str] = "PORT_CPP3_RECORD_MALFORMED"
PORT_CPP3_RECORDED_STATE_FIELD_ABSENT: Final[str] = "PORT_CPP3_RECORDED_STATE_FIELD_ABSENT"
PORT_CPP3_CITATION_MALFORMED: Final[str] = "PORT_CPP3_CITATION_MALFORMED"
PORT_CPP3_CITATION_UNRESOLVED: Final[str] = "PORT_CPP3_CITATION_UNRESOLVED"
PORT_CPP3_CITATION_AMBIGUOUS: Final[str] = "PORT_CPP3_CITATION_AMBIGUOUS"
PORT_CPP3_CITATION_SET_DIVERGED: Final[str] = "PORT_CPP3_CITATION_SET_DIVERGED"

# Iterating this frozen tuple to build `reasons` is what makes ordering structural rather than
# incidental (D-11), exactly as the sibling adapters' own precedence tuples do. Seam failure
# outranks everything; commit resolution outranks record availability; record availability
# outranks a malformed record; a malformed record outranks a single absent recorded-state field;
# recorded-state completeness outranks citation resolution; and citation resolution (malformed,
# then unresolved, then ambiguous) outranks the citation-set divergence check -- an individually
# unresolvable citation is a more specific, more actionable finding than the coarser set-level
# divergence that citation's own absence would also produce.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    PORT_CPP3_PROVIDER_UNAVAILABLE,
    PORT_CPP3_PINNED_COMMIT_MALFORMED,
    PORT_CPP3_PINNED_COMMIT_UNRESOLVED,
    PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT,
    PORT_CPP3_RECORD_MALFORMED,
    PORT_CPP3_RECORDED_STATE_FIELD_ABSENT,
    PORT_CPP3_CITATION_MALFORMED,
    PORT_CPP3_CITATION_UNRESOLVED,
    PORT_CPP3_CITATION_AMBIGUOUS,
    PORT_CPP3_CITATION_SET_DIVERGED,
)


class _Message(NamedTuple):
    """One (code, text) pair -- a NamedTuple rather than a plain tuple so `_MESSAGES` entries are
    self-documenting at the declaration site, mirroring the sibling adapters' own shape."""

    code: str
    text: str


_MESSAGES: Final[tuple[_Message, ...]] = (
    _Message(
        PORT_CPP3_PROVIDER_UNAVAILABLE,
        "The injected snapshot seam raised or returned something other than a dict.",
    ),
    _Message(
        PORT_CPP3_PINNED_COMMIT_MALFORMED,
        "The pinned CPP3 commit was reported malformed by the object store.",
    ),
    _Message(
        PORT_CPP3_PINNED_COMMIT_UNRESOLVED,
        "The pinned CPP3 commit could not be resolved to exactly one object.",
    ),
    _Message(
        PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT,
        "The CPP3 roadmap closeout review artifact is not present at the pinned commit.",
    ),
    _Message(
        PORT_CPP3_RECORD_MALFORMED,
        "The CPP3 roadmap closeout review artifact could not be parsed at the pinned commit.",
    ),
    _Message(
        PORT_CPP3_RECORDED_STATE_FIELD_ABSENT,
        "A named field this adapter transcribes is missing from the parsed CPP3 record.",
    ),
    _Message(
        PORT_CPP3_CITATION_MALFORMED,
        "A cited object name did not match the object-name pattern and was refused before "
        "resolution.",
    ),
    _Message(
        PORT_CPP3_CITATION_UNRESOLVED,
        "A cited object could not be found in the object store.",
    ),
    _Message(
        PORT_CPP3_CITATION_AMBIGUOUS,
        "A cited object's abbreviated name matched more than one object.",
    ),
    _Message(
        PORT_CPP3_CITATION_SET_DIVERGED,
        "The set of citations the record itself declares as required evidence no longer "
        "equals the set of citations the pinned manifest carries for this stream.",
    ),
)
_MESSAGE_BY_CODE: Final[dict[str, str]] = {m.code: m.text for m in _MESSAGES}


def _message(code: str) -> str:
    return _MESSAGE_BY_CODE[code]


# The seven (artifact_path, field_path) pairs this adapter transcribes, in this fixed order
# (ADAPT-05). Seven, where AA4 records five and Ruby three -- deliberately unequal, because
# flattening the three streams' recorded-state shapes to a common count is exactly the identity
# collapse IDENT-02 exists to prevent. This adapter forms no view about the values; it transcribes
# whatever the record carries, and never compares any two of them to each other (D7-13).
RECORDED_STATE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (ARTIFACT_PATHS[0], "artifact_type"),
    (ARTIFACT_PATHS[0], "status"),
    (ARTIFACT_PATHS[0], "accepted_aggregate_result.active_controls"),
    (ARTIFACT_PATHS[0], "accepted_aggregate_result.failure_count"),
    (ARTIFACT_PATHS[0], "accepted_aggregate_result.persistent_control_results"),
    (ARTIFACT_PATHS[0], "remaining_mandatory_cpp3_demonstration_gates"),
    (ARTIFACT_PATHS[0], "new_authority_granted"),
)

# The five identity labels (target, authorization, reviewer, evidence, certification) are shared
# across all three streams (D8-02); the (artifact_path, field_path) pairs below are this stream's
# own. This adapter forms no view about any value it transcribes and never compares two of them
# (D7-13). CPP3's record genuinely declares no target or certification identity -- recording that
# as NOT_DECLARED rather than omitting the label is what keeps this asymmetry visible. The
# reviewer binding's field path is `review_authorization.approver`, whose *value* is a personal
# identifier (D7-13's own personal-identifier note above, restated here for the identity map): the
# field path is safe to declare here; the value it resolves to at run time is never written into
# this module's own source, in a comment, in a docstring, or as a constant.
IDENTITY_SOURCES: Final[tuple[tuple[str, str | None, str | None], ...]] = (
    ("target", None, None),
    ("authorization", ARTIFACT_PATHS[0], "review_authorization.decision"),
    ("reviewer", ARTIFACT_PATHS[0], "review_authorization.approver"),
    ("evidence", ARTIFACT_PATHS[0], "review_git_blob_oid"),
    ("certification", None, None),
)

# Resolution-state classification for in-record citations (REF-01). `RESOLVED` contributes no
# code; the other three each get their own, checked in `PRIMARY_REASON_PRECEDENCE` order above.
_CITATION_CODE_BY_RESOLUTION_STATE: Final[dict[str, str]] = {
    "MALFORMED": PORT_CPP3_CITATION_MALFORMED,
    "NOT_FOUND": PORT_CPP3_CITATION_UNRESOLVED,
    "AMBIGUOUS": PORT_CPP3_CITATION_AMBIGUOUS,
}


def _walk_dotted_field(parsed: dict, field_path: str) -> tuple[Any, bool]:
    """Walk `field_path` (dot-separated) through `parsed`. Returns `(value, present)` -- `present`
    is decided by key membership, never by truthiness, so a legitimately falsy value (`False`,
    `0`, `""`) is never misclassified as absent."""
    current: Any = parsed
    for part in field_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None, False
        current = current[part]
    return current, True


def _classify_identity_presence(parsed: dict, field_path: str) -> tuple[Any, str]:
    """Thin wrapper over `_walk_dotted_field` producing D8-05's three-state presence
    classification: not present is `NOT_DECLARED`; present with an explicit `null` value is
    `DECLARED_NULL` (a deliberate governance statement, never conflated with absence); otherwise
    `DECLARED`."""
    value, present = _walk_dotted_field(parsed, field_path)
    if not present:
        return None, "NOT_DECLARED"
    if value is None:
        return None, "DECLARED_NULL"
    return value, "DECLARED"


def _record(
    codes: set[str],
    detail_by_code: dict[str, dict[str, list[Any]]],
    code: str,
    **fields: Any,
) -> None:
    """Add `code` to the present-codes set, appending each keyword's value onto that code's own
    accumulating detail list -- so more than one artifact, field or citation can contribute to the
    same code without one overwriting another (mirrors the sibling adapters' own `_record`)."""
    codes.add(code)
    entry = detail_by_code.setdefault(code, {})
    for key, value in fields.items():
        entry.setdefault(key, []).append(value)


def _blocked_provider_unavailable_envelope(exception_type: str | None) -> dict:
    reasons = [
        {
            "code": PORT_CPP3_PROVIDER_UNAVAILABLE,
            "message": _message(PORT_CPP3_PROVIDER_UNAVAILABLE),
            "detail": {"exception_type": exception_type},
        }
    ]
    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "stream_id": STREAM_ID,
        "read_state": "BLOCKED",
        "stream_recorded_state": [],
        "anchor_status": {
            "commit": PINNED_COMMIT,
            "reachable_from_ref": False,
            "containing_refs": [],
            "is_ancestor_of_head": False,
            "anchoring_worktree": None,
            "anchoring_worktree_measured_utc": None,
        },
        "citations": [],
        "cross_stream_assertions": [],
        "reasons": reasons,
        "primary_reason": PORT_CPP3_PROVIDER_UNAVAILABLE,
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": {},
            "blob_sha256_by_artifact": {},
        },
        "identity": [],
    }


def build_cpp3_stream_envelope(*, snapshot_seam: StreamSnapshotSeam) -> dict:
    """Build one portfolio envelope for the CPP3 stream (D7-06). Returns a dict conforming to
    `schemas/stream_portfolio_envelope.schema.json`. Raises nothing (D-05): every seam exception,
    and every other classification below, becomes a reason code in the returned dict.
    """
    try:
        snapshot = snapshot_seam()
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        return _blocked_provider_unavailable_envelope(type(exc).__name__)

    if not isinstance(snapshot, dict):
        return _blocked_provider_unavailable_envelope(type(snapshot).__name__)

    codes: set[str] = set()
    detail_by_code: dict[str, dict[str, list[Any]]] = {}

    # 1. Classify the pinned commit's own resolution state.
    commit_resolution = snapshot.get("commit_resolution")
    resolution_state = (
        commit_resolution.get("resolution_state") if isinstance(commit_resolution, dict) else None
    )
    if resolution_state == "MALFORMED":
        _record(
            codes,
            detail_by_code,
            PORT_CPP3_PINNED_COMMIT_MALFORMED,
            resolution_state=resolution_state,
        )
    elif resolution_state in ("NOT_FOUND", "AMBIGUOUS"):
        _record(
            codes,
            detail_by_code,
            PORT_CPP3_PINNED_COMMIT_UNRESOLVED,
            resolution_state=resolution_state,
        )

    # 2. The one artifact path: classify presence/parse state and, if parseable, transcribe the
    # parsed content unmodified (D7-11).
    artifacts_snapshot = snapshot.get("artifacts")
    if not isinstance(artifacts_snapshot, dict):
        artifacts_snapshot = {}

    transcribed_records: dict[str, Any] = {}
    blob_sha256_by_artifact: dict[str, str] = {}

    for artifact_path in ARTIFACT_PATHS:
        artifact_result = artifacts_snapshot.get(artifact_path)
        if not isinstance(artifact_result, dict) or not artifact_result.get("blob_present", False):
            _record(
                codes,
                detail_by_code,
                PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT,
                artifact_path=artifact_path,
            )
            continue

        blob_sha256_by_artifact[artifact_path] = artifact_result.get("blob_sha256", "")

        if artifact_result.get("parse_error") is not None:
            _record(
                codes,
                detail_by_code,
                PORT_CPP3_RECORD_MALFORMED,
                artifact_path=artifact_path,
                parse_error=artifact_result.get("parse_error"),
            )
            continue

        transcribed_records[artifact_path] = artifact_result.get("parsed")

    # 3. Transcribe the seven named recorded-state fields (ADAPT-05).
    stream_recorded_state: list[dict[str, Any]] = []
    for artifact_path, field_path in RECORDED_STATE_SOURCES:
        parsed = transcribed_records.get(artifact_path)
        if not isinstance(parsed, dict):
            _record(
                codes,
                detail_by_code,
                PORT_CPP3_RECORDED_STATE_FIELD_ABSENT,
                field_ref=f"{artifact_path}::{field_path}",
            )
            continue
        value, present = _walk_dotted_field(parsed, field_path)
        if not present:
            _record(
                codes,
                detail_by_code,
                PORT_CPP3_RECORDED_STATE_FIELD_ABSENT,
                field_ref=f"{artifact_path}::{field_path}",
            )
            continue
        stream_recorded_state.append(
            {"declared_by": artifact_path, "field_path": field_path, "value": value}
        )

    # 3b. Build the identity list (D8-02/D8-05). All-or-nothing is deliberate: a partially
    # populated identity list would let an unreadable artifact masquerade as a stream that
    # declares fewer identity kinds than it actually does -- the NOT_DECLARED-versus-unreadable
    # conflation D8-05 exists to prevent. An unreadable artifact already forces
    # PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_CPP3_RECORD_MALFORMED and therefore a BLOCKED
    # read_state, where the schema does not require five entries.
    identity: list[dict[str, Any]] = []
    for label, artifact_path, field_path in IDENTITY_SOURCES:
        if field_path is None:
            identity.append(
                {
                    "label": label,
                    "declared_by": None,
                    "field_path": None,
                    "presence": "NOT_DECLARED",
                    "value": None,
                }
            )
            continue
        parsed = transcribed_records.get(artifact_path)
        if not isinstance(parsed, dict):
            identity = []
            break
        value, presence = _classify_identity_presence(parsed, field_path)
        # A field this stream is expected to declare (IDENTITY_SOURCES names a field_path) can
        # still resolve NOT_DECLARED if the parsed record itself lacks that key. Per the schema's
        # own identity_entry allOf (Task 1), a NOT_DECLARED entry must never carry a declared_by
        # or field_path -- it must not smuggle evidence of an attempted declaration (T-8-07).
        identity.append(
            {
                "label": label,
                "declared_by": artifact_path if presence != "NOT_DECLARED" else None,
                "field_path": field_path if presence != "NOT_DECLARED" else None,
                "presence": presence,
                "value": value,
            }
        )

    primary_record = transcribed_records.get(ARTIFACT_PATHS[0])

    # 4. Citations: classify resolution state and never drop an unresolvable citation from the
    # array (REF-01). Every citation's stated_sha256/computed_sha256/hash_verified is forced to
    # None -- the record states no hash for anything it cites, so there is no hash claim to make,
    # honest or otherwise (unlike the Ruby stream's cited-hash verification).
    citations_snapshot = snapshot.get("citations")
    if not isinstance(citations_snapshot, list):
        citations_snapshot = []

    citations_out: list[dict[str, Any]] = []
    pinned_fields: set[str] = set()
    for citation in citations_snapshot:
        if not isinstance(citation, dict):
            continue

        cited_by_field = citation.get("cited_by_field")
        if isinstance(cited_by_field, str):
            pinned_fields.add(cited_by_field)

        citation_resolution_state = citation.get("resolution_state")
        classification_code = _CITATION_CODE_BY_RESOLUTION_STATE.get(citation_resolution_state)
        if classification_code is not None:
            _record(
                codes,
                detail_by_code,
                classification_code,
                cited_by_field=cited_by_field,
            )

        match_count = citation.get("match_count", 0)
        citations_out.append(
            {
                "cited_by_field": cited_by_field or "",
                "recorded_form": citation.get("recorded_form") or "",
                "object_name": citation.get("object_name") or "",
                "object_type": citation.get("object_type") or "",
                "resolution_state": (
                    citation_resolution_state
                    if isinstance(citation_resolution_state, str)
                    else "NOT_FOUND"
                ),
                "match_count": match_count if isinstance(match_count, int) else 0,
                "stated_sha256": None,
                "computed_sha256": None,
                "hash_verified": None,
            }
        )

    # 5. The citation-set divergence check (D7-01/T-7-42): derive what the record itself declares
    # as required evidence, compare it against what the pinned manifest actually handed this
    # adapter through the seam, and fail closed on a difference in either direction. Guarded on
    # the record having parsed at all -- if it did not, PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT or
    # PORT_CPP3_RECORD_MALFORMED already carries the more specific cause.
    if isinstance(primary_record, dict):
        required_evidence_commits = primary_record.get("required_evidence_commits")
        if not isinstance(required_evidence_commits, dict):
            required_evidence_commits = {}
        # CR-01's repair (`07-VERIFICATION.md` § Post-Review Corrections): `review_git_blob_oid`
        # is included only when the key is actually present in `primary_record` -- membership,
        # never truthiness, so a record declaring the field with an empty or falsy value still
        # counts as declaring it. Mirrors `required_evidence_commits` immediately below: derive
        # from the record, never assume.
        declared_fields = (
            {"review_git_blob_oid"} if "review_git_blob_oid" in primary_record else set()
        ) | {f"required_evidence_commits.{key}" for key in required_evidence_commits}
        if declared_fields != pinned_fields:
            _record(
                codes,
                detail_by_code,
                PORT_CPP3_CITATION_SET_DIVERGED,
                declared_only=sorted(declared_fields - pinned_fields),
                manifest_only=sorted(pinned_fields - declared_fields),
            )

    # 6. Build reasons by iterating the frozen precedence tuple -- ordering is structural, never
    # incidental.
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in codes
    ]
    primary_reason = reasons[0]["code"] if reasons else None
    # No special-casing: read_state is derived solely from whether any reason is present. This
    # adapter never compares active_controls/expected_records/observed_records/failure_count/
    # all_pass to one another, and never derives anything from persistent_control_results (D7-13).
    read_state = "RESOLVED" if not reasons else "BLOCKED"

    # 7. anchor_status: the snapshot's own anchor dict supplies the two derivable fields
    # (reachable_from_ref, is_ancestor_of_head) plus containing_refs; anchoring_worktree and its
    # measurement date are manifest-pinned values that arrive through the same snapshot dict rather
    # than being read from disk here (this module cannot read files).
    anchor_snapshot = snapshot.get("anchor")
    if not isinstance(anchor_snapshot, dict):
        anchor_snapshot = {}
    anchor_status_out = {
        "commit": anchor_snapshot.get("commit") or PINNED_COMMIT,
        "reachable_from_ref": bool(anchor_snapshot.get("reachable_from_ref", False)),
        "containing_refs": list(anchor_snapshot.get("containing_refs") or []),
        "is_ancestor_of_head": bool(anchor_snapshot.get("is_ancestor_of_head", False)),
        "anchoring_worktree": anchor_snapshot.get("anchoring_worktree"),
        "anchoring_worktree_measured_utc": anchor_snapshot.get("anchoring_worktree_measured_utc"),
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "stream_id": STREAM_ID,
        "read_state": read_state,
        "stream_recorded_state": stream_recorded_state,
        "anchor_status": anchor_status_out,
        "citations": citations_out,
        # 8. CPP3's own record makes no assertion about another stream.
        "cross_stream_assertions": [],
        "reasons": reasons,
        "primary_reason": primary_reason,
        # 9. detail carries the pinned commit, the one artifact path, the parsed artifact content
        # unmodified (D7-11), and its own blob_sha256 (D7-14). This adapter never compares any two
        # of these values to each other, never sums or counts them, and never asserts any internal
        # consistency of the CPP3 record (D7-13).
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": transcribed_records,
            "blob_sha256_by_artifact": blob_sha256_by_artifact,
        },
        "identity": identity,
    }
