"""The run recovery decision as a pure, total, hand-written table (D44-18).

What it decides. Given what is on disk for one run id, reduced by the entry to seven primitives
(`DECISION_KEYS`), `decide` returns exactly one of the eight `ACTIONS`: start fresh, resume before
consumption (D44-09, D44-12, R44-09), seal BLOCKED because another run spent the authorization
(D44-11), seal FAILED interrupted after consumption (D44-13, R44-08), verify a published package
and seal from it (D44-14, R44-12), finish a seal whose terminal record is durable (D44-14), return
the sealed run as a duplicate (D44-07, D44-08), or refuse a shape that is not intact. Anything that
is not a dict of exactly those keys with in-domain values is refused, never raised on.
`manifest_drift` names the first of the eleven D44-10 and D45-04 bindings that changed between
the stored and the recomputed manifest, and `missing_accept_states` names the accept events a
resume still appends.

What it touches. It reads no file, no clock, no environment and no module location, and it reaches
no network and no process. Its only first-party import is the lifecycle module, whose state
constants it reaches by attribute.

Why by hand. `RULES` is a literal tuple, first match wins, built by no loop or comprehension: a
generated table would let the totality test pass vacuously against its own generator (the
`LEGAL_TRANSITIONS` pattern). PRE is no event, RECEIVED, VALIDATED or AUTHORIZED; POST is CONSUMED,
ACQUIRING or EVALUATING; FINAL is SEALED, BLOCKED or FAILED.

Readings, in short.
* R8 is D44-12: every pre-consumption state with no ledger record resumes, a bare manifest too.
* R9 is D44-11: a ledger record naming another run seals an unconsumed run BLOCKED.
* R10 and R11 are D44-13: a run the ledger names, crashed before or after its CONSUMED event, seals
  FAILED interrupted; R11's ABSENT member is R44-08, the legacy CONSUMED run with no ledger record.
  No row ever leads to writing a ledger record.
* R6 is D44-14 for a published package at EVALUATING; its ABSENT member is R44-12, the legacy
  rebuild path.
* R5 runs before R9 on purpose: a durable terminal record is finished, never sealed a second time.
* The fallback refuses tampered or impossible shapes.
"""

from __future__ import annotations

from typing import Final

from hayes_verify import run_service_lifecycle as lifecycle

START_FRESH: Final[str] = "START_FRESH"
RESUME: Final[str] = "RESUME"
SEAL_BLOCKED_SPENT: Final[str] = "SEAL_BLOCKED_SPENT"
SEAL_FAILED_INTERRUPTED: Final[str] = "SEAL_FAILED_INTERRUPTED"
VERIFY_PACKAGE_THEN_SEAL: Final[str] = "VERIFY_PACKAGE_THEN_SEAL"
FINISH_SEAL: Final[str] = "FINISH_SEAL"
RETURN_DUPLICATE: Final[str] = "RETURN_DUPLICATE"
REFUSE_NOT_INTACT: Final[str] = "REFUSE_NOT_INTACT"

ACTIONS: Final[tuple[str, ...]] = (
    START_FRESH,
    RESUME,
    SEAL_BLOCKED_SPENT,
    SEAL_FAILED_INTERRUPTED,
    VERIFY_PACKAGE_THEN_SEAL,
    FINISH_SEAL,
    RETURN_DUPLICATE,
    REFUSE_NOT_INTACT,
)

LEDGER_ABSENT: Final[str] = "LEDGER_ABSENT"
LEDGER_THIS_RUN: Final[str] = "LEDGER_THIS_RUN"
LEDGER_OTHER_RUN: Final[str] = "LEDGER_OTHER_RUN"
LEDGERS: Final[tuple[str, ...]] = (LEDGER_ABSENT, LEDGER_THIS_RUN, LEDGER_OTHER_RUN)

DECISION_KEYS: Final[frozenset[str]] = frozenset(
    {
        "manifest_present",
        "chain_intact",
        "last_state",
        "ledger",
        "package_present",
        "terminal_present",
        "seal_intact",
    }
)
_BOOLEAN_KEYS: Final[tuple[str, ...]] = (
    "manifest_present",
    "chain_intact",
    "package_present",
    "terminal_present",
    "seal_intact",
)

ANY: Final[None] = None

_PRE: Final[frozenset[str | None]] = frozenset(
    {None, lifecycle.RECEIVED, lifecycle.VALIDATED, lifecycle.AUTHORIZED}
)
_POST: Final[frozenset[str | None]] = frozenset(
    {lifecycle.CONSUMED, lifecycle.ACQUIRING, lifecycle.EVALUATING}
)
_FINAL: Final[frozenset[str | None]] = frozenset(
    {lifecycle.SEALED, lifecycle.BLOCKED, lifecycle.FAILED}
)
_PRE_OR_POST: Final[frozenset[str | None]] = frozenset(
    {
        None,
        lifecycle.RECEIVED,
        lifecycle.VALIDATED,
        lifecycle.AUTHORIZED,
        lifecycle.CONSUMED,
        lifecycle.ACQUIRING,
        lifecycle.EVALUATING,
    }
)
_EVAL: Final[frozenset[str | None]] = frozenset({lifecycle.EVALUATING})
_AUTH: Final[frozenset[str | None]] = frozenset({lifecycle.AUTHORIZED})
_ABSENT: Final[frozenset[str]] = frozenset({LEDGER_ABSENT})
_OTHER: Final[frozenset[str]] = frozenset({LEDGER_OTHER_RUN})
_THIS: Final[frozenset[str]] = frozenset({LEDGER_THIS_RUN})
_THIS_OR_ABSENT: Final[frozenset[str]] = frozenset({LEDGER_THIS_RUN, LEDGER_ABSENT})

