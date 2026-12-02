"""The run service's terminal record: built once per accepted run, then sealed (D43-14, D43-15).

This module builds the terminal record of D43-14 as a plain dict, checks it against the closed
contract `schemas/run_service_terminal_record.schema.json` by hand, and cross-checks a sealed run's
manifest, event log and terminal bytes. Every accepted run ends in exactly one terminal record,
written before the final event that cites its sha256 (D42-14).

* `terminal_state` is the lifecycle's own final state, SEALED, BLOCKED or FAILED (D43-06). No
  other run-outcome vocabulary is created.
* `control_accounting` holds exactly 21 rows built from the manifest's `control_ids`, in profile
  order, never from whatever results exist (D43-07, D43-08). A row is EVALUATED only under SEALED,
  where `outcome` and `unresolved_condition` are copied untouched from the package by a canonical
  JSON round trip; they are never read, compared or spelled here. A NOT_EVALUATED row carries the
  record's SVC reason code instead. The record carries no count, tally or score.
* `stopped_at` is the last lifecycle state entered before the final event, null only for SEALED;
  BLOCKED pairs with RECEIVED, VALIDATED or AUTHORIZED and FAILED with CONSUMED, ACQUIRING or
  EVALUATING (D43-11, D41-10). Each stop code maps to its state through the hand-written table
  `STATE_OF_CODE` (D43-12). `cause_code` is the underlying demo3 or store code, copied untouched,
  or the resume cause below, else null for the service's own checks; there is no separate
  evaluator code, so demo3's
  post-evaluation refusals arrive as the cause under SVC_FIXTURE_ASSEMBLY_REFUSED (R43-08), and
  SVC_RUN_RAISED_UNEXPECTEDLY always carries a null cause (R43-04).
  SVC_BOUND_FILES_NOT_PINNED is the BLOCKED stop of a repository tree whose five bound files
  differ from the entry's pinned digests (R43-18).
  SVC_BOUND_FILES_CHANGED_DURING_RUN is the FAILED stop of a bound file that no longer matches its
  pinned digest when `build_document` returns (R43-22).
  SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION is the FAILED stop the next invocation seals for a run
  consumed and never sealed, with a null cause (D44-13, D44-14, R44-08).
  SVC_RESUME_INPUT_CHANGED and SVC_RESUME_AUTHORIZATION_REFUSED are the BLOCKED stops of a resume
  (D44-10, D44-11, R44-04): their cause is the first changed manifest binding, upper-cased, or the
  stage-3 refusal code.

Head anchor (R43-05, closing R42-04's "anchor in 43"): no field anchors the head of the event log.
The anchor is the named cross-check `seal_problems`: a terminal record is present exactly when the
last event is the single final event citing its sha256, the reason codes are equal,
`sealed_at_utc` equals the event's `entered_at_utc`, `stopped_at` equals the state derived from the
events before the final one, and the record is bound to its manifest. The SC1 checker and replay
share it. The keyless-forger limit T-42-05 still stands: the chain carries no key, so a writer who
controls the files can recompute every digest.
The same check binds the run's `package.json` to that final event: a package is present exactly
when it entered SEALED, else TERMINAL_PACKAGE_PRESENCE_MISMATCH (R43-16, R43-20). For a SEALED
run the package must also be the bytes the record cites, else TERMINAL_PACKAGE_CONTENT_MISMATCH
(D49-06); a package rebuilt differently from its inputs is still replay's REPLAY_PACKAGE_DIFFERS.

Masking (R43-02): under real EMS authority every control stops at the applicability gate, so a
missing source reaches the record as EVALUATOR_NOT_INVOKED on all 21 rows and is never named
EVIDENCE_MISSING there. The named missing-source conditions are copied untouched from a stand-in
artifact by the pure row builder, and the SEALED builder refuses that stand-in kind.

Known limitations (R43-13): exactly two texts, a copy of demo3_fixture_run.FIXTURE_STATEMENT and
the ruled Phase 43 consumption sentence. The copy is checked equal to the original by a test; this
module never imports demo3.

Synthetic controls (DSYN-01, D69-02 as narrowed by R69-01): every record carries
`synthetic_controls_label`, which states in words that controls EMS-CTRL-030, EMS-CTRL-052,
EMS-CTRL-062 and EMS-CTRL-075 are synthetic.

This module reads no file and no clock, and it reaches no network and no process. Every instant
and digest is an argument. Builders raise ValueError (TypeError for a wrong container) on a caller
error and never return a partial record; `terminal_record_problems` and `seal_problems` are total
and never raise.
"""

