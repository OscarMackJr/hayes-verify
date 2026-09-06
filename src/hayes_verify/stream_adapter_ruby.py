"""The Ruby stream adapter: a pure, capability-free decision module producing one portfolio
envelope for RB6G18 (D7-06).

This is the first Phase 7 adapter to resolve in-record citations and verify a cited hash, and the
only one that carries a cross-stream assertion. RB6G18's own record states the sha256 of a blob it
cites, and that blob exists in this repository's object store today -- so "does this citation
resolve to the bytes the record says?" is REF-01's substance, answerable against real data rather
than only described.

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_adapter_ruby_import_closure_is_allowlisted`,
created by plan 07-07 Task 1. Task 1 of this plan (07-05) proves the same fact directly, once,
against this file.

This module reaches git only through the injected zero-argument `StreamSnapshotSeam` it declares
below. It never imports this phase's one deliberately impure sibling provider module, by name or
otherwise; `tests/test_stream_adapters_purity.py::test_the_adapters_do_not_import_the_provider`
is that claim's enforcing check.

No governance condition raises. Every outcome -- including a raising seam or a seam that returns
something other than a dict -- is a returned dict a downstream reader can capture (D-05).

**D7-12: cited-hash verification is reference integrity and it fails closed.** RB6G18 carries
`published_closure.raw_git_blob_sha256` and a `blob_oid`. Confirming that cited blob exists and
hashes to what the record itself states is REF-01's job -- it is not re-deriving the stream's own
result. A citation resolving to *different bytes* than the record claims is worse than one that
fails to resolve at all, so a mismatch sets `read_state` `BLOCKED` with its own reason code rather
than being buried as a `False` flag inside an otherwise-`RESOLVED` envelope; the observed-red proof
of this is
`tests/test_stream_adapter_ruby.py::test_a_cited_hash_mismatch_blocks_rather_than_reports`
(created by Task 2 of this plan).

**The third case: a hash claim that disappeared (08-REVIEW.md CR-01).** A mismatch is one way the
hash path can fail; the other is that the claim the manifest pins as hash-bearing is no longer
there to compare against. `schemas/stream_manifest.json` pins
`stated_sha256_field: "published_closure.raw_git_blob_sha256"` for the blob citation, which is a
declaration that *this citation is hash-bearing and must be verified*. Until this repair, an
unwalkable or explicitly-null stated hash -- or a resolved citation carrying no computed hash --
left `stated_value`/`computed_value` at `None` and simply skipped verification, producing a
`RESOLVED` envelope whose blob citation was byte-indistinguishable from the commit citation, which
legitimately states no hash at all. That renders a *declared-then-vanished* claim identical to a
*never-declared* one, which is the same conflation D8-05's DECLARED_NULL/NOT_DECLARED split exists
to prevent, applied to hashes instead of identities. `PORT_RB_CITED_HASH_UNVERIFIABLE` is that
case's own governed stop; its driving tests are
`tests/test_stream_adapter_ruby.py::test_a_vanished_stated_hash_claim_blocks_rather_than_reading_as_no_claim`
and `::test_a_resolved_citation_with_no_computed_hash_blocks_rather_than_reading_as_no_claim`.

**D7-13: this adapter never adjudicates RB6G18's own numbers.** `counts` and `negative_invariants`
are transcribed intact, never summed, never cross-checked against each other, never asserted
internally consistent. Confirming a cited object's bytes match a stated hash is reference
integrity and is in scope; forming a view about whether the record's own numbers agree with one
another is result adjudication and is not (D7-12/D7-13, stated once in 07-CONTEXT.md so it is not
re-litigated here).

**D7-15: the AA4 claim is carried verbatim and additionally flagged.** RB6G18's own
`negative_invariants.aa4_state_remains_frozen` is a Ruby record's claim *about* AA4. Under D7-11 it
stays byte-faithful inside `detail.transcribed_records` -- flagging it in the typed
`cross_stream_assertions` field is additional, never a substitute. Whether a downstream reader may
treat that claim as AA4 authority is IDENT-03, Phase 8's question; this module only makes the claim
visible and typed, and claims nothing more about it.

**Three, not five.** This stream transcribes three named fields where the AA4 adapter transcribes
five (`RECORDED_STATE_SOURCES` below) -- deliberately unequal in length, because flattening the two
streams' recorded-state shapes to a common count is exactly the identity collapse IDENT-02 exists
to prevent. `tests/test_stream_adapter_ruby.py::
test_the_ruby_stream_records_three_entries_where_aa4_records_five` (created by Task 2 of this
plan) fails if that asymmetry is ever normalized away.
"""

