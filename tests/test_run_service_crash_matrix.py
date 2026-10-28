"""Phase 44 plan 08, the crash matrix: the crash seam, the 24-row table and its completeness test.

What this proves.
* D44-15 / R44-07 / SC5 (completeness half): `ROWS` holds exactly one row per side of every
  exclusive publish a clean run makes (eleven) plus the refused-request journal publish (R44-07),
  24 rows. The required set is derived from a clean run and a refused request through a recording
  seam over `store._publish_exclusive`, never from the table, so dropping a row, or adding a
  publish without a row, fails `test_every_write_boundary_has_two_rows`; both controls are shown.
* D44-16: the crash is `SimulatedCrash`, a test-only `BaseException` subclass that neither the
  entry's `except Exception` handlers nor any store handler catches. It is raised from a wrapper
  rebound over `store._publish_exclusive` through the `monkeypatch` fixture. The before side
  fabricates only a `.record-crash<N>.tmp` residue beside the record and never calls the real
  publish, whose own `finally` would remove its temporary; the after side publishes, then raises.
* T-44-11b: `ROWS` is a literal tuple of tuples, checked by AST, so the completeness test can never
  pass against a generator of its own.

The in-process fidelity limit, stated plainly: the before side models a hard kill between
`mkstemp` and `os.link` by fabricating the residue such a kill leaves; no real kill is executed
(accepted as T-44-16). What this does not prove yet: the per-row next-invocation outcomes (action,
end state, exit, stopped_at, acquisitions, rebuilds, ledger and journal counts) are asserted row by
row in plan 44-09 over this same table.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_crash_matrix.py
"""

from __future__ import annotations

import ast
import itertools
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest
import test_run_service_entry as entry_tests
from demo3_applicability_seam import seam_applicability_records
from test_run_service_entry import _case, _run
from test_run_service_store import _target_snapshot

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_recovery as recovery

BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
SIDES: Final[tuple[str, str]] = ("before", "after")
# The real publish, taken before any test rebinds the seam.
REAL_PUBLISH: Final[Callable[..., None]] = store._publish_exclusive

# Pre-registered at planning (44-08-PLAN.md): a clean run's eleven publishes in order, then the
# one publish of a refused request `42`.
EXPECTED_BOUNDARIES: Final[list[str]] = [
    "manifest.json",
    "0001-RECEIVED.json",
    "0002-VALIDATED.json",
    "0003-AUTHORIZED.json",
    "RSA-PHASE41-TEST-01.json",
    "0004-CONSUMED.json",
    "0005-ACQUIRING.json",
    "0006-EVALUATING.json",
    "package.json",
    "terminal.json",
    "0007-SEALED.json",
    "000001-SVC_REQUEST_NOT_AN_OBJECT.json",
]

