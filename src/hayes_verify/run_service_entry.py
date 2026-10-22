"""The run service's entry: one accepted request run to exactly one sealed terminal record.

D43-01 and D43-15. `run(...)` drives the run store and the certified demo3 `build_document`, and it
publishes the package, the terminal record and the final event. Every write goes through the store
(D43-01); this module opens no file, creates no directory and imports no filesystem module of its
own.

Write order (43-RESEARCH.md Pattern 2, "intent before action"): CONSUMED, ACQUIRING and EVALUATING
are appended before `build_document`; then the package is published, then the terminal record, then
the final event. The terminal record is always published before the final event that cites its
sha256 (D42-14). So in this phase BLOCKED always stops at AUTHORIZED and FAILED always at
EVALUATING.

Input checks (D43-10): three checks run as a first-match chain of `(CODE, predicate_name)` pairs,
looked up by name at call time, after the run is opened and before CONSUMED: the applicability
records are bound to the request's EMS triple and are of the package kind (D43-04), the fixture
manifest is readable, and its corpus digest equals the one the manifest bound at acceptance. A
refusal seals BLOCKED at AUTHORIZED, so a refused input never spends the authorization. Once
consumed, everything from `build_document` on FAILS. No request-target versus fixture-target check
is made; the input-check list is closed at three (R43-10).

Consumption (D43-03): consumption is the CONSUMED event only. `consumed_ids` is an argument, and no
consumed-authorization ledger exists before Phase 44. An identical request is refused by the
store's STORE_RECORD_EXISTS on its manifest.

Rulings applied:

* R43-03: a fixture manifest unreadable before a run writes nothing and returns
  SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35). The fixture is read through the one module function
  `_fixture_manifest`, looked up by name at call time.
* R43-04: only after CONSUMED, an uncoded `Exception` seals FAILED with SVC_RUN_RAISED_UNEXPECTEDLY
  and a null cause. An interrupt outside `Exception` is never caught, and before CONSUMED nothing
  is caught.
* R43-08: a demo3 refusal from `build_document`, including its post-evaluation refusals, seals
  FAILED with SVC_FIXTURE_ASSEMBLY_REFUSED and the demo3 code as `cause_code`.
* R43-11: SC1 is read in two classes. An accepted run ends in exactly one sealed terminal record.
  A request refused before a run leaves no run directory: one journal entry (exit 32), or no file
  at all (exits 33 and 35).

A store refusal mid-run (an append, the terminal publish or the final event) leaves the run
unsealed: no seal is possible when the store refuses its own write. It is returned with its STORE
code (exit 33) and the run id, and left to Phase 44's crash matrix.

`run` returns an envelope of exactly the eight keys of `ENVELOPE_KEYS`, carrying codes and digests
only, never a path or a detail (D43-17); `exit_code_of` maps it to the ruled exit.

Every root, instant and the Hayes code commit are arguments. This module reads no environment, no
clock, no module location, no working directory and no git (D43-16, SC5).
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store
from hayes_verify import run_service_terminal as terminal

ENVELOPE_RECORD_KIND: Final[str] = "RUN_SERVICE_RESULT_ENVELOPE"
ENVELOPE_KEYS: Final[tuple[str, ...]] = (
    "journal_entry",
    "package_sha256",
    "reason_code",
    "record_kind",
    "run_id",
    "submission",
    "terminal_record_sha256",
    "terminal_state",
)

EXIT_RUN_SEALED: Final[int] = 0
EXIT_RUN_BLOCKED: Final[int] = 30
EXIT_RUN_FAILED: Final[int] = 31
EXIT_REQUEST_JOURNALED: Final[int] = 32
EXIT_STORE_REFUSED: Final[int] = 33
EXIT_APPLICABILITY_FILE_REFUSED: Final[int] = 34
EXIT_ARGUMENTS_REFUSED: Final[int] = 35

SVC_APPLICABILITY_FILE_UNREADABLE: Final[str] = "SVC_APPLICABILITY_FILE_UNREADABLE"
SVC_APPLICABILITY_FILE_DIGEST_MISMATCH: Final[str] = "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH"
SVC_APPLICABILITY_FILE_NOT_BOUND: Final[str] = "SVC_APPLICABILITY_FILE_NOT_BOUND"
SVC_ARGUMENTS_REFUSED: Final[str] = "SVC_ARGUMENTS_REFUSED"
APPLICABILITY_FILE_CODES: Final[tuple[str, ...]] = (
    SVC_APPLICABILITY_FILE_UNREADABLE,
    SVC_APPLICABILITY_FILE_DIGEST_MISMATCH,
    SVC_APPLICABILITY_FILE_NOT_BOUND,
)

REPLAY_RECORDS_UNREADABLE: Final[str] = "REPLAY_RECORDS_UNREADABLE"
REPLAY_SEAL_INCONSISTENT: Final[str] = "REPLAY_SEAL_INCONSISTENT"
REPLAY_REQUEST_MISMATCH: Final[str] = "REPLAY_REQUEST_MISMATCH"
REPLAY_AUTHORIZATION_MISMATCH: Final[str] = "REPLAY_AUTHORIZATION_MISMATCH"
REPLAY_CORPUS_MISMATCH: Final[str] = "REPLAY_CORPUS_MISMATCH"
REPLAY_APPLICABILITY_NOT_BOUND: Final[str] = "REPLAY_APPLICABILITY_NOT_BOUND"
REPLAY_STOP_DIFFERS: Final[str] = "REPLAY_STOP_DIFFERS"
REPLAY_PACKAGE_ABSENT: Final[str] = "REPLAY_PACKAGE_ABSENT"
REPLAY_PACKAGE_UNREBUILDABLE: Final[str] = "REPLAY_PACKAGE_UNREBUILDABLE"
REPLAY_PACKAGE_DIFFERS: Final[str] = "REPLAY_PACKAGE_DIFFERS"
REPLAY_TERMINAL_UNREBUILDABLE: Final[str] = "REPLAY_TERMINAL_UNREBUILDABLE"
REPLAY_TERMINAL_DIFFERS: Final[str] = "REPLAY_TERMINAL_DIFFERS"
REPLAY_FINDING_CODES: Final[tuple[str, ...]] = (
    REPLAY_RECORDS_UNREADABLE,
    REPLAY_SEAL_INCONSISTENT,
    REPLAY_REQUEST_MISMATCH,
    REPLAY_AUTHORIZATION_MISMATCH,
    REPLAY_CORPUS_MISMATCH,
    REPLAY_APPLICABILITY_NOT_BOUND,
    REPLAY_STOP_DIFFERS,
    REPLAY_PACKAGE_ABSENT,
    REPLAY_PACKAGE_UNREBUILDABLE,
    REPLAY_PACKAGE_DIFFERS,
    REPLAY_TERMINAL_UNREBUILDABLE,
    REPLAY_TERMINAL_DIFFERS,
)

_INPUT_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (terminal.SVC_APPLICABILITY_NOT_BOUND, "_applicability_bound"),
    (terminal.SVC_FIXTURE_MANIFEST_UNREADABLE, "_fixture_readable"),
    (terminal.SVC_FIXTURE_CORPUS_MISMATCH, "_corpus_matches"),
)

_STORE_CODES: Final[frozenset[str]] = frozenset(
    {
        *store.ROOT_REFUSAL_CODES,
        *store.WRITE_REFUSAL_CODES,
        store.STORE_LOG_NOT_INTACT,
        store.STORE_JOURNAL_NOT_INTACT,
    }
)

# The failures a fixture read can raise; each is answered by a code, never propagated.
_READ_ERRORS: Final[tuple[type[Exception], ...]] = (
    OSError,
    UnicodeDecodeError,
    ValueError,
    TypeError,
    KeyError,
    RecursionError,
)

# The journal entry name is `NNNNNN-<REASON_CODE>.json`.
_JOURNAL_PREFIX_LENGTH: Final[int] = 7
_JOURNAL_SUFFIX: Final[str] = ".json"


# ---------------------------------------------------------------------------------------------
# Input checks (D43-10): a first-match chain, predicates looked up by name at call time
# ---------------------------------------------------------------------------------------------


def _fixture_manifest(fixture_directory: object) -> dict:
    """The parsed fixture manifest; the one read seam of this module (R43-03)."""
    return fixture_run.load_fixture(Path(fixture_directory))


def _acceptance_digest(fixture_directory: object) -> str | None:
    """The fixture corpus digest bound at acceptance, or None when the manifest is unreadable."""
    try:
        manifest = globals()["_fixture_manifest"](fixture_directory)
        return fixture_run.fixture_corpus_sha256(manifest)
    except _READ_ERRORS:
        return None


def _applicability_bound(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True only when every record carries exactly the request's EMS triple as its one citation,
    the records name exactly the manifest's controls, and they are of the package kind.

    The citation loop is a copy of `fixture_package_launcher._citations_bound`, never imported;
    the wanted citation is taken from the manifest's EMS pin (D43-04). Never raises.
    """
    if not isinstance(applicability_records, dict) or not applicability_records:
        return False
    pin = manifest.get("ems_authority_pin") if isinstance(manifest, dict) else None
    if not isinstance(pin, dict):
        return False
    wanted = {
        "ems_commit": pin.get("ems_commit"),
        "path": pin.get("authority_path"),
        "blob": pin.get("authority_blob"),
    }
    for record in applicability_records.values():
        if not isinstance(record, dict):
            return False
        citations = record.get("applicability_rule_citations")
        if not isinstance(citations, list) or len(citations) != 1 or citations[0] != wanted:
            return False
    try:
        control_ids = sorted(applicability_records)
    except TypeError:
        return False
    if control_ids != manifest.get("control_ids"):
        return False
    return fixture_run.document_kind_of(applicability_records) == fixture_run.PACKAGE_KIND


