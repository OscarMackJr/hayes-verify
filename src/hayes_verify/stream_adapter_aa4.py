"""The AA4 stream adapter: a pure, capability-free decision module producing one portfolio
envelope (D7-09).

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_adapter_aa4_import_closure_is_allowlisted`,
created by plan 07-07 Task 1. Task 1 of this plan (07-04) proves the same fact directly, once,
against this file.

This module reaches git only through the injected zero-argument `StreamSnapshotSeam` it declares
below. It never imports this phase's one deliberately impure sibling provider module, by name or
otherwise; `tests/test_stream_adapters_purity.py::test_the_adapters_do_not_import_the_provider`
is that claim's enforcing check.

No governance condition raises. Every outcome -- including a raising seam or a seam that returns
something other than a dict -- is a returned dict a downstream reader can capture (D-05).

The purity claim rests on the zero-argument seam contract *together with* the import closure,
never on the import closure alone: `assert_pure`'s import-closure check does not detect an
injected `Path` read (measured, D3-18). A seam typed to accept an argument beyond `self` could
pass `assert_pure` today while holding real filesystem or network capability. No seam declared
here accepts anything beyond `self`.

**ADAPT-03's proving discipline, stated once so it need not be re-argued at each call site.** Five
named `(artifact_path, field_path)` pairs are transcribed verbatim from the AA4 records the
provider hands this module through the snapshot -- never recomputed, never compared to one
another, never internally validated for consistency (D7-13). The fifth pair,
`gap_dispositions.sealed_blocked_record_persistence.disposition`, is deliberately included even
though its value is `"explicitly still open"` while the other four gap dispositions AA4's own
record carries are `"closed"`. Curating it out because it does not match the other four would be
exactly the curation D7-11 forbids, and would let this envelope imply a completeness the record
itself does not claim.

`read_state` is derived solely from whether any reason code is present, never from anything
`stream_recorded_state` carries (D7-08). AA4's own recorded state *is* blocked by design -- an
expired, unconsumed authorization and zero executions -- and that must never make `read_state`
itself `BLOCKED`. Folding the two together is the D-11 conflation this project has already caught
in three other locations; `tests/test_stream_adapter_aa4.py::
test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked` (created by Task 2 of
this plan) is the enforcing check, observed red against a deliberately conflating variant of this
module before being believed.
"""

from __future__ import annotations

from typing import Any, Final, NamedTuple, Protocol

MODULE_NAME: Final[str] = "stream_adapter_aa4"
STREAM_ID: Final[str] = "aa4"
SCHEMA_VERSION: Final[str] = "1.1.0"

# Pinned identically to schemas/stream_manifest.json's own "aa4" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit and artifact paths are declared here
# as their own literal constants, deliberately duplicating the manifest's data rather than
# deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_aa4.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_aa4.py::test_module_constants_match_the_manifest_pinned_values
PINNED_COMMIT: Final[str] = "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b"

ARTIFACT_PATHS: Final[tuple[str, ...]] = (
    "schemas/aa4_one_run_authorization.json",
    "schemas/aa4_d8_closure_record.json",
    "docs/aa4-d8-implementation-review.md",
    "docs/aa4-d8-corrected-readiness-declaration.md",
)

# The two JSON artifacts are parsed and transcribed; the two .md artifacts are checked for
# presence and hash only (D7-11 -- transcribing prose would be a projection this module does not
# perform).
_JSON_ARTIFACT_PATHS: Final[frozenset[str]] = frozenset(
    path for path in ARTIFACT_PATHS if path.endswith(".json")
)


class StreamSnapshotSeam(Protocol):
    """Zero-argument beyond `self`. Everything the provider needs is bound at its own
    construction -- this module never constructs, imports, or names the provider."""

    def __call__(self) -> dict: ...


# Reason vocabulary (D7-07): exactly six codes, every one PORT_AA4_-prefixed, each value equal to
# its own name (D-16's convention, restated here for this phase's own namespace).
PORT_AA4_PROVIDER_UNAVAILABLE: Final[str] = "PORT_AA4_PROVIDER_UNAVAILABLE"
PORT_AA4_PINNED_COMMIT_MALFORMED: Final[str] = "PORT_AA4_PINNED_COMMIT_MALFORMED"
PORT_AA4_PINNED_COMMIT_UNRESOLVED: Final[str] = "PORT_AA4_PINNED_COMMIT_UNRESOLVED"
PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT: Final[str] = "PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT"
PORT_AA4_RECORD_MALFORMED: Final[str] = "PORT_AA4_RECORD_MALFORMED"
PORT_AA4_RECORDED_STATE_FIELD_ABSENT: Final[str] = "PORT_AA4_RECORDED_STATE_FIELD_ABSENT"