from __future__ import annotations

import json
import re
from typing import Final

from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract

TERMINAL_RECORD_KIND: Final[str] = "RUN_SERVICE_TERMINAL_RECORD"
TERMINAL_SCHEMA_VERSION: Final[str] = "1"
# A copy of demo3_fixture_run.PACKAGE_KIND; a test asserts the two are equal.
PACKAGE_RECORD_KIND: Final[str] = "DEMO3_FIXTURE_RUN_PACKAGE"

EVALUATED: Final[str] = "EVALUATED"
NOT_EVALUATED: Final[str] = "NOT_EVALUATED"
ACCOUNTING_STATES: Final[tuple[str, ...]] = (EVALUATED, NOT_EVALUATED)

SVC_APPLICABILITY_NOT_BOUND: Final[str] = "SVC_APPLICABILITY_NOT_BOUND"
SVC_FIXTURE_MANIFEST_UNREADABLE: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
SVC_FIXTURE_CORPUS_MISMATCH: Final[str] = "SVC_FIXTURE_CORPUS_MISMATCH"
SVC_BOUND_FILES_NOT_PINNED: Final[str] = "SVC_BOUND_FILES_NOT_PINNED"
SVC_RESUME_INPUT_CHANGED: Final[str] = "SVC_RESUME_INPUT_CHANGED"
SVC_RESUME_AUTHORIZATION_REFUSED: Final[str] = "SVC_RESUME_AUTHORIZATION_REFUSED"
SVC_FIXTURE_ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
SVC_PACKAGE_PUBLISH_REFUSED: Final[str] = "SVC_PACKAGE_PUBLISH_REFUSED"
SVC_RUN_RAISED_UNEXPECTEDLY: Final[str] = "SVC_RUN_RAISED_UNEXPECTEDLY"
SVC_BOUND_FILES_CHANGED_DURING_RUN: Final[str] = "SVC_BOUND_FILES_CHANGED_DURING_RUN"
SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION: Final[str] = "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"
BLOCKED_CODES: Final[tuple[str, ...]] = (
    SVC_APPLICABILITY_NOT_BOUND,
    SVC_FIXTURE_MANIFEST_UNREADABLE,
    SVC_FIXTURE_CORPUS_MISMATCH,
    SVC_BOUND_FILES_NOT_PINNED,
    SVC_RESUME_INPUT_CHANGED,
    SVC_RESUME_AUTHORIZATION_REFUSED,
)
FAILED_CODES: Final[tuple[str, ...]] = (
    SVC_FIXTURE_ASSEMBLY_REFUSED,
    SVC_PACKAGE_PUBLISH_REFUSED,
    SVC_RUN_RAISED_UNEXPECTEDLY,
    SVC_BOUND_FILES_CHANGED_DURING_RUN,
    SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION,
)
STOP_CODES: Final[tuple[str, ...]] = BLOCKED_CODES + FAILED_CODES
CAUSED_CODES: Final[frozenset[str]] = frozenset(
    {
        SVC_FIXTURE_ASSEMBLY_REFUSED,
        SVC_PACKAGE_PUBLISH_REFUSED,
        SVC_RESUME_INPUT_CHANGED,
        SVC_RESUME_AUTHORIZATION_REFUSED,
    }
)