from __future__ import annotations

from typing import Any, Final, NamedTuple, Protocol

MODULE_NAME: Final[str] = "stream_adapter_ruby"
STREAM_ID: Final[str] = "ruby"
SCHEMA_VERSION: Final[str] = "1.1.0"

# Pinned identically to schemas/stream_manifest.json's own "ruby" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values
PINNED_COMMIT: Final[str] = "01954bdfa33b9413c1c279dd82eee15bc243d0ef"

ARTIFACT_PATHS: Final[tuple[str, ...]] = (
    "generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json",
)

# The two citations RB6G18's own record declares as required evidence (D7-16). `stated_sha256_field`
# is `None` for the commit citation -- the record states no hash for it, and an absent claim is not
# a failed one -- and the dotted field path for the blob citation, whose stated value this adapter
# walks out of the parsed record at build time.
CITATIONS: Final[tuple[dict[str, str | None], ...]] = (
    {
        "cited_by_field": "published_closure.commit",
        "recorded_form": "60904eea4668a03259d6cbf2ce0e745f70bf6be8",
        "object_type": "commit",
        "stated_sha256_field": None,
    },
    {
        "cited_by_field": "published_closure.blob_oid",
        "recorded_form": "19dea0ade119f5ae04f29240300bd2177493f38b",
        "object_type": "blob",
        "stated_sha256_field": "published_closure.raw_git_blob_sha256",
    },
)

# The dotted field paths the two citations above are cited by, derived from `CITATIONS` rather than
# written a second time, so the citation-set divergence check below can never key on a field this
# stream does not actually pin. `CITATIONS` is itself cross-checked against
# `schemas/stream_manifest.json` by `tests/test_stream_adapter_ruby.py::
# test_module_constants_match_the_manifest_pinned_values`, so the chain manifest -> CITATIONS ->
# CITED_FIELD_PATHS is asserted end to end and no link can drift alone. That same test additionally
# pins this constant directly, by `==` against a fresh derivation from `CITATIONS`, so a change to
# how this tuple is built (not merely to the manifest data it traces back to) is also caught.
# enforced-by: tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values
CITED_FIELD_PATHS: Final[tuple[str, ...]] = tuple(
    citation["cited_by_field"]
    for citation in CITATIONS
    if isinstance(citation["cited_by_field"], str)
)


class StreamSnapshotSeam(Protocol):
    """Zero-argument beyond `self`. Everything the provider needs is bound at its own
    construction -- this module never constructs, imports, or names the provider."""

    def __call__(self) -> dict: ...


# Reason vocabulary (D7-07): exactly twelve codes, every one PORT_RB_-prefixed, each value equal to
# its own name (D-16's convention, restated here for this phase's own namespace). Phase 7 shipped
# ten; `PORT_RB_CITED_HASH_UNVERIFIABLE` and `PORT_RB_CITATION_SET_DIVERGED` are the eleventh and
# twelfth, added by 08-REVIEW.md CR-01's and CR-02's repairs.
PORT_RB_PROVIDER_UNAVAILABLE: Final[str] = "PORT_RB_PROVIDER_UNAVAILABLE"
PORT_RB_PINNED_COMMIT_MALFORMED: Final[str] = "PORT_RB_PINNED_COMMIT_MALFORMED"
PORT_RB_PINNED_COMMIT_UNRESOLVED: Final[str] = "PORT_RB_PINNED_COMMIT_UNRESOLVED"
PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT: Final[str] = "PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT"
PORT_RB_RECORD_MALFORMED: Final[str] = "PORT_RB_RECORD_MALFORMED"
PORT_RB_RECORDED_STATE_FIELD_ABSENT: Final[str] = "PORT_RB_RECORDED_STATE_FIELD_ABSENT"
PORT_RB_CITATION_MALFORMED: Final[str] = "PORT_RB_CITATION_MALFORMED"
PORT_RB_CITATION_UNRESOLVED: Final[str] = "PORT_RB_CITATION_UNRESOLVED"
PORT_RB_CITATION_AMBIGUOUS: Final[str] = "PORT_RB_CITATION_AMBIGUOUS"
PORT_RB_CITED_HASH_MISMATCH: Final[str] = "PORT_RB_CITED_HASH_MISMATCH"
PORT_RB_CITED_HASH_UNVERIFIABLE: Final[str] = "PORT_RB_CITED_HASH_UNVERIFIABLE"
PORT_RB_CITATION_SET_DIVERGED: Final[str] = "PORT_RB_CITATION_SET_DIVERGED"

