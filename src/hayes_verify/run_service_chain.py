"""The run store's pure half: records, canonical bytes, digests and chain checks (D42-07..D42-20).

This module builds the run manifest (D42-18), each lifecycle event (D42-11..D42-15) and each
rejected-request journal entry (D42-19, D42-20) as plain dicts. It gives their canonical bytes,
which are `run_service_request.canonical_text` encoded as UTF-8, and the sha256 of those bytes
(D42-07). It verifies an event chain or a journal from bytes alone (D42-16, D42-19).

* The event-to-state map is the identity: an event's kind is the one of the nine lifecycle states
  it enters (D42-11).
* Event 0001 cites the sha256 of the manifest bytes, and every later event cites the sha256 of the
  bytes of the event before it (D42-12). Journal entry 000001 cites `JOURNAL_GENESIS_SHA256`.
* The log is bound to its manifest: the manifest must be a canonical, well-formed manifest and
  every event must carry the manifest's run id (review ruling CR42-02).
* The current state is never stored: it is `derive_state` over the states entered after event
  0001, whose state must be RECEIVED (IN41-04). There is no status field or status file (D41-11).
* This module reads no file and no clock, and it reaches no network and no process. Every instant
  and the Hayes code commit are arguments (D42-13, T-1-28).
* The consumption ledger record of D44-04 is built and checked here; it carries no
  authorization body and cites no other record (D44-04, "Records are not chained").

Builders validate every input and raise ValueError on a caller error; they never return a partial
record. Verifiers are total: they return a tuple of `(code, seq)` findings for any input, `()` for
an intact log, and never raise. A container that is not a tuple of `(name, bytes)` pairs is itself
reported, at position 0 for the container and at its 1-based position for an element.

Two limits are stated here, per R42-04 (developer ruling "Accept now, anchor in 43") and T-42-05:

* A backward hash chain cannot see its own tail. Removing or altering the last event, or the last
  journal entry, leaves the verifier at `()`. A head anchor is left to Phase 43's terminal record.
* The chain carries no key, so a writer who controls the files can recompute every digest. It is
  tamper-evidence against an unnoticed edit, not against a forger.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Final

from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract

MANIFEST_RECORD_KIND: Final[str] = "RUN_SERVICE_MANIFEST"
EVENT_RECORD_KIND: Final[str] = "RUN_SERVICE_EVENT"
JOURNAL_RECORD_KIND: Final[str] = "RUN_SERVICE_JOURNAL_ENTRY"

REASON_CODE_PATTERN: Final[str] = "SVC_[A-Z0-9_]{1,60}"
RUN_ID_PATTERN: Final[str] = "SVC-[0-9a-f]{64}"
EVENT_SEQUENCE_LIMIT: Final[int] = 9999
JOURNAL_SEQUENCE_LIMIT: Final[int] = 999999
JOURNAL_GENESIS_SHA256: Final[str] = "0" * 64

EVENT_KINDS: Final[tuple[str, ...]] = lifecycle.STATES
_REASON_STATES: Final[frozenset[str]] = frozenset({lifecycle.BLOCKED, lifecycle.FAILED})

CHAIN_EVENT_MALFORMED: Final[str] = "CHAIN_EVENT_MALFORMED"
CHAIN_EVENT_MISSING: Final[str] = "CHAIN_EVENT_MISSING"
CHAIN_EVENT_REORDERED: Final[str] = "CHAIN_EVENT_REORDERED"
CHAIN_EVENT_DUPLICATED: Final[str] = "CHAIN_EVENT_DUPLICATED"
CHAIN_EVENT_ALTERED: Final[str] = "CHAIN_EVENT_ALTERED"
CHAIN_MANIFEST_MISMATCH: Final[str] = "CHAIN_MANIFEST_MISMATCH"
CHAIN_TRANSITION_ILLEGAL: Final[str] = "CHAIN_TRANSITION_ILLEGAL"
# Review ruling CR42-02 ("New code, fix now"): an event whose run id is not the manifest's.
CHAIN_RUN_MISMATCH: Final[str] = "CHAIN_RUN_MISMATCH"
CHAIN_FINDING_CODES: Final[tuple[str, ...]] = (
    CHAIN_EVENT_MALFORMED,
    CHAIN_EVENT_MISSING,
    CHAIN_EVENT_REORDERED,
    CHAIN_EVENT_DUPLICATED,
    CHAIN_EVENT_ALTERED,
    CHAIN_MANIFEST_MISMATCH,
    CHAIN_TRANSITION_ILLEGAL,
    CHAIN_RUN_MISMATCH,
)

JOURNAL_ENTRY_MALFORMED: Final[str] = "JOURNAL_ENTRY_MALFORMED"
JOURNAL_ENTRY_MISSING: Final[str] = "JOURNAL_ENTRY_MISSING"
JOURNAL_ENTRY_REORDERED: Final[str] = "JOURNAL_ENTRY_REORDERED"
JOURNAL_ENTRY_DUPLICATED: Final[str] = "JOURNAL_ENTRY_DUPLICATED"
JOURNAL_ENTRY_ALTERED: Final[str] = "JOURNAL_ENTRY_ALTERED"
JOURNAL_GENESIS_MISMATCH: Final[str] = "JOURNAL_GENESIS_MISMATCH"
JOURNAL_FINDING_CODES: Final[tuple[str, ...]] = (
    JOURNAL_ENTRY_MALFORMED,
    JOURNAL_ENTRY_MISSING,
    JOURNAL_ENTRY_REORDERED,
    JOURNAL_ENTRY_DUPLICATED,
    JOURNAL_ENTRY_ALTERED,
    JOURNAL_GENESIS_MISMATCH,
)

# R42-02: the clock code is a caller error, raised and never journaled, so it has no stage here.
STAGE_OF_CODE: Final[dict[str, int]] = {
    **{code: 1 for code in request_contract.REQUEST_REFUSAL_CODES},
    **{code: 2 for code in request_contract.PROFILE_REFUSAL_CODES},
    **{code: 3 for code in request_contract.AUTHORIZATION_DEFECT_CODES},
}
JOURNAL_REASON_CODES: Final[tuple[str, ...]] = (
    request_contract.REQUEST_REFUSAL_CODES
    + request_contract.PROFILE_REFUSAL_CODES
    + request_contract.AUTHORIZATION_DEFECT_CODES
)

MANIFEST_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "run_id",
        "request_digest",
        "request_record_sha256",
        "authorization_record_sha256",
        "profile_document_sha256",
        "ems_authority_pin",
        "control_ids",
        "target_repository",
        "commit_sha",
        "hayes_code_commit",
        "fixture_corpus_sha256",
        "retained_set_sha256",
    }
)
JOURNAL_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "sequence",
        "reason_code",
        "stage",
        "submitted_sha256",
        "authorization_id",
        "entered_at_utc",
        "previous_sha256",
    }
)


def _matches(pattern: str, value: object) -> bool:
    return type(value) is str and re.fullmatch(pattern, value) is not None


def _retained_binding_ok(value: object) -> bool:
    """True for null or 64 lowercase hex: the one rule of the retained-set binding (D45-04)."""
    return value is None or _matches(request_contract.DIGEST_PATTERN, value)


def _sequence_ok(sequence: object, limit: int) -> bool:
    return type(sequence) is int and 1 <= sequence <= limit


def record_bytes(document: object) -> bytes:
    """The canonical bytes of a record: the request contract's canonical text as UTF-8."""
    return request_contract.canonical_text(document).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    """The lowercase sha256 hex of `data`."""
    return hashlib.sha256(data).hexdigest()