# Written out by hand, eleven entries, no loop or comprehension (the LEGAL_TRANSITIONS pattern): a
# generated table would let the completeness test pass against its own generator.
STATE_OF_CODE: Final[dict[str, str]] = {
    SVC_APPLICABILITY_NOT_BOUND: lifecycle.BLOCKED,
    SVC_FIXTURE_MANIFEST_UNREADABLE: lifecycle.BLOCKED,
    SVC_FIXTURE_CORPUS_MISMATCH: lifecycle.BLOCKED,
    SVC_BOUND_FILES_NOT_PINNED: lifecycle.BLOCKED,
    SVC_RESUME_INPUT_CHANGED: lifecycle.BLOCKED,
    SVC_RESUME_AUTHORIZATION_REFUSED: lifecycle.BLOCKED,
    SVC_FIXTURE_ASSEMBLY_REFUSED: lifecycle.FAILED,
    SVC_PACKAGE_PUBLISH_REFUSED: lifecycle.FAILED,
    SVC_RUN_RAISED_UNEXPECTEDLY: lifecycle.FAILED,
    SVC_BOUND_FILES_CHANGED_DURING_RUN: lifecycle.FAILED,
    SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION: lifecycle.FAILED,
}

BLOCKED_STOPPED_AT: Final[tuple[str, ...]] = (
    lifecycle.RECEIVED,
    lifecycle.VALIDATED,
    lifecycle.AUTHORIZED,
)
FAILED_STOPPED_AT: Final[tuple[str, ...]] = (
    lifecycle.CONSUMED,
    lifecycle.ACQUIRING,
    lifecycle.EVALUATING,
)
_STOPPED_AT_OF_STATE: Final[dict[str, tuple[str, ...]]] = {
    lifecycle.BLOCKED: BLOCKED_STOPPED_AT,
    lifecycle.FAILED: FAILED_STOPPED_AT,
}

CONTROL_ID_PATTERN: Final[str] = "EMS-CTRL-[0-9]{3}"
OUTCOME_PATTERN: Final[str] = "[A-Z][A-Z0-9_]{0,63}"
CONDITION_CODE_PATTERN: Final[str] = "[A-Z][A-Z0-9_]{2,63}"
CAUSE_CODE_PATTERN: Final[str] = "[A-Z][A-Z0-9_]{2,63}"
DETAIL_PATTERN: Final[str] = r"\S(?:[^\r\n\t]*\S)?"

FIXTURE_LIMITATION: Final[str] = (
    "This document was produced by a fixture run over committed fixtures. It is not a live "
    "assessment. It carries no aggregate score and no compliance claim."
)
LEDGER_LIMITATION: Final[str] = (
    "This run's authorization is recorded as consumed only by this run's CONSUMED event; no "
    "consumed-authorization ledger exists before Phase 44, so a different request naming the "
    "same authorization is not refused as already consumed."
)
KNOWN_LIMITATIONS: Final[tuple[str, ...]] = (FIXTURE_LIMITATION, LEDGER_LIMITATION)
SYNTHETIC_CONTROLS_LABEL: Final[str] = (
    "Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is "
    "assessed over a synthetic supplied placeholder record, not over material from the target "
    "repository, so its outcome is not an assessment of the target."
)

TERMINAL_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "run_id",
        "request_digest",
        "manifest_sha256",
        "terminal_state",
        "stopped_at",
        "reason_code",
        "cause_code",
        "package_sha256",
        "sealed_at_utc",
        "control_accounting",
        "known_limitations",
        "synthetic_controls_label",
    }
)
ROW_FIELDS: Final[frozenset[str]] = frozenset(
    {"control_id", "accounting_state", "outcome", "unresolved_condition", "reason_code"}
)
CONDITION_FIELDS: Final[frozenset[str]] = frozenset({"condition_code", "control_id", "detail"})

TERMINAL_FIELDS_MISMATCH: Final[str] = "TERMINAL_FIELDS_MISMATCH"
TERMINAL_VALUE_MALFORMED: Final[str] = "TERMINAL_VALUE_MALFORMED"
TERMINAL_ROWS_MISMATCH: Final[str] = "TERMINAL_ROWS_MISMATCH"
TERMINAL_STATE_PAIRING_MISMATCH: Final[str] = "TERMINAL_STATE_PAIRING_MISMATCH"
TERMINAL_CODE_STATE_MISMATCH: Final[str] = "TERMINAL_CODE_STATE_MISMATCH"
TERMINAL_CAUSE_PAIRING_MISMATCH: Final[str] = "TERMINAL_CAUSE_PAIRING_MISMATCH"
VALIDATOR_FINDING_CODES: Final[tuple[str, ...]] = (
    TERMINAL_FIELDS_MISMATCH,
    TERMINAL_VALUE_MALFORMED,
    TERMINAL_ROWS_MISMATCH,
    TERMINAL_STATE_PAIRING_MISMATCH,
    TERMINAL_CODE_STATE_MISMATCH,
    TERMINAL_CAUSE_PAIRING_MISMATCH,
)

