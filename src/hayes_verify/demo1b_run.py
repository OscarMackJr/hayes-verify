"""The one no-argument DEMO-1B run entry (D31-03) and the one-run consumption record.

This module is the single entry the developer starts for the one DEMO-1B run the v4.1 Scope
amendment permits. From 31-02 it is also the only demo1b module that reads the environment (for
the one credential variable the transport names) and the only one that prints. At 31-01 it holds
ONERUN-03's machinery only:

- `CONSUMPTION_RECORD_PATH` (`.planning/v4.1-DEMO1B-CONSUMPTION.json`, D31-01): the dated record
  that the single-use authorization was consumed. It is published exclusively (`tempfile.mkstemp`
  O_CREAT|O_EXCL, fsync, `os.link`) and never overwritten; a start is refused whenever it exists,
  committed or not.
- `V41_CLOSE_MARKER_PATH` (`.planning/v4.1-MILESTONE-AUDIT.md`, D31-02): once the v4.1 close
  writes it, every start is refused. No clock and no network are involved.
- The two candidate "started" points (D31-01, "Not decided here"), each its own function:
  `consume_before_any_request` (the record is written before any request is made) and
  `consuming_fetch` (the record is written immediately before the first request). `STARTED_POINT`
  stays `None` until the developer's go/no-go ruling selects one.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_consumption_record.py tests/test_demo1b_run.py
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Final

from hayes_verify import demo1b_github_transport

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

STARTED_BEFORE_ANY_REQUEST: Final[str] = "BEFORE_ANY_REQUEST"
STARTED_AT_FIRST_REQUEST: Final[str] = "AT_FIRST_REQUEST"
STARTED_POINTS: Final[tuple[str, ...]] = (STARTED_BEFORE_ANY_REQUEST, STARTED_AT_FIRST_REQUEST)

# The one line the go/no-go ruling sets (31-06 Task 1), pinned by
# tests/test_demo1b_go_no_go_gate_record.py::test_the_started_point_is_the_ruled_value.
STARTED_POINT: Final[str | None] = None

AUTHORIZATION_EXPIRED: Final[str] = "AUTHORIZATION_EXPIRED"
CONSUMPTION_RECORD_ALREADY_EXISTS: Final[str] = "CONSUMPTION_RECORD_ALREADY_EXISTS"
CONSUMPTION_RECORD_WRITE_FAILED: Final[str] = "CONSUMPTION_RECORD_WRITE_FAILED"
CONSUMPTION_INSTANT_INVALID: Final[str] = "CONSUMPTION_INSTANT_INVALID"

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


def require_authorization_unconsumed(*, record_path: Path, close_marker_path: Path) -> None:
    """Refuse a start after v4.1 closes (checked first), then a start once a record exists."""
    if close_marker_path.exists() or close_marker_path.is_symlink():
        raise ConsumptionRefusedError(
            AUTHORIZATION_EXPIRED, detail=f"the v4.1 close marker exists: {close_marker_path.name}"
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
    *, record_path: Path, close_marker_path: Path, clock: Callable[[], str]
) -> None:
    """Started point A: the record is written before any request is made."""
    require_authorization_unconsumed(record_path=record_path, close_marker_path=close_marker_path)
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
) -> Callable[[str], object]:
    """Started point B: a fetch that writes the record immediately before its first request.

    On the first call only, the start is checked and the record written; then the call is
    delegated. Later calls only delegate. A refused check or write re-raises and never delegates,
    and a later call tries again rather than delegating without a record.
    """
    recorded: list[bool] = []

    def _consuming(url: str) -> object:
        if not recorded:
            require_authorization_unconsumed(
                record_path=record_path, close_marker_path=close_marker_path
            )
            write_consumption_record(
                consumption_record(started_point=STARTED_AT_FIRST_REQUEST, started_at_utc=clock()),
                record_path=record_path,
            )
            recorded.append(True)
        return fetch(url)

    return _consuming