def state_entered_by(event_kind: str) -> str:
    """The state an event of `event_kind` enters: the kind itself (D42-11)."""
    if type(event_kind) is not str or event_kind not in EVENT_KINDS:
        raise ValueError(f"not an event kind: {event_kind!r}")
    return event_kind


def event_name(sequence: int, entered_state: str) -> str:
    """The file name of an event: `NNNN-<STATE>.json`."""
    if not _sequence_ok(sequence, EVENT_SEQUENCE_LIMIT):
        raise ValueError(f"event sequence out of range: {sequence!r}")
    state = state_entered_by(entered_state)
    return f"{sequence:04d}-{state}.json"


def journal_entry_name(sequence: int, reason_code: str) -> str:
    """The file name of a journal entry: `NNNNNN-<REASON_CODE>.json` (D42-19)."""
    if not _sequence_ok(sequence, JOURNAL_SEQUENCE_LIMIT):
        raise ValueError(f"journal sequence out of range: {sequence!r}")
    if not _matches(REASON_CODE_PATTERN, reason_code):
        raise ValueError(f"not a reason code: {reason_code!r}")
    return f"{sequence:06d}-{reason_code}.json"


def manifest_for(
    request: object,
    authorization: object,
    *,
    hayes_code_commit: str,
    fixture_corpus_sha256: str,
    retained_set_sha256: str | None = None,
) -> dict:
    """The run manifest binding every input the run reads (D42-18).

    The Hayes code commit is injected, never read (T-1-28). The fixture corpus digest is
    injected and bound (D43-02). The retained-set digest is always present: null for a
    fixture-only run, 64 lowercase hex for a retained replay (D45-04).
    """
    code = request_contract.check_request(request)
    if code is not None:
        raise ValueError(f"request refused at stage 1: {code}")
    code = request_contract.check_profile_and_control_set(request)
    if code is not None:
        raise ValueError(f"request refused at stage 2: {code}")
    if type(authorization) is not dict:
        raise ValueError("authorization must be a dict record")
    if not _matches(request_contract.COMMIT_SHA_PATTERN, hayes_code_commit):
        raise ValueError("hayes_code_commit must be a 40-hex lowercase commit")
    if not _matches(request_contract.DIGEST_PATTERN, fixture_corpus_sha256):
        raise ValueError("fixture_corpus_sha256 must be 64 lowercase hex")
    if not _retained_binding_ok(retained_set_sha256):
        raise ValueError("retained_set_sha256 must be null or 64 lowercase hex")
    identity = request_contract.identity_of(request)
    return {
        "record_kind": MANIFEST_RECORD_KIND,
        "run_id": request_contract.run_id_for(request),
        "request_digest": request_contract.request_digest(request),
        "request_record_sha256": sha256_hex(record_bytes(request)),
        "authorization_record_sha256": sha256_hex(record_bytes(authorization)),
        "profile_document_sha256": identity["profile_digest"],
        "ems_authority_pin": identity["ems_authority_pin"],
        "control_ids": identity["control_ids"],
        "target_repository": identity["target_repository"],
        "commit_sha": identity["commit_sha"],
        "hayes_code_commit": hayes_code_commit,
        "fixture_corpus_sha256": fixture_corpus_sha256,
        "retained_set_sha256": retained_set_sha256,
    }