TERMINAL_CHAIN_NOT_INTACT: Final[str] = "TERMINAL_CHAIN_NOT_INTACT"
TERMINAL_RUN_UNSEALED: Final[str] = "TERMINAL_RUN_UNSEALED"
TERMINAL_RECORD_MISSING: Final[str] = "TERMINAL_RECORD_MISSING"
TERMINAL_RECORD_ORPHANED: Final[str] = "TERMINAL_RECORD_ORPHANED"
TERMINAL_FINAL_EVENT_MISPLACED: Final[str] = "TERMINAL_FINAL_EVENT_MISPLACED"
TERMINAL_RECORD_MALFORMED: Final[str] = "TERMINAL_RECORD_MALFORMED"
TERMINAL_CITATION_MISMATCH: Final[str] = "TERMINAL_CITATION_MISMATCH"
TERMINAL_STATE_MISMATCH: Final[str] = "TERMINAL_STATE_MISMATCH"
TERMINAL_REASON_MISMATCH: Final[str] = "TERMINAL_REASON_MISMATCH"
TERMINAL_INSTANT_MISMATCH: Final[str] = "TERMINAL_INSTANT_MISMATCH"
TERMINAL_STOPPED_AT_MISMATCH: Final[str] = "TERMINAL_STOPPED_AT_MISMATCH"
TERMINAL_MANIFEST_MISMATCH: Final[str] = "TERMINAL_MANIFEST_MISMATCH"
TERMINAL_PACKAGE_PRESENCE_MISMATCH: Final[str] = "TERMINAL_PACKAGE_PRESENCE_MISMATCH"
TERMINAL_PACKAGE_CONTENT_MISMATCH: Final[str] = "TERMINAL_PACKAGE_CONTENT_MISMATCH"
SEAL_FINDING_CODES: Final[tuple[str, ...]] = (
    TERMINAL_CHAIN_NOT_INTACT,
    TERMINAL_RUN_UNSEALED,
    TERMINAL_RECORD_MISSING,
    TERMINAL_RECORD_ORPHANED,
    TERMINAL_FINAL_EVENT_MISPLACED,
    TERMINAL_RECORD_MALFORMED,
    TERMINAL_CITATION_MISMATCH,
    TERMINAL_STATE_MISMATCH,
    TERMINAL_REASON_MISMATCH,
    TERMINAL_INSTANT_MISMATCH,
    TERMINAL_STOPPED_AT_MISMATCH,
    TERMINAL_MANIFEST_MISMATCH,
    TERMINAL_PACKAGE_PRESENCE_MISMATCH,
    TERMINAL_PACKAGE_CONTENT_MISMATCH,
)

_NON_FINAL_STATES: Final[tuple[str, ...]] = BLOCKED_STOPPED_AT + FAILED_STOPPED_AT


def _matches(pattern: str, value: object) -> bool:
    return type(value) is str and re.fullmatch(pattern, value) is not None


def _has_no_control_character(value: str) -> bool:
    return all(ord(character) > 0x1F and ord(character) != 0x7F for character in value)


def _copied(value: object) -> object:
    """An unaliased copy of a JSON value by the canonical round trip; the value is unchanged."""
    return json.loads(chain.record_bytes(value))


def _condition_ok(condition: object) -> bool:
    """True for None or a closed unresolved condition of the evaluator schema's shape."""
    if condition is None:
        return True
    if type(condition) is not dict or set(condition) != CONDITION_FIELDS:
        return False
    code = condition["condition_code"]
    detail = condition["detail"]
    return (
        _matches(CONDITION_CODE_PATTERN, code)
        and _has_no_control_character(code)
        and _matches(CONTROL_ID_PATTERN, condition["control_id"])
        and _matches(DETAIL_PATTERN, detail)
        and _has_no_control_character(detail)
    )