# Iterating this frozen tuple to build `reasons` is what makes ordering structural rather than
# incidental (D-11), exactly as stream_adapter_aa4.py's own precedence tuple does. Seam failure
# outranks everything; commit resolution outranks record availability; record availability outranks
# a malformed record; a malformed record outranks a single absent recorded-state field; recorded-
# state completeness outranks citation resolution; and citation resolution (malformed, then
# unresolved, then ambiguous) outranks hash integrity -- a citation that never resolved has nothing
# for hash verification to compare against in the first place.
#
# Within hash integrity, a mismatch outranks an unverifiable claim, for the reason the module
# docstring's D7-12 paragraph already states: a citation resolving to *different bytes* than the
# record claims is worse than one whose claim cannot be compared at all. Both are governed stops;
# the mismatch is the more specific, more actionable finding, so it is the one a reader is told
# about first when a single envelope carries both.
#
# `PORT_RB_CITATION_SET_DIVERGED` sits below the three per-citation resolution codes and above the
# two hash codes, for the same reason `stream_adapter_cpp3.py`'s own precedence tuple places its
# twin below them: an individually unresolvable citation is a more specific, more actionable
# finding than the coarser set-level divergence its absence would also produce. It outranks the
# hash codes because hash verification presupposes the right set of citations arrived at all.
# enforced-by: tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    PORT_RB_PROVIDER_UNAVAILABLE,
    PORT_RB_PINNED_COMMIT_MALFORMED,
    PORT_RB_PINNED_COMMIT_UNRESOLVED,
    PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT,
    PORT_RB_RECORD_MALFORMED,
    PORT_RB_RECORDED_STATE_FIELD_ABSENT,
    PORT_RB_CITATION_MALFORMED,
    PORT_RB_CITATION_UNRESOLVED,
    PORT_RB_CITATION_AMBIGUOUS,
    PORT_RB_CITATION_SET_DIVERGED,
    PORT_RB_CITED_HASH_MISMATCH,
    PORT_RB_CITED_HASH_UNVERIFIABLE,
)


class _Message(NamedTuple):
    """One (code, text) pair -- a NamedTuple rather than a plain tuple so `_MESSAGES` entries are
    self-documenting at the declaration site, mirroring `stream_adapter_aa4.py`'s own shape."""

    code: str
    text: str


_MESSAGES: Final[tuple[_Message, ...]] = (
    _Message(
        PORT_RB_PROVIDER_UNAVAILABLE,
        "The injected snapshot seam raised or returned something other than a dict.",
    ),
    _Message(
        PORT_RB_PINNED_COMMIT_MALFORMED,
        "The pinned Ruby commit was reported malformed by the object store.",
    ),
    _Message(
        PORT_RB_PINNED_COMMIT_UNRESOLVED,
        "The pinned Ruby commit could not be resolved to exactly one object.",
    ),
    _Message(
        PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT,
        "The RB6G18 certification artifact is not present at the pinned commit.",
    ),
    _Message(
        PORT_RB_RECORD_MALFORMED,
        "The RB6G18 certification artifact could not be parsed at the pinned commit.",
    ),
    _Message(
        PORT_RB_RECORDED_STATE_FIELD_ABSENT,
        "A named field this adapter transcribes is missing from the parsed RB6G18 record.",
    ),
    _Message(
        PORT_RB_CITATION_MALFORMED,
        "A cited object name did not match the object-name pattern and was refused before "
        "resolution, or the citation entry itself was not a mapping this adapter can classify.",
    ),
    _Message(
        PORT_RB_CITATION_UNRESOLVED,
        "A cited object could not be found in the object store.",
    ),
    _Message(
        PORT_RB_CITATION_AMBIGUOUS,
        "A cited object's abbreviated name matched more than one object.",
    ),
    _Message(
        PORT_RB_CITED_HASH_MISMATCH,
        "A cited object resolved to bytes whose sha256 does not match the sha256 the record "
        "itself states.",
    ),
    _Message(
        PORT_RB_CITED_HASH_UNVERIFIABLE,
        "A citation the manifest pins as hash-bearing carries no comparable pair: the record no "
        "longer states the sha256 at the pinned field, or states it as null, or the resolved "
        "citation carries no computed sha256.",
    ),
    _Message(
        PORT_RB_CITATION_SET_DIVERGED,
        "The set of citation fields the RB6G18 record itself declares differs from the set the "
        "pinned manifest handed this adapter.",
    ),
)
_MESSAGE_BY_CODE: Final[dict[str, str]] = {m.code: m.text for m in _MESSAGES}


