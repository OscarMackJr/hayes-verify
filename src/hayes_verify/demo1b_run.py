"""The one no-argument DEMO-1B run entry (D31-03) and the one-run consumption record.

This module is the single entry the developer starts for the one DEMO-1B run the v4.1 Scope
amendment permits. From 31-02 it is also the only demo1b module that reads the environment (for
the one credential variable the transport names) and the only one that prints. It holds
ONERUN-03's machinery:

- `CONSUMPTION_RECORD_PATH` (`.planning/v4.1-DEMO1B-CONSUMPTION.json`, D31-01): the dated record
  that the single-use authorization was consumed. It is published exclusively (`tempfile.mkstemp`
  O_CREAT|O_EXCL, fsync, `os.link`) and never overwritten; a start is refused whenever it exists,
  committed or not.
- `V41_CLOSE_MARKER_PATH` (`.planning/v4.1-MILESTONE-AUDIT.md`, D31-02): once the v4.1 close
  writes it, every start is refused. No clock and no network are involved. The same refusal holds
  for `V41_ARCHIVED_CLOSE_MARKER_PATH` (`.planning/milestones/v4.1-MILESTONE-AUDIT.md`,
  P31-WR-03), where `milestone.complete` archives a milestone audit.
- The two candidate "started" points (D31-01, "Not decided here"), each its own function:
  `consume_before_any_request` (the record is written before any request is made) and
  `consuming_fetch` (the record is written immediately before the first request). `STARTED_POINT`
  stays `None` until the developer's go/no-go ruling selects one.

and the run's pinned inputs (D31-03, D31-04): the live target contract, the registry on the real
repository id, the Phase 23 profile route, the acquisition paths (start ruling Q6), the run
directory and the EMS root. `build_run_inputs` composes exactly `run_live_assessment`'s eight
keyword parameters from them, and `assess` is the one place that calls the run.

This live entry point reads a file under `tests/` on purpose: `LIVE_TARGET_CONTRACT_PATH` is
`tests/fixtures/demo1b/contracts/live_target_contract.valid.json` because the frozen, gate-approved
contract and the test fixture are the same document by design (Phase 29 contract gate, LIVE_TARGET
"Approve", ruling commit 9674daa5e1; the bytes frozen by WR-01). It is not a fixture standing in
for a live contract, and no `fixture:` tag is applied (31-PATTERNS.md, Design Question). Any bytes
whose sha256 is not `LIVE_TARGET_CONTRACT_SHA256` are refused before anything is consumed.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_consumption_record.py tests/test_demo1b_run.py
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from hayes_verify import (
    demo1a_git_reader,
    demo1a_profile_approval_gate,
    demo1b_evidence_acquisition,
    demo1b_github_transport,
    demo1b_live_target_resolution,
)

MODULE_NAME: Final[str] = "demo1b_run"
SCHEMA_VERSION: Final[str] = "1.0.0"
RECORD_KIND: Final[str] = "DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION"

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# D31-01: the pinned consumption record. D31-02: the pinned v4.1-close marker (the v4.0 precedent
# is `.planning/v4.0-MILESTONE-AUDIT.md`).
CONSUMPTION_RECORD_PATH: Final[Path] = (
    REPOSITORY_ROOT / ".planning" / "v4.1-DEMO1B-CONSUMPTION.json"
)
V41_CLOSE_MARKER_PATH: Final[Path] = REPOSITORY_ROOT / ".planning" / "v4.1-MILESTONE-AUDIT.md"
# P31-WR-03: the same marker where `milestone.complete` archives a milestone audit (the v1.0,
# v2.0 and v2.1 audits live there). A start is refused while either path exists.
V41_ARCHIVED_CLOSE_MARKER_PATH: Final[Path] = (
    REPOSITORY_ROOT / ".planning" / "milestones" / "v4.1-MILESTONE-AUDIT.md"
)

# D31-04: recorded verbatim in `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`.
REPOSITORY_ID: Final[int] = 1147623580

TARGET_REPOSITORY_URL: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
TARGET_COMMIT_SHA: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
TARGET_ID: Final[str] = "TARGET-riskmvp-live"

# CLAUDE.md Section 'Scope amendment -- v4.1 DEMO-1B one-run acceptance', verbatim.
AUTHORIZED_PROFILE: Final[str] = "Full profile: 21 controls"
AUTHORIZED_EVIDENCE_SOURCE_CLASSES: Final[str] = "All six classes"

AUTHORIZATION_RULING_RECORD_PATH: Final[str] = (
    ".planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md"
)
AUTHORIZATION_RULING_RECORD_COMMIT: Final[str] = "e92a5c7ad69653a36d3b977fa19e79033edbba5c"
AUTHORIZATION_ITEM_IDS: Final[tuple[str, ...]] = ("AUTHZ", "SCOPE")
SCOPE_AMENDMENT: Final[str] = (
    "CLAUDE.md Section 'Scope amendment -- v4.1 DEMO-1B one-run acceptance'"
)

GO_NO_GO_RECORD_PATH: Final[str] = (
    ".planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/"
    "31-CHECKPOINT-GO-NO-GO-GATE.md"
)

# Gitignored (`.gitignore`: `evidence/`).
RUN_DIRECTORY: Final[Path] = (
    REPOSITORY_ROOT / "evidence" / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698"
)
RUN_COMMAND: Final[str] = "./.venv/Scripts/python.exe -m hayes_verify.demo1b_run"

# WR-01: the Phase 29 gate-approved contract bytes, frozen at 9674daa5e1 (see the docstring).
LIVE_TARGET_CONTRACT_PATH: Final[Path] = (
    REPOSITORY_ROOT
    / "tests"
    / "fixtures"
    / "demo1b"
    / "contracts"
    / "live_target_contract.valid.json"
)
LIVE_TARGET_CONTRACT_SHA256: Final[str] = (
    "5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2"
)

# Start ruling Q6, verbatim selection "Live mirror of fixture shape (Recommended)": exactly, in
# order, the `evidence_paths` of the `demo1a-fixture-repository` entry of
# tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json, pinned by
# tests/test_demo1b_run.py::test_the_acquisition_paths_mirror_the_fixture_evidence_shape.
REPOSITORY_ACQUISITION_PATHS: Final[tuple[str, ...]] = (
    "README.md",
    "SECURITY.md",
    "CODEOWNERS",
    ".github/workflows/ci.yml",
)

# The `demo1a_run_entrypoint` precedent: the EMS checkout beside this repository.
EMS_REPOSITORY_ROOT: Final[Path] = REPOSITORY_ROOT.parent / "ems"

STARTED_BEFORE_ANY_REQUEST: Final[str] = "BEFORE_ANY_REQUEST"
STARTED_AT_FIRST_REQUEST: Final[str] = "AT_FIRST_REQUEST"
STARTED_POINTS: Final[tuple[str, ...]] = (STARTED_BEFORE_ANY_REQUEST, STARTED_AT_FIRST_REQUEST)

# The one line the go/no-go ruling sets (31-06 Task 1), pinned by
# tests/test_demo1b_go_no_go_gate_record.py::test_the_started_point_is_the_ruled_value.
STARTED_POINT: Final[str | None] = STARTED_BEFORE_ANY_REQUEST

AUTHORIZATION_EXPIRED: Final[str] = "AUTHORIZATION_EXPIRED"
CONSUMPTION_RECORD_ALREADY_EXISTS: Final[str] = "CONSUMPTION_RECORD_ALREADY_EXISTS"
CONSUMPTION_RECORD_WRITE_FAILED: Final[str] = "CONSUMPTION_RECORD_WRITE_FAILED"
CONSUMPTION_INSTANT_INVALID: Final[str] = "CONSUMPTION_INSTANT_INVALID"
STARTED_POINT_NOT_RULED: Final[str] = "STARTED_POINT_NOT_RULED"
CREDENTIAL_ABSENT: Final[str] = "CREDENTIAL_ABSENT"
CREDENTIAL_MALFORMED: Final[str] = "CREDENTIAL_MALFORMED"
RUN_DIRECTORY_PRESENT: Final[str] = "RUN_DIRECTORY_PRESENT"
RUN_INPUT_REFUSED: Final[str] = "RUN_INPUT_REFUSED"

# The entry's own exit codes, disjoint from every `demo1b_evidence_acquisition.EXIT_*` value
# (tests/test_demo1b_run.py::test_the_entry_exit_codes_are_disjoint_from_the_run_exit_codes).
EXIT_AUTHORIZATION_EXPIRED: Final[int] = 20
EXIT_AUTHORIZATION_CONSUMED: Final[int] = 21
EXIT_STARTED_POINT_NOT_RULED: Final[int] = 22
EXIT_CREDENTIAL_ABSENT: Final[int] = 23
EXIT_RUN_DIRECTORY_PRESENT: Final[int] = 24
EXIT_RUN_INPUT_REFUSED: Final[int] = 25
EXIT_CONSUMPTION_RECORD_FAILED: Final[int] = 26
# P31-CR-01: a present credential that the transport would refuse (whitespace, CR/LF, a
# non-printable or non-ASCII character), refused before any record or request.
EXIT_CREDENTIAL_MALFORMED: Final[int] = 27

_INSTANT_PATTERN: Final[str] = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"


class ConsumptionRefusedError(RuntimeError):
    """A refused start or a refused record write, named by one of the refusal codes above."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def _write_failed(operation: str, exc: OSError) -> ConsumptionRefusedError:
    """The operation and the exception type only -- never the exception's own message."""
    return ConsumptionRefusedError(
        CONSUMPTION_RECORD_WRITE_FAILED, detail=f"{operation}: {type(exc).__name__}"
    )