def control_accounting_for(package: object, control_ids: list) -> list[dict]:
    """The 21 EVALUATED rows of a SEALED record, in `control_ids` order (D43-07, D43-08).

    The package's controls must carry exactly `control_ids`, in order. Each row copies the
    evaluator's outcome (None when there is no control result) and unresolved condition untouched.
    """
    if type(control_ids) is not list:
        raise TypeError("control_ids must be a list")
    if type(package) is not dict:
        raise ValueError("package must be a dict")
    controls = package.get("controls")
    if type(controls) is not list or len(controls) != len(control_ids) or len(controls) != 21:
        raise ValueError("package controls are not 21 entries")
    rows: list[dict] = []
    for control_id, control in zip(control_ids, controls, strict=True):
        if type(control) is not dict or control.get("control_id") != control_id:
            raise ValueError("package controls do not follow the profile order")
        output = control.get("evaluator_output")
        if type(output) is not dict or "unresolved_condition" not in output:
            raise ValueError("a control has no evaluator output")
        result = output.get("control_result", ())
        if result is None:
            outcome = None
        elif type(result) is dict and "outcome" in result:
            outcome = _copied(result["outcome"])
        else:
            raise ValueError("a control result is neither a dict nor None")
        rows.append(
            {
                "control_id": control_id,
                "accounting_state": EVALUATED,
                "outcome": outcome,
                "unresolved_condition": _copied(output["unresolved_condition"]),
                "reason_code": None,
            }
        )
    return rows


def not_evaluated_rows(control_ids: list, reason_code: str) -> list[dict]:
    """One NOT_EVALUATED row per id, in order, carrying the stop code (D43-07)."""
    if type(control_ids) is not list:
        raise TypeError("control_ids must be a list")
    if type(reason_code) is not str or reason_code not in STATE_OF_CODE:
        raise ValueError(f"not a stop code: {reason_code!r}")
    return [
        {
            "control_id": control_id,
            "accounting_state": NOT_EVALUATED,
            "outcome": None,
            "unresolved_condition": None,
            "reason_code": reason_code,
        }
        for control_id in control_ids
    ]


def _cause_ok(reason_code: object, cause_code: object) -> bool:
    if type(reason_code) is str and reason_code in CAUSED_CODES:
        return _matches(CAUSE_CODE_PATTERN, cause_code)
    return cause_code is None


def terminal_record_for(
    *,
    manifest: dict,
    manifest_sha256: str,
    terminal_state: str,
    stopped_at: str | None,
    reason_code: str | None,
    cause_code: str | None,
    package: dict | None,
    sealed_at_utc: str,
) -> dict:
    """The terminal record of D43-14 for one accepted run; ValueError on any caller error."""
    if not chain.manifest_is_well_formed(manifest):
        raise ValueError("manifest is not a well-formed run manifest")
    if not _matches(request_contract.DIGEST_PATTERN, manifest_sha256):
        raise ValueError("manifest_sha256 is not 64 lowercase hex")
    if not request_contract.is_utc_instant(sealed_at_utc):
        raise ValueError("sealed_at_utc is not a calendar-valid Z instant")
    if type(terminal_state) is not str or terminal_state not in lifecycle.FINAL_STATES:
        raise ValueError(f"not a final state: {terminal_state!r}")
    control_ids = list(manifest["control_ids"])
    if terminal_state == lifecycle.SEALED:
        if type(package) is not dict or package.get("record_kind") != PACKAGE_RECORD_KIND:
            raise ValueError("SEALED needs a fixture run package")
        if stopped_at is not None or reason_code is not None or cause_code is not None:
            raise ValueError("SEALED carries no stopped_at, reason_code or cause_code")
        rows = control_accounting_for(package, control_ids)
        package_sha256 = chain.sha256_hex(chain.record_bytes(package))
    else:
        if package is not None:
            raise ValueError(f"{terminal_state} carries no package")
        if type(reason_code) is not str or STATE_OF_CODE.get(reason_code) != terminal_state:
            raise ValueError(f"reason_code does not map to {terminal_state}")
        if type(stopped_at) is not str or stopped_at not in _STOPPED_AT_OF_STATE[terminal_state]:
            raise ValueError(f"stopped_at is not a state {terminal_state} may follow")
        if not _cause_ok(reason_code, cause_code):
            raise ValueError("cause_code does not pair with reason_code")
        rows = not_evaluated_rows(control_ids, reason_code)
        package_sha256 = None
    record = {
        "record_kind": TERMINAL_RECORD_KIND,
        "schema_version": TERMINAL_SCHEMA_VERSION,
        "run_id": manifest["run_id"],
        "request_digest": manifest["request_digest"],
        "manifest_sha256": manifest_sha256,
        "terminal_state": terminal_state,
        "stopped_at": stopped_at,
        "reason_code": reason_code,
        "cause_code": cause_code,
        "package_sha256": package_sha256,
        "sealed_at_utc": sealed_at_utc,
        "control_accounting": rows,
        "known_limitations": list(KNOWN_LIMITATIONS),
        "synthetic_controls_label": SYNTHETIC_CONTROLS_LABEL,
    }
    problems = terminal_record_problems(record, manifest)
    if problems != ():
        raise ValueError(f"terminal record refused by its validator: {problems}")
    return record