def event_for(
    *,
    run_id: str,
    sequence: int,
    entered_state: str,
    entered_at_utc: str,
    previous_sha256: str,
    terminal_record_sha256: str | None = None,
    reason_code: str | None = None,
) -> dict:
    """One lifecycle event entering `entered_state` (D42-11..D42-15).

    SEALED, BLOCKED and FAILED require a 64-hex `terminal_record_sha256`, and every other state
    forbids it (D42-14). BLOCKED and FAILED require an `SVC_*` `reason_code`, and every other state
    forbids it (D42-15).
    """
    if not _matches(RUN_ID_PATTERN, run_id):
        raise ValueError("run_id is not SVC- followed by 64 lowercase hex")
    if not _sequence_ok(sequence, EVENT_SEQUENCE_LIMIT):
        raise ValueError(f"event sequence out of range: {sequence!r}")
    state = state_entered_by(entered_state)
    if not request_contract.is_utc_instant(entered_at_utc):
        raise ValueError("entered_at_utc is not a calendar-valid Z instant")
    if not _matches(request_contract.DIGEST_PATTERN, previous_sha256):
        raise ValueError("previous_sha256 is not 64 lowercase hex")
    final = state in lifecycle.FINAL_STATES
    if final != (terminal_record_sha256 is not None):
        raise ValueError("terminal_record_sha256 is required exactly on a final event")
    if final and not _matches(request_contract.DIGEST_PATTERN, terminal_record_sha256):
        raise ValueError("terminal_record_sha256 is not 64 lowercase hex")
    needs_reason = state in _REASON_STATES
    if needs_reason != (reason_code is not None):
        raise ValueError("reason_code is required exactly on BLOCKED and FAILED")
    if needs_reason and not _matches(REASON_CODE_PATTERN, reason_code):
        raise ValueError("reason_code is not an SVC_ code")
    event: dict = {
        "record_kind": EVENT_RECORD_KIND,
        "run_id": run_id,
        "sequence": sequence,
        "entered_state": state,
        "entered_at_utc": entered_at_utc,
        "previous_sha256": previous_sha256,
    }
    if final:
        event["terminal_record_sha256"] = terminal_record_sha256
    if needs_reason:
        event["reason_code"] = reason_code
    return event