def _message(code: str) -> str:
    return _MESSAGE_BY_CODE[code]


# The three (artifact_path, field_path) pairs this adapter transcribes, in this fixed order
# (ADAPT-04). Three, not five: this stream records three things where AA4 records five, and that
# asymmetry is information -- flattening the two to a common count is the identity collapse
# IDENT-02 exists to prevent. This adapter forms no view about the values; it transcribes whatever
# the record carries.
RECORDED_STATE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (ARTIFACT_PATHS[0], "certification_id"),
    (ARTIFACT_PATHS[0], "status"),
    (ARTIFACT_PATHS[0], "result"),
)

# Exactly one pinned (field_path, about_stream) pair (D7-15): RB6G18's own claim about AA4. A
# missing pinned cross-stream field is NOT a reason code here -- it is a change in the source
# record, and the completeness gate for that lives in Task 2's own test, not in this adapter's
# verdict.
CROSS_STREAM_ASSERTION_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("negative_invariants.aa4_state_remains_frozen", "aa4"),
)

# The five identity labels (target, authorization, reviewer, evidence, certification) are shared
# across all three streams (D8-02); the (artifact_path, field_path) pairs below are this stream's
# own. This adapter forms no view about any value it transcribes and never compares two of them
# (D7-13). RB6G18's record genuinely declares no target, authorization, or reviewer identity --
# recording that as NOT_DECLARED rather than omitting the label is what keeps this asymmetry
# against AA4 visible instead of smoothing it away.
IDENTITY_SOURCES: Final[tuple[tuple[str, str | None, str | None], ...]] = (
    ("target", None, None),
    ("authorization", None, None),
    ("reviewer", None, None),
    ("evidence", ARTIFACT_PATHS[0], "published_closure.blob_oid"),
    ("certification", ARTIFACT_PATHS[0], "certification_id"),
)