def _condition_matches_row(row: dict) -> bool:
    """True when a row's unresolved condition is None or names the row's own control.

    CR43-10, D49-07: a row may not carry another control's condition. `_row_value_ok` calls this
    only after `_condition_ok` has proved the condition's shape, so the lookup cannot raise.
    """
    condition = row["unresolved_condition"]
    return condition is None or condition["control_id"] == row["control_id"]


def _row_value_ok(row: dict) -> bool:
    outcome = row["outcome"]
    reason = row["reason_code"]
    return (
        _matches(CONTROL_ID_PATTERN, row["control_id"])
        and type(row["accounting_state"]) is str
        and row["accounting_state"] in ACCOUNTING_STATES
        and (outcome is None or _matches(OUTCOME_PATTERN, outcome))
        and _condition_ok(row["unresolved_condition"])
        and _condition_matches_row(row)
        and (reason is None or _matches(chain.REASON_CODE_PATTERN, reason))
    )


def _scalars_ok(record: dict) -> bool:
    digest = request_contract.DIGEST_PATTERN
    stopped_at = record["stopped_at"]
    reason = record["reason_code"]
    cause = record["cause_code"]
    package_sha256 = record["package_sha256"]
    return (
        record["record_kind"] == TERMINAL_RECORD_KIND
        and record["schema_version"] == TERMINAL_SCHEMA_VERSION
        and _matches(chain.RUN_ID_PATTERN, record["run_id"])
        and _matches(digest, record["request_digest"])
        and _matches(digest, record["manifest_sha256"])
        and type(record["terminal_state"]) is str
        and record["terminal_state"] in lifecycle.FINAL_STATES
        and (stopped_at is None or (type(stopped_at) is str and stopped_at in _NON_FINAL_STATES))
        and (reason is None or _matches(chain.REASON_CODE_PATTERN, reason))
        and (cause is None or _matches(CAUSE_CODE_PATTERN, cause))
        and (package_sha256 is None or _matches(digest, package_sha256))
        and request_contract.is_utc_instant(record["sealed_at_utc"])
        and record["known_limitations"] == list(KNOWN_LIMITATIONS)
        and record["synthetic_controls_label"] == SYNTHETIC_CONTROLS_LABEL
    )


def _state_pairing_ok(record: dict, rows: list) -> bool:
    state = record["terminal_state"]
    if state == lifecycle.SEALED:
        evaluated = all(row["accounting_state"] == EVALUATED for row in rows)
        return (
            record["stopped_at"] is None
            and record["reason_code"] is None
            and _matches(request_contract.DIGEST_PATTERN, record["package_sha256"])
            and evaluated
            and all(row["reason_code"] is None for row in rows)
        )
    stopped_at = record["stopped_at"]
    return (
        type(stopped_at) is str
        and stopped_at in _STOPPED_AT_OF_STATE[state]
        and record["reason_code"] is not None
        and record["package_sha256"] is None
        and all(
            row["accounting_state"] == NOT_EVALUATED
            and row["outcome"] is None
            and row["unresolved_condition"] is None
            for row in rows
        )
    )