def journal_entry_for(
    *,
    sequence: int,
    reason_code: str,
    submitted: object,
    entered_at_utc: str,
    previous_sha256: str,
) -> dict:
    """One rejected-request journal entry: the refusal, never the body (D42-19, D42-20).

    The authorization id is the submitted request's `run_authorization_id` when the request is a
    dict and that value is well formed, else None (R42-03). A `submitted` value that cannot be
    serialised raises TypeError from `record_bytes`.
    """
    if type(reason_code) is not str or reason_code not in STAGE_OF_CODE:
        raise ValueError(f"not a journaled refusal code: {reason_code!r}")
    if not _sequence_ok(sequence, JOURNAL_SEQUENCE_LIMIT):
        raise ValueError(f"journal sequence out of range: {sequence!r}")
    if not request_contract.is_utc_instant(entered_at_utc):
        raise ValueError("entered_at_utc is not a calendar-valid Z instant")
    if not _matches(request_contract.DIGEST_PATTERN, previous_sha256):
        raise ValueError("previous_sha256 is not 64 lowercase hex")
    submitted_sha256 = sha256_hex(record_bytes(submitted))
    authorization_id = None
    if type(submitted) is dict:
        candidate = submitted.get("run_authorization_id")
        if _matches(request_contract.AUTHORIZATION_ID_PATTERN, candidate):
            authorization_id = candidate
    return {
        "record_kind": JOURNAL_RECORD_KIND,
        "sequence": sequence,
        "reason_code": reason_code,
        "stage": STAGE_OF_CODE[reason_code],
        "submitted_sha256": submitted_sha256,
        "authorization_id": authorization_id,
        "entered_at_utc": entered_at_utc,
        "previous_sha256": previous_sha256,
    }


def _parsed_dict(data: object) -> dict | None:
    """The dict that the UTF-8 JSON bytes `data` hold, or None."""
    if type(data) is not bytes:
        return None
    try:
        document = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        return None
    if type(document) is not dict:
        return None
    return document


def _canonical_document(data: object) -> dict | None:
    """The dict whose canonical bytes are exactly `data`, or None."""
    document = _parsed_dict(data)
    if document is None:
        return None
    try:
        if record_bytes(document) != data:
            return None
    except (TypeError, ValueError, RecursionError):
        return None
    return document


def manifest_is_well_formed(document: object) -> bool:
    """True when `document` has exactly the shape `manifest_for` emits (CR42-02, WR42-01).

    That is: exactly the manifest fields; the record kind; a run id that is `SVC-` followed by
    the request digest; 64-hex digests; the approved profile digest; the confirmed EMS pin; the
    sorted approved control set; a well-formed target and two 40-hex commits; and a retained-set
    digest that is null or 64-hex (D45-04).
    """
    if type(document) is not dict or set(document) != MANIFEST_FIELDS:
        return False
    digest = request_contract.DIGEST_PATTERN
    commit = request_contract.COMMIT_SHA_PATTERN
    pin = document["ems_authority_pin"]
    control_ids = document["control_ids"]
    target = document["target_repository"]
    return (
        document["record_kind"] == MANIFEST_RECORD_KIND
        and _matches(RUN_ID_PATTERN, document["run_id"])
        and _matches(digest, document["request_digest"])
        and document["run_id"] == request_contract.RUN_ID_PREFIX + document["request_digest"]
        and _matches(digest, document["request_record_sha256"])
        and _matches(digest, document["authorization_record_sha256"])
        and document["profile_document_sha256"] == request_contract.APPROVED_PROFILE_DIGEST
        and type(pin) is dict
        and pin
        == {
            "ems_commit": request_contract.CONFIRMED_EMS_COMMIT,
            "authority_path": request_contract.AUTHORITY_PATH,
            "authority_blob": request_contract.CONFIRMED_AUTHORITY_BLOB,
        }
        and type(control_ids) is list
        and control_ids == sorted(request_contract.APPROVED_CONTROL_IDS)
        and type(target) is str
        and len(target) <= request_contract.TARGET_REPOSITORY_MAX_LENGTH
        and _matches(request_contract.TARGET_REPOSITORY_PATTERN, target)
        and _matches(commit, document["commit_sha"])
        and _matches(commit, document["hayes_code_commit"])
        and _matches(digest, document["fixture_corpus_sha256"])
        and _retained_binding_ok(document["retained_set_sha256"])
    )