# The crash matrix (44-08-PLAN.md § The crash matrix table), by hand, never generated:
# row, publish name, side, next action, end state, exit, stopped_at, acquisitions (next
# invocation, both invocations), rebuilds, ledger records, journal entries. `-` marks no value.
ROWS: Final[tuple[tuple, ...]] = (
    (1, "manifest.json", "before", "START_FRESH", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (2, "manifest.json", "after", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (3, "0001-RECEIVED.json", "before", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (4, "0001-RECEIVED.json", "after", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (5, "0002-VALIDATED.json", "before", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (6, "0002-VALIDATED.json", "after", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (7, "0003-AUTHORIZED.json", "before", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (8, "0003-AUTHORIZED.json", "after", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (9, "RSA-PHASE41-TEST-01.json", "before", "RESUME", "SEALED", 0, "-", (1, 1), 0, 1, 0),
    (
        10,
        "RSA-PHASE41-TEST-01.json",
        "after",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        11,
        "0004-CONSUMED.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        12,
        "0004-CONSUMED.json",
        "after",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        13,
        "0005-ACQUIRING.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        14,
        "0005-ACQUIRING.json",
        "after",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "ACQUIRING",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        15,
        "0006-EVALUATING.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "ACQUIRING",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        16,
        "0006-EVALUATING.json",
        "after",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "EVALUATING",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        17,
        "package.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (18, "package.json", "after", "VERIFY_PACKAGE_THEN_SEAL", "SEALED", 0, "-", (0, 1), 1, 1, 0),
    (19, "terminal.json", "before", "VERIFY_PACKAGE_THEN_SEAL", "SEALED", 0, "-", (0, 1), 1, 1, 0),
    (20, "terminal.json", "after", "FINISH_SEAL", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (21, "0007-SEALED.json", "before", "FINISH_SEAL", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (22, "0007-SEALED.json", "after", "RETURN_DUPLICATE", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (
        23,
        "000001-SVC_REQUEST_NOT_AN_OBJECT.json",
        "before",
        "JOURNAL_REFUSAL",
        "-",
        32,
        "-",
        (0, 0),
        0,
        0,
        1,
    ),
    (
        24,
        "000001-SVC_REQUEST_NOT_AN_OBJECT.json",
        "after",
        "JOURNAL_REFUSAL",
        "-",
        32,
        "-",
        (0, 0),
        0,
        0,
        2,
    ),
)


# ---------------------------------------------------------------------------------------------
# The crash, the seams and the completeness check
# ---------------------------------------------------------------------------------------------


class SimulatedCrash(BaseException):
    """A test-only hard stop at a write boundary (D44-16). Not an `Exception`, so neither the
    entry's `except Exception` handlers nor any store handler catches it."""


def recording_seam(log: list[str]) -> Callable[..., None]:
    """A wrapper over the real publish that appends each published record's name to `log`."""

    def recording(data: bytes, *, record_path: Path) -> None:
        log.append(record_path.name)
        return REAL_PUBLISH(data, record_path=record_path)

    return recording


def crashing_seam(index: int, side: str, log: list[str]) -> Callable[..., None]:
    """A wrapper that counts publishes from 1 and crashes at publish `index`.

    `before`: write the data to `.record-crash<index>.tmp` beside the record and raise, never
    calling the real publish (its `finally` would remove its own temporary). `after`: publish
    through the real function, then raise. Every other publish passes through.
    """
    assert side in SIDES, side
    counter = itertools.count(1)

    def crashing(data: bytes, *, record_path: Path) -> None:
        number = next(counter)
        log.append(record_path.name)
        if number != index:
            return REAL_PUBLISH(data, record_path=record_path)
        if side == "before":
            (record_path.parent / f".record-crash{index}.tmp").write_bytes(data)
            raise SimulatedCrash(record_path.name)
        REAL_PUBLISH(data, record_path=record_path)
        raise SimulatedCrash(record_path.name)

    return crashing


def observed_boundaries(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The publish names of one clean run, then of one refused request `42`, each in a fresh
    store, under `recording_seam`. The rebinding is left for the caller to undo."""
    log: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(log))
    store_root, repository_root = _case(tmp_path)
    sealed = _run(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED", sealed
    store_root, repository_root = _case(tmp_path)
    refused = _run(store_root, repository_root, request=42)
    assert refused["journal_entry"] == "000001-SVC_REQUEST_NOT_AN_OBJECT.json", refused
    return log


def _row_key(row: tuple) -> tuple[int, str, str]:
    """`(publish index, name, side)`: rows 2i-1 and 2i are the two sides of publish i."""
    return ((row[0] + 1) // 2, row[1], row[2])


def matrix_problems(rows: tuple, observed: list[str]) -> list[str]:
    """Every required `(index, name, side)` the rows lack, then every row key not required."""
    required = {(i, name, side) for i, name in enumerate(observed, 1) for side in SIDES}
    keys = [_row_key(row) for row in rows]
    problems = [f"missing row {i} {name} {side}" for i, name, side in sorted(required - set(keys))]
    problems += [
        f"unexpected row {i} {name} {side}"
        for i, name, side in keys
        if (i, name, side) not in required
    ]
    return problems


# ---------------------------------------------------------------------------------------------
# Completeness (SC5, D44-15, R44-07) and its two controls
# ---------------------------------------------------------------------------------------------


def test_every_write_boundary_has_two_rows(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    observed = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_BOUNDARIES
    assert len(ROWS) == 24
    assert matrix_problems(ROWS, observed) == []


def test_the_completeness_check_fires_when_a_row_is_dropped() -> None:
    assert matrix_problems(ROWS, EXPECTED_BOUNDARIES) == []
    for position, row in enumerate(ROWS):
        dropped = ROWS[:position] + ROWS[position + 1 :]
        index, name, side = _row_key(row)
        assert matrix_problems(dropped, EXPECTED_BOUNDARIES) == [
            f"missing row {index} {name} {side}"
        ], row


def test_the_completeness_check_fires_when_a_publish_is_added(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    original = store.publish_package

    def publish_with_phantom(
        data: bytes, *, run_id: str, store_root: Path, repository_root: Path
    ) -> str:
        name = original(data, run_id=run_id, store_root=store_root, repository_root=repository_root)
        phantom = Path(store_root) / "runs" / run_id / "phantom.json"
        store._publish_exclusive(b"{}\n", record_path=phantom)
        return name

    monkeypatch.setattr(store, "publish_package", publish_with_phantom)
    observed = observed_boundaries(tmp_path, monkeypatch)
    assert len(observed) == 13
    assert observed[9] == "phantom.json"
    problems = matrix_problems(ROWS, observed)
    assert "missing row 10 phantom.json before" in problems, problems
    assert "missing row 10 phantom.json after" in problems, problems
    monkeypatch.undo()

    restored = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert restored == EXPECTED_BOUNDARIES
    assert matrix_problems(ROWS, restored) == []


# ---------------------------------------------------------------------------------------------
# The crash seam and the table's own shape
# ---------------------------------------------------------------------------------------------


def _temporaries(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob(".record-*"))


def test_the_crash_seam_leaves_only_a_temporary_on_the_before_side(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Row 1: publish 1 (`manifest.json`), before side.
    log: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(1, "before", log))
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(SimulatedCrash):
        _run(store_root, repository_root)
    monkeypatch.undo()
    run_directory = store_root / "runs" / BASELINE_RUN_ID
    assert log == ["manifest.json"]
    assert not (run_directory / "manifest.json").exists()
    assert sorted(path.name for path in run_directory.iterdir()) == [".record-crash1.tmp", "events"]
    assert _temporaries(store_root) == [f"runs/{BASELINE_RUN_ID}/.record-crash1.tmp"]

    # Row 8: publish 4 (`0003-AUTHORIZED.json`), after side.
    log = []
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(4, "after", log))
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(SimulatedCrash):
        _run(store_root, repository_root)
    monkeypatch.undo()
    run_directory = store_root / "runs" / BASELINE_RUN_ID
    assert log == [
        "manifest.json",
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
    ]
    assert sorted(path.name for path in (run_directory / "events").iterdir()) == [
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
    ]
    assert _temporaries(store_root) == []


def test_the_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in ROWS] == list(range(1, 25))
    actions = (*recovery.ACTIONS, "JOURNAL_REFUSAL")
    for row in ROWS:
        assert len(row) == 11, row
        number, name, side, action, end_state, exit_code, stopped_at = row[:7]
        acquisitions, rebuilds, ledger, journal = row[7:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert action in actions, row
        assert end_state in ("SEALED", "FAILED", "-"), row
        assert exit_code in (0, 31, 32), row
        assert stopped_at in ("-", "CONSUMED", "ACQUIRING", "EVALUATING"), row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to ROWS holds only tuples and constants -- no call, comprehension,
    # loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "ROWS" for target in node.targets)
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 24
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


# ---------------------------------------------------------------------------------------------
# Each row to its next invocation (IDEM-06, SC5)
# ---------------------------------------------------------------------------------------------
#
# Plan 44-09. Each row of `ROWS` is crashed at its write boundary by `crashing_seam` (D44-16), the
# publish seam is put back, and the ordinary command runs once more (D44-09) under
# `recording_seam`. Acquisitions and rebuilds are counted at the entry's own seams
# `_acquire_document` and `_rebuild_document` (R44-05), by stand-ins that delegate to the
# originals. `row_problems` compares what was observed with the row and with SC5's invariants.
# The T-43-12 and T-43-52 closures run the Phase 43 single-invocation set-ups, then the next
# invocation with the seams put back (D44-17: the Phase 43 tests themselves are not touched).

NEXT_NOW: Final[str] = "2026-10-17T12:00:07Z"
AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
TERMINAL_SHA256: Final[str] = "f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874"
REFUSED_REQUEST: Final[int] = 42
# Row 10 is the first crash after the ledger record is durable (the after side of publish 5,
# `RSA-PHASE41-TEST-01.json`); rows 10-22 must not acquire in the next invocation.
FIRST_ROW_AFTER_LEDGER: Final[int] = 10
# Rows 1-22 open a run; rows 23-24 are the refused request's journal publish (R44-07).
LAST_RUN_ROW: Final[int] = 22
# The originals of the two counted seams, taken before any test rebinds them.
REAL_ACQUIRE: Final[Callable[..., object]] = entry._acquire_document
REAL_REBUILD: Final[Callable[..., object]] = entry._rebuild_document
# Phase 43 helpers, read only (imported through the module, so the import block above only grows).
_checker = entry_tests._checker
_sealed_state = entry_tests._sealed_state
_skip_the_pre_run_applicability_check = entry_tests._skip_the_pre_run_applicability_check
PINNED_RECORDS: Final[dict] = entry_tests.PINNED_RECORDS


def _crash_index(row: tuple) -> int:
    """The publish `crashing_seam` counts to: the row's publish index for rows 1-22, and 1 for
    the journal rows, whose refused request publishes once into a fresh store."""
    return 1 if row[0] > LAST_RUN_ROW else (row[0] + 1) // 2


def _expected(row: tuple) -> dict:
    """The row's columns under the names of an observed dict."""
    _number, _name, _side, action, end_state, exit_code, stopped_at = row[:7]
    (acq_next, acq_total), rebuilds, ledger, journal = row[7:]
    return {
        "action": action,
        "terminal_state": end_state,
        "exit": exit_code,
        "stopped_at": stopped_at,
        "acq_next": acq_next,
        "acq_total": acq_total,
        "reb_next": rebuilds,
        "ledger": ledger,
        "journal": journal,
    }


def row_problems(row: tuple, observed: dict) -> list[str]:
    """Every column of `row` the observation differs on, then every SC5 invariant it breaks:
    at most one ledger record, at most one acquisition over both invocations, none in the next
    invocation once the ledger record was durable (rows 10-22), and for rows 1-22 a run ending
    with its final event and `seal_problems == ()`. Pure; `[]` means the row holds."""
    problems = [
        f"{key}: expected {value!r}, observed {observed.get(key)!r}"
        for key, value in _expected(row).items()
        if observed.get(key) != value
    ]
    ledger = observed.get("ledger")
    if type(ledger) is not int or ledger > 1:
        problems.append(f"SC5 ledger: a second consumption, {ledger!r} ledger records")
    acq_total = observed.get("acq_total")
    if type(acq_total) is not int or acq_total > 1:
        problems.append(f"SC5 acq_total: {acq_total!r} acquisitions over both invocations")
    if FIRST_ROW_AFTER_LEDGER <= row[0] <= LAST_RUN_ROW and observed.get("acq_next") != 0:
        problems.append(
            f"SC5 acq_next: {observed.get('acq_next')!r} acquisitions after the ledger record"
        )
    if row[0] <= LAST_RUN_ROW:
        if observed.get("final_event_last") is not True:
            problems.append("SC5 final_event_last: the run does not end with its final event")
        if observed.get("seal_problems") != ():
            problems.append(f"SC5 seal_problems: {observed.get('seal_problems')!r}")
    return problems


def _counting_seams(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Rebind the acquisition and rebuild seams to stand-ins that count, then delegate."""
    counts = {"acquire": 0, "rebuild": 0}

    def acquiring(**arguments: object) -> object:
        counts["acquire"] += 1
        return REAL_ACQUIRE(**arguments)

    def rebuilding(**arguments: object) -> object:
        counts["rebuild"] += 1
        return REAL_REBUILD(**arguments)

    monkeypatch.setattr(entry, "_acquire_document", acquiring)
    monkeypatch.setattr(entry, "_rebuild_document", rebuilding)
    return counts


def drive_row(row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict:
    """Crash `row` at its boundary in a fresh case, then run the ordinary command once more.

    Returns `observed` (what `row_problems` reads), the residue snapshot taken between the two
    invocations, the next invocation's publish log and envelope, and the roots. The rebindings
    are left for the caller's `monkeypatch.undo()` at the test's end.
    """
    number, _name, side = row[:3]
    journal_row = number > LAST_RUN_ROW
    request = {"request": REFUSED_REQUEST} if journal_row else {}
    counts = _counting_seams(monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(_crash_index(row), side, []))
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(SimulatedCrash):
        _run(store_root, repository_root, **request)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    crashed = dict(counts)
    residue = _target_snapshot(store_root)
    roots = {"store_root": store_root, "repository_root": repository_root}
    if journal_row:
        action = "JOURNAL_REFUSAL"
    else:
        found = entry._on_disk_state(
            run_id=BASELINE_RUN_ID, authorization_id=AUTHORIZATION_ID, **roots
        )
        action = recovery.START_FRESH if found is None else recovery.decide(found["decision"])

    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    envelope = _run(
        store_root,
        repository_root,
        consumed_ids=store.read_consumed_ids(**roots),
        now=NEXT_NOW,
        **request,
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)

    manifest = (store_root / "runs" / BASELINE_RUN_ID / "manifest.json").is_file()
    seal: tuple[str, ...] | None = None
    final_event_last: bool | None = None
    stopped_at = "-"
    if manifest:
        state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
        seal = _checker(state)
        final_event_last = chain.current_state(state["events"]) in lifecycle.FINAL_STATES
        if state["record"] is not None and state["record"]["stopped_at"] is not None:
            stopped_at = state["record"]["stopped_at"]
    observed = {
        "action": action,
        "terminal_state": "-" if envelope["terminal_state"] is None else envelope["terminal_state"],
        "exit": entry.exit_code_of(envelope),
        "stopped_at": stopped_at,
        "acq_next": counts["acquire"] - crashed["acquire"],
        "acq_total": counts["acquire"],
        "reb_next": counts["rebuild"] - crashed["rebuild"],
        "ledger": len(store.read_consumed_ids(**roots)),
        "journal": len(store.read_journal(**roots)),
        "seal_problems": seal,
        "final_event_last": final_event_last,
    }
    return {
        "observed": observed,
        "manifest": manifest,
        "residue": residue,
        "published": published,
        "envelope": envelope,
        "store_root": store_root,
        "repository_root": repository_root,
    }


def _row_id(row: tuple) -> str:
    return f"{row[0]:02d}-{row[1]}-{row[2]}"


@pytest.mark.parametrize("row", ROWS, ids=[_row_id(row) for row in ROWS])
def test_crash_matrix_rows(row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    driven = drive_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert row_problems(row, driven["observed"]) == [], driven["observed"]
    temporaries = [path for path, _data in driven["residue"] if "/.record-" in f"/{path}"]
    if row[2] == "before":
        assert [path.rsplit("/", 1)[-1] for path in temporaries] == [
            f".record-crash{_crash_index(row)}.tmp"
        ]
    else:
        assert temporaries == []
    if 20 <= row[0] <= 22:
        assert driven["envelope"]["terminal_record_sha256"] == TERMINAL_SHA256
    if row[0] == 22:
        assert driven["published"] == []


def test_the_row_check_fires_on_a_planted_divergence(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    [row] = [row for row in ROWS if row[0] == 12]
    true = drive_row(row, tmp_path, monkeypatch)["observed"]
    monkeypatch.undo()
    assert row_problems(row, true) == []
    planted = (
        ("acq_next", 1),
        ("ledger", 2),
        ("final_event_last", False),
        ("action", "RESUME"),
    )
    for column, value in planted:
        problems = row_problems(row, {**true, column: value})
        assert problems != [], column
        assert all(column in problem for problem in problems), (column, problems)


def test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    driven = {row[0]: drive_row(row, tmp_path, monkeypatch) for row in ROWS}
    monkeypatch.undo()
    observed = {number: item["observed"] for number, item in driven.items()}
    assert sorted(observed) == list(range(1, 25))
    assert max(item["ledger"] for item in observed.values()) == 1
    assert max(item["acq_total"] for item in observed.values()) == 1
    assert [
        number
        for number, item in observed.items()
        if number >= FIRST_ROW_AFTER_LEDGER and item["acq_next"] != 0
    ] == []
    with_manifest = [number for number, item in driven.items() if item["manifest"]]
    assert with_manifest == list(range(1, LAST_RUN_ROW + 1))
    assert [
        number
        for number in with_manifest
        if observed[number]["final_event_last"] is not True
        or observed[number]["seal_problems"] != ()
    ] == []


def test_a_stray_temp_is_ignored_and_never_deleted(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    before_rows = [row for row in ROWS if row[2] == "before"]
    assert len(before_rows) == 12
    for row in before_rows:
        driven = drive_row(row, tmp_path, monkeypatch)
        name = f".record-crash{_crash_index(row)}.tmp"
        [(relative, data)] = [
            (path, data) for path, data in driven["residue"] if path.rsplit("/", 1)[-1] == name
        ]
        assert data is not None and data != b"", row[0]
        assert (driven["store_root"] / relative).read_bytes() == data, row[0]
        roots = {"store_root": driven["store_root"], "repository_root": driven["repository_root"]}
        listed = [entry_name for entry_name, _data in store.read_journal(**roots)]
        listed += sorted(store.read_consumed_ids(**roots))
        if row[0] <= LAST_RUN_ROW:
            _manifest_bytes, events = store.read_run(run_id=BASELINE_RUN_ID, **roots)
            listed += [event_name for event_name, _data in events]
        assert listed != [], row[0]
        assert [item for item in listed if ".record-" in item or name in item] == [], row[0]
    monkeypatch.undo()


def test_finish_and_verify_paths_publish_only_missing_files(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    package_path = f"runs/{BASELINE_RUN_ID}/package.json"
    for row in [row for row in ROWS if 18 <= row[0] <= 21]:
        driven = drive_row(row, tmp_path, monkeypatch)
        residue = dict(driven["residue"])
        on_disk = {path.rsplit("/", 1)[-1] for path, data in residue.items() if data is not None}
        assert driven["published"] != [], row[0]
        assert "package.json" not in driven["published"], row[0]
        assert set(driven["published"]).isdisjoint(on_disk), (row[0], driven["published"])
        assert residue[package_path] is not None
        assert (driven["store_root"] / package_path).read_bytes() == residue[package_path]
    monkeypatch.undo()


def test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    real_append = store.append_event
    real_build = fixture_run.build_document
    real_publish_terminal = store.publish_terminal_record
    real_pre_run = entry._pre_run_applicability_refusal

    def refuse_acquiring(**arguments: object) -> str:
        if arguments["entered_state"] == "ACQUIRING":
            raise store.StoreRefusedError("STORE_WRITE_FAILED")
        return real_append(**arguments)

    def raising(**_arguments: object) -> dict:
        raise KeyError("planted uncoded error")

    def refuse_terminal(*_arguments: object, **_keywords: object) -> str:
        raise store.StoreRefusedError("STORE_WRITE_FAILED")

    def mid_run() -> None:
        monkeypatch.setattr(store, "append_event", refuse_acquiring)

    def while_sealing() -> None:
        monkeypatch.setattr(fixture_run, "build_document", raising)
        monkeypatch.setattr(store, "publish_terminal_record", refuse_terminal)
        _skip_the_pre_run_applicability_check(monkeypatch)

    def put_back() -> None:
        monkeypatch.setattr(store, "append_event", real_append)
        monkeypatch.setattr(fixture_run, "build_document", real_build)
        monkeypatch.setattr(store, "publish_terminal_record", real_publish_terminal)
        monkeypatch.setattr(entry, "_pre_run_applicability_refusal", real_pre_run)

    seam_records = {"applicability_records": seam_applicability_records(sorted(PINNED_RECORDS))}
    # set-up, overrides, last event of the unsealed run, then the next invocation's state,
    # reason, stopped_at, exit and ledger count.
    legs = (
        (mid_run, {}, "0004-CONSUMED.json", "FAILED", "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
         "CONSUMED", 31, 1),
        (while_sealing, {}, "0006-EVALUATING.json", "FAILED",
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", "EVALUATING", 31, 1),
        (while_sealing, seam_records, "0003-AUTHORIZED.json", "BLOCKED",
         "SVC_APPLICABILITY_NOT_BOUND", "AUTHORIZED", 30, 0),
    )  # fmt: skip
    for set_up, overrides, last_event, state, reason, stopped_at, exit_code, ledger in legs:
        set_up()
        store_root, repository_root = _case(tmp_path)
        roots = {"store_root": store_root, "repository_root": repository_root}
        first = _run(store_root, repository_root, **overrides)
        put_back()
        assert first["run_id"] == BASELINE_RUN_ID, last_event
        assert first["terminal_state"] is None and first["reason_code"] == "STORE_WRITE_FAILED"
        assert entry.exit_code_of(first) == 33
        unsealed = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
        assert unsealed["names"][-1] == last_event
        assert _checker(unsealed) == ("TERMINAL_RUN_UNSEALED",)

        if overrides:
            # The pre-run check is skipped again for this call only (it is never reached: the
            # existing-run probe answers first).
            _skip_the_pre_run_applicability_check(monkeypatch)
        envelope = _run(
            store_root,
            repository_root,
            consumed_ids=store.read_consumed_ids(**roots),
            **overrides,
        )
        put_back()
        assert envelope["run_id"] == BASELINE_RUN_ID, last_event
        assert envelope["terminal_state"] == state, envelope
        assert envelope["reason_code"] == reason, envelope
        assert entry.exit_code_of(envelope) == exit_code
        sealed = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
        assert _checker(sealed) == ()
        assert sealed["record"]["stopped_at"] == stopped_at
        assert len(store.read_consumed_ids(**roots)) == ledger <= 1
    monkeypatch.undo()


def test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    real_bound = entry._applicability_bound
    real_pre_run = entry._pre_run_applicability_refusal

    def raising(*_arguments: object) -> bool:
        raise KeyError("planted error before consumption")

    counts = _counting_seams(monkeypatch)
    monkeypatch.setattr(entry, "_applicability_bound", raising)
    _skip_the_pre_run_applicability_check(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    roots = {"store_root": store_root, "repository_root": repository_root}
    with pytest.raises(KeyError):
        _run(store_root, repository_root)
    monkeypatch.setattr(entry, "_applicability_bound", real_bound)
    monkeypatch.setattr(entry, "_pre_run_applicability_refusal", real_pre_run)
    stopped = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    assert stopped["names"][-1] == "0003-AUTHORIZED.json"
    assert stopped["terminal"] is None and stopped["package"] is None
    assert store.read_consumed_ids(**roots) == frozenset()
    assert counts["acquire"] == 0

    envelope = _run(store_root, repository_root, consumed_ids=store.read_consumed_ids(**roots))
    assert envelope["run_id"] == BASELINE_RUN_ID
    assert envelope["terminal_state"] == "SEALED", envelope
    assert entry.exit_code_of(envelope) == 0
    assert store.read_consumed_ids(**roots) == frozenset({"RSA-PHASE41-TEST-01"})
    assert counts == {"acquire": 1, "rebuild": 0}
    assert _checker(_sealed_state(store_root, repository_root, BASELINE_RUN_ID)) == ()
    monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# Gap closure 44-12: consumption from the run log and the dispatched action (R44-30, R44-37)
# ---------------------------------------------------------------------------------------------
#
# WR44-04 / R44-30: ledger files are keyed by authorization id, so a ledger count can never
# exceed 1 and cannot show a second consumption. The CONSUMED events in the run log can, so each
# row is also checked from the log, against a second CONSUMED event the real store writes once
# its transition guard is disarmed in memory. IN44-01 / R44-37: the `action` column is predicted
# by `drive_row` from the residue; the entry's own call to `recovery.decide` is now recorded too.

ENTRY_MODULE: Final[str] = "hayes_verify.run_service_entry"
# Rows whose next invocation never reaches `recovery.decide`: START_FRESH (row 1, where
# `_on_disk_state` answers None) and JOURNAL_REFUSAL (rows 23-24, refused at stage 1).
NO_DISPATCH_ROWS: Final[tuple[int, ...]] = (1, 23, 24)


def consumed_event_names(store_root: Path) -> list[str]:
    """The sorted names of every `runs/*/events/*-CONSUMED.json`, from the directory listing.

    It does not go through `store.read_run`, so a log the store would refuse is still counted.
    """
    return sorted(path.name for path in Path(store_root).glob("runs/*/events/*-CONSUMED.json"))


def consumption_problems(store_root: Path) -> list[str]:
    """A second CONSUMED event in the run log, a second run directory, and any ledger record
    whose parsed `run_id` is not `BASELINE_RUN_ID`. `[]` means one consumption at most."""
    problems: list[str] = []
    events = consumed_event_names(store_root)
    if len(events) > 1:
        problems.append(f"second consumption: {len(events)} CONSUMED events")
    runs = Path(store_root) / "runs"
    directories = [path for path in runs.iterdir() if path.is_dir()] if runs.is_dir() else []
    if len(directories) > 1:
        problems.append(f"second run: {len(directories)} run directories")
    for path in sorted((Path(store_root) / "consumed").glob("*.json")):
        document = chain._canonical_document(path.read_bytes())
        run_id = None if document is None else document.get("run_id")
        if run_id != BASELINE_RUN_ID:
            problems.append(f"ledger names another run: {run_id}")
    return problems


def dispatch_recorder(
    monkeypatch: pytest.MonkeyPatch, *, misroute: tuple[str, str] | None = None
) -> list[str]:
    """Rebind `recovery.decide` to a wrapper over the original; returns the record it fills.

    Only a call made from `ENTRY_MODULE` (the entry's `_existing_run`) is recorded. With
    `misroute=(real, planted)`, such a call that returns `real` returns and records `planted`.
    A call from this test module, such as `drive_row`'s prediction, is neither recorded nor
    mis-routed. The rebinding is left for the caller's `monkeypatch.undo()`.
    """
    recorded: list[str] = []
    original = recovery.decide

    def recording(*arguments: object, **keywords: object) -> str:
        action = original(*arguments, **keywords)
        if sys._getframe(1).f_globals.get("__name__") != ENTRY_MODULE:
            return action
        if misroute is not None and action == misroute[0]:
            action = misroute[1]
        recorded.append(action)
        return action

    monkeypatch.setattr(recovery, "decide", recording)
    return recorded


def dispatched_action(row: tuple, recorded: list[str]) -> str:
    """The action the entry dispatched for `row`: none for rows 1 and 23-24, whose column is
    returned as is, and exactly one recorded call for every other row."""
    if row[0] in NO_DISPATCH_ROWS:
        assert recorded == [], (row[0], recorded)
        return row[3]
    assert len(recorded) == 1, (row[0], recorded)
    return recorded[0]


def _crashed_case(
    index: int, side: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict[str, Path]:
    """A fresh case whose clean run is crashed at publish `index` on `side`, with the real
    publish put back; returns the roots."""
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(index, side, []))
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(SimulatedCrash):
        _run(store_root, repository_root)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    return {"store_root": store_root, "repository_root": repository_root}


@pytest.mark.parametrize("row", ROWS, ids=[_row_id(row) for row in ROWS])
def test_each_row_dispatches_its_action_and_consumes_at_most_once(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """IN44-01: the `action` column is predicted by `drive_row` from the residue, so a mis-routed
    dispatch with the same outcome would pass it. Here the action is the one the entry itself
    dispatched. WR44-04: consumption is read from the run log's CONSUMED events, which (unlike
    the ledger, keyed by authorization id) can show a second consumption."""
    recorded = dispatch_recorder(monkeypatch)
    driven = drive_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    store_root = driven["store_root"]
    assert dispatched_action(row, recorded) == row[3], recorded
    assert consumption_problems(store_root) == []
    assert len(consumed_event_names(store_root)) == (1 if row[0] <= LAST_RUN_ROW else 0)
    ledger = sorted(path.name for path in (store_root / "consumed").glob("*.json"))
    if row[0] <= LAST_RUN_ROW:
        assert [path.name for path in (store_root / "runs").iterdir()] == [BASELINE_RUN_ID]
        assert ledger == ["RSA-PHASE41-TEST-01.json"]
    else:
        assert not (store_root / "runs").exists()
        assert ledger == []


def test_the_dispatch_record_fires_on_a_misrouted_action(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    [row] = [row for row in ROWS if row[0] == 12]
    misroute = ("SEAL_FAILED_INTERRUPTED", "VERIFY_PACKAGE_THEN_SEAL")
    recorded = dispatch_recorder(monkeypatch, misroute=misroute)
    driven = drive_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    expected = _expected(row)
    for key in ("terminal_state", "exit", "stopped_at", "action"):
        assert observed[key] == expected[key], (key, observed)
    assert driven["envelope"]["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"
    assert dispatched_action(row, recorded) == "VERIFY_PACKAGE_THEN_SEAL"
    assert dispatched_action(row, recorded) != row[3]

    restored = dispatch_recorder(monkeypatch)
    driven = drive_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert dispatched_action(row, restored) == "SEAL_FAILED_INTERRUPTED" == row[3]
    assert row_problems(row, driven["observed"]) == []


def test_the_consumption_check_fires_on_a_real_second_consumed_event(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Row 12's residue: the clean run crashed after publish 6 (`0004-CONSUMED.json`).
    roots = _crashed_case(6, "after", tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_step_legal", lambda *_arguments: True)
    name = store.append_event(
        run_id=BASELINE_RUN_ID, entered_state="CONSUMED", entered_at_utc=NEXT_NOW, **roots
    )
    assert name == "0005-CONSUMED.json"
    names = consumed_event_names(roots["store_root"])
    assert names == ["0004-CONSUMED.json", "0005-CONSUMED.json"]
    problems = consumption_problems(roots["store_root"])
    assert "second consumption: 2 CONSUMED events" in problems, problems
    # The old measure misses it: the ledger is keyed by authorization id.
    assert len(store.read_consumed_ids(**roots)) == 1
    monkeypatch.undo()

    roots = _crashed_case(6, "after", tmp_path, monkeypatch)
    with pytest.raises(store.StoreRefusedError) as refused:
        store.append_event(
            run_id=BASELINE_RUN_ID, entered_state="CONSUMED", entered_at_utc=NEXT_NOW, **roots
        )
    monkeypatch.undo()
    assert refused.value.code == "STORE_TRANSITION_ILLEGAL"
    assert consumed_event_names(roots["store_root"]) == ["0004-CONSUMED.json"]
    assert consumption_problems(roots["store_root"]) == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-12: BLOCKED-seal and recovery-seal publishes (R44-31)
# ---------------------------------------------------------------------------------------------
#
# WR44-05 / R44-31: `ROWS` is derived from a clean SEALED run and a refused request, so the
# publishes of a BLOCKED seal and of a recovery seal had no rows. Two recovery paths each start
# from a real crash of the clean run, then run one recovery invocation at `NEXT_NOW`: `drift`
# (row 2's residue, a changed Hayes commit: RESUME appends the accept events, then seals BLOCKED)
# and `interrupted` (row 10's residue: SEAL_FAILED_INTERRUPTED appends CONSUMED, then seals
# FAILED). `RECOVERY_ROWS` crashes that recovery invocation at each side of each of its publishes
# and runs a third invocation at `THIRD_NOW`. The required set is derived from the two paths'
# observed publishes, never from the table.

OTHER_HAYES_COMMIT: Final[str] = "0123456789abcdef0123456789abcdef01234567"
THIRD_NOW: Final[str] = "2026-10-17T12:00:09Z"
# path: (clean-run publish index, side, overrides of every later invocation).
RECOVERY_PATHS: Final[dict[str, tuple[int, str, dict[str, str]]]] = {
    "drift": (1, "after", {"hayes_code_commit": OTHER_HAYES_COMMIT}),
    "interrupted": (5, "after", {}),
}
FIRST_RECOVERY_ROW: Final[dict[str, int]] = {"drift": 25, "interrupted": 35}
# Pre-registered at planning (44-12-PLAN.md): each path's recovery-invocation publishes in order.
EXPECTED_RECOVERY_BOUNDARIES: Final[dict[str, list[str]]] = {
    "drift": [
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "terminal.json",
        "0004-BLOCKED.json",
    ],
    "interrupted": ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
}
# path: the recovery invocation's terminal state, reason, exit and the terminal record's cause.
RECOVERY_ENVELOPES: Final[dict[str, tuple[str, str, int, str | None]]] = {
    "drift": ("BLOCKED", "SVC_RESUME_INPUT_CHANGED", 30, "HAYES_CODE_COMMIT"),
    "interrupted": ("FAILED", "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", 31, None),
}

# By hand, never generated: row, path, publish name, side, third-invocation action, end state,
# exit, stopped_at, acquisitions (third invocation, all invocations), rebuilds, ledger records,
# journal entries.
RECOVERY_ROWS: Final[tuple[tuple, ...]] = (
    (
        25,
        "drift",
        "0001-RECEIVED.json",
        "before",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        26,
        "drift",
        "0001-RECEIVED.json",
        "after",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        27,
        "drift",
        "0002-VALIDATED.json",
        "before",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        28,
        "drift",
        "0002-VALIDATED.json",
        "after",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        29,
        "drift",
        "0003-AUTHORIZED.json",
        "before",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        30,
        "drift",
        "0003-AUTHORIZED.json",
        "after",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        31,
        "drift",
        "terminal.json",
        "before",
        "RESUME",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        32,
        "drift",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        33,
        "drift",
        "0004-BLOCKED.json",
        "before",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        34,
        "drift",
        "0004-BLOCKED.json",
        "after",
        "RETURN_DUPLICATE",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        0,
        0,
    ),
    (
        35,
        "interrupted",
        "0004-CONSUMED.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        36,
        "interrupted",
        "0004-CONSUMED.json",
        "after",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        37,
        "interrupted",
        "terminal.json",
        "before",
        "SEAL_FAILED_INTERRUPTED",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        38,
        "interrupted",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        39,
        "interrupted",
        "0005-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        40,
        "interrupted",
        "0005-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "CONSUMED",
        (0, 0),
        0,
        1,
        0,
    ),
)


def _start(path: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, Path]:
    """A fresh case crashed at the recovery path's clean-run boundary, the real publish put back."""
    index, side, _overrides = RECOVERY_PATHS[path]
    return _crashed_case(index, side, tmp_path, monkeypatch)


def observed_recovery_boundaries(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict[str, list[str]]:
    """Each path's recovery-invocation publish names under `recording_seam`, each from a fresh
    start; the invocation's envelope and cause are asserted. The rebindings are left for the
    caller's `monkeypatch.undo()`."""
    observed: dict[str, list[str]] = {}
    for path, (_index, _side, overrides) in RECOVERY_PATHS.items():
        roots = _start(path, tmp_path, monkeypatch)
        log: list[str] = []
        monkeypatch.setattr(store, "_publish_exclusive", recording_seam(log))
        envelope = _run(
            roots["store_root"],
            roots["repository_root"],
            consumed_ids=store.read_consumed_ids(**roots),
            now=NEXT_NOW,
            **overrides,
        )
        monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
        state, reason, exit_code, cause = RECOVERY_ENVELOPES[path]
        assert envelope["terminal_state"] == state, envelope
        assert envelope["reason_code"] == reason, envelope
        assert entry.exit_code_of(envelope) == exit_code, envelope
        sealed = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
        assert sealed["record"]["cause_code"] == cause, sealed["record"]
        observed[path] = log
    return observed


def _recovery_key(row: tuple) -> tuple[str, int, str, str]:
    """`(path, publish index, name, side)`: the two sides of a path's publish i are its rows
    `FIRST_RECOVERY_ROW[path] + 2(i - 1)` and the one after."""
    path = row[1]
    return (path, (row[0] - FIRST_RECOVERY_ROW[path]) // 2 + 1, row[2], row[3])


def recovery_matrix_problems(rows: tuple, observed: dict[str, list[str]]) -> list[str]:
    """Every required `(path, index, name, side)` the rows lack, then every row key not required."""
    required = {
        (path, i, name, side)
        for path, names in observed.items()
        for i, name in enumerate(names, 1)
        for side in SIDES
    }
    keys = [_recovery_key(row) for row in rows]
    problems = [
        f"missing row {path} {i} {name} {side}"
        for path, i, name, side in sorted(required - set(keys))
    ]
    problems += [
        f"unexpected row {path} {i} {name} {side}"
        for path, i, name, side in keys
        if (path, i, name, side) not in required
    ]
    return problems


def drive_recovery_row(row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict:
    """Start the row's path, crash its recovery invocation at the row's boundary, then run the
    ordinary command a third time at `THIRD_NOW`. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
    number, path, _name, side = row[:4]
    index = (number - FIRST_RECOVERY_ROW[path]) // 2 + 1
    overrides = RECOVERY_PATHS[path][2]
    counts = _counting_seams(monkeypatch)
    roots = _start(path, tmp_path, monkeypatch)
    store_root, repository_root = roots["store_root"], roots["repository_root"]
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(index, side, []))
    with pytest.raises(SimulatedCrash):
        _run(
            store_root,
            repository_root,
            consumed_ids=store.read_consumed_ids(**roots),
            now=NEXT_NOW,
            **overrides,
        )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    crashed = dict(counts)
    residue = _target_snapshot(store_root)

    recorded = dispatch_recorder(monkeypatch)
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    envelope = _run(
        store_root,
        repository_root,
        consumed_ids=store.read_consumed_ids(**roots),
        now=THIRD_NOW,
        **overrides,
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)

    state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    record = state["record"]
    stopped_at = "-" if record is None or record["stopped_at"] is None else record["stopped_at"]
    observed = {
        "action": dispatched_action(row, recorded),
        "terminal_state": "-" if envelope["terminal_state"] is None else envelope["terminal_state"],
        "exit": entry.exit_code_of(envelope),
        "stopped_at": stopped_at,
        "acq_next": counts["acquire"] - crashed["acquire"],
        "acq_total": counts["acquire"],
        "reb_next": counts["rebuild"] - crashed["rebuild"],
        "ledger": len(store.read_consumed_ids(**roots)),
        "journal": len(store.read_journal(**roots)),
        "seal_problems": _checker(state),
        "final_event_last": chain.current_state(state["events"]) in lifecycle.FINAL_STATES,
        "consumption_problems": consumption_problems(store_root),
        "consumed_events": consumed_event_names(store_root),
    }
    return {
        "observed": observed,
        "residue": residue,
        "published": published,
        "envelope": envelope,
        "index": index,
    }


def recovery_row_problems(row: tuple, observed: dict) -> list[str]:
    """Every column of `row` the observation differs on, then every SC5 invariant it breaks: at
    most one ledger record, at most one acquisition over all invocations, none in the third, a
    run ending with its final event, `seal_problems == ()` and no consumption problem."""
    _number, _path, _name, _side, action, end_state, exit_code, stopped_at = row[:8]
    (acq_next, acq_total), rebuilds, ledger, journal = row[8:]
    expected = {
        "action": action,
        "terminal_state": end_state,
        "exit": exit_code,
        "stopped_at": stopped_at,
        "acq_next": acq_next,
        "acq_total": acq_total,
        "reb_next": rebuilds,
        "ledger": ledger,
        "journal": journal,
    }
    problems = [
        f"{key}: expected {value!r}, observed {observed.get(key)!r}"
        for key, value in expected.items()
        if observed.get(key) != value
    ]
    if type(observed.get("ledger")) is not int or observed["ledger"] > 1:
        problems.append(f"SC5 ledger: {observed.get('ledger')!r} ledger records")
    if type(observed.get("acq_total")) is not int or observed["acq_total"] > 1:
        problems.append(f"SC5 acq_total: {observed.get('acq_total')!r} acquisitions")
    if observed.get("acq_next") != 0:
        problems.append(f"SC5 acq_next: {observed.get('acq_next')!r} acquisitions in recovery")
    if observed.get("final_event_last") is not True:
        problems.append("SC5 final_event_last: the run does not end with its final event")
    if observed.get("seal_problems") != ():
        problems.append(f"SC5 seal_problems: {observed.get('seal_problems')!r}")
    if observed.get("consumption_problems") != []:
        problems.append(f"SC5 consumption: {observed.get('consumption_problems')!r}")
    return problems


def test_every_recovery_write_boundary_has_two_rows(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_RECOVERY_BOUNDARIES
    assert len(RECOVERY_ROWS) == 16
    assert recovery_matrix_problems(RECOVERY_ROWS, observed) == []


def test_the_recovery_completeness_check_fires_when_a_row_is_dropped() -> None:
    assert recovery_matrix_problems(RECOVERY_ROWS, EXPECTED_RECOVERY_BOUNDARIES) == []
    for position, row in enumerate(RECOVERY_ROWS):
        dropped = RECOVERY_ROWS[:position] + RECOVERY_ROWS[position + 1 :]
        path, index, name, side = _recovery_key(row)
        assert recovery_matrix_problems(dropped, EXPECTED_RECOVERY_BOUNDARIES) == [
            f"missing row {path} {index} {name} {side}"
        ], row


def test_the_recovery_completeness_check_fires_when_a_publish_is_added(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    original = store.publish_terminal_record

    def publish_with_phantom(
        data: bytes, *, run_id: str, store_root: Path, repository_root: Path
    ) -> str:
        name = original(data, run_id=run_id, store_root=store_root, repository_root=repository_root)
        phantom = Path(store_root) / "runs" / run_id / "phantom.json"
        store._publish_exclusive(b"{}\n", record_path=phantom)
        return name

    monkeypatch.setattr(store, "publish_terminal_record", publish_with_phantom)
    observed = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed["drift"][4] == "phantom.json"
    assert observed["interrupted"][2] == "phantom.json"
    problems = recovery_matrix_problems(RECOVERY_ROWS, observed)
    for missing in (
        "missing row drift 5 phantom.json before",
        "missing row drift 5 phantom.json after",
        "missing row interrupted 3 phantom.json before",
        "missing row interrupted 3 phantom.json after",
    ):
        assert missing in problems, problems

    restored = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert restored == EXPECTED_RECOVERY_BOUNDARIES
    assert recovery_matrix_problems(RECOVERY_ROWS, restored) == []


def test_the_recovery_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in RECOVERY_ROWS] == list(range(25, 41))
    for row in RECOVERY_ROWS:
        assert len(row) == 12, row
        number, path, name, side, action, end_state, exit_code, stopped_at = row[:8]
        acquisitions, rebuilds, ledger, journal = row[8:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert path in RECOVERY_PATHS, row
        assert action in recovery.ACTIONS, row
        assert end_state in ("BLOCKED", "FAILED"), row
        assert exit_code in (30, 31), row
        assert stopped_at in ("AUTHORIZED", "CONSUMED"), row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to RECOVERY_ROWS holds only tuples and constants -- no call,
    # comprehension, loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "RECOVERY_ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "RECOVERY_ROWS" for target in node.targets
        )
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 16
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


def _recovery_row_id(row: tuple) -> str:
    return f"{row[0]:02d}-{row[1]}-{row[2]}-{row[3]}"


@pytest.mark.parametrize("row", RECOVERY_ROWS, ids=[_recovery_row_id(row) for row in RECOVERY_ROWS])
def test_recovery_matrix_rows(row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    driven = drive_recovery_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    assert recovery_row_problems(row, observed) == [], observed
    assert len(observed["consumed_events"]) == (0 if row[1] == "drift" else 1), observed
    if row[0] in (34, 40):
        assert driven["published"] == []
    temporaries = [path for path, _data in driven["residue"] if "/.record-" in f"/{path}"]
    if row[3] == "before":
        assert [path.rsplit("/", 1)[-1] for path in temporaries] == [
            f".record-crash{driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-14: the VERIFY_PACKAGE_THEN_SEAL recovery seal's publishes (R44-47)
# ---------------------------------------------------------------------------------------------
#
# GR44-01 / R44-47: VERIFY_PACKAGE_THEN_SEAL is the one recovery path that writes SEALED (rule
# R6), and no row covered its publishes. It starts from row 18's residue: the clean run crashed
# after publish 9 (`package.json`), so one recovery invocation at `NEXT_NOW` re-verifies the
# durable package and seals. `VERIFY_ROWS` crashes that invocation at each side of each of its
# publishes and runs a third invocation at `THIRD_NOW`. The required set is derived from the
# seal's observed publishes, never from the table. R44-47 does not rule on the other T-44-53c
# paths (the input-check, resume-authorization and ledger-race BLOCKED seals and
# SEAL_BLOCKED_SPENT); they have not been ruled and are not covered here.

# The clean-run publish index and side the VERIFY path starts from (row 18's residue).
VERIFY_START: Final[tuple[int, str]] = (9, "after")
FIRST_VERIFY_ROW: Final[int] = 41
# Pre-registered at planning (44-14-PLAN.md): the VERIFY seal's publishes, in order.
EXPECTED_VERIFY_BOUNDARIES: Final[list[str]] = ["terminal.json", "0007-SEALED.json"]
VERIFY_TERMINAL_SHA256: Final[str] = (
    "b9acca0f650a588165ae8aa450d4ce19e3fdc891ca9b7f3a369f0120b5d493cc"
)
# Row 41's third invocation seals afresh at `THIRD_NOW`.
VERIFY_RESEALED_SHA256: Final[str] = (
    "b7be6df0d8f4c5ab5d6294babd4d31e4fdc5d9ab83bfabcb1339ab042b0b3d21"
)
VERIFY_PACKAGE_SHA256: Final[str] = (
    "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
)
# Row: the third invocation's publishes, in order.
VERIFY_THIRD_PUBLISHES: Final[dict[int, list[str]]] = {
    41: ["terminal.json", "0007-SEALED.json"],
    42: ["0007-SEALED.json"],
    43: ["0007-SEALED.json"],
    44: [],
}

# By hand, never generated, in `RECOVERY_ROWS`'s columns: row, path, publish name, side,
# third-invocation action, end state, exit, stopped_at, acquisitions (third invocation, all
# invocations), rebuilds (third invocation), ledger records, journal entries.
VERIFY_ROWS: Final[tuple[tuple, ...]] = (
    (
        41,
        "verify",
        "terminal.json",
        "before",
        "VERIFY_PACKAGE_THEN_SEAL",
        "SEALED",
        0,
        "-",
        (0, 1),
        1,
        1,
        0,
    ),
    (
        42,
        "verify",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "SEALED",
        0,
        "-",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        43,
        "verify",
        "0007-SEALED.json",
        "before",
        "FINISH_SEAL",
        "SEALED",
        0,
        "-",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        44,
        "verify",
        "0007-SEALED.json",
        "after",
        "RETURN_DUPLICATE",
        "SEALED",
        0,
        "-",
        (0, 1),
        0,
        1,
        0,
    ),
)


def observed_verify_boundaries(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The VERIFY seal's publish names under `recording_seam`, from a fresh start at row 18's
    residue; the invocation's envelope, digests and terminal-record cause are asserted. The
    rebindings are left for the caller's `monkeypatch.undo()`."""
    roots = _crashed_case(*VERIFY_START, tmp_path, monkeypatch)
    log: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(log))
    envelope = _run(
        roots["store_root"],
        roots["repository_root"],
        consumed_ids=store.read_consumed_ids(**roots),
        now=NEXT_NOW,
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["reason_code"] is None, envelope
    assert entry.exit_code_of(envelope) == 0, envelope
    assert envelope["terminal_record_sha256"] == VERIFY_TERMINAL_SHA256, envelope
    assert envelope["package_sha256"] == VERIFY_PACKAGE_SHA256, envelope
    sealed = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
    assert sealed["record"]["cause_code"] is None, sealed["record"]
    return log


def _verify_key(row: tuple) -> tuple[int, str, str]:
    """`(publish index, name, side)`: the two sides of the VERIFY seal's publish i are rows
    `FIRST_VERIFY_ROW + 2(i - 1)` and the one after."""
    return ((row[0] - FIRST_VERIFY_ROW) // 2 + 1, row[2], row[3])


def verify_matrix_problems(rows: tuple, observed: list[str]) -> list[str]:
    """Every required `(index, name, side)` the rows lack, then every row key not required."""
    required = {(i, name, side) for i, name in enumerate(observed, 1) for side in SIDES}
    keys = [_verify_key(row) for row in rows]
    problems = [f"missing row {i} {name} {side}" for i, name, side in sorted(required - set(keys))]
    problems += [
        f"unexpected row {i} {name} {side}"
        for i, name, side in keys
        if (i, name, side) not in required
    ]
    return problems


def drive_verify_row(row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict:
    """Start at row 18's residue, crash the VERIFY seal's recovery invocation at the row's
    boundary, then run the ordinary command a third time at `THIRD_NOW`. The rebindings are left
    for the caller's `monkeypatch.undo()`."""
    side = row[3]
    index = _verify_key(row)[0]
    counts = _counting_seams(monkeypatch)
    roots = _crashed_case(*VERIFY_START, tmp_path, monkeypatch)
    store_root, repository_root = roots["store_root"], roots["repository_root"]
    monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(index, side, []))
    with pytest.raises(SimulatedCrash):
        _run(
            store_root,
            repository_root,
            consumed_ids=store.read_consumed_ids(**roots),
            now=NEXT_NOW,
        )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    crashed = dict(counts)
    residue = _target_snapshot(store_root)

    recorded = dispatch_recorder(monkeypatch)
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    envelope = _run(
        store_root,
        repository_root,
        consumed_ids=store.read_consumed_ids(**roots),
        now=THIRD_NOW,
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)

    state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    record = state["record"]
    stopped_at = "-" if record is None or record["stopped_at"] is None else record["stopped_at"]
    observed = {
        "action": dispatched_action(row, recorded),
        "terminal_state": "-" if envelope["terminal_state"] is None else envelope["terminal_state"],
        "exit": entry.exit_code_of(envelope),
        "stopped_at": stopped_at,
        "acq_next": counts["acquire"] - crashed["acquire"],
        "acq_total": counts["acquire"],
        "reb_next": counts["rebuild"] - crashed["rebuild"],
        "ledger": len(store.read_consumed_ids(**roots)),
        "journal": len(store.read_journal(**roots)),
        "seal_problems": _checker(state),
        "final_event_last": chain.current_state(state["events"]) in lifecycle.FINAL_STATES,
        "consumption_problems": consumption_problems(store_root),
        "consumed_events": consumed_event_names(store_root),
    }
    return {
        "observed": observed,
        "residue": residue,
        "published": published,
        "envelope": envelope,
        "index": index,
    }


def test_every_verify_seal_write_boundary_has_two_rows(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_VERIFY_BOUNDARIES
    assert len(VERIFY_ROWS) == 4
    assert verify_matrix_problems(VERIFY_ROWS, observed) == []


def test_the_verify_completeness_check_fires_when_a_row_is_dropped() -> None:
    assert verify_matrix_problems(VERIFY_ROWS, EXPECTED_VERIFY_BOUNDARIES) == []
    for position, row in enumerate(VERIFY_ROWS):
        dropped = VERIFY_ROWS[:position] + VERIFY_ROWS[position + 1 :]
        index, name, side = _verify_key(row)
        assert verify_matrix_problems(dropped, EXPECTED_VERIFY_BOUNDARIES) == [
            f"missing row {index} {name} {side}"
        ], row


def test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """GR44-01, probe P1, R44-47: `_verified_rebuild` is rebound in memory to delegate, then
    publish `phantom.json` into the run directory through the real publish seam. The VERIFY check
    reports both sides of it; the clean-run and recovery checks, in the same leg, do not."""
    original = entry._verified_rebuild

    def verified_publishing(**keywords: object) -> object:
        rebuilt = original(**keywords)
        caller = sys._getframe(1).f_locals
        phantom = Path(caller["store_root"]) / "runs" / caller["run_id"] / "phantom.json"
        store._publish_exclusive(b"{}\n", record_path=phantom)
        return rebuilt

    monkeypatch.setattr(entry, "_verified_rebuild", verified_publishing)
    observed = observed_verify_boundaries(tmp_path, monkeypatch)
    assert observed == ["phantom.json", "terminal.json", "0007-SEALED.json"]
    problems = verify_matrix_problems(VERIFY_ROWS, observed)
    assert "missing row 1 phantom.json before" in problems, problems
    assert "missing row 1 phantom.json after" in problems, problems
    # With the plant still installed, the clean-run and recovery checks are blind to it.
    clean = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert clean == EXPECTED_BOUNDARIES
    assert matrix_problems(ROWS, clean) == []
    recovered = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert recovered == EXPECTED_RECOVERY_BOUNDARIES
    assert recovery_matrix_problems(RECOVERY_ROWS, recovered) == []
    monkeypatch.undo()

    restored = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert restored == EXPECTED_VERIFY_BOUNDARIES
    assert verify_matrix_problems(VERIFY_ROWS, restored) == []


def test_the_verify_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in VERIFY_ROWS] == [41, 42, 43, 44]
    for row in VERIFY_ROWS:
        assert len(row) == 12, row
        number, path, name, side, action, end_state, exit_code, stopped_at = row[:8]
        acquisitions, rebuilds, ledger, journal = row[8:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert path == "verify", row
        assert action in recovery.ACTIONS, row
        assert end_state == "SEALED", row
        assert exit_code == 0, row
        assert stopped_at == "-", row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to VERIFY_ROWS holds only tuples and constants -- no call,
    # comprehension, loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "VERIFY_ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "VERIFY_ROWS" for target in node.targets
        )
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 4
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


@pytest.mark.parametrize("row", VERIFY_ROWS, ids=[_recovery_row_id(row) for row in VERIFY_ROWS])
def test_verify_matrix_rows(row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    driven = drive_verify_row(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    assert recovery_row_problems(row, observed) == [], observed
    assert observed["consumed_events"] == ["0004-CONSUMED.json"], observed
    assert driven["published"] == VERIFY_THIRD_PUBLISHES[row[0]], driven["published"]
    envelope = driven["envelope"]
    expected_sha256 = VERIFY_RESEALED_SHA256 if row[0] == 41 else VERIFY_TERMINAL_SHA256
    assert envelope["terminal_record_sha256"] == expected_sha256, envelope
    assert envelope["package_sha256"] == VERIFY_PACKAGE_SHA256, envelope
    temporaries = [path for path, _data in driven["residue"] if "/.record-" in f"/{path}"]
    if row[3] == "before":
        assert [path.rsplit("/", 1)[-1] for path in temporaries] == [
            f".record-crash{driven['index']}.tmp"
        ]
    else:
        assert temporaries == []