def _code_state_ok(record: dict, rows: list) -> bool:
    state = record["terminal_state"]
    reason = record["reason_code"]
    if state != lifecycle.SEALED and (
        type(reason) is not str or STATE_OF_CODE.get(reason) != state
    ):
        return False
    return all(row["reason_code"] == reason for row in rows)


def _cause_pairing_ok(record: dict) -> bool:
    if record["terminal_state"] == lifecycle.SEALED:
        return record["cause_code"] is None
    return _cause_ok(record["reason_code"], record["cause_code"])


def terminal_record_problems(record: object, manifest: object) -> tuple[str, ...]:
    """Every validator finding over a terminal record, in `VALIDATOR_FINDING_CODES` order.

    Total: `()` for a record the builder would emit against `manifest`, findings for anything
    else, and never an exception. A wrong field set at the root or in a row is reported alone.
    """
    if type(record) is not dict or set(record) != TERMINAL_FIELDS:
        return (TERMINAL_FIELDS_MISMATCH,)
    rows = record["control_accounting"]
    rows_listed = type(rows) is list
    if rows_listed and not all(type(row) is dict and set(row) == ROW_FIELDS for row in rows):
        return (TERMINAL_FIELDS_MISMATCH,)
    found: set[str] = set()
    if not _scalars_ok(record) or (rows_listed and not all(_row_value_ok(r) for r in rows)):
        found.add(TERMINAL_VALUE_MALFORMED)
    expected_ids = manifest.get("control_ids") if type(manifest) is dict else None
    if (
        not rows_listed
        or len(rows) != 21
        or type(expected_ids) is not list
        or [row["control_id"] for row in rows] != expected_ids
    ):
        found.add(TERMINAL_ROWS_MISMATCH)
    state = record["terminal_state"]
    if type(state) is str and state in lifecycle.FINAL_STATES:
        checked_rows = rows if rows_listed else []
        if not _state_pairing_ok(record, checked_rows):
            found.add(TERMINAL_STATE_PAIRING_MISMATCH)
        if not _code_state_ok(record, checked_rows):
            found.add(TERMINAL_CODE_STATE_MISMATCH)
        if not _cause_pairing_ok(record):
            found.add(TERMINAL_CAUSE_PAIRING_MISMATCH)
    return tuple(code for code in VALIDATOR_FINDING_CODES if code in found)


def _event_documents(events: object) -> list[dict | None]:
    """Each element's event document by the chain module's canonical parse, or None."""
    if type(events) is not tuple:
        return []
    documents: list[dict | None] = []
    for item in events:
        document = None
        if type(item) is tuple and len(item) == 2:
            document = chain._canonical_document(item[1])
        if document is not None and document.get("record_kind") != chain.EVENT_RECORD_KIND:
            document = None
        documents.append(document)
    return documents


def _is_final(document: dict | None) -> bool:
    if document is None:
        return False
    state = document.get("entered_state")
    return type(state) is str and state in lifecycle.FINAL_STATES


def _bound_problems(
    manifest_bytes: object,
    events: tuple,
    final_event: dict,
    terminal_bytes: object,
) -> set[str]:
    """The findings of a log whose single final event is last and whose record is present."""
    found: set[str] = set()
    manifest_doc = chain.manifest_document(manifest_bytes)
    record = chain._canonical_document(terminal_bytes)
    if (
        record is None
        or manifest_doc is None
        or terminal_record_problems(record, manifest_doc) != ()
    ):
        found.add(TERMINAL_RECORD_MALFORMED)
    terminal_sha256 = chain.sha256_hex(terminal_bytes) if type(terminal_bytes) is bytes else None
    if terminal_sha256 is None or final_event.get("terminal_record_sha256") != terminal_sha256:
        found.add(TERMINAL_CITATION_MISMATCH)
    parsed = chain._parsed_dict(terminal_bytes)
    if parsed is None:
        return found
    if final_event.get("entered_state") != parsed.get("terminal_state"):
        found.add(TERMINAL_STATE_MISMATCH)
    if final_event.get("reason_code") != parsed.get("reason_code"):
        found.add(TERMINAL_REASON_MISMATCH)
    if final_event.get("entered_at_utc") != parsed.get("sealed_at_utc"):
        found.add(TERMINAL_INSTANT_MISMATCH)
    if parsed.get("terminal_state") == lifecycle.SEALED:
        expected_stopped_at = None
    else:
        expected_stopped_at = chain.current_state(events[:-1])
    if parsed.get("stopped_at") != expected_stopped_at:
        found.add(TERMINAL_STOPPED_AT_MISMATCH)
    manifest_sha256 = chain.sha256_hex(manifest_bytes) if type(manifest_bytes) is bytes else None
    if (
        manifest_sha256 is None
        or parsed.get("manifest_sha256") != manifest_sha256
        or (
            manifest_doc is not None
            and (
                parsed.get("run_id") != manifest_doc["run_id"]
                or parsed.get("request_digest") != manifest_doc["request_digest"]
            )
        )
    ):
        found.add(TERMINAL_MANIFEST_MISMATCH)
    return found