def manifest_document(data: object) -> dict | None:
    """The manifest whose canonical bytes are exactly `data` when it is well formed, else None."""
    document = _canonical_document(data)
    if document is None or not manifest_is_well_formed(document):
        return None
    return document


def _pair(item: object) -> tuple[object, object] | None:
    if type(item) is not tuple or len(item) != 2:
        return None
    return item[0], item[1]


def _event_document(name: object, data: object) -> dict | None:
    """The event in `data` when it is canonical, rebuilds unchanged and is named for itself."""
    document = _canonical_document(data)
    if document is None or document.get("record_kind") != EVENT_RECORD_KIND:
        return None
    fields = {key: value for key, value in document.items() if key != "record_kind"}
    try:
        rebuilt = event_for(**fields)
    except (TypeError, ValueError):
        return None
    if rebuilt != document:
        return None
    expected = event_name(document["sequence"], document["entered_state"])
    if type(name) is not str or name != expected:
        return None
    return document


def _journal_document(name: object, data: object) -> dict | None:
    """The journal entry in `data` when it is canonical, well formed and named for itself."""
    document = _canonical_document(data)
    if document is None or set(document) != JOURNAL_FIELDS:
        return None
    reason = document["reason_code"]
    authorization_id = document["authorization_id"]
    well_formed = (
        document["record_kind"] == JOURNAL_RECORD_KIND
        and type(reason) is str
        and reason in STAGE_OF_CODE
        and type(document["stage"]) is int
        and document["stage"] == STAGE_OF_CODE[reason]
        and _sequence_ok(document["sequence"], JOURNAL_SEQUENCE_LIMIT)
        and _matches(request_contract.DIGEST_PATTERN, document["submitted_sha256"])
        and _matches(request_contract.DIGEST_PATTERN, document["previous_sha256"])
        and request_contract.is_utc_instant(document["entered_at_utc"])
        and (
            authorization_id is None
            or _matches(request_contract.AUTHORIZATION_ID_PATTERN, authorization_id)
        )
    )
    if not well_formed:
        return None
    if type(name) is not str or name != journal_entry_name(document["sequence"], reason):
        return None
    return document


def _order_findings(
    sequences: list[int], duplicated: str, reordered: str, missing: str
) -> list[tuple[str, int]]:
    """Duplicates and reorders in the given order, then every gap below the highest sequence."""
    findings: list[tuple[str, int]] = []
    seen: set[int] = set()
    highest = 0
    for sequence in sequences:
        if sequence in seen:
            findings.append((duplicated, sequence))
        elif sequence < highest:
            findings.append((reordered, sequence))
        seen.add(sequence)
        highest = max(highest, sequence)
    findings.extend((missing, number) for number in range(1, highest + 1) if number not in seen)
    return findings