# Iterating this frozen tuple to build `reasons` is what makes ordering structural rather than
# incidental (D-11), exactly as aa4_real_evidence.py:836-842 does. The cause that makes every
# other reason meaningless comes first: a totally unavailable provider outranks a malformed pinned
# commit, which outranks an unresolved one, which outranks a missing record, which outranks a
# malformed one, which outranks a single absent field within an otherwise-parsed record.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    PORT_AA4_PROVIDER_UNAVAILABLE,
    PORT_AA4_PINNED_COMMIT_MALFORMED,
    PORT_AA4_PINNED_COMMIT_UNRESOLVED,
    PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT,
    PORT_AA4_RECORD_MALFORMED,
    PORT_AA4_RECORDED_STATE_FIELD_ABSENT,
)


class _Message(NamedTuple):
    """One (code, text) pair -- a NamedTuple rather than a plain tuple so `_MESSAGES` entries are
    self-documenting at the declaration site, mirroring `aa4_real_evidence.py:119-126`."""

    code: str
    text: str


_MESSAGES: Final[tuple[_Message, ...]] = (
    _Message(
        PORT_AA4_PROVIDER_UNAVAILABLE,
        "The injected snapshot seam raised or returned something other than a dict.",
    ),
    _Message(
        PORT_AA4_PINNED_COMMIT_MALFORMED,
        "The pinned AA4 commit was reported malformed by the object store.",
    ),
    _Message(
        PORT_AA4_PINNED_COMMIT_UNRESOLVED,
        "The pinned AA4 commit could not be resolved to exactly one object.",
    ),
    _Message(
        PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT,
        "An expected AA4 artifact is not present at the pinned commit.",
    ),
    _Message(
        PORT_AA4_RECORD_MALFORMED,
        "An expected AA4 JSON artifact could not be parsed at the pinned commit.",
    ),
    _Message(
        PORT_AA4_RECORDED_STATE_FIELD_ABSENT,
        "A named field this adapter transcribes is missing from a parsed AA4 record.",
    ),
)
_MESSAGE_BY_CODE: Final[dict[str, str]] = {m.code: m.text for m in _MESSAGES}


def _message(code: str) -> str:
    return _MESSAGE_BY_CODE[code]


# The five (artifact_path, field_path) pairs this adapter transcribes, in this fixed order
# (ADAPT-03). The fifth entry is deliberate: four of AA4's five gap dispositions are "closed" and
# `sealed_blocked_record_persistence` is "explicitly still open" -- transcribing only the closed
# ones would curate the envelope into implying a completeness the record does not claim (D7-11).
# This adapter forms no view about the value; it transcribes whatever the record carries.
RECORDED_STATE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("schemas/aa4_one_run_authorization.json", "status"),
    ("schemas/aa4_one_run_authorization.json", "consumed"),
    (
        "schemas/aa4_d8_closure_record.json",
        "authorization_ledger.pinned_counters.executions",
    ),
    ("schemas/aa4_d8_closure_record.json", "record_kind"),
    (
        "schemas/aa4_d8_closure_record.json",
        "gap_dispositions.sealed_blocked_record_persistence.disposition",
    ),
)