def _package_presence_ok(terminal_state: object, package_bytes: object) -> bool:
    """True when a package is present exactly when the terminal state is SEALED (R43-16, R43-20)."""
    present = package_bytes is not None
    if present:
        return terminal_state == lifecycle.SEALED
    return terminal_state != lifecycle.SEALED


def _package_content_ok(
    entered_state: object, package_bytes: object, terminal_bytes: object
) -> bool:
    """False only when a SEALED run's package is not the bytes its record cites.

    T-43-63, GC43-IN-06, D49-06: under SEALED, a present package's sha256 must equal the record's
    `package_sha256`. A record that does not parse, or whose `package_sha256` is not a string, is
    unjudgeable here and is left to `_bound_problems`. Never raises.
    """
    if entered_state != lifecycle.SEALED or type(package_bytes) is not bytes:
        return True
    record = chain._parsed_dict(terminal_bytes)
    if type(record) is not dict or type(record.get("package_sha256")) is not str:
        return True
    return chain.sha256_hex(package_bytes) == record["package_sha256"]


def seal_problems(
    *, manifest_bytes: object, events: object, terminal_bytes: object, package_bytes: object
) -> tuple[str, ...]:
    """The R43-05 cross-check over a run's manifest, event log and terminal bytes.

    Total: findings in `SEAL_FINDING_CODES` order, each at most once, `()` for a sealed run whose
    record and final event agree, and never an exception. `terminal_bytes` is None when the run
    has no terminal record; an element that is not a canonical event counts as no event.
    `package_bytes` is the run's `package.json` bytes, or None when it has none, and is required:
    once the single final event is last and its record present, a package must be present exactly
    when that event entered SEALED, else TERMINAL_PACKAGE_PRESENCE_MISMATCH (R43-16, R43-20). For
    a SEALED final event the package's sha256 must equal the record's `package_sha256`, else
    TERMINAL_PACKAGE_CONTENT_MISMATCH (D49-06); an unsealed run is not judged on the package.
    """
    found: set[str] = set()
    if chain.verify_chain(manifest_bytes, events) != ():
        found.add(TERMINAL_CHAIN_NOT_INTACT)
    documents = _event_documents(events)
    finals = [index for index, document in enumerate(documents) if _is_final(document)]
    if not finals:
        found.add(TERMINAL_RUN_UNSEALED if terminal_bytes is None else TERMINAL_RECORD_ORPHANED)
    elif len(finals) > 1 or finals[0] != len(documents) - 1:
        found.add(TERMINAL_FINAL_EVENT_MISPLACED)
    elif terminal_bytes is None:
        found.add(TERMINAL_RECORD_MISSING)
    else:
        final_event = documents[finals[0]]
        found |= _bound_problems(manifest_bytes, events, final_event, terminal_bytes)
        entered_state = final_event.get("entered_state")
        if not globals()["_package_presence_ok"](entered_state, package_bytes):
            found.add(TERMINAL_PACKAGE_PRESENCE_MISMATCH)
        if not globals()["_package_content_ok"](entered_state, package_bytes, terminal_bytes):
            found.add(TERMINAL_PACKAGE_CONTENT_MISMATCH)
    return tuple(code for code in SEAL_FINDING_CODES if code in found)