def verify_chain(
    manifest: bytes, events: tuple[tuple[str, bytes], ...]
) -> tuple[tuple[str, int], ...]:
    """Every `(code, seq)` finding over a run's event log; `()` when the log is intact (D42-16).

    An element that is not a canonical, self-consistent, correctly named event is
    `CHAIN_EVENT_MALFORMED` at its 1-based position and is set aside. Gaps, reorders and
    duplicates are judged on the content sequence numbers. A link and a transition are judged only
    between consecutive present sequences, using the first well-formed event at each, so one
    planted defect gives one code. The tail limit of the module docstring applies (R42-04).

    The log is bound to its manifest (review ruling CR42-02): manifest bytes that are not a
    canonical, well-formed manifest are `CHAIN_MANIFEST_MISMATCH` at 1, reported first and also
    for an empty log, and a well-formed event whose run id is not the manifest's is
    `CHAIN_RUN_MISMATCH` at its 1-based position.
    """
    if type(events) is not tuple:
        return ((CHAIN_EVENT_MALFORMED, 0),)
    manifest_doc = manifest_document(manifest)
    findings: list[tuple[str, int]] = []
    if manifest_doc is None:
        findings.append((CHAIN_MANIFEST_MISMATCH, 1))
    manifest_sha256 = None if manifest_doc is None else sha256_hex(manifest)
    parsed: list[tuple[int, str, bytes]] = []
    for position, item in enumerate(events, start=1):
        pair = _pair(item)
        document = None if pair is None else _event_document(pair[0], pair[1])
        if document is None:
            findings.append((CHAIN_EVENT_MALFORMED, position))
            continue
        if manifest_doc is not None and document["run_id"] != manifest_doc["run_id"]:
            findings.append((CHAIN_RUN_MISMATCH, position))
        parsed.append((document["sequence"], document["entered_state"], pair[1]))
    findings.extend(
        _order_findings(
            [sequence for sequence, _state, _data in parsed],
            CHAIN_EVENT_DUPLICATED,
            CHAIN_EVENT_REORDERED,
            CHAIN_EVENT_MISSING,
        )
    )
    first: dict[int, tuple[str, bytes]] = {}
    for sequence, state, data in parsed:
        first.setdefault(sequence, (state, data))
    for sequence in sorted(first):
        state, data = first[sequence]
        cited = json.loads(data.decode("utf-8"))["previous_sha256"]
        if sequence == 1:
            if manifest_sha256 is not None and cited != manifest_sha256:
                findings.append((CHAIN_MANIFEST_MISMATCH, 1))
            if state != lifecycle.RECEIVED:
                findings.append((CHAIN_TRANSITION_ILLEGAL, 1))
            continue
        before = first.get(sequence - 1)
        if before is None:
            continue
        if cited != sha256_hex(before[1]):
            findings.append((CHAIN_EVENT_ALTERED, sequence - 1))
        if not lifecycle.is_legal(before[0], state):
            findings.append((CHAIN_TRANSITION_ILLEGAL, sequence))
    return tuple(findings)


def verify_journal(entries: tuple[tuple[str, bytes], ...]) -> tuple[tuple[str, int], ...]:
    """Every `(code, seq)` finding over the rejected-request journal; `()` when intact (D42-19).

    The shape is `verify_chain`'s: malformed entries are reported at their 1-based position and
    set aside, gaps, reorders and duplicates are judged on the content sequence numbers, entry 1
    must cite `JOURNAL_GENESIS_SHA256`, and a later broken link is `JOURNAL_ENTRY_ALTERED` at the
    earlier sequence. The tail limit of the module docstring applies (R42-04).
    """
    if type(entries) is not tuple:
        return ((JOURNAL_ENTRY_MALFORMED, 0),)
    findings: list[tuple[str, int]] = []
    parsed: list[tuple[int, str, bytes]] = []
    for position, item in enumerate(entries, start=1):
        pair = _pair(item)
        document = None if pair is None else _journal_document(pair[0], pair[1])
        if document is None:
            findings.append((JOURNAL_ENTRY_MALFORMED, position))
            continue
        parsed.append((document["sequence"], document["previous_sha256"], pair[1]))
    findings.extend(
        _order_findings(
            [sequence for sequence, _cited, _data in parsed],
            JOURNAL_ENTRY_DUPLICATED,
            JOURNAL_ENTRY_REORDERED,
            JOURNAL_ENTRY_MISSING,
        )
    )
    first: dict[int, tuple[str, bytes]] = {}
    for sequence, cited, data in parsed:
        first.setdefault(sequence, (cited, data))
    for sequence in sorted(first):
        cited, _data = first[sequence]
        if sequence == 1:
            if cited != JOURNAL_GENESIS_SHA256:
                findings.append((JOURNAL_GENESIS_MISMATCH, 1))
            continue
        before = first.get(sequence - 1)
        if before is not None and cited != sha256_hex(before[1]):
            findings.append((JOURNAL_ENTRY_ALTERED, sequence - 1))
    return tuple(findings)