# The five identity labels (target, authorization, reviewer, evidence, certification) are shared
# across all three streams (D8-02); the (artifact_path, field_path) pairs below are this stream's
# own. This adapter forms no view about any value it transcribes and never compares two of them
# (D7-13). AA4's evidence binding is null -- `authorization_ledger.pinned_counters.evidence` is a
# counter, not an identity, and binding it would be the projection D7-13 forbids. The other four
# labels are genuinely declared by AA4's own records: `granted_by` is an explicit governance null
# under D3-07 (DECLARED_NULL, not an absence).
IDENTITY_SOURCES: Final[tuple[tuple[str, str | None, str | None], ...]] = (
    ("target", "schemas/aa4_one_run_authorization.json", "target_id"),
    ("authorization", "schemas/aa4_one_run_authorization.json", "authorization_id"),
    ("reviewer", "schemas/aa4_one_run_authorization.json", "granted_by"),
    ("evidence", None, None),
    ("certification", "schemas/aa4_d8_closure_record.json", "record_kind"),
)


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
    accumulating detail list -- so more than one artifact or field can contribute to the same code
    without one overwriting another (mirrors the additive-merge discipline of
    `aa4_real_evidence.py`'s `_merge_detail`, simplified for this module's flatter shape)."""
    codes.add(code)
    entry = detail_by_code.setdefault(code, {})
    for key, value in fields.items():
        entry.setdefault(key, []).append(value)


def _blocked_provider_unavailable_envelope(exception_type: str | None) -> dict:
    reasons = [
        {
            "code": PORT_AA4_PROVIDER_UNAVAILABLE,
            "message": _message(PORT_AA4_PROVIDER_UNAVAILABLE),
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
        "primary_reason": PORT_AA4_PROVIDER_UNAVAILABLE,
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": {},
            "blob_sha256_by_artifact": {},
        },
        "identity": [],
    }


def build_aa4_stream_envelope(*, snapshot_seam: StreamSnapshotSeam) -> dict:
    """Build one portfolio envelope for the AA4 stream (D7-06). Returns a dict conforming to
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

    # 2. Classify the pinned commit's own resolution state.
    commit_resolution = snapshot.get("commit_resolution")
    resolution_state = (
        commit_resolution.get("resolution_state") if isinstance(commit_resolution, dict) else None
    )
    if resolution_state == "MALFORMED":
        _record(
            codes,
            detail_by_code,
            PORT_AA4_PINNED_COMMIT_MALFORMED,
            resolution_state=resolution_state,
        )
    elif resolution_state in ("NOT_FOUND", "AMBIGUOUS"):
        _record(
            codes,
            detail_by_code,
            PORT_AA4_PINNED_COMMIT_UNRESOLVED,
            resolution_state=resolution_state,
        )

    # 3-4. For each of the four artifact paths, classify presence/parse state and, for the two
    # JSON artifacts, transcribe the parsed content and walk the five named fields out of it.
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
                PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT,
                artifact_path=artifact_path,
            )
            continue

        blob_sha256_by_artifact[artifact_path] = artifact_result.get("blob_sha256", "")

        if artifact_path not in _JSON_ARTIFACT_PATHS:
            # The two .md artifacts are checked for presence and hash only; they are not parsed
            # (D7-11 -- transcribing prose is not this module's job).
            continue

        if artifact_result.get("parse_error") is not None:
            _record(
                codes,
                detail_by_code,
                PORT_AA4_RECORD_MALFORMED,
                artifact_path=artifact_path,
                parse_error=artifact_result.get("parse_error"),
            )
            continue

        transcribed_records[artifact_path] = artifact_result.get("parsed")

    stream_recorded_state: list[dict[str, Any]] = []
    for artifact_path, field_path in RECORDED_STATE_SOURCES:
        parsed = transcribed_records.get(artifact_path)
        if not isinstance(parsed, dict):
            _record(
                codes,
                detail_by_code,
                PORT_AA4_RECORDED_STATE_FIELD_ABSENT,
                field_ref=f"{artifact_path}::{field_path}",
            )
            continue
        value, present = _walk_dotted_field(parsed, field_path)
        if not present:
            _record(
                codes,
                detail_by_code,
                PORT_AA4_RECORDED_STATE_FIELD_ABSENT,
                field_ref=f"{artifact_path}::{field_path}",
            )
            continue
        stream_recorded_state.append(
            {"declared_by": artifact_path, "field_path": field_path, "value": value}
        )

    # 4b. Build the identity list (D8-02/D8-05). All-or-nothing is deliberate: a partially
    # populated identity list would let an unreadable artifact masquerade as a stream that
    # declares fewer identity kinds than it actually does -- the NOT_DECLARED-versus-unreadable
    # conflation D8-05 exists to prevent. An unreadable artifact already forces
    # PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_AA4_RECORD_MALFORMED and therefore a BLOCKED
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

    # 5. Build reasons by iterating the frozen precedence tuple -- ordering is structural, never
    # incidental.
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in codes
    ]
    primary_reason = reasons[0]["code"] if reasons else None
    # No special-casing: read_state is derived solely from whether any reason is present. In
    # particular, no branch here ever consults stream_recorded_state -- AA4's recorded state is
    # blocked by design and must never make the read verdict BLOCKED (D7-08).
    read_state = "RESOLVED" if not reasons else "BLOCKED"

    # 6. anchor_status: the snapshot's own anchor dict supplies the two derivable fields
    # (reachable_from_ref, is_ancestor_of_head) plus containing_refs; anchoring_worktree and its
    # measurement date are manifest-pinned values that arrive through the same snapshot dict
    # rather than being read from disk here (this module cannot read files).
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
        # 7. The AA4 records declare no in-record object citations (unlike Ruby/C++) -- this
        # asymmetry is information, not a gap (D7-02/D7-05's asymmetry discipline restated here).
        "citations": [],
        # 8. AA4's own records make no assertion about another stream.
        "cross_stream_assertions": [],
        "reasons": reasons,
        "primary_reason": primary_reason,
        # 9. detail carries the pinned commit, the four artifact paths, each JSON artifact's
        # parsed content unmodified (D7-11), and each artifact's own blob_sha256 (D7-14). This
        # adapter never compares any two of these values to each other, never sums or counts them,
        # and never asserts any internal consistency of the AA4 records (D7-13).
        "detail": {
            "pinned_commit": PINNED_COMMIT,
            "artifact_paths": list(ARTIFACT_PATHS),
            "transcribed_records": transcribed_records,
            "blob_sha256_by_artifact": blob_sha256_by_artifact,
        },
        "identity": identity,
    }