def consumption_record(*, started_point: str, started_at_utc: str) -> dict:
    """The record, pure: the authorization, the ruled target tuple, the start point and instant,
    the run directory and the command. Refuses an unknown point (`ValueError`) and an instant not
    of the form `YYYY-MM-DDTHH:MM:SSZ` (`CONSUMPTION_INSTANT_INVALID`)."""
    if started_point not in STARTED_POINTS:
        raise ValueError(f"unknown started point: {started_point!r}")
    if (
        not isinstance(started_at_utc, str)
        or re.fullmatch(_INSTANT_PATTERN, started_at_utc) is None
    ):
        raise ConsumptionRefusedError(
            CONSUMPTION_INSTANT_INVALID, detail="the start instant is not a UTC second instant"
        )
    return {
        "record_kind": RECORD_KIND,
        "schema_version": SCHEMA_VERSION,
        "authorization": {
            "scope_amendment": SCOPE_AMENDMENT,
            "ruling_record": {
                "path": AUTHORIZATION_RULING_RECORD_PATH,
                "commit": AUTHORIZATION_RULING_RECORD_COMMIT,
            },
            "item_ids": list(AUTHORIZATION_ITEM_IDS),
        },
        "go_no_go_record": GO_NO_GO_RECORD_PATH,
        "target": {
            "repository_url": TARGET_REPOSITORY_URL,
            "repository_host": demo1b_github_transport.REPOSITORY_HOST,
            "repository_owner": demo1b_github_transport.REPOSITORY_OWNER,
            "repository_name": demo1b_github_transport.REPOSITORY_NAME,
            "repository_id": REPOSITORY_ID,
            "commit_sha": TARGET_COMMIT_SHA,
            "target_id": TARGET_ID,
            "profile": AUTHORIZED_PROFILE,
            "evidence_source_classes": AUTHORIZED_EVIDENCE_SOURCE_CLASSES,
        },
        "started_point": started_point,
        "started_at_utc": started_at_utc,
        "run_directory": RUN_DIRECTORY.relative_to(REPOSITORY_ROOT).as_posix(),
        "command": RUN_COMMAND,
    }