def current_state(events: tuple[tuple[str, bytes], ...]) -> str | None:
    """The derived state of a log whose first event enters RECEIVED, else None (IN41-04).

    The fold is `derive_state` over the states entered after event 0001. Call it on a log that
    `verify_chain` reads as `()`.
    """
    if type(events) is not tuple:
        return None
    entered: list[str] = []
    for item in events:
        pair = _pair(item)
        document = None if pair is None else _parsed_dict(pair[1])
        if document is None or type(document.get("entered_state")) is not str:
            return None
        entered.append(document["entered_state"])
    if tuple(entered[:1]) != (lifecycle.RECEIVED,):
        return None
    return lifecycle.derive_state(tuple(entered[1:]))


# Consumption ledger record (D44-04)

CONSUMPTION_RECORD_KIND: Final[str] = "RUN_SERVICE_CONSUMPTION_RECORD"
CONSUMPTION_SCHEMA_VERSION: Final[str] = "1"
CONSUMPTION_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "authorization_id",
        "run_id",
        "manifest_sha256",
        "consumed_at_utc",
    }
)

CONSUMPTION_FIELDS_MISMATCH: Final[str] = "CONSUMPTION_FIELDS_MISMATCH"
CONSUMPTION_VALUE_MALFORMED: Final[str] = "CONSUMPTION_VALUE_MALFORMED"
CONSUMPTION_FINDING_CODES: Final[tuple[str, ...]] = (
    CONSUMPTION_FIELDS_MISMATCH,
    CONSUMPTION_VALUE_MALFORMED,
)


def consumption_record_for(
    *,
    authorization_id: str,
    run_id: str,
    manifest_sha256: str,
    consumed_at_utc: str,
) -> dict:
    """The six-member consumption ledger record of one authorization id (D44-04).

    Every value is injected and validated before anything is built; the instant is an argument,
    never a clock read. The record carries no authorization body and cites no other record.
    """
    if not _matches(request_contract.AUTHORIZATION_ID_PATTERN, authorization_id):
        raise ValueError(f"not an authorization id: {authorization_id!r}")
    if not _matches(RUN_ID_PATTERN, run_id):
        raise ValueError(f"not a run id: {run_id!r}")
    if not _matches(request_contract.DIGEST_PATTERN, manifest_sha256):
        raise ValueError("manifest_sha256 must be 64 lowercase hex")
    if not request_contract.is_utc_instant(consumed_at_utc):
        raise ValueError(f"not a Z-form UTC instant: {consumed_at_utc!r}")
    return {
        "record_kind": CONSUMPTION_RECORD_KIND,
        "schema_version": CONSUMPTION_SCHEMA_VERSION,
        "authorization_id": authorization_id,
        "run_id": run_id,
        "manifest_sha256": manifest_sha256,
        "consumed_at_utc": consumed_at_utc,
    }


def consumption_record_problems(record: object) -> tuple[str, ...]:
    """The finding of a consumption record: `()` when it is well formed (total, never raises).

    A non-dict or a wrong key set is `CONSUMPTION_FIELDS_MISMATCH` alone; otherwise any malformed
    value is `CONSUMPTION_VALUE_MALFORMED`.
    """
    if type(record) is not dict or set(record) != CONSUMPTION_FIELDS:
        return (CONSUMPTION_FIELDS_MISMATCH,)
    kind = record["record_kind"]
    version = record["schema_version"]
    well_formed = (
        type(kind) is str
        and kind == CONSUMPTION_RECORD_KIND
        and type(version) is str
        and version == CONSUMPTION_SCHEMA_VERSION
        and _matches(request_contract.AUTHORIZATION_ID_PATTERN, record["authorization_id"])
        and _matches(RUN_ID_PATTERN, record["run_id"])
        and _matches(request_contract.DIGEST_PATTERN, record["manifest_sha256"])
        and request_contract.is_utc_instant(record["consumed_at_utc"])
    )
    if not well_formed:
        return (CONSUMPTION_VALUE_MALFORMED,)
    return ()


def consumption_document(data: object) -> dict | None:
    """The consumption record whose canonical bytes are exactly `data` and which has no
    problem, else None."""
    document = _canonical_document(data)
    if document is None or consumption_record_problems(document) != ():
        return None
    return document


def consumption_name(authorization_id: str) -> str:
    """The ledger file name of an authorization id: `<authorization_id>.json` (D44-04)."""
    if not _matches(request_contract.AUTHORIZATION_ID_PATTERN, authorization_id):
        raise ValueError(f"not an authorization id: {authorization_id!r}")
    return f"{authorization_id}.json"