# Resolution-state classification for in-record citations (REF-01). `RESOLVED` contributes no
# code; the other three each get their own, checked in `PRIMARY_REASON_PRECEDENCE` order above.
_CITATION_CODE_BY_RESOLUTION_STATE: Final[dict[str, str]] = {
    "MALFORMED": PORT_RB_CITATION_MALFORMED,
    "NOT_FOUND": PORT_RB_CITATION_UNRESOLVED,
    "AMBIGUOUS": PORT_RB_CITATION_AMBIGUOUS,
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
    same code without one overwriting another (mirrors `stream_adapter_aa4.py`'s own `_record`)."""
    codes.add(code)
    entry = detail_by_code.setdefault(code, {})
    for key, value in fields.items():
        entry.setdefault(key, []).append(value)


def _blocked_provider_unavailable_envelope(exception_type: str | None) -> dict:
    reasons = [
        {
            "code": PORT_RB_PROVIDER_UNAVAILABLE,
            "message": _message(PORT_RB_PROVIDER_UNAVAILABLE),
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
        "primary_reason": PORT_RB_PROVIDER_UNAVAILABLE,
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": {},
            "blob_sha256_by_artifact": {},
        },
        "identity": [],
    }


def build_ruby_stream_envelope(*, snapshot_seam: StreamSnapshotSeam) -> dict:
    """Build one portfolio envelope for the Ruby stream (D7-06). Returns a dict conforming to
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
            PORT_RB_PINNED_COMMIT_MALFORMED,
            resolution_state=resolution_state,
        )
    elif resolution_state in ("NOT_FOUND", "AMBIGUOUS"):
        _record(
            codes,
            detail_by_code,
            PORT_RB_PINNED_COMMIT_UNRESOLVED,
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
                PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT,
                artifact_path=artifact_path,
            )
            continue

        blob_sha256_by_artifact[artifact_path] = artifact_result.get("blob_sha256", "")

        if artifact_result.get("parse_error") is not None:
            _record(
                codes,
                detail_by_code,
                PORT_RB_RECORD_MALFORMED,
                artifact_path=artifact_path,
                parse_error=artifact_result.get("parse_error"),
            )
            continue

        transcribed_records[artifact_path] = artifact_result.get("parsed")

    # 3. Transcribe the three named recorded-state fields (ADAPT-04).
    stream_recorded_state: list[dict[str, Any]] = []
    for artifact_path, field_path in RECORDED_STATE_SOURCES:
        parsed = transcribed_records.get(artifact_path)
        if not isinstance(parsed, dict):
            _record(
                codes,
                detail_by_code,
                PORT_RB_RECORDED_STATE_FIELD_ABSENT,
                field_ref=f"{artifact_path}::{field_path}",
            )
            continue
        value, present = _walk_dotted_field(parsed, field_path)
        if not present:
            _record(
                codes,
                detail_by_code,
                PORT_RB_RECORDED_STATE_FIELD_ABSENT,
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
    # PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_RB_RECORD_MALFORMED and therefore a BLOCKED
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

    # 4. Citations: classify resolution state, verify the one hash-bearing citation, and never
    # drop an unresolvable citation from the array (REF-01). An entry that is not a mapping names
    # no citation this adapter can classify, so it cannot be emitted into `citations` -- but it is
    # never discarded silently either: it draws PORT_RB_CITATION_MALFORMED here, and, because it
    # contributes nothing to `pinned_fields`, it also drives the set-divergence check below. Before
    # 08-REVIEW.md CR-02's repair this was a bare `continue`, and a garbled entry produced a fully
    # RESOLVED envelope with a silently shortened citation array.
    citations_snapshot = snapshot.get("citations")
    if not isinstance(citations_snapshot, list):
        citations_snapshot = []

    citations_out: list[dict[str, Any]] = []
    pinned_fields: set[str] = set()
    for citation in citations_snapshot:
        if not isinstance(citation, dict):
            _record(
                codes,
                detail_by_code,
                PORT_RB_CITATION_MALFORMED,
                entry_type=type(citation).__name__,
            )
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
                cited_by_field=citation.get("cited_by_field"),
            )

        # The snapshot's own "stated_sha256" key carries the manifest-pinned FIELD PATH (or None)
        # -- not yet the value -- because this pure adapter, not the impure provider, is the module
        # that reads the transcribed record. Walk it out here to get the actual stated value.
        #
        # A non-None field path is the manifest declaring this citation hash-bearing, so a stated
        # hash that is absent from the record, or present as an explicit null, is a governed stop
        # (PORT_RB_CITED_HASH_UNVERIFIABLE), never a silent downgrade to "no claim was ever made"
        # -- see the module docstring's third-case paragraph. Guarded on the record having parsed
        # at all: if it did not, PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT or PORT_RB_RECORD_MALFORMED
        # already carries the more specific cause, the same guard `stream_adapter_cpp3.py`'s own
        # citation-set divergence check uses.
        stated_field_path = citation.get("stated_sha256")
        stated_value: Any = None
        if isinstance(stated_field_path, str) and isinstance(primary_record, dict):
            value, present = _walk_dotted_field(primary_record, stated_field_path)
            if present and value is not None:
                stated_value = value
            else:
                _record(
                    codes,
                    detail_by_code,
                    PORT_RB_CITED_HASH_UNVERIFIABLE,
                    cited_by_field=citation.get("cited_by_field"),
                    stated_sha256_field=stated_field_path,
                )

        computed_value = citation.get("computed_sha256") or None

        hash_verified: bool | None = None
        if stated_value is not None:
            if computed_value is None:
                # The record states a hash and this citation carries nothing to compare it
                # against. Recorded only when the citation drew no resolution-state code of its
                # own: an unresolved, ambiguous or malformed citation never produced bytes to
                # hash, and its own code is the more specific cause.
                if classification_code is None:
                    _record(
                        codes,
                        detail_by_code,
                        PORT_RB_CITED_HASH_UNVERIFIABLE,
                        cited_by_field=citation.get("cited_by_field"),
                        computed_sha256=citation.get("computed_sha256"),
                    )
            else:
                hash_verified = stated_value == computed_value
                if not hash_verified:
                    _record(
                        codes,
                        detail_by_code,
                        PORT_RB_CITED_HASH_MISMATCH,
                        cited_by_field=citation.get("cited_by_field"),
                    )

        match_count = citation.get("match_count", 0)
        citations_out.append(
            {
                "cited_by_field": citation.get("cited_by_field") or "",
                "recorded_form": citation.get("recorded_form") or "",
                "object_name": citation.get("object_name") or "",
                "object_type": citation.get("object_type") or "",
                "resolution_state": (
                    citation_resolution_state
                    if isinstance(citation_resolution_state, str)
                    else "NOT_FOUND"
                ),
                "match_count": match_count if isinstance(match_count, int) else 0,
                "stated_sha256": stated_value,
                "computed_sha256": computed_value,
                "hash_verified": hash_verified,
            }
        )

    # 4b. The citation-set divergence check (08-REVIEW.md CR-02), mirroring
    # `stream_adapter_cpp3.py`'s own `PORT_CPP3_CITATION_SET_DIVERGED` gate: derive which of this
    # stream's pinned citation fields the record itself still declares, compare that against what
    # the pinned manifest actually handed this adapter through the seam, and fail closed on a
    # difference in either direction. Until this landed, a provider or manifest that lost both of
    # RB6G18's declared citations produced a fully RESOLVED, fully schema-valid envelope carrying
    # zero citations -- and Ruby's `evidence` identity binding is `published_closure.blob_oid`, the
    # very object whose citation could silently disappear.
    #
    # Membership, never truthiness (`_walk_dotted_field`'s own `present` flag), so a record
    # declaring a citation field with a falsy value still counts as declaring it. Guarded on the
    # record having parsed at all -- if it did not, PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT or
    # PORT_RB_RECORD_MALFORMED already carries the more specific cause.
    if isinstance(primary_record, dict):
        declared_fields = {
            field_path
            for field_path in CITED_FIELD_PATHS
            if _walk_dotted_field(primary_record, field_path)[1]
        }
        if declared_fields != pinned_fields:
            _record(
                codes,
                detail_by_code,
                PORT_RB_CITATION_SET_DIVERGED,
                declared_only=sorted(declared_fields - pinned_fields),
                manifest_only=sorted(pinned_fields - declared_fields),
            )

    # 5. Cross-stream assertions (D7-15): carried verbatim inside transcribed_records already;
    # this additionally flags the pinned claim in a typed field. A missing pinned field is not a
    # reason code -- that completeness gate lives in Task 2's own test, not in this verdict.
    cross_stream_assertions: list[dict[str, Any]] = []
    for field_path, about_stream in CROSS_STREAM_ASSERTION_SOURCES:
        if not isinstance(primary_record, dict):
            continue
        value, present = _walk_dotted_field(primary_record, field_path)
        if not present:
            continue
        cross_stream_assertions.append(
            {
                "asserted_by_stream": STREAM_ID,
                "about_stream": about_stream,
                "key": field_path,
                "value": value,
            }
        )

    # 6. Build reasons by iterating the frozen precedence tuple -- ordering is structural, never
    # incidental.
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in codes
    ]
    primary_reason = reasons[0]["code"] if reasons else None
    read_state = "RESOLVED" if not reasons else "BLOCKED"

    # 7. anchor_status: the snapshot's own anchor dict supplies the two derivable fields
    # (reachable_from_ref, is_ancestor_of_head) plus containing_refs; anchoring_worktree and its
    # measurement date are manifest-pinned values that arrive through the same snapshot dict rather
    # than being read from disk here (this module cannot read files). For this stream,
    # `reachable_from_ref` is False and `anchoring_worktree` is the manifest-pinned
    # `C:/temp/hayes-rb0-benchmark` (D7-02) -- neither is hardcoded here; both arrive through the
    # seam.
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
        "cross_stream_assertions": cross_stream_assertions,
        "reasons": reasons,
        "primary_reason": primary_reason,
        # 8. detail carries the pinned commit, the one artifact path, the parsed artifact content
        # unmodified (D7-11), and its own blob_sha256 (D7-14). This adapter never compares any two
        # of these values to each other, never sums or counts them, and never asserts any internal
        # consistency of the RB6G18 record (D7-13).
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": transcribed_records,
            "blob_sha256_by_artifact": blob_sha256_by_artifact,
        },
        "identity": identity,
    }