# Written out by hand, eleven rows, first match wins, no loop or comprehension. Columns:
# manifest_present, chain_intact, last_state, ledger, package_present, terminal_present,
# seal_intact, action. ANY (None) matches anything; a frozenset matches its members.
RULES: Final[tuple[tuple[object, ...], ...]] = (
    (False, ANY, ANY, ANY, ANY, ANY, ANY, START_FRESH),  # R1
    (True, False, ANY, ANY, ANY, ANY, ANY, REFUSE_NOT_INTACT),  # R2
    (True, True, _FINAL, ANY, ANY, True, True, RETURN_DUPLICATE),  # R3
    (True, True, _FINAL, ANY, ANY, ANY, ANY, REFUSE_NOT_INTACT),  # R4
    (True, True, _PRE_OR_POST, ANY, ANY, True, ANY, FINISH_SEAL),  # R5
    (True, True, _EVAL, _THIS_OR_ABSENT, True, False, ANY, VERIFY_PACKAGE_THEN_SEAL),  # R6
    (True, True, ANY, ANY, True, False, ANY, REFUSE_NOT_INTACT),  # R7
    (True, True, _PRE, _ABSENT, False, False, ANY, RESUME),  # R8
    (True, True, _PRE, _OTHER, False, False, ANY, SEAL_BLOCKED_SPENT),  # R9
    (True, True, _AUTH, _THIS, False, False, ANY, SEAL_FAILED_INTERRUPTED),  # R10
    (True, True, _POST, _THIS_OR_ABSENT, False, False, ANY, SEAL_FAILED_INTERRUPTED),  # R11
)

DRIFT_BINDINGS: Final[tuple[str, ...]] = (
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
)
CAUSE_OF_BINDING: Final[dict[str, str]] = {
    "request_digest": "REQUEST_DIGEST",
    "request_record_sha256": "REQUEST_RECORD_SHA256",
    "authorization_record_sha256": "AUTHORIZATION_RECORD_SHA256",
    "profile_document_sha256": "PROFILE_DOCUMENT_SHA256",
    "ems_authority_pin": "EMS_AUTHORITY_PIN",
    "control_ids": "CONTROL_IDS",
    "target_repository": "TARGET_REPOSITORY",
    "commit_sha": "COMMIT_SHA",
    "hayes_code_commit": "HAYES_CODE_COMMIT",
    "fixture_corpus_sha256": "FIXTURE_CORPUS_SHA256",
    "retained_set_sha256": "RETAINED_SET_SHA256",
}


def _cell_matches(cell: object, value: object) -> bool:
    if cell is ANY:
        return True
    if type(cell) is frozenset:
        return value in cell
    return cell is value


def _row_matches(row: tuple[object, ...], values: tuple[object, ...]) -> bool:
    for index in range(7):
        if not _cell_matches(row[index], values[index]):
            return False
    return True


def decide(state: object) -> str:
    """The one action for this on-disk shape; anything malformed is REFUSE_NOT_INTACT."""
    if type(state) is not dict or set(state) != DECISION_KEYS:
        return REFUSE_NOT_INTACT
    for key in _BOOLEAN_KEYS:
        if type(state[key]) is not bool:
            return REFUSE_NOT_INTACT
    last_state = state["last_state"]
    if last_state is not None and type(last_state) is not str:
        return REFUSE_NOT_INTACT
    if last_state is not None and last_state not in lifecycle.STATES:
        return REFUSE_NOT_INTACT
    ledger = state["ledger"]
    if type(ledger) is not str or ledger not in LEDGERS:
        return REFUSE_NOT_INTACT
    values = (
        state["manifest_present"],
        state["chain_intact"],
        last_state,
        ledger,
        state["package_present"],
        state["terminal_present"],
        state["seal_intact"],
    )
    for row in RULES:
        if _row_matches(row, values):
            return row[7]
    return REFUSE_NOT_INTACT


def manifest_drift(stored: object, fresh: object) -> str | None:
    """The cause of the first binding that differs; None when all eleven are equal (D45-04)."""
    if type(stored) is not dict or type(fresh) is not dict:
        return CAUSE_OF_BINDING[DRIFT_BINDINGS[0]]
    for binding in DRIFT_BINDINGS:
        if stored.get(binding) != fresh.get(binding):
            return CAUSE_OF_BINDING[binding]
    return None


def missing_accept_states(last_state: object) -> tuple[str, ...]:
    """The accept events a resume still appends after `last_state` (D44-12, R44-09)."""
    if last_state is None:
        return (lifecycle.RECEIVED, lifecycle.VALIDATED, lifecycle.AUTHORIZED)
    if type(last_state) is not str:
        return ()
    if last_state == lifecycle.RECEIVED:
        return (lifecycle.VALIDATED, lifecycle.AUTHORIZED)
    if last_state == lifecycle.VALIDATED:
        return (lifecycle.AUTHORIZED,)
    return ()