def record_bytes(record: dict) -> bytes:
    """Canonical bytes: sorted keys, two-space indent, one trailing LF, ASCII only."""
    return (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")


def require_authorization_unconsumed(
    *,
    record_path: Path,
    close_marker_path: Path,
    archived_close_marker_paths: tuple[Path, ...] = (),
) -> None:
    """Refuse a start after v4.1 closes (checked first: `close_marker_path`, then each of
    `archived_close_marker_paths`), then a start once a record exists."""
    for marker_path in (close_marker_path, *archived_close_marker_paths):
        if marker_path.exists() or marker_path.is_symlink():
            raise ConsumptionRefusedError(
                AUTHORIZATION_EXPIRED, detail=f"the v4.1 close marker exists: {marker_path.name}"
            )
    if record_path.exists() or record_path.is_symlink():
        raise ConsumptionRefusedError(
            CONSUMPTION_RECORD_ALREADY_EXISTS,
            detail=f"the consumption record exists: {record_path.name}",
        )


def _remove_temporary(tmp_name: str) -> None:
    """Remove the temporary name. A cleanup failure never masks the write's own outcome."""
    try:
        os.unlink(tmp_name)
    except OSError:
        return


def write_consumption_record(record: dict, *, record_path: Path) -> None:
    """Publish `record` at `record_path` exclusively, never overwriting.

    The `demo1a_assessment_package_writer` idiom for one file: a `tempfile.mkstemp` name
    (O_CREAT|O_EXCL) beside the target, its bytes written, flushed and fsynced, then published by
    `os.link`, which fails atomically when the target exists (`CONSUMPTION_RECORD_ALREADY_EXISTS`).
    There is no existence pre-check here: `os.link` is the enforcement. Any other `OSError` is
    `CONSUMPTION_RECORD_WRITE_FAILED`. The temporary name is always removed.
    """
    data = record_bytes(record)
    try:
        fd, tmp_name = tempfile.mkstemp(
            prefix=".consumption-", suffix=".tmp", dir=record_path.parent
        )
    except OSError as exc:
        raise _write_failed("create a temporary file", exc) from exc
    try:
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
        except OSError as exc:
            raise _write_failed("write and fsync", exc) from exc
        try:
            os.link(tmp_name, record_path)
        except FileExistsError as exc:
            raise ConsumptionRefusedError(
                CONSUMPTION_RECORD_ALREADY_EXISTS,
                detail=f"{record_path.name} appeared before publish",
            ) from exc
        except OSError as exc:
            raise _write_failed("publish", exc) from exc
    finally:
        _remove_temporary(tmp_name)


def consume_before_any_request(
    *,
    record_path: Path,
    close_marker_path: Path,
    clock: Callable[[], str],
    archived_close_marker_paths: tuple[Path, ...] = (),
) -> None:
    """Started point A: the record is written before any request is made."""
    require_authorization_unconsumed(
        record_path=record_path,
        close_marker_path=close_marker_path,
        archived_close_marker_paths=archived_close_marker_paths,
    )
    write_consumption_record(
        consumption_record(started_point=STARTED_BEFORE_ANY_REQUEST, started_at_utc=clock()),
        record_path=record_path,
    )


def consuming_fetch(
    fetch: Callable[[str], object],
    *,
    record_path: Path,
    close_marker_path: Path,
    clock: Callable[[], str],
    archived_close_marker_paths: tuple[Path, ...] = (),
    on_recorded: Callable[[], None] | None = None,
) -> Callable[[str], object]:
    """Started point B: a fetch that writes the record immediately before its first request.

    On the first call only, the start is checked and the record written; then the call is
    delegated. Later calls only delegate. A refused check or write re-raises and never delegates,
    and a later call tries again rather than delegating without a record. `on_recorded`, when
    given, is called once, just after this wrapper's own write succeeds (P31-IN-03).
    """
    recorded: list[bool] = []

    def _consuming(url: str) -> object:
        if not recorded:
            require_authorization_unconsumed(
                record_path=record_path,
                close_marker_path=close_marker_path,
                archived_close_marker_paths=archived_close_marker_paths,
            )
            write_consumption_record(
                consumption_record(started_point=STARTED_AT_FIRST_REQUEST, started_at_utc=clock()),
                record_path=record_path,
            )
            recorded.append(True)
            if on_recorded is not None:
                on_recorded()
        return fetch(url)

    return _consuming


class _FirstRequestRefused(BaseException):
    """Raised by `_stopping_on_refusal` when the first-request point refuses its record. A
    `BaseException`, so `run_live_assessment`'s `except Exception` handlers never turn the
    refusal into a governed package (P31-WR-01): it returns straight to `main` with no request
    made and nothing written."""


def _stopping_on_refusal(
    fetch: Callable[[str], object], refusals: list[ConsumptionRefusedError]
) -> Callable[[str], object]:
    """Wrap a `consuming_fetch`: a `ConsumptionRefusedError` it raises is recorded in
    `refusals` for `main` and the run is stopped by `_FirstRequestRefused`."""

    def _stopping(url: str) -> object:
        try:
            return fetch(url)
        except ConsumptionRefusedError as exc:
            refusals.append(exc)
            raise _FirstRequestRefused from exc

    return _stopping


# ---------------------------------------------------------------------------------------------
# The run's pinned inputs (D31-03, D31-04)
# ---------------------------------------------------------------------------------------------


def utc_clock() -> str:
    """The wall clock as a UTC second instant, `YYYY-MM-DDTHH:MM:SSZ`."""
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


class RunInputRefusedError(RuntimeError):
    """A run input could not be loaded or was not the pinned input; `code` is always
    `RUN_INPUT_REFUSED`. `detail` names an exception type and code only, never a message."""

    def __init__(self, detail: str) -> None:
        super().__init__(f"{RUN_INPUT_REFUSED}: {detail}")
        self.code = RUN_INPUT_REFUSED
        self.detail = detail


def load_live_target_contract(*, path: Path) -> dict:
    """The contract at `path`, refused unless its bytes hash to `LIVE_TARGET_CONTRACT_SHA256`."""
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != LIVE_TARGET_CONTRACT_SHA256:
        raise RunInputRefusedError("the live target contract is not the approved bytes")
    return json.loads(data.decode("utf-8"))


def live_registry() -> dict:
    """The one live registration, on the real repository id (D31-04)."""
    host = demo1b_github_transport.REPOSITORY_HOST
    owner = demo1b_github_transport.REPOSITORY_OWNER
    name = demo1b_github_transport.REPOSITORY_NAME
    return {
        (host, owner, name): demo1b_live_target_resolution.LiveTargetRegistration(
            host, owner, name, REPOSITORY_ID
        )
    }


def _head_commit() -> str:
    """This repository's HEAD, for the profile gate. `demo1a_git_reader.GitReadError` subclasses
    `RuntimeError`; a failed read is `RunInputRefusedError` naming its type only (P31-WR-02),
    never a traceback. Caught as `RuntimeError`, scoped to this one call, so the pinned import row
    does not widen."""
    try:
        return demo1a_git_reader.resolve_head_commit(repository_root=REPOSITORY_ROOT)
    except RuntimeError as exc:
        raise RunInputRefusedError(type(exc).__name__) from exc


def build_run_inputs(
    *, fetch: Callable[[str], object], clock: Callable[[], str], run_root: Path
) -> dict:
    """Exactly `run_live_assessment`'s eight keyword parameters. The profile is reached only
    through the Phase 23 gate at this repository's HEAD; this module reads no profile file.
    Every `Exception` raised while the contract or the profile loads is `RunInputRefusedError`,
    naming the exception's type and never its message: the gate's refusal (with its refusal
    code), an `OSError` or `ValueError`, a `RuntimeError` such as
    `demo1a_git_reader.GitReadError` (P31R2-WR-02), and any other `Exception`, such as the
    `subprocess.TimeoutExpired` of a git read that times out (P31R3-WR-01). A
    `RunInputRefusedError` passes through unchanged. A `BaseException` that is not an
    `Exception` (for example `KeyboardInterrupt`) propagates."""
    try:
        target_contract = load_live_target_contract(path=LIVE_TARGET_CONTRACT_PATH)
        profile = demo1a_profile_approval_gate.load_approved_profile(
            repository_root=REPOSITORY_ROOT,
            reachable_from=_head_commit(),
        )
    except demo1a_profile_approval_gate.ProfileApprovalRefusedError as exc:
        raise RunInputRefusedError(f"{type(exc).__name__}: {exc.code}") from exc
    except RunInputRefusedError:
        raise
    except (OSError, ValueError) as exc:
        raise RunInputRefusedError(type(exc).__name__) from exc
    except RuntimeError as exc:
        # P31R2-WR-02: `demo1a_git_reader.GitReadError` subclasses `RuntimeError`; the profile
        # gate's own blob read raises it, not only the HEAD read. Caught by its base class, so
        # the pinned import row does not widen. `RunInputRefusedError` is a `RuntimeError` too,
        # and is re-raised unchanged above.
        raise RunInputRefusedError(type(exc).__name__) from exc
    except Exception as exc:
        # P31R3-WR-01: step 6 precedes any record. Any other failure on this route, for example
        # the `subprocess.TimeoutExpired` of a git read that times out, is the same input
        # refusal, named by its type, never its message.
        raise RunInputRefusedError(type(exc).__name__) from exc
    return {
        "target_contract": target_contract,
        "profile": profile,
        "registry": live_registry(),
        "fetch": fetch,
        "repository_acquisition_paths": REPOSITORY_ACQUISITION_PATHS,
        "run_root": run_root,
        "clock": clock,
        "ems_repository_root": EMS_REPOSITORY_ROOT,
    }


def assess(run_inputs: dict) -> dict:
    """The run: the only reference to `run_live_assessment` in this module."""
    return demo1b_evidence_acquisition.run_live_assessment(**run_inputs)


class _StoppedAtFirstFetch(BaseException):
    """Raised by `_stop_at_first_fetch`. A `BaseException`, so none of `run_live_assessment`'s
    `except Exception` handlers catches it: it returns straight to `pre_request_refusal` with
    nothing fetched, retained or written (`RetainingFetch` retains only after its fetch
    returns)."""


def _stop_at_first_fetch(url: str) -> object:
    raise _StoppedAtFirstFetch


def pre_request_refusal(run_inputs: dict) -> dict | None:
    """P31-CR-02: the run's own network-free checks, run before anything is consumed.

    `assess` runs over `run_inputs` with a fetch that stops the run at its first call, so exactly
    the code `run_live_assessment` runs before its first GET runs here, in its own order: the
    start clock, `live_target_contract_errors`, the run root's availability,
    `resolve_head_commit`, `require_approved_profile`, the acquisition-path constructor and the EMS
    applicability resolution. No function of the run is re-implemented or imported here.

    Returns `None` when every check passed (the run reached its first fetch), and otherwise the
    run's own result for the refusal it reached, no fetch having been made.

    P31R2-WR-01: the inputs are `run_inputs` with only `fetch` and `run_root` replaced. The run
    root is a scratch directory, freshly made by `tempfile.TemporaryDirectory` in the directory
    Python's `tempfile` resolves (TMPDIR, TEMP or TMP, then the platform defaults, and the
    current directory as a last resort), so a refusal the run reports with a governed package
    leaves that package there and never in the real run directory. Its removal afterwards is best
    effort: a cleanup failure is ignored, never masking the result, and the directory may then be
    left behind. P31R3-IN-01: an `OSError` while making it is `RunInputRefusedError` naming its
    type, raised before any record.

    `main`'s step 3 has already refused an existing run directory; if
    `run_inputs["run_root"]` exists again by now, the scratch root is made non-empty, so the
    run's own run-root check refuses here (`RUN_ROOT_NOT_EMPTY`, nothing written)."""
    real_run_root = Path(run_inputs["run_root"])
    try:
        scratch_directory = tempfile.TemporaryDirectory(
            prefix="demo1b-pre-check-", ignore_cleanup_errors=True
        )
    except OSError as exc:
        # P31R3-IN-01: the scratch root could not be made. Before any record, so classified.
        raise RunInputRefusedError(type(exc).__name__) from exc
    with scratch_directory as scratch:
        scratch_run_root = Path(scratch)
        if real_run_root.exists() or real_run_root.is_symlink():
            (scratch_run_root / "run-directory-present").write_bytes(b"")
        try:
            result = assess(
                {**run_inputs, "run_root": scratch_run_root, "fetch": _stop_at_first_fetch}
            )
        except _StoppedAtFirstFetch:
            return None
    return result


# ---------------------------------------------------------------------------------------------
# The command (D31-03): no arguments, no mode
# ---------------------------------------------------------------------------------------------


def _display_path(path: Path) -> str:
    """Repo-relative POSIX when `path` is inside this repository; absolute POSIX otherwise."""
    try:
        return path.relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def _emit(lines: list[str]) -> None:
    """The module's one `print`: the report and refusal lines, and nothing else."""
    for line in lines:
        print(line)


def _record_line(*, written_by_this_run: bool = False) -> str:
    """`(written)` only when this run wrote the record (P31-IN-03); a record some other start
    wrote is reported as present, not as written."""
    if written_by_this_run:
        state = "written"
    elif CONSUMPTION_RECORD_PATH.exists() or CONSUMPTION_RECORD_PATH.is_symlink():
        state = "present, not written by this run"
    else:
        state = "not written"
    return f"consumption_record: {_display_path(CONSUMPTION_RECORD_PATH)} ({state})"


def _refused(code: str, exit_code: int, *, detail: str | None = None) -> int:
    """The refusal lines; a `detail:` line only when `detail` is given (exit 25, P31R2-IN-01)."""
    detail_lines = [] if detail is None else [f"detail: {detail}"]
    _emit([f"refusal: {code}", *detail_lines, f"exit_code: {exit_code}", _record_line()])
    return exit_code


def _token_is_well_formed(token: object) -> bool:
    """The transport's own token rule (`demo1b_github_transport._require_valid_token`): a
    non-empty `str` of printable ASCII `!`..`~`, no whitespace. Mirrored rather than imported, so
    the pinned import row does not widen by a private name;
    tests/test_demo1b_run.py::test_the_entry_token_rule_is_the_transport_token_rule runs both over
    the same inputs. Returns a bool only: the token is never echoed (P31-CR-01)."""
    return isinstance(token, str) and bool(token) and all("!" <= ch <= "~" for ch in token)


def _consumption_exit_code(code: str) -> int:
    if code == AUTHORIZATION_EXPIRED:
        return EXIT_AUTHORIZATION_EXPIRED
    if code == CONSUMPTION_RECORD_ALREADY_EXISTS:
        return EXIT_AUTHORIZATION_CONSUMED
    return EXIT_CONSUMPTION_RECORD_FAILED


def main() -> int:
    """The one DEMO-1B run. Every entry check (steps 1-6) comes before any record or request;
    once the record is written it stays, whatever exit code the run then returns (ONERUN-03).

    The run's own pre-request checks (the start clock through the EMS applicability resolution)
    run once at the first-request point, before its record. At the before-any-request point they
    run twice: once in `pre_request_refusal`, before the record (step 7), and once more inside
    the run, after it (step 8). A change, or a transient git or filesystem failure, between those
    two executions refuses after the record with no request made, and the authorization is
    consumed (P31R2-CR-01, disclosed;
    tests/test_demo1b_run.py::test_a_check_failing_only_in_the_run_consumes_with_no_request
    documents it)."""
    # 1. The authorization is neither expired (v4.1 closed) nor already consumed.
    try:
        require_authorization_unconsumed(
            record_path=CONSUMPTION_RECORD_PATH,
            close_marker_path=V41_CLOSE_MARKER_PATH,
            archived_close_marker_paths=(V41_ARCHIVED_CLOSE_MARKER_PATH,),
        )
    except ConsumptionRefusedError as exc:
        return _refused(exc.code, _consumption_exit_code(exc.code))
    # 2. The go/no-go ruling has selected a started point.
    if STARTED_POINT not in STARTED_POINTS:
        return _refused(STARTED_POINT_NOT_RULED, EXIT_STARTED_POINT_NOT_RULED)
    # 3. The run directory does not exist yet.
    if RUN_DIRECTORY.exists() or RUN_DIRECTORY.is_symlink():
        return _refused(RUN_DIRECTORY_PRESENT, EXIT_RUN_DIRECTORY_PRESENT)
    # 4. The one credential read (D31-03, P30-H13): never printed, logged or written.
    token = os.environ.get(demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME)
    if not token:
        return _refused(CREDENTIAL_ABSENT, EXIT_CREDENTIAL_ABSENT)

    def token_provider() -> str:
        return token

    # P31-CR-01: the token the transport will send passes the transport's own rule now, before
    # anything is consumed; otherwise the first request's own check would refuse it only after the
    # record is written, and the one-run authorization would be spent with no request sent.
    if not _token_is_well_formed(token_provider()):
        return _refused(CREDENTIAL_MALFORMED, EXIT_CREDENTIAL_MALFORMED)
    # 5. The transport; at the first-request point the record is written just before request 1.
    fetch = demo1b_github_transport.make_fetch(token_provider=token_provider, clock=utc_clock)
    first_request_refusals: list[ConsumptionRefusedError] = []
    record_written: list[bool] = []
    if STARTED_POINT == STARTED_AT_FIRST_REQUEST:
        fetch = consuming_fetch(
            fetch,
            record_path=CONSUMPTION_RECORD_PATH,
            close_marker_path=V41_CLOSE_MARKER_PATH,
            clock=utc_clock,
            archived_close_marker_paths=(V41_ARCHIVED_CLOSE_MARKER_PATH,),
            on_recorded=lambda: record_written.append(True),
        )
        fetch = _stopping_on_refusal(fetch, first_request_refusals)
    # 6. The pinned inputs: the frozen contract and the gated profile.
    try:
        run_inputs = build_run_inputs(fetch=fetch, clock=utc_clock, run_root=RUN_DIRECTORY)
    except RunInputRefusedError as exc:
        # P31R2-IN-01: the detail is a fixed sentence, an exception type name, or a type name
        # and a gate's refusal code -- never a message. It is printed only when it does not
        # contain the token, which `build_run_inputs` is never given.
        detail = exc.detail if token not in exc.detail else None
        return _refused(exc.code, EXIT_RUN_INPUT_REFUSED, detail=detail)
    # 7. At the before-any-request point, the run's own pre-request checks run first (P31-CR-02),
    # and the record is written now, only once they have passed. A refusal there is reported
    # exactly as the run reports it, with nothing consumed. (At the first-request point those
    # checks already precede the record, which is written inside the first fetch.) At this point
    # the run runs the same checks again after the record; a check that fails only then refuses
    # with the record written and no request made (P31R2-CR-01, disclosed in the docstring).
    result: dict | None = None
    if STARTED_POINT == STARTED_BEFORE_ANY_REQUEST:
        try:
            result = pre_request_refusal(run_inputs)
        except RunInputRefusedError as exc:
            # P31R3-IN-01: the pre-check's scratch root could not be made; nothing is consumed.
            # The detail is an exception type name, dropped as at step 6 if it holds the token.
            pre_check_detail = None if token in exc.detail else exc.detail
            return _refused(exc.code, EXIT_RUN_INPUT_REFUSED, detail=pre_check_detail)
    # P31R2-WR-01: a package from a pre-check refusal was left in the scratch run root, which is
    # removed, so the report names no package for it.
    refused_in_pre_check = result is not None
    if STARTED_POINT == STARTED_BEFORE_ANY_REQUEST and result is None:
        try:
            consume_before_any_request(
                record_path=CONSUMPTION_RECORD_PATH,
                close_marker_path=V41_CLOSE_MARKER_PATH,
                clock=utc_clock,
                archived_close_marker_paths=(V41_ARCHIVED_CLOSE_MARKER_PATH,),
            )
        except ConsumptionRefusedError as exc:
            return _refused(exc.code, _consumption_exit_code(exc.code))
        record_written.append(True)
    # 8. The run, unless a pre-request check already refused it. An unclassified exception
    # propagates.
    # At the first-request point a refused record (it exists, v4.1 closed, or the write failed)
    # stops the run before request 1 and is reported with its own exit code (P31-WR-01).
    if result is None:
        try:
            result = assess(run_inputs)
        except _FirstRequestRefused:
            refusal = first_request_refusals[-1]
            return _refused(refusal.code, _consumption_exit_code(refusal.code))
    # 9. The report.
    written = bool(result["written"]) and not refused_in_pre_check
    package = RUN_DIRECTORY / "package.json"
    _emit(
        [
            f"exit_code: {result['exit_code']}",
            f"package: {_display_path(package) if written else 'none'}",
            f"package_sha256: {(result['package_sha256'] or 'none') if written else 'none'}",
            _record_line(written_by_this_run=bool(record_written)),
        ]
    )
    # 10.
    return result["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