def _fixture_readable(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True when the fixture manifest reads again as a dict."""
    try:
        return type(globals()["_fixture_manifest"](fixture_directory)) is dict
    except _READ_ERRORS:
        return False


def _corpus_matches(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True when a fresh read's corpus digest equals the one the run manifest bound."""
    if not isinstance(manifest, dict):
        return False
    try:
        fresh = globals()["_fixture_manifest"](fixture_directory)
        digest = fixture_run.fixture_corpus_sha256(fresh)
    except _READ_ERRORS:
        return False
    return digest == manifest.get("fixture_corpus_sha256")


def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None


# ---------------------------------------------------------------------------------------------
# Envelope and seal
# ---------------------------------------------------------------------------------------------


def _envelope(
    *,
    submission: str | None = None,
    run_id: str | None = None,
    terminal_state: str | None = None,
    terminal_record_sha256: str | None = None,
    package_sha256: str | None = None,
    reason_code: str | None = None,
    journal_entry: str | None = None,
) -> dict:
    """The result envelope: exactly `ENVELOPE_KEYS`, codes and digests only (D43-17)."""
    return {
        "journal_entry": journal_entry,
        "package_sha256": package_sha256,
        "reason_code": reason_code,
        "record_kind": ENVELOPE_RECORD_KIND,
        "run_id": run_id,
        "submission": submission,
        "terminal_record_sha256": terminal_record_sha256,
        "terminal_state": terminal_state,
    }


def _seal(
    *,
    run_id: str,
    manifest: dict,
    manifest_bytes: bytes,
    terminal_state: str,
    reason_code: str | None,
    cause_code: str | None,
    package: dict | None,
    now: str,
    store_root: Path,
    repository_root: Path,
) -> dict:
    """Publish the run's one terminal record, then the final event citing it (D42-14, D43-11)."""
    _manifest_bytes, events = store.read_run(
        run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    stopped_at = None if terminal_state == lifecycle.SEALED else chain.current_state(events)
    record = terminal.terminal_record_for(
        manifest=manifest,
        manifest_sha256=chain.sha256_hex(manifest_bytes),
        terminal_state=terminal_state,
        stopped_at=stopped_at,
        reason_code=reason_code,
        cause_code=cause_code,
        package=package,
        sealed_at_utc=now,
    )
    data = chain.record_bytes(record)
    terminal_sha256 = chain.sha256_hex(data)
    store.publish_terminal_record(
        data, run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    store.append_event(
        run_id=run_id,
        entered_state=terminal_state,
        entered_at_utc=now,
        store_root=store_root,
        repository_root=repository_root,
        terminal_record_sha256=terminal_sha256,
        reason_code=reason_code,
    )
    return _envelope(
        submission=store.SUBMISSION_RUN_OPENED,
        run_id=run_id,
        terminal_state=terminal_state,
        terminal_record_sha256=terminal_sha256,
        package_sha256=record["package_sha256"],
        reason_code=reason_code,
    )


# ---------------------------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------------------------


def run(
    request: object,
    authorization: object,
    *,
    applicability_records: object,
    fixture_directory: object,
    consumed_ids: frozenset,
    now: str,
    hayes_code_commit: str,
    store_root: Path,
    repository_root: Path,
) -> dict:
    """Run one request to its envelope; an accepted run ends in exactly one terminal record.

    An instant that is not a calendar-valid Z instant is a caller error, raised before anything is
    read or written; ValueError and TypeError from the store's caller checks propagate (R42-02).
    """
    if not request_contract.is_utc_instant(now):
        raise ValueError(f"{request_contract.SVC_CLOCK_INSTANT_INVALID}: now is not a Z instant")
    digest = globals()["_acceptance_digest"](fixture_directory)
    if digest is None:
        return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
    try:
        submission, name = store.submit_request(
            request,
            authorization,
            consumed_ids=consumed_ids,
            now=now,
            hayes_code_commit=hayes_code_commit,
            fixture_corpus_sha256=digest,
            store_root=store_root,
            repository_root=repository_root,
        )
    except store.StoreRefusedError as exc:
        return _envelope(reason_code=exc.code)
    if submission == store.SUBMISSION_JOURNALED:
        return _envelope(
            submission=store.SUBMISSION_JOURNALED,
            reason_code=name[_JOURNAL_PREFIX_LENGTH : -len(_JOURNAL_SUFFIX)],
            journal_entry=name,
        )
    run_id = name
    roots = {"store_root": store_root, "repository_root": repository_root}
    try:
        manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
        manifest = chain.manifest_document(manifest_bytes)
        if manifest is None:
            return _envelope(
                submission=store.SUBMISSION_RUN_OPENED,
                run_id=run_id,
                reason_code=store.STORE_LOG_NOT_INTACT,
            )
        code = _first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)
        if code is not None:
            return globals()["_seal"](
                run_id=run_id,
                manifest=manifest,
                manifest_bytes=manifest_bytes,
                terminal_state=lifecycle.BLOCKED,
                reason_code=code,
                cause_code=None,
                package=None,
                now=now,
                **roots,
            )
        store.append_event(
            run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=now, **roots
        )
    except store.StoreRefusedError as exc:
        return _envelope(
            submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code
        )
    sealing = {
        "run_id": run_id,
        "manifest": manifest,
        "manifest_bytes": manifest_bytes,
        "now": now,
        **roots,
    }
    try:
        try:
            for state in (lifecycle.ACQUIRING, lifecycle.EVALUATING):
                store.append_event(run_id=run_id, entered_state=state, entered_at_utc=now, **roots)
            try:
                document = fixture_run.build_document(
                    fixture_directory=fixture_directory,
                    applicability_records=applicability_records,
                    repository_root=repository_root,
                )
            except fixture_run.FixtureRunRefusedError as exc:
                return globals()["_seal"](
                    terminal_state=lifecycle.FAILED,
                    reason_code=terminal.SVC_FIXTURE_ASSEMBLY_REFUSED,
                    cause_code=exc.code,
                    package=None,
                    **sealing,
                )
            try:
                store.publish_package(chain.record_bytes(document), run_id=run_id, **roots)
            except store.StoreRefusedError as exc:
                return globals()["_seal"](
                    terminal_state=lifecycle.FAILED,
                    reason_code=terminal.SVC_PACKAGE_PUBLISH_REFUSED,
                    cause_code=exc.code,
                    package=None,
                    **sealing,
                )
            return globals()["_seal"](
                terminal_state=lifecycle.SEALED,
                reason_code=None,
                cause_code=None,
                package=document,
                **sealing,
            )
        except store.StoreRefusedError:
            raise
        except Exception:  # noqa: BLE001 -- R43-04: after CONSUMED, an uncoded error seals FAILED
            return globals()["_seal"](
                terminal_state=lifecycle.FAILED,
                reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
                cause_code=None,
                package=None,
                **sealing,
            )
    except store.StoreRefusedError as exc:
        return _envelope(
            submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code
        )


def exit_code_of(envelope: dict) -> int:
    """The ruled exit of an envelope (D43-17); ValueError for an envelope no path returns."""
    state = envelope.get("terminal_state")
    if state == lifecycle.SEALED:
        return EXIT_RUN_SEALED
    if state == lifecycle.BLOCKED:
        return EXIT_RUN_BLOCKED
    if state == lifecycle.FAILED:
        return EXIT_RUN_FAILED
    if envelope.get("submission") == store.SUBMISSION_JOURNALED:
        return EXIT_REQUEST_JOURNALED
    reason = envelope.get("reason_code")
    if reason in _STORE_CODES:
        return EXIT_STORE_REFUSED
    if reason in APPLICABILITY_FILE_CODES:
        return EXIT_APPLICABILITY_FILE_REFUSED
    if reason in (SVC_ARGUMENTS_REFUSED, terminal.SVC_FIXTURE_MANIFEST_UNREADABLE):
        return EXIT_ARGUMENTS_REFUSED
    raise ValueError(f"no exit for reason code {reason!r}")


def replay(
    run_id: object,
    *,
    request: object,
    authorization: object,
    applicability_records: object,
    fixture_directory: object,
    store_root: Path,
    repository_root: Path,
) -> tuple[str, ...]:
    """Replay one sealed run from the inputs its manifest binds; `()` when everything matches.

    D43-05, R43-09, R43-12. Replay reads the manifest, the events and the sealed files through the
    store's readers, checks the R43-05 cross-check `seal_problems`, checks the supplied request
    and authorization against the manifest's digests, and rebuilds and compares byte for byte. A
    SEALED run rebuilds both the package and the terminal record; a BLOCKED or FAILED run
    re-derives its stop from the supplied inputs and rebuilds the terminal record only. Findings
    are returned in `REPLAY_FINDING_CODES` order. Replay writes nothing.

    Total over exactly these classes: a store refusal or ValueError from the readers, a
    TypeError or ValueError from serialising the request or authorization, the demo3 refusal from
    `build_document`, and a ValueError from `terminal_record_for`. Any other exception raised
    inside `build_document` propagates (T-43-54).
    """
    roots = {"store_root": store_root, "repository_root": repository_root}
    try:
        manifest_bytes, events = store.read_run(run_id=run_id, **roots)
        package_bytes, terminal_bytes = store.read_sealed_files(run_id=run_id, **roots)
    except (store.StoreRefusedError, ValueError):
        return (REPLAY_RECORDS_UNREADABLE,)
    manifest = chain.manifest_document(manifest_bytes)
    if manifest is None:
        return (REPLAY_RECORDS_UNREADABLE,)
    if (
        terminal.seal_problems(
            manifest_bytes=manifest_bytes, events=events, terminal_bytes=terminal_bytes
        )
        != ()
    ):
        return (REPLAY_SEAL_INCONSISTENT,)
    found: set[str] = set()
    for supplied, field, code in (
        (request, "request_record_sha256", REPLAY_REQUEST_MISMATCH),
        (authorization, "authorization_record_sha256", REPLAY_AUTHORIZATION_MISMATCH),
    ):
        try:
            if chain.sha256_hex(chain.record_bytes(supplied)) != manifest[field]:
                found.add(code)
        except (TypeError, ValueError):
            found.add(code)
    if found:
        return tuple(code for code in REPLAY_FINDING_CODES if code in found)
    # The cross-check passed, so the last event is the single final event and both it and the
    # terminal record are canonical documents.
    final_event = chain._canonical_document(events[-1][1])
    stored_record = chain._canonical_document(terminal_bytes)
    terminal_state = final_event["entered_state"]
    reason_code = final_event.get("reason_code")
    sealed_at_utc = final_event["entered_at_utc"]
    rebuilding = {
        "fixture_directory": fixture_directory,
        "applicability_records": applicability_records,
        "repository_root": repository_root,
    }
    if terminal_state == lifecycle.SEALED:
        if _acceptance_digest(fixture_directory) != manifest["fixture_corpus_sha256"]:
            found.add(REPLAY_CORPUS_MISMATCH)
        if not _applicability_bound(applicability_records, manifest, fixture_directory):
            found.add(REPLAY_APPLICABILITY_NOT_BOUND)
        if found:
            return tuple(code for code in REPLAY_FINDING_CODES if code in found)
        if package_bytes is None:
            return (REPLAY_PACKAGE_ABSENT,)
        try:
            package = fixture_run.build_document(**rebuilding)
        except fixture_run.FixtureRunRefusedError:
            return (REPLAY_PACKAGE_UNREBUILDABLE,)
        bindings = package.get("bindings") if isinstance(package, dict) else None
        bound_corpus = bindings.get("fixture_corpus_sha256") if isinstance(bindings, dict) else None
        if (
            chain.record_bytes(package) != package_bytes
            or bound_corpus != manifest["fixture_corpus_sha256"]
        ):
            found.add(REPLAY_PACKAGE_DIFFERS)
        stop = {"stopped_at": None, "reason_code": None, "cause_code": None}
    else:
        package = None
        derived = _first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)
        if terminal_state == lifecycle.BLOCKED:
            if derived is None or derived != reason_code:
                return (REPLAY_STOP_DIFFERS,)
            cause_code = None
        elif derived is not None:
            return (REPLAY_STOP_DIFFERS,)
        elif reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED:
            try:
                fixture_run.build_document(**rebuilding)
            except fixture_run.FixtureRunRefusedError as exc:
                if exc.code != stored_record["cause_code"]:
                    return (REPLAY_STOP_DIFFERS,)
                cause_code = exc.code
            else:
                return (REPLAY_STOP_DIFFERS,)
        else:
            # SVC_PACKAGE_PUBLISH_REFUSED and SVC_RUN_RAISED_UNEXPECTEDLY depend on store or
            # exception state no input reproduces; the cross-check binds them (T-43-50).
            cause_code = stored_record["cause_code"]
        stop = {
            "stopped_at": chain.current_state(events[:-1]),
            "reason_code": reason_code,
            "cause_code": cause_code,
        }
    try:
        record = terminal.terminal_record_for(
            manifest=manifest,
            manifest_sha256=chain.sha256_hex(manifest_bytes),
            terminal_state=terminal_state,
            package=package,
            sealed_at_utc=sealed_at_utc,
            **stop,
        )
    except ValueError:
        found.add(REPLAY_TERMINAL_UNREBUILDABLE)
    else:
        if chain.record_bytes(record) != terminal_bytes:
            found.add(REPLAY_TERMINAL_DIFFERS)
    return tuple(code for code in REPLAY_FINDING_CODES if code in found)
