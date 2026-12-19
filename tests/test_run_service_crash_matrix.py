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
import test_run_service_pins as pins
from demo3_applicability_seam import seam_applicability_records
from test_run_service_entry import _case, _run
from test_run_service_store import _target_snapshot

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_recovery as recovery
from hayes_verify import run_service_retained as retained

BASELINE_RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
SIDES: Final[tuple[str, str]] = ("before", "after")
# The real publish, taken before any test rebinds the seam.
REAL_PUBLISH: Final[Callable[..., None]] = store._publish_exclusive
# F5 (D48-06): the real ledger reader, taken before any test rebinds it.
REAL_READ_CONSUMED_IDS: Final[Callable[..., frozenset]] = store.read_consumed_ids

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
TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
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
    "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479"
)
# Row 41's third invocation seals afresh at `THIRD_NOW`.
VERIFY_RESEALED_SHA256: Final[str] = (
    "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce"
)
VERIFY_PACKAGE_SHA256: Final[str] = (
    "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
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


# ---------------------------------------------------------------------------------------------
# Gap closure 44-15: the remaining BLOCKED-seal sources and the FINISH_SEAL branch (R44-51)
# ---------------------------------------------------------------------------------------------
#
# R44-51 authorized crash-matrix rows and completeness checks, each with a phantom-publish
# control, for six seal paths. `SEAL_ROWS` covers five of them: the input-check BLOCKED seal of
# `_run_opened`, the resume-authorization BLOCKED seal and SEAL_BLOCKED_SPENT of
# `_existing_run`, the ledger-race BLOCKED seal of `_run_opened`, and the FINISH_SEAL branch of
# `_existing_run` as its own source. The sixth, the fresh FAILED seal, follows in its own table.
# Each source's sealing invocation starts from a pinned residue; its publishes after a pinned
# prefix of the clean run's own publishes (`EXPECTED_BOUNDARIES[:prefix]`, already covered by
# `ROWS`) are the seal's. The required set is derived from each seal's observed publishes, never
# from the table. T-44-53c and T-44-55c are not ruled by this.

OTHER_RUN_ID: Final[str] = "SVC-0000000000000000000000000000000000000000000000000000000000000000"
# path: the clean-run publish index and side the sealing invocation starts from, or None for a
# fresh case. The key order is the table's path order.
SEAL_STARTS: Final[dict[str, tuple[int, str] | None]] = {
    "input": (4, "after"),
    "resume_auth": (4, "after"),
    "spent": (4, "after"),
    "race": None,
    "finish": (10, "after"),
}
# path: the number of leading publishes of the sealing invocation that are the clean run's own.
SEAL_PREFIX: Final[dict[str, int]] = {
    "input": 0,
    "resume_auth": 0,
    "spent": 0,
    "race": 5,
    "finish": 0,
}
# path: (the sealing invocation's `now`, the next invocation's `now`).
SEAL_INSTANTS: Final[dict[str, tuple[str, str]]] = {
    "input": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
    "resume_auth": ("2026-11-02T00:00:00Z", "2026-11-02T00:00:02Z"),
    "spent": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
    "race": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
    "finish": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
}
FIRST_SEAL_ROW: Final[dict[str, int]] = {
    "input": 45,
    "resume_auth": 49,
    "spent": 53,
    "race": 57,
    "finish": 61,
}
# Pre-registered at planning (44-15-PLAN.md): each seal's publishes after the prefix, in order.
EXPECTED_SEAL_BOUNDARIES: Final[dict[str, list[str]]] = {
    "input": ["terminal.json", "0004-BLOCKED.json"],
    "resume_auth": ["terminal.json", "0004-BLOCKED.json"],
    "spent": ["terminal.json", "0004-BLOCKED.json"],
    "race": ["terminal.json", "0004-BLOCKED.json"],
    "finish": ["0007-SEALED.json"],
}
# path: the sealing invocation's terminal state, reason, exit, terminal-record cause, terminal
# record sha256 and package sha256.
SEAL_ENVELOPES: Final[dict[str, tuple]] = {
    "input": (
        "BLOCKED",
        "SVC_APPLICABILITY_NOT_BOUND",
        30,
        None,
        "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
        None,
    ),
    "resume_auth": (
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        30,
        "SVC_AUTHORIZATION_EXPIRED",
        "0fc5773ed85854e439737c95b4e306439cc9e6c55f118b6f5b2ac19158515018",
        None,
    ),
    "spent": (
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        30,
        "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038",
        None,
    ),
    "race": (
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        30,
        "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        "81ed3556b1e726232402ad1f2a8caeeaf1b0f1714d61499501a9a3dd19ab0d5c",
        None,
    ),
    "finish": (
        "SEALED",
        None,
        0,
        None,
        "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
    ),
}
# path: the next invocation's terminal record sha256 on the `terminal.json` before row, which
# seals afresh at the second instant. `race`'s is `spent`'s sealing digest: the same
# SEAL_BLOCKED_SPENT record at the same instant.
SEAL_RESEALED_SHA256: Final[dict[str, str]] = {
    "input": "a6276a041dd15bc7c9fd862f686762ff4cec8fc1553a478083ec8dd2b45005e9",
    "resume_auth": "a9b988c3c6c605a689c3b1b4bfb2ba5aeb6cb7423f899c10f5c5a9e096cdedcb",
    "spent": "8dff13ea2f50381c236e2032a118c30c31dbcfaf6d900b2e42b6e50d5b1df08c",
    "race": "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038",
}
# Row: the next invocation's publishes, in order.
SEAL_NEXT_PUBLISHES: Final[dict[int, list[str]]] = {
    45: ["terminal.json", "0004-BLOCKED.json"],
    46: ["0004-BLOCKED.json"],
    47: ["0004-BLOCKED.json"],
    48: [],
    49: ["terminal.json", "0004-BLOCKED.json"],
    50: ["0004-BLOCKED.json"],
    51: ["0004-BLOCKED.json"],
    52: [],
    53: ["terminal.json", "0004-BLOCKED.json"],
    54: ["0004-BLOCKED.json"],
    55: ["0004-BLOCKED.json"],
    56: [],
    57: ["terminal.json", "0004-BLOCKED.json"],
    58: ["0004-BLOCKED.json"],
    59: ["0004-BLOCKED.json"],
    60: [],
    61: ["0007-SEALED.json"],
    62: [],
}
# path: (the expected `consumption_problems`, the expected CONSUMED event names). `spent` and
# `race` hold another run's ledger record by design.
SEAL_CONSUMPTION: Final[dict[str, tuple[list[str], list[str]]]] = {
    "input": ([], []),
    "resume_auth": ([], []),
    "spent": (
        [
            (
                "ledger names another run: "
                "SVC-0000000000000000000000000000000000000000000000000000000000000000"
            )
        ],
        [],
    ),
    "race": (
        [
            (
                "ledger names another run: "
                "SVC-0000000000000000000000000000000000000000000000000000000000000000"
            )
        ],
        [],
    ),
    "finish": ([], ["0004-CONSUMED.json"]),
}
# path: the phantom plant's key. A 5-tuple is matched against `_seal`'s caller, terminal state,
# reason, cause and the name of the exception being handled; "_finishable" plants into the
# FINISH_SEAL branch, which does not call `_seal`.
SEAL_PLANTS: Final[dict[str, tuple | str]] = {
    "input": ("_run_opened", "BLOCKED", "SVC_APPLICABILITY_NOT_BOUND", None, None),
    "resume_auth": (
        "_existing_run",
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        "SVC_AUTHORIZATION_EXPIRED",
        None,
    ),
    "spent": (
        "_existing_run",
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        None,
    ),
    "race": (
        "_run_opened",
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        "StoreRefusedError",
    ),
    "finish": "_finishable",
}

# By hand, never generated, in `RECOVERY_ROWS`'s columns: row, path, publish name, side,
# next-invocation action, end state, exit, stopped_at, acquisitions (next invocation, all
# invocations), rebuilds (next invocation), ledger records, journal entries.
SEAL_ROWS: Final[tuple[tuple, ...]] = (
    (
        45,
        "input",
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
        46,
        "input",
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
        47,
        "input",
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
        48,
        "input",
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
        49,
        "resume_auth",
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
        50,
        "resume_auth",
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
        51,
        "resume_auth",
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
        52,
        "resume_auth",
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
        53,
        "spent",
        "terminal.json",
        "before",
        "SEAL_BLOCKED_SPENT",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        54,
        "spent",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        55,
        "spent",
        "0004-BLOCKED.json",
        "before",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        56,
        "spent",
        "0004-BLOCKED.json",
        "after",
        "RETURN_DUPLICATE",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        57,
        "race",
        "terminal.json",
        "before",
        "SEAL_BLOCKED_SPENT",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        58,
        "race",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        59,
        "race",
        "0004-BLOCKED.json",
        "before",
        "FINISH_SEAL",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (
        60,
        "race",
        "0004-BLOCKED.json",
        "after",
        "RETURN_DUPLICATE",
        "BLOCKED",
        30,
        "AUTHORIZED",
        (0, 0),
        0,
        1,
        0,
    ),
    (61, "finish", "0007-SEALED.json", "before", "FINISH_SEAL", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (
        62,
        "finish",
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


def _plant_other_ledger(roots: dict[str, Path]) -> None:
    """Publish another run's ledger record for the valid authorization through the real store
    (`test_run_service_resume.py::_store_spent_by_another_run`'s record)."""
    record = chain.consumption_record_for(
        authorization_id=AUTHORIZATION_ID,
        run_id=OTHER_RUN_ID,
        manifest_sha256="6" * 64,
        consumed_at_utc="2026-10-17T12:00:00Z",
    )
    store.publish_consumption(
        chain.record_bytes(record), authorization_id=AUTHORIZATION_ID, **roots
    )


def _seal_set_up(path: str, roots: dict[str, Path], tmp_path: Path) -> dict:
    """Plant the other run's ledger record for `spent` and `race`; return the overrides of every
    later invocation (the seam's applicability records for `input`)."""
    if path in ("spent", "race"):
        _plant_other_ledger(roots)
    if path == "input":
        return {"applicability_records": seam_applicability_records(sorted(PINNED_RECORDS))}
    return {}


# R65-01 (DDEBT-01): the SEAL_TABLE rows (matrix row id `row[0]`, never `_seal_key`'s publish
# index) whose next invocation finishes with `_run`'s bound default set; the invocation that
# builds their BLOCKED record keeps the seam set.
R65_01_BOUND_FINISH_ROWS: Final[frozenset[int]] = frozenset({46, 47})

# The per-table values the generic seal helpers below read.
SEAL_TABLE: Final[dict] = {
    "starts": SEAL_STARTS,
    "prefix": SEAL_PREFIX,
    "instants": SEAL_INSTANTS,
    "first": FIRST_SEAL_ROW,
    "boundaries": EXPECTED_SEAL_BOUNDARIES,
    "envelopes": SEAL_ENVELOPES,
    "plants": SEAL_PLANTS,
    "set_up": _seal_set_up,
    "fault": None,
    "unfault": None,
    "empty_consumed": ("race",),
}


def _seal_case(
    table: dict, path: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[dict[str, Path], dict]:
    """The residue the path's sealing invocation runs on, and its persistent overrides."""
    start = table["starts"][path]
    if start is not None:
        roots = _crashed_case(*start, tmp_path, monkeypatch)
    else:
        store_root, repository_root = _case(tmp_path)
        roots = {"store_root": store_root, "repository_root": repository_root}
    overrides = table["set_up"](path, roots, tmp_path)
    return roots, overrides


def _seal_arguments(
    table: dict, path: str, roots: dict[str, Path], overrides: dict, *, sealing: bool
) -> dict:
    """The sealing (or next) invocation's `now`, `consumed_ids` and the path's overrides."""
    first, second = table["instants"][path]
    if sealing and path in table["empty_consumed"]:
        consumed_ids: frozenset = frozenset()
    else:
        consumed_ids = store.read_consumed_ids(**roots)
    return {"now": first if sealing else second, "consumed_ids": consumed_ids, **overrides}


def _run_sealing(
    table: dict,
    path: str,
    roots: dict[str, Path],
    overrides: dict,
    seam: Callable[..., None],
    monkeypatch: pytest.MonkeyPatch,
) -> dict:
    """Run the path's sealing invocation under `seam`, with the table's fault installed for it
    only. The real publish is put back, and the fault removed, even on a `SimulatedCrash`."""
    arguments = _seal_arguments(table, path, roots, overrides, sealing=True)
    try:
        if table["fault"] is not None:
            table["fault"](path, roots, monkeypatch)
        if path in table["empty_consumed"]:
            # F5 (D48-06): a stale ledger read, as made before the other run's publish.
            monkeypatch.setattr(store, "read_consumed_ids", lambda **_k: frozenset())
        monkeypatch.setattr(store, "_publish_exclusive", seam)
        return _run(roots["store_root"], roots["repository_root"], **arguments)
    finally:
        monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
        monkeypatch.setattr(store, "read_consumed_ids", REAL_READ_CONSUMED_IDS)
        if table["unfault"] is not None:
            table["unfault"](monkeypatch)


def observed_seal_boundaries(
    table: dict,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    paths: list[str] | None = None,
) -> dict[str, list[str]]:
    """Each path's seal publishes under `recording_seam`, each from a fresh start: the sealing
    invocation's publishes after its prefix, which must be the clean run's own. The envelope,
    digests and terminal-record cause are asserted. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
    observed: dict[str, list[str]] = {}
    for path in table["starts"] if paths is None else paths:
        roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
        log: list[str] = []
        envelope = _run_sealing(table, path, roots, overrides, recording_seam(log), monkeypatch)
        prefix = table["prefix"][path]
        assert log[:prefix] == EXPECTED_BOUNDARIES[:prefix], (path, log)
        state, reason, exit_code, cause, terminal_sha256, package_sha256 = table["envelopes"][path]
        assert envelope["submission"] == "RUN_OPENED", envelope
        assert envelope["terminal_state"] == state, envelope
        assert envelope["reason_code"] == reason, envelope
        assert entry.exit_code_of(envelope) == exit_code, envelope
        assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
        assert envelope["package_sha256"] == package_sha256, envelope
        sealed = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
        assert sealed["record"]["cause_code"] == cause, sealed["record"]
        observed[path] = log[prefix:]
    return observed


def _seal_key(table: dict, row: tuple) -> tuple[str, int, str, str]:
    """`(path, publish index, name, side)`: the two sides of a path's seal publish i are its rows
    `table["first"][path] + 2(i - 1)` and the one after."""
    path = row[1]
    return (path, (row[0] - table["first"][path]) // 2 + 1, row[2], row[3])


def seal_matrix_problems(table: dict, rows: tuple, observed: dict[str, list[str]]) -> list[str]:
    """Every required `(path, index, name, side)` the rows lack, then every row key not required."""
    required = {
        (path, i, name, side)
        for path, names in observed.items()
        for i, name in enumerate(names, 1)
        for side in SIDES
    }
    keys = [_seal_key(table, row) for row in rows]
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


def drive_seal_row(
    table: dict, row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict:
    """Start the row's path, crash its sealing invocation at the row's boundary, then run the
    ordinary command once more at the path's second instant. The rebindings are left for the
    caller's `monkeypatch.undo()`."""
    path, side = row[1], row[3]
    index = _seal_key(table, row)[1]
    prefix = table["prefix"][path]
    counts = _counting_seams(monkeypatch)
    roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
    store_root, repository_root = roots["store_root"], roots["repository_root"]
    with pytest.raises(SimulatedCrash):
        _run_sealing(
            table, path, roots, overrides, crashing_seam(prefix + index, side, []), monkeypatch
        )
    crashed = dict(counts)
    residue = _target_snapshot(store_root)

    recorded = dispatch_recorder(monkeypatch)
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    envelope = _run(
        store_root,
        repository_root,
        **{
            key: value
            for key, value in _seal_arguments(
                table, path, roots, overrides, sealing=False
            ).items()
            # R65-01 (DDEBT-01): rows 46/47 finish with `_run`'s bound default set.
            if not (key == "applicability_records" and row[0] in R65_01_BOUND_FINISH_ROWS)
        },
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)

    state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    record = state["record"]
    stopped_at = "-" if record is None or record["stopped_at"] is None else record["stopped_at"]
    observed = {
        "action": dispatched_action(row, recorded),
        "terminal_state": "-" if envelope["terminal_state"] is None else envelope["terminal_state"],
        "reason": envelope["reason_code"],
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
        "prefix": prefix,
    }


def seal_row_problems(row: tuple, observed: dict, expected_consumption: list[str]) -> list[str]:
    """`recovery_row_problems` with the consumption check taken against `expected_consumption`,
    since `spent` and `race` hold another run's ledger record by design."""
    problems = recovery_row_problems(row, {**observed, "consumption_problems": []})
    if observed.get("consumption_problems") != expected_consumption:
        problems.append(f"SC5 consumption: {observed.get('consumption_problems')!r}")
    return problems


def install_seal_phantom(table: dict, path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Plant a publish into the path's own source, in memory: `phantom.json` in the run
    directory, through the real publish seam resolved at call time.

    A 5-tuple plant rebinds `entry._seal` to a wrapper that publishes exactly when its caller's
    function name, the seal's state, reason and cause, and the name of the exception being
    handled equal the plant. "_finishable" rebinds `entry._finishable` to publish when the
    FINISH_SEAL branch's check answers True."""
    plant = table["plants"][path]
    if plant == "_finishable":
        original_finishable = entry._finishable

        def finishable_publishing(*arguments: object, **keywords: object) -> bool:
            finishable = original_finishable(*arguments, **keywords)
            if finishable is True:
                caller = sys._getframe(1).f_locals
                phantom = Path(caller["store_root"]) / "runs" / caller["run_id"] / "phantom.json"
                store._publish_exclusive(b"{}\n", record_path=phantom)
            return finishable

        monkeypatch.setattr(entry, "_finishable", finishable_publishing)
        return
    original_seal = entry._seal

    def sealing_publishing(**keywords: object) -> dict:
        handled = sys.exc_info()[1]
        key = (
            sys._getframe(1).f_code.co_name,
            keywords["terminal_state"],
            keywords["reason_code"],
            keywords["cause_code"],
            None if handled is None else type(handled).__name__,
        )
        if key == plant:
            phantom = Path(keywords["store_root"]) / "runs" / keywords["run_id"] / "phantom.json"
            store._publish_exclusive(b"{}\n", record_path=phantom)
        return original_seal(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing_publishing)


def test_every_seal_write_boundary_has_two_rows(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(SEAL_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_SEAL_BOUNDARIES
    assert len(SEAL_ROWS) == 18
    assert seal_matrix_problems(SEAL_TABLE, SEAL_ROWS, observed) == []


def test_the_seal_completeness_check_fires_when_a_row_is_dropped() -> None:
    assert seal_matrix_problems(SEAL_TABLE, SEAL_ROWS, EXPECTED_SEAL_BOUNDARIES) == []
    for position, row in enumerate(SEAL_ROWS):
        dropped = SEAL_ROWS[:position] + SEAL_ROWS[position + 1 :]
        path, index, name, side = _seal_key(SEAL_TABLE, row)
        assert seal_matrix_problems(SEAL_TABLE, dropped, EXPECTED_SEAL_BOUNDARIES) == [
            f"missing row {path} {index} {name} {side}"
        ], row


@pytest.mark.parametrize("path", list(SEAL_STARTS), ids=list(SEAL_STARTS))
def test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-51, SC5: a publish is planted in memory into this source's branch only, through the
    real publish seam. The seal check reports both sides of it; the clean-run, recovery and
    VERIFY checks, in the same leg, do not."""
    install_seal_phantom(SEAL_TABLE, path, monkeypatch)
    observed = observed_seal_boundaries(SEAL_TABLE, tmp_path, monkeypatch, paths=[path])
    assert observed[path] == ["phantom.json", *EXPECTED_SEAL_BOUNDARIES[path]], observed
    rows = tuple(row for row in SEAL_ROWS if row[1] == path)
    problems = seal_matrix_problems(SEAL_TABLE, rows, observed)
    assert f"missing row {path} 1 phantom.json before" in problems, problems
    assert f"missing row {path} 1 phantom.json after" in problems, problems
    # With the plant still installed, the clean-run, recovery and VERIFY checks are blind to it.
    clean = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert clean == EXPECTED_BOUNDARIES
    assert matrix_problems(ROWS, clean) == []
    recovered = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert recovered == EXPECTED_RECOVERY_BOUNDARIES
    assert recovery_matrix_problems(RECOVERY_ROWS, recovered) == []
    verified = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert verified == EXPECTED_VERIFY_BOUNDARIES
    assert verify_matrix_problems(VERIFY_ROWS, verified) == []
    monkeypatch.undo()

    restored = observed_seal_boundaries(SEAL_TABLE, tmp_path, monkeypatch, paths=[path])
    monkeypatch.undo()
    assert restored[path] == EXPECTED_SEAL_BOUNDARIES[path]
    assert seal_matrix_problems(SEAL_TABLE, rows, restored) == []


def test_the_seal_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in SEAL_ROWS] == list(range(45, 63))
    for row in SEAL_ROWS:
        assert len(row) == 12, row
        number, path, name, side, action, end_state, exit_code, stopped_at = row[:8]
        acquisitions, rebuilds, ledger, journal = row[8:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert path in SEAL_STARTS, row
        assert action in recovery.ACTIONS, row
        assert end_state in ("BLOCKED", "SEALED"), row
        assert exit_code in (30, 0), row
        assert stopped_at in ("AUTHORIZED", "-"), row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to SEAL_ROWS holds only tuples and constants -- no call,
    # comprehension, loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "SEAL_ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "SEAL_ROWS" for target in node.targets
        )
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 18
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


@pytest.mark.parametrize("row", SEAL_ROWS, ids=[_recovery_row_id(row) for row in SEAL_ROWS])
def test_seal_matrix_rows(row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    driven = drive_seal_row(SEAL_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    path = row[1]
    expected_problems, expected_events = SEAL_CONSUMPTION[path]
    assert seal_row_problems(row, observed, expected_problems) == [], observed
    assert observed["consumed_events"] == expected_events, observed
    assert driven["published"] == SEAL_NEXT_PUBLISHES[row[0]], driven["published"]
    envelope = driven["envelope"]
    _state, reason, _exit, _cause, terminal_sha256, package_sha256 = SEAL_ENVELOPES[path]
    if (row[2], row[3]) == ("terminal.json", "before"):
        expected_sha256 = SEAL_RESEALED_SHA256[path]
    else:
        expected_sha256 = terminal_sha256
    assert envelope["terminal_record_sha256"] == expected_sha256, envelope
    assert envelope["package_sha256"] == package_sha256, envelope
    assert envelope["reason_code"] == reason, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-15: the five FAILED seal call sites of `_run_opened` (R44-51)
# ---------------------------------------------------------------------------------------------
#
# R44-51's sixth path is the fresh FAILED seal. `_run_opened` seals FAILED at five call sites:
# the demo3 refusal over a changed tree (R43-26), the demo3 assembly refusal, the post-build
# bound-file/binding mismatch, the package-publish refusal and the R43-04 uncoded-exception
# handler. GR44-01 showed that a shared `_seal` does not cover a publish added in a branch body,
# so each call site is read here as its own source. That is the planner's reading, not a ruling.
# Each path starts from a fresh case; a fault is installed for the sealing invocation only and
# removed, and checked removed, before the next. The Task 1 helpers are reused unchanged.

REAL_BUILD_DOCUMENT: Final[Callable[..., object]] = fixture_run.build_document
REAL_PUBLISH_PACKAGE: Final[Callable[..., str]] = store.publish_package
FRESH_FAILED_STARTS: Final[dict[str, tuple[int, str] | None]] = {
    "assembly_changed": None,
    "assembly_refused": None,
    "bound_changed": None,
    "package_refused": None,
    "raised": None,
}
FRESH_FAILED_PREFIX: Final[dict[str, int]] = {
    "assembly_changed": 8,
    "assembly_refused": 8,
    "bound_changed": 8,
    "package_refused": 8,
    "raised": 8,
}
FRESH_FAILED_INSTANTS: Final[dict[str, tuple[str, str]]] = {
    "assembly_changed": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
    "assembly_refused": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
    "bound_changed": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
    "package_refused": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
    "raised": ("2026-10-17T12:00:00Z", "2026-10-17T12:00:07Z"),
}
FIRST_FRESH_FAILED_ROW: Final[dict[str, int]] = {
    "assembly_changed": 63,
    "assembly_refused": 67,
    "bound_changed": 71,
    "package_refused": 75,
    "raised": 79,
}
# Pre-registered at planning (44-15-PLAN.md): each call site's seal publishes after the prefix.
EXPECTED_FRESH_FAILED_BOUNDARIES: Final[dict[str, list[str]]] = {
    "assembly_changed": ["terminal.json", "0007-FAILED.json"],
    "assembly_refused": ["terminal.json", "0007-FAILED.json"],
    "bound_changed": ["terminal.json", "0007-FAILED.json"],
    "package_refused": ["terminal.json", "0007-FAILED.json"],
    "raised": ["terminal.json", "0007-FAILED.json"],
}
# path: the sealing invocation's terminal state, reason, exit, terminal-record cause, terminal
# record sha256 and package sha256. `assembly_changed` and `bound_changed` seal byte-identical
# records; they differ in call site, which their plants tell apart.
FRESH_FAILED_ENVELOPES: Final[dict[str, tuple]] = {
    "assembly_changed": (
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        31,
        None,
        "5c7db6b231ad39f30b14ac1ada1c76a4886cdf5f1060fa7d1ef14a57de2dd381",
        None,
    ),
    "assembly_refused": (
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        31,
        "FIXTURE_MANIFEST_UNUSABLE",
        "5f407891f80a4f7c1f76c6b6b65a62f050b57316ef4a1e333c3423138ae37a52",
        None,
    ),
    "bound_changed": (
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        31,
        None,
        "5c7db6b231ad39f30b14ac1ada1c76a4886cdf5f1060fa7d1ef14a57de2dd381",
        None,
    ),
    "package_refused": (
        "FAILED",
        "SVC_PACKAGE_PUBLISH_REFUSED",
        31,
        "STORE_WRITE_FAILED",
        "d2fe809ee506c2d04a96b12dc55421e652a9b912a42d5a8efd3c376182025f53",
        None,
    ),
    "raised": (
        "FAILED",
        "SVC_RUN_RAISED_UNEXPECTEDLY",
        31,
        None,
        "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
        None,
    ),
}
# path: the next invocation's terminal record sha256 on the `terminal.json` before row, which
# seals SEAL_FAILED_INTERRUPTED afresh at the second instant.
FRESH_FAILED_RESEALED_SHA256: Final[dict[str, str]] = {
    "assembly_changed": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
    "assembly_refused": "bab8dae4b3a618d89706d08f97148b277d2f5334cee4ebbe583c4679ca2d4ebd",
    "bound_changed": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
    "package_refused": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
    "raised": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
}
# Row: the next invocation's publishes, in order.
FRESH_FAILED_NEXT_PUBLISHES: Final[dict[int, list[str]]] = {
    63: ["terminal.json", "0007-FAILED.json"],
    64: ["0007-FAILED.json"],
    65: ["0007-FAILED.json"],
    66: [],
    67: ["terminal.json", "0007-FAILED.json"],
    68: ["0007-FAILED.json"],
    69: ["0007-FAILED.json"],
    70: [],
    71: ["terminal.json", "0007-FAILED.json"],
    72: ["0007-FAILED.json"],
    73: ["0007-FAILED.json"],
    74: [],
    75: ["terminal.json", "0007-FAILED.json"],
    76: ["0007-FAILED.json"],
    77: ["0007-FAILED.json"],
    78: [],
    79: ["terminal.json", "0007-FAILED.json"],
    80: ["0007-FAILED.json"],
    81: ["0007-FAILED.json"],
    82: [],
}
# path: the phantom plant's key, matched against `_seal`'s caller, terminal state, reason, cause
# and the name of the exception being handled.
FRESH_FAILED_PLANTS: Final[dict[str, tuple | str]] = {
    "assembly_changed": (
        "_run_opened",
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        None,
        "FixtureRunRefusedError",
    ),
    "assembly_refused": (
        "_run_opened",
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        "FIXTURE_MANIFEST_UNUSABLE",
        "FixtureRunRefusedError",
    ),
    "bound_changed": ("_run_opened", "FAILED", "SVC_BOUND_FILES_CHANGED_DURING_RUN", None, None),
    "package_refused": (
        "_run_opened",
        "FAILED",
        "SVC_PACKAGE_PUBLISH_REFUSED",
        "STORE_WRITE_FAILED",
        "StoreRefusedError",
    ),
    "raised": ("_run_opened", "FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY", None, "KeyError"),
}

# By hand, never generated, in `RECOVERY_ROWS`'s columns: row, path, publish name, side,
# next-invocation action, end state, exit, stopped_at, acquisitions (next invocation, all
# invocations), rebuilds (next invocation), ledger records, journal entries.
FRESH_FAILED_ROWS: Final[tuple[tuple, ...]] = (
    (
        63,
        "assembly_changed",
        "terminal.json",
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
    (
        64,
        "assembly_changed",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        65,
        "assembly_changed",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        66,
        "assembly_changed",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        67,
        "assembly_refused",
        "terminal.json",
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
    (
        68,
        "assembly_refused",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        69,
        "assembly_refused",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        70,
        "assembly_refused",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        71,
        "bound_changed",
        "terminal.json",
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
    (
        72,
        "bound_changed",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        73,
        "bound_changed",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        74,
        "bound_changed",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        75,
        "package_refused",
        "terminal.json",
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
    (
        76,
        "package_refused",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        77,
        "package_refused",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        78,
        "package_refused",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        79,
        "raised",
        "terminal.json",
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
    (
        80,
        "raised",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        81,
        "raised",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        82,
        "raised",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
)


def _fresh_failed_set_up(path: str, roots: dict[str, Path], tmp_path: Path) -> dict:
    """The overrides of every invocation: a planted unusable corpus for `assembly_refused`."""
    if path == "assembly_refused":
        return {"fixture_directory": entry_tests._planted_unusable_corpus(tmp_path)}
    return {}


def _install_fresh_failed_fault(
    path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    """The path's fault, for the sealing invocation only. The build-document wrappers write only
    the case repository's criteria file, named by the call's own `repository_root`."""

    def criteria(arguments: dict) -> Path:
        return Path(arguments["repository_root"]) / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"

    if path == "assembly_changed":

        def building_over_a_changed_tree(**arguments: object) -> object:
            criteria(arguments).write_bytes(b"{}")
            return REAL_BUILD_DOCUMENT(**arguments)

        monkeypatch.setattr(fixture_run, "build_document", building_over_a_changed_tree)
    elif path == "bound_changed":

        def building_then_changed(**arguments: object) -> object:
            criteria(arguments).write_bytes(criteria(arguments).read_bytes() + b"\n")
            return REAL_BUILD_DOCUMENT(**arguments)

        monkeypatch.setattr(fixture_run, "build_document", building_then_changed)
    elif path == "package_refused":

        def refusing(*_arguments: object, **_keywords: object) -> str:
            raise store.StoreRefusedError("STORE_WRITE_FAILED")

        monkeypatch.setattr(store, "publish_package", refusing)
    elif path == "raised":

        def raising(**_arguments: object) -> object:
            raise KeyError("planted uncoded error")

        monkeypatch.setattr(fixture_run, "build_document", raising)


def _remove_fresh_failed_fault(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(fixture_run, "build_document", REAL_BUILD_DOCUMENT)
    monkeypatch.setattr(store, "publish_package", REAL_PUBLISH_PACKAGE)


def _unfault_and_check(monkeypatch: pytest.MonkeyPatch) -> None:
    """The table's `unfault` hook: remove the fault, then check it is gone before any next
    invocation runs (T-44-64)."""
    _remove_fresh_failed_fault(monkeypatch)
    assert fixture_run.build_document is REAL_BUILD_DOCUMENT
    assert store.publish_package is REAL_PUBLISH_PACKAGE


# The per-table values the generic seal helpers read (the same keys as `SEAL_TABLE`).
FRESH_FAILED_TABLE: Final[dict] = {
    "starts": FRESH_FAILED_STARTS,
    "prefix": FRESH_FAILED_PREFIX,
    "instants": FRESH_FAILED_INSTANTS,
    "first": FIRST_FRESH_FAILED_ROW,
    "boundaries": EXPECTED_FRESH_FAILED_BOUNDARIES,
    "envelopes": FRESH_FAILED_ENVELOPES,
    "plants": FRESH_FAILED_PLANTS,
    "set_up": _fresh_failed_set_up,
    "fault": _install_fresh_failed_fault,
    "unfault": _unfault_and_check,
    "empty_consumed": (),
}


def test_every_fresh_failed_seal_write_boundary_has_two_rows(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(FRESH_FAILED_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
    assert len(FRESH_FAILED_ROWS) == 20
    assert seal_matrix_problems(FRESH_FAILED_TABLE, FRESH_FAILED_ROWS, observed) == []


def test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped() -> None:
    expected = EXPECTED_FRESH_FAILED_BOUNDARIES
    assert seal_matrix_problems(FRESH_FAILED_TABLE, FRESH_FAILED_ROWS, expected) == []
    for position, row in enumerate(FRESH_FAILED_ROWS):
        dropped = FRESH_FAILED_ROWS[:position] + FRESH_FAILED_ROWS[position + 1 :]
        path, index, name, side = _seal_key(FRESH_FAILED_TABLE, row)
        assert seal_matrix_problems(FRESH_FAILED_TABLE, dropped, expected) == [
            f"missing row {path} {index} {name} {side}"
        ], row


@pytest.mark.parametrize("path", list(FRESH_FAILED_STARTS), ids=list(FRESH_FAILED_STARTS))
def test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-51, SC5: a publish is planted in memory into this FAILED call site only, through the
    real publish seam. The fresh FAILED check reports both sides of it; the clean-run, recovery,
    VERIFY and Task 1 seal checks, in the same leg, do not."""
    install_seal_phantom(FRESH_FAILED_TABLE, path, monkeypatch)
    observed = observed_seal_boundaries(FRESH_FAILED_TABLE, tmp_path, monkeypatch, paths=[path])
    assert observed[path] == ["phantom.json", *EXPECTED_FRESH_FAILED_BOUNDARIES[path]], observed
    rows = tuple(row for row in FRESH_FAILED_ROWS if row[1] == path)
    problems = seal_matrix_problems(FRESH_FAILED_TABLE, rows, observed)
    assert f"missing row {path} 1 phantom.json before" in problems, problems
    assert f"missing row {path} 1 phantom.json after" in problems, problems
    # With the plant still installed, every earlier check is blind to it.
    clean = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert clean == EXPECTED_BOUNDARIES
    assert matrix_problems(ROWS, clean) == []
    recovered = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert recovered == EXPECTED_RECOVERY_BOUNDARIES
    assert recovery_matrix_problems(RECOVERY_ROWS, recovered) == []
    verified = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert verified == EXPECTED_VERIFY_BOUNDARIES
    assert verify_matrix_problems(VERIFY_ROWS, verified) == []
    sealed = observed_seal_boundaries(SEAL_TABLE, tmp_path, monkeypatch)
    assert sealed == EXPECTED_SEAL_BOUNDARIES
    assert seal_matrix_problems(SEAL_TABLE, SEAL_ROWS, sealed) == []
    monkeypatch.undo()

    restored = observed_seal_boundaries(FRESH_FAILED_TABLE, tmp_path, monkeypatch, paths=[path])
    monkeypatch.undo()
    assert restored[path] == EXPECTED_FRESH_FAILED_BOUNDARIES[path]
    assert seal_matrix_problems(FRESH_FAILED_TABLE, rows, restored) == []


def test_the_fresh_failed_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in FRESH_FAILED_ROWS] == list(range(63, 83))
    for row in FRESH_FAILED_ROWS:
        assert len(row) == 12, row
        number, path, name, side, action, end_state, exit_code, stopped_at = row[:8]
        acquisitions, rebuilds, ledger, journal = row[8:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert path in FRESH_FAILED_STARTS, row
        assert action in recovery.ACTIONS, row
        assert end_state == "FAILED", row
        assert exit_code == 31, row
        assert stopped_at == "EVALUATING", row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to FRESH_FAILED_ROWS holds only tuples and constants -- no call,
    # comprehension, loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "FRESH_FAILED_ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "FRESH_FAILED_ROWS"
            for target in node.targets
        )
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 20
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_matrix_rows(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    driven = drive_seal_row(FRESH_FAILED_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    path = row[1]
    assert seal_row_problems(row, observed, []) == [], observed
    assert observed["consumed_events"] == ["0004-CONSUMED.json"], observed
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    envelope = driven["envelope"]
    _state, reason, _exit, _cause, terminal_sha256, _package = FRESH_FAILED_ENVELOPES[path]
    if (row[2], row[3]) == ("terminal.json", "before"):
        assert envelope["terminal_record_sha256"] == FRESH_FAILED_RESEALED_SHA256[path], envelope
        assert envelope["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", envelope
    else:
        assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
        assert envelope["reason_code"] == reason, envelope
    assert envelope["package_sha256"] is None, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-16: HR44-01..04, plant exclusivity and fault restoration (R44-52)
# ---------------------------------------------------------------------------------------------
#
# R44-52 ruled "Fix all four" (HR44-01..04, 44-REVIEW-GAPCLOSURE-3.md). 44-15's plants and
# controls are not edited: `install_seal_phantom`, `_unfault_and_check`, `FRESH_FAILED_TABLE` and
# every 44-15 test keep their own bytes. The sited plants below are new and sit beside them. A
# sited plant matches 44-15's 5-tuple key and, in addition, the seal's caller line against the
# AST span of one `globals()["_seal"](...)` call site; a call site is found by AST, never by a
# pinned line number. The restoring fault hook snapshots the `entry`, `store` and `fixture_run`
# module dicts and the case repository tree before the fault, and checks both are back before
# any next invocation runs. Nothing here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66.

SEAL_CALL_SITE_FUNCTIONS: Final[tuple[str, str]] = ("_existing_run", "_run_opened")


def _seal_call_sites() -> dict[str, list[tuple[int, int, str | None]]]:
    """Every `globals()["_seal"](...)` call in each top-level function of the entry module, by
    AST, in source order: `(first line, last line, reason)`, where reason is `ast.unparse` of the
    `reason_code` keyword's value, or None when the call has no such keyword. Only functions
    with at least one such call appear."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    sites: dict[str, list[tuple[int, int, str | None]]] = {}
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        calls = [
            call
            for call in ast.walk(node)
            if isinstance(call, ast.Call)
            and isinstance(call.func, ast.Subscript)
            and isinstance(call.func.value, ast.Call)
            and isinstance(call.func.value.func, ast.Name)
            and call.func.value.func.id == "globals"
            and isinstance(call.func.slice, ast.Constant)
            and call.func.slice.value == "_seal"
        ]
        if not calls:
            continue
        calls.sort(key=lambda call: (call.lineno, call.col_offset))
        found: list[tuple[int, int, str | None]] = []
        for call in calls:
            reason = None
            for keyword in call.keywords:
                if keyword.arg == "reason_code":
                    reason = ast.unparse(keyword.value)
            found.append((call.lineno, call.end_lineno, reason))
        sites[node.name] = found
    return sites


# path: the call site a sited plant fires at, `(function, ordinal of its `_seal` call site,
# the function that must call that function or None)`, or, for FINISH_SEAL, the terminal state
# whose final event the plant fires on.
SEAL_PLANT_SITES: Final[dict[str, tuple[str, int, str | None] | str]] = {
    "input": ("_run_opened", 0, None),
    "resume_auth": ("_existing_run", 2, None),
    "spent": ("_existing_run", 0, None),
    "race": ("_run_opened", 1, None),
    "finish": "SEALED",
    "assembly_changed": ("_run_opened", 2, None),
    "assembly_refused": ("_run_opened", 3, None),
    "bound_changed": ("_run_opened", 5, None),
    "package_refused": ("_run_opened", 6, None),
    "raised": ("_run_opened", 4, None),
}
# The ten 44-15 sources: `SEAL_STARTS`' keys, then `FRESH_FAILED_STARTS`' keys, in table order.
EARLIER_SEAL_SOURCES: Final[tuple[str, ...]] = (
    "input",
    "resume_auth",
    "spent",
    "race",
    "finish",
    "assembly_changed",
    "assembly_refused",
    "bound_changed",
    "package_refused",
    "raised",
)
# HR44-01's reachable input: the resume-authorization seal (`_existing_run`'s third `_seal`
# call site, `resume_auth`'s) reached with cause SVC_AUTHORIZATION_ALREADY_CONSUMED, which is
# `spent`'s 5-tuple key. An exclusivity probe, not a source.
CROSSTALK_PATH: Final[str] = "resume_auth_consumed"
CROSSTALK_NOW: Final[str] = "2026-10-17T12:00:07Z"
EXPECTED_CROSSTALK_BOUNDARIES: Final[list[str]] = ["terminal.json", "0004-BLOCKED.json"]
CROSSTALK_TERMINAL_SHA256: Final[str] = (
    "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038"
)


def install_sited_seal_phantom(
    plant: tuple | str,
    site: tuple[str, int, str | None] | str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Plant a publish into one call site only, in memory: `phantom.json` in the run directory,
    through the real publish seam resolved at call time.

    "_finishable" with a terminal state rebinds `entry._finishable` to publish when the
    FINISH_SEAL check answers True and the would-be final event is `-<state>.json`. A 5-tuple
    with `(function, ordinal, outer)` rebinds `entry._seal` to publish when 44-15's key equals
    the plant, the caller is `function`, the caller's line lies inside the AST span of that
    function's `ordinal`-th `_seal` call, and, when `outer` is given, the caller's caller is
    `outer`. The rebinding is left for the caller's `monkeypatch.undo()`."""
    if plant == "_finishable":
        assert site in ("SEALED", "BLOCKED", "FAILED"), site
        original_finishable = entry._finishable

        def finishable_publishing(state: dict, event_bytes: bytes, event_name: str) -> bool:
            finishable = original_finishable(state, event_bytes, event_name)
            if finishable is True and event_name.endswith(f"-{site}.json"):
                caller = sys._getframe(1).f_locals
                phantom = Path(caller["store_root"]) / "runs" / caller["run_id"] / "phantom.json"
                store._publish_exclusive(b"{}\n", record_path=phantom)
            return finishable

        monkeypatch.setattr(entry, "_finishable", finishable_publishing)
        return
    function, ordinal, outer = site
    first, last, _reason = _seal_call_sites()[function][ordinal]
    original_seal = entry._seal

    def sealing_publishing(**keywords: object) -> dict:
        handled = sys.exc_info()[1]
        caller = sys._getframe(1)
        key = (
            caller.f_code.co_name,
            keywords["terminal_state"],
            keywords["reason_code"],
            keywords["cause_code"],
            None if handled is None else type(handled).__name__,
        )
        if (
            key == plant
            and caller.f_code.co_name == function
            and first <= caller.f_lineno <= last
            and (outer is None or sys._getframe(2).f_code.co_name == outer)
        ):
            phantom = Path(keywords["store_root"]) / "runs" / keywords["run_id"] / "phantom.json"
            store._publish_exclusive(b"{}\n", record_path=phantom)
        return original_seal(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing_publishing)


def _seal_source_table(path: str) -> dict:
    """The 44-15 table a source belongs to."""
    if path in SEAL_STARTS:
        return SEAL_TABLE
    if path in FRESH_FAILED_STARTS:
        return FRESH_FAILED_TABLE
    raise KeyError(path)


def observed_every_seal_source(
    tables: tuple[dict, ...],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    plant: Callable[[pytest.MonkeyPatch], None],
    *,
    include_crosstalk: bool,
) -> dict[str, list[str]]:
    """Every source's sealing-invocation publishes after its prefix, under one plant.

    Every start is built first and the plant installed only then: `finish_blocked`'s set-up runs
    the `input` sealing invocation, and a plant installed first would change that start, not
    fire in it. With `include_crosstalk`, HR44-01's resume-authorization input is observed too,
    under `CROSSTALK_PATH`, and its envelope and cause are asserted, so the input demonstrably
    reaches the resume-authorization seal with `spent`'s key. The rebindings are left for the
    caller's `monkeypatch.undo()`."""
    built: list[tuple[dict, str, dict[str, Path], dict]] = []
    for table in tables:
        for path in table["starts"]:
            roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
            built.append((table, path, roots, overrides))
    crosstalk = _crashed_case(4, "after", tmp_path, monkeypatch) if include_crosstalk else None
    plant(monkeypatch)
    observed: dict[str, list[str]] = {}
    for table, path, roots, overrides in built:
        log: list[str] = []
        _run_sealing(table, path, roots, overrides, recording_seam(log), monkeypatch)
        observed[path] = log[table["prefix"][path] :]
    if crosstalk is not None:
        log = []
        monkeypatch.setattr(store, "_publish_exclusive", recording_seam(log))
        envelope = _run(
            crosstalk["store_root"],
            crosstalk["repository_root"],
            consumed_ids=frozenset({AUTHORIZATION_ID}),
            now=CROSSTALK_NOW,
        )
        monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
        assert envelope["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED", envelope
        assert envelope["terminal_record_sha256"] == CROSSTALK_TERMINAL_SHA256, envelope
        sealed = _sealed_state(
            crosstalk["store_root"], crosstalk["repository_root"], BASELINE_RUN_ID
        )
        assert sealed["record"]["cause_code"] == "SVC_AUTHORIZATION_ALREADY_CONSUMED", sealed
        observed[CROSSTALK_PATH] = log
    return observed


def _rows_of(rows: tuple, paths: object) -> tuple:
    """The rows whose path is in `paths`."""
    return tuple(row for row in rows if row[1] in paths)


# HR44-02: the restoring fault hook. `FAULT_SNAPSHOT` holds what the hook saw before the fault.
FAULT_SNAPSHOT: dict[str, object] = {}
SNAPSHOT_MODULES: Final[tuple] = (entry, store, fixture_run)


def _case_tree_bytes(root: Path) -> dict[str, bytes]:
    """Every file under `root`, keyed by its POSIX path relative to `root`, sorted."""
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(Path(root).rglob("*"))
        if path.is_file()
    }


def _snapshot_then(
    install: Callable[[str, dict[str, Path], pytest.MonkeyPatch], None],
) -> Callable[[str, dict[str, Path], pytest.MonkeyPatch], None]:
    """A fault hook: snapshot the three modules' bindings, the case repository tree and the
    bound-file check, then install the fault."""

    def fault(path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch) -> None:
        FAULT_SNAPSHOT.clear()
        FAULT_SNAPSHOT["modules"] = tuple(dict(vars(module)) for module in SNAPSHOT_MODULES)
        FAULT_SNAPSHOT["repository_root"] = roots["repository_root"]
        FAULT_SNAPSHOT["tree"] = _case_tree_bytes(roots["repository_root"])
        FAULT_SNAPSHOT["bound_files_unchanged"] = vars(entry)["_bound_files_unchanged"]
        install(path, roots, monkeypatch)

    return fault


def _restore_case_tree() -> None:
    """Put the case repository tree back to the snapshot: delete every file the snapshot lacks,
    write back every snapshot file that is missing or differs."""
    root = Path(FAULT_SNAPSHOT["repository_root"])
    snapshot = FAULT_SNAPSHOT["tree"]
    current = _case_tree_bytes(root)
    for relative in current:
        if relative not in snapshot:
            (root / relative).unlink()
    for relative, data in snapshot.items():
        if current.get(relative) != data:
            (root / relative).write_bytes(data)


def _rebindings_since(modules: tuple[dict, ...]) -> list[str]:
    """Every name added, removed or bound to another object in `SNAPSHOT_MODULES` relative to
    `modules`, as `module.name`, sorted per module."""
    rebound: list[str] = []
    for module, before in zip(SNAPSHOT_MODULES, modules, strict=True):
        after = vars(module)
        for name in sorted(set(before) | set(after)):
            if name not in before or name not in after or before[name] is not after[name]:
                rebound.append(f"{module.__name__}.{name}")
    return rebound


def _module_rebindings() -> list[str]:
    return _rebindings_since(FAULT_SNAPSHOT["modules"])


def _unfault_restore_and_check(monkeypatch: pytest.MonkeyPatch) -> None:
    """The restoring `unfault` hook (HR44-02): remove the fault and restore the case tree, then
    check that no binding of the three modules differs from the pre-fault snapshot, the tree is
    its pre-fault bytes, and the bound-file check holds over it, before any next invocation."""
    _remove_fresh_failed_fault(monkeypatch)
    _restore_case_tree()
    root = FAULT_SNAPSHOT["repository_root"]
    assert _module_rebindings() == []
    assert _case_tree_bytes(root) == FAULT_SNAPSHOT["tree"]
    assert FAULT_SNAPSHOT["bound_files_unchanged"](root) is True


# 44-15's FAILED table with the restoring hooks. `FRESH_FAILED_TABLE` itself is not mutated.
FRESH_FAILED_RESTORED_TABLE: Final[dict] = {
    **FRESH_FAILED_TABLE,
    "fault": _snapshot_then(_install_fresh_failed_fault),
    "unfault": _unfault_restore_and_check,
}
# path: the case repository files a real FAILED seal of that kind leaves changed under 44-15's
# `FRESH_FAILED_TABLE`.
FRESH_FAILED_TREE_CHANGES: Final[dict[str, list[str]]] = {
    "assembly_changed": ["docs/demo3/CRITERIA_RULING_RECORD.json"],
    "assembly_refused": [],
    "bound_changed": ["docs/demo3/CRITERIA_RULING_RECORD.json"],
    "package_refused": [],
    "raised": [],
}


@pytest.mark.parametrize("path", EARLIER_SEAL_SOURCES, ids=list(EARLIER_SEAL_SOURCES))
def test_each_seal_plant_leaves_every_sibling_source_unchanged(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-04, R44-52: under each 44-15 plant, with every start built first, only its own
    source among the ten 44-15 sources shows the phantom; every sibling of both 44-15 tables
    reads its expected publishes and its rows' problems read `[]`."""
    table = _seal_source_table(path)
    observed = observed_every_seal_source(
        (SEAL_TABLE, FRESH_FAILED_TABLE),
        tmp_path,
        monkeypatch,
        lambda patch: install_seal_phantom(table, path, patch),
        include_crosstalk=False,
    )
    monkeypatch.undo()
    assert [name for name, names in observed.items() if "phantom.json" in names] == [path]
    assert observed[path] == ["phantom.json", *table["boundaries"][path]], observed
    for sibling_table, sibling_rows in (
        (SEAL_TABLE, SEAL_ROWS),
        (FRESH_FAILED_TABLE, FRESH_FAILED_ROWS),
    ):
        siblings = [name for name in sibling_table["starts"] if name != path]
        for sibling in siblings:
            assert observed[sibling] == sibling_table["boundaries"][sibling], (sibling, observed)
        sibling_observed = {sibling: observed[sibling] for sibling in siblings}
        rows = _rows_of(sibling_rows, siblings)
        assert seal_matrix_problems(sibling_table, rows, sibling_observed) == []
    own_rows = _rows_of(SEAL_ROWS + FRESH_FAILED_ROWS, (path,))
    problems = seal_matrix_problems(table, own_rows, {path: observed[path]})
    assert f"missing row {path} 1 phantom.json before" in problems, problems
    assert f"missing row {path} 1 phantom.json after" in problems, problems


@pytest.mark.parametrize("path", EARLIER_SEAL_SOURCES, ids=list(EARLIER_SEAL_SOURCES))
def test_each_sited_seal_plant_fires_at_its_own_call_site_only(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-01, R44-52: under each sited plant, only its own source shows the phantom, among the
    ten 44-15 sources and the resume-authorization input with `spent`'s key; every sibling reads
    its expected publishes and its rows' problems read `[]`."""
    table = _seal_source_table(path)
    observed = observed_every_seal_source(
        (SEAL_TABLE, FRESH_FAILED_TABLE),
        tmp_path,
        monkeypatch,
        lambda patch: install_sited_seal_phantom(
            table["plants"][path], SEAL_PLANT_SITES[path], patch
        ),
        include_crosstalk=True,
    )
    monkeypatch.undo()
    assert [name for name, names in observed.items() if "phantom.json" in names] == [path]
    assert observed[path] == ["phantom.json", *table["boundaries"][path]], observed
    assert observed[CROSSTALK_PATH] == EXPECTED_CROSSTALK_BOUNDARIES, observed
    for sibling_table, sibling_rows in (
        (SEAL_TABLE, SEAL_ROWS),
        (FRESH_FAILED_TABLE, FRESH_FAILED_ROWS),
    ):
        siblings = [name for name in sibling_table["starts"] if name != path]
        for sibling in siblings:
            assert observed[sibling] == sibling_table["boundaries"][sibling], (sibling, observed)
        sibling_observed = {sibling: observed[sibling] for sibling in siblings}
        rows = _rows_of(sibling_rows, siblings)
        assert seal_matrix_problems(sibling_table, rows, sibling_observed) == []
    own_rows = _rows_of(SEAL_ROWS + FRESH_FAILED_ROWS, (path,))
    problems = seal_matrix_problems(table, own_rows, {path: observed[path]})
    assert f"missing row {path} 1 phantom.json before" in problems, problems
    assert f"missing row {path} 1 phantom.json after" in problems, problems


def test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-01: "the `spent` plant's 5-tuple key also matches the resume-authorization seal
    reached with cause SVC_AUTHORIZATION_ALREADY_CONSUMED, so T-44-60's 'plants into that source
    only' has no test behind it." Pinned here: 44-15's `spent` plant fires at that input; the
    sited `spent` plant does not, and still fires at `spent`."""
    planted = ["phantom.json", "terminal.json", "0004-BLOCKED.json"]
    observed = observed_every_seal_source(
        (SEAL_TABLE,),
        tmp_path,
        monkeypatch,
        lambda patch: install_seal_phantom(SEAL_TABLE, "spent", patch),
        include_crosstalk=True,
    )
    monkeypatch.undo()
    assert observed["spent"] == planted, observed
    assert observed[CROSSTALK_PATH] == planted, observed
    sited = observed_every_seal_source(
        (SEAL_TABLE,),
        tmp_path,
        monkeypatch,
        lambda patch: install_sited_seal_phantom(
            SEAL_PLANTS["spent"], SEAL_PLANT_SITES["spent"], patch
        ),
        include_crosstalk=True,
    )
    monkeypatch.undo()
    assert sited["spent"] == planted, sited
    assert sited[CROSSTALK_PATH] == EXPECTED_CROSSTALK_BOUNDARIES, sited


def test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(FRESH_FAILED_RESTORED_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
    assert seal_matrix_problems(FRESH_FAILED_RESTORED_TABLE, FRESH_FAILED_ROWS, observed) == []


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_rows_hold_over_a_restored_case_tree(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-02, R44-52: rows 63-82 driven with the restoring fault hook, so the next invocation
    runs over the pre-fault case tree with no leaked binding, hold every value
    `test_fresh_failed_matrix_rows` pins."""
    driven = drive_seal_row(FRESH_FAILED_RESTORED_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    path = row[1]
    assert seal_row_problems(row, observed, []) == [], observed
    assert observed["consumed_events"] == ["0004-CONSUMED.json"], observed
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    envelope = driven["envelope"]
    _state, reason, _exit, _cause, terminal_sha256, _package = FRESH_FAILED_ENVELOPES[path]
    if (row[2], row[3]) == ("terminal.json", "before"):
        assert envelope["terminal_record_sha256"] == FRESH_FAILED_RESEALED_SHA256[path], envelope
        assert envelope["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", envelope
    else:
        assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
        assert envelope["reason_code"] == reason, envelope
    assert envelope["package_sha256"] is None, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


@pytest.mark.parametrize("path", list(FRESH_FAILED_STARTS), ids=list(FRESH_FAILED_STARTS))
def test_only_the_criteria_writing_faults_leave_the_case_tree_changed(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-02, the disclosure, pinned: under 44-15's `FRESH_FAILED_TABLE`, the next invocation
    of rows 63-66 and 71-74 runs over a changed `CRITERIA_RULING_RECORD.json`, because a real
    FAILED seal of either kind (`assembly_changed`, `bound_changed`) leaves the case tree
    changed. `test_fresh_failed_rows_hold_over_a_restored_case_tree` shows those rows hold over
    a restored tree as well. Under `FRESH_FAILED_RESTORED_TABLE` no path leaves it changed."""
    roots, overrides = _seal_case(FRESH_FAILED_TABLE, path, tmp_path, monkeypatch)
    repository = roots["repository_root"]
    before = _case_tree_bytes(repository)
    for relative, data in before.items():
        assert data == (entry_tests.REPO_ROOT / relative).read_bytes(), relative
    _run_sealing(FRESH_FAILED_TABLE, path, roots, overrides, REAL_PUBLISH, monkeypatch)
    after = _case_tree_bytes(repository)
    changed = sorted(name for name in before if before[name] != after.get(name))
    assert changed == FRESH_FAILED_TREE_CHANGES[path], changed
    assert sorted(after) == sorted(before), sorted(after)
    expected_unchanged = FRESH_FAILED_TREE_CHANGES[path] == []
    assert entry._bound_files_unchanged(repository) is expected_unchanged

    roots, overrides = _seal_case(FRESH_FAILED_RESTORED_TABLE, path, tmp_path, monkeypatch)
    repository = roots["repository_root"]
    before = _case_tree_bytes(repository)
    _run_sealing(FRESH_FAILED_RESTORED_TABLE, path, roots, overrides, REAL_PUBLISH, monkeypatch)
    assert _case_tree_bytes(repository) == before
    assert entry._bound_files_unchanged(repository) is True
    monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# Gap closure 44-16: the VERIFY FAILED arm, RESUME to its seal, and FINISH_SEAL over BLOCKED and
# FAILED (R44-53, HR44-03)
# ---------------------------------------------------------------------------------------------
#
# R44-53 named the two T-44-66 paths: (a) the FAILED-interrupted arm of VERIFY_PACKAGE_THEN_SEAL
# (`verify_failed`) and (b) RESUME continuing through `_run_opened` to its seal (`resume`).
# HR44-03 asked for FINISH_SEAL's BLOCKED and FAILED arms (`finish_blocked`, `finish_failed`).
# Planner's reading 5, not a ruling: (b) is the run resumed from row 8's residue through
# `_existing_run`'s RESUME branch into `_run_opened`, to its SEALED seal; the completeness test
# observes every publish of that invocation (prefix 0), so a publish added in the RESUME branch
# body is caught too.
#
# R44-56 pinned SC5 as NOT met for rows 84-85: a crash inside the VERIFY FAILED-interrupted seal
# left a consumed run without an outcome. R44-106 ("Fix in a src gap plan") superseded that: since
# 44-23, FINISH_SEAL finishes that record, so rows 84-85 end in their final event, and their one
# remaining seal finding, row 86's, is exempted through `R44_106_FINISHED_ROWS`.
# `SC5_UNRULED_EXCEPTION_ROWS` is empty. Row 86 stays under R44-13 through `R44_13_RULED_ROWS`.

# path: the clean-run publish index and side the sealing invocation starts from, or None for a
# fresh case. The key order is the table's path order.
EXTRA_SEAL_STARTS: Final[dict[str, tuple[int, str] | None]] = {
    "verify_failed": (9, "after"),
    "resume": (4, "after"),
    "finish_blocked": (4, "after"),
    "finish_failed": None,
}
EXTRA_SEAL_PREFIX: Final[dict[str, int]] = {
    "verify_failed": 0,
    "resume": 0,
    "finish_blocked": 0,
    "finish_failed": 0,
}
# path: (the sealing invocation's `now`, the next invocation's `now`).
EXTRA_SEAL_INSTANTS: Final[dict[str, tuple[str, str]]] = {
    "verify_failed": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
    "resume": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
    "finish_blocked": ("2026-10-17T12:00:09Z", "2026-10-17T12:00:11Z"),
    "finish_failed": ("2026-10-17T12:00:07Z", "2026-10-17T12:00:09Z"),
}
FIRST_EXTRA_SEAL_ROW: Final[dict[str, int]] = {
    "verify_failed": 83,
    "resume": 87,
    "finish_blocked": 101,
    "finish_failed": 103,
}
# Pre-registered at planning (44-16-PLAN.md): each sealing invocation's publishes, in order.
EXPECTED_EXTRA_SEAL_BOUNDARIES: Final[dict[str, list[str]]] = {
    "verify_failed": ["terminal.json", "0007-FAILED.json"],
    "resume": [
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    "finish_blocked": ["0004-BLOCKED.json"],
    "finish_failed": ["0007-FAILED.json"],
}
# path: the sealing invocation's terminal state, reason, exit, terminal-record cause, terminal
# record sha256 and package sha256.
EXTRA_SEAL_ENVELOPES: Final[dict[str, tuple]] = {
    "verify_failed": (
        "FAILED",
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
        31,
        None,
        "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
        None,
    ),
    "resume": (
        "SEALED",
        None,
        0,
        None,
        "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
    ),
    "finish_blocked": (
        "BLOCKED",
        "SVC_APPLICABILITY_NOT_BOUND",
        30,
        None,
        "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
        None,
    ),
    "finish_failed": (
        "FAILED",
        "SVC_RUN_RAISED_UNEXPECTEDLY",
        31,
        None,
        "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
        None,
    ),
}
# path: 44-15's plant key. The 5-tuples alone would also match another call site (the
# SEAL_FAILED_INTERRUPTED tail for `verify_failed`, the clean run's SEALED seal for `resume`);
# the sited plants below tell them apart.
EXTRA_SEAL_PLANTS: Final[dict[str, tuple | str]] = {
    "verify_failed": (
        "_existing_run",
        "FAILED",
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
        None,
        None,
    ),
    "resume": ("_run_opened", "SEALED", None, None, None),
    "finish_blocked": "_finishable",
    "finish_failed": "_finishable",
}
EXTRA_SEAL_PLANT_SITES: Final[dict[str, tuple[str, int, str | None] | str]] = {
    "verify_failed": ("_existing_run", 4, None),
    "resume": ("_run_opened", 7, "_existing_run"),
    "finish_blocked": "BLOCKED",
    "finish_failed": "FAILED",
}
# path: the sealing invocation's publishes under its sited plant, installed before the start.
EXTRA_SEAL_PHANTOM_OBSERVED: Final[dict[str, list[str]]] = {
    "verify_failed": ["phantom.json", "terminal.json", "0007-FAILED.json"],
    "resume": [
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "phantom.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    "finish_blocked": ["phantom.json", "0004-BLOCKED.json"],
    "finish_failed": ["phantom.json", "0007-FAILED.json"],
}
EXTRA_SEAL_PHANTOM_INDEX: Final[dict[str, int]] = {
    "verify_failed": 1,
    "resume": 6,
    "finish_blocked": 1,
    "finish_failed": 1,
}
# Row: the next invocation's publishes, then its envelope's terminal record sha256, package
# sha256 and reason code.
EXTRA_SEAL_NEXT: Final[dict[int, tuple]] = {
    83: (
        ["terminal.json", "0007-SEALED.json"],
        "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    84: (
        ["0007-FAILED.json"],
        "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    85: (
        ["0007-FAILED.json"],
        "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    86: ([], None, None, "STORE_LOG_NOT_INTACT"),
    87: (
        [
            "RSA-PHASE41-TEST-01.json",
            "0004-CONSUMED.json",
            "0005-ACQUIRING.json",
            "0006-EVALUATING.json",
            "package.json",
            "terminal.json",
            "0007-SEALED.json",
        ],
        "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    88: (
        ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
        "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    89: (
        ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
        "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    90: (
        ["terminal.json", "0005-FAILED.json"],
        "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    91: (
        ["terminal.json", "0005-FAILED.json"],
        "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    92: (
        ["terminal.json", "0006-FAILED.json"],
        "cdf913c2dc93d3d6053f1ecd395e7363285c54f3436c368b85572ae3beecdc4d",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    93: (
        ["terminal.json", "0006-FAILED.json"],
        "cdf913c2dc93d3d6053f1ecd395e7363285c54f3436c368b85572ae3beecdc4d",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    94: (
        ["terminal.json", "0007-FAILED.json"],
        "008d3e352f958a8d7521b65bdac21ffc8d3ecee75f39e16a7382f44271186f53",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    95: (
        ["terminal.json", "0007-FAILED.json"],
        "008d3e352f958a8d7521b65bdac21ffc8d3ecee75f39e16a7382f44271186f53",
        None,
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
    ),
    96: (
        ["terminal.json", "0007-SEALED.json"],
        "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    97: (
        ["terminal.json", "0007-SEALED.json"],
        "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    98: (
        ["0007-SEALED.json"],
        "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    99: (
        ["0007-SEALED.json"],
        "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    100: (
        [],
        "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
        None,
    ),
    101: (
        ["0004-BLOCKED.json"],
        "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
        None,
        "SVC_APPLICABILITY_NOT_BOUND",
    ),
    102: (
        [],
        "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
        None,
        "SVC_APPLICABILITY_NOT_BOUND",
    ),
    103: (
        ["0007-FAILED.json"],
        "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
        None,
        "SVC_RUN_RAISED_UNEXPECTEDLY",
    ),
    104: (
        [],
        "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
        None,
        "SVC_RUN_RAISED_UNEXPECTEDLY",
    ),
}
# path: the CONSUMED event names after the next invocation.
EXTRA_SEAL_CONSUMED_EVENTS: Final[dict[str, list[str]]] = {
    "verify_failed": ["0004-CONSUMED.json"],
    "resume": ["0004-CONSUMED.json"],
    "finish_blocked": [],
    "finish_failed": ["0004-CONSUMED.json"],
}
# The one row whose next invocation acquires: the crash came before the ledger record, so RESUME
# runs again and acquires once. Its acquisitions over all invocations are still 1.
EXTRA_ACQUIRING_ROWS: Final[tuple[int, ...]] = (87,)

# R44-56, "Pin as a named SC5 exception", superseded as to disposition by R44-106 ("Fix in a src
# gap plan"): no row is exempted from the final-event check any more. The constant stays, empty,
# so that exemption cannot quietly return.
SC5_UNRULED_EXCEPTION_ROWS: Final[tuple[int, ...]] = ()
SC5_UNRULED_EXCEPTION_PROBLEMS: Final[tuple[str, ...]] = (
    "SC5 final_event_last: the run does not end with its final event",
    "SC5 seal_problems: ('TERMINAL_RECORD_ORPHANED',)",
)
# R44-13 ("DS-6 stray"): "Exit 33, accepted and tested". Row 86 stays under that ruling.
R44_13_RULED_ROWS: Final[tuple[int, ...]] = (86,)
R44_13_RULED_PROBLEMS: Final[tuple[str, ...]] = (
    "SC5 seal_problems: ('TERMINAL_PACKAGE_PRESENCE_MISMATCH',)",
)
# R44-106: rows 84-85, finished by FINISH_SEAL to the run row 86's seal leaves, carry exactly row
# 86's finding (`R44_13_RULED_PROBLEMS`) and are exempted from it as row 86 is.
R44_106_FINISHED_ROWS: Final[tuple[int, ...]] = (84, 85)

# By hand, never generated, in `RECOVERY_ROWS`'s columns: row, path, publish name, side,
# next-invocation action, end state, exit, stopped_at, acquisitions (next invocation, all
# invocations), rebuilds (next invocation), ledger records, journal entries.
EXTRA_SEAL_ROWS: Final[tuple[tuple, ...]] = (
    (
        83,
        "verify_failed",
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
        84,
        "verify_failed",
        "terminal.json",
        "after",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        85,
        "verify_failed",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        86,
        "verify_failed",
        "0007-FAILED.json",
        "after",
        "REFUSE_NOT_INTACT",
        "-",
        33,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        87,
        "resume",
        "RSA-PHASE41-TEST-01.json",
        "before",
        "RESUME",
        "SEALED",
        0,
        "-",
        (1, 1),
        0,
        1,
        0,
    ),
    (
        88,
        "resume",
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
        89,
        "resume",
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
        90,
        "resume",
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
        91,
        "resume",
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
        92,
        "resume",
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
        93,
        "resume",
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
        94,
        "resume",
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
        95,
        "resume",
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
    (
        96,
        "resume",
        "package.json",
        "after",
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
        97,
        "resume",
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
    (98, "resume", "terminal.json", "after", "FINISH_SEAL", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (99, "resume", "0007-SEALED.json", "before", "FINISH_SEAL", "SEALED", 0, "-", (0, 1), 0, 1, 0),
    (
        100,
        "resume",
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
    (
        101,
        "finish_blocked",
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
        102,
        "finish_blocked",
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
        103,
        "finish_failed",
        "0007-FAILED.json",
        "before",
        "FINISH_SEAL",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
    (
        104,
        "finish_failed",
        "0007-FAILED.json",
        "after",
        "RETURN_DUPLICATE",
        "FAILED",
        31,
        "EVALUATING",
        (0, 1),
        0,
        1,
        0,
    ),
)

# Every `globals()["_seal"](...)` call site of the entry module, per function in source order:
# the unparsed `reason_code` keyword. The string "None" is an explicit `reason_code=None`; the
# Python value None is a call with no `reason_code` keyword (it passes `**interrupted`).
EXPECTED_SEAL_CALL_SITES: Final[dict[str, list[str | None]]] = {
    "_existing_run": [
        "terminal.SVC_RESUME_AUTHORIZATION_REFUSED",
        "terminal.SVC_RESUME_INPUT_CHANGED",
        "terminal.SVC_RESUME_AUTHORIZATION_REFUSED",
        "None",
        None,
        None,
    ],
    "_run_opened": [
        "code",
        "terminal.SVC_RESUME_AUTHORIZATION_REFUSED",
        "terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN",
        "terminal.SVC_FIXTURE_ASSEMBLY_REFUSED",
        "terminal.SVC_RUN_RAISED_UNEXPECTEDLY",
        "terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN",
        "terminal.SVC_PACKAGE_PUBLISH_REFUSED",
        "None",
    ],
}
# `(function, ordinal)`: the sources that cover that call site.
SEAL_CALL_SITE_SOURCES: Final[dict[tuple[str, int], tuple[str, ...]]] = {
    ("_existing_run", 0): ("spent",),
    ("_existing_run", 1): ("drift",),
    ("_existing_run", 2): ("resume_auth",),
    ("_existing_run", 3): ("verify",),
    ("_existing_run", 4): ("verify_failed",),
    ("_existing_run", 5): ("interrupted",),
    ("_run_opened", 0): ("input",),
    ("_run_opened", 1): ("race",),
    ("_run_opened", 2): ("assembly_changed",),
    ("_run_opened", 3): ("assembly_refused",),
    ("_run_opened", 4): ("raised",),
    ("_run_opened", 5): ("bound_changed",),
    ("_run_opened", 6): ("package_refused",),
    ("_run_opened", 7): ("clean", "resume"),
}


def _raise_planted_uncoded_error(**_arguments: object) -> object:
    raise KeyError("planted uncoded error")


def _extra_seal_set_up(path: str, roots: dict[str, Path], tmp_path: Path) -> dict:
    """The residue the start leaves for `finish_blocked` (the `input` sealing invocation crashed
    after `terminal.json`) and `finish_failed` (a fresh run sealed FAILED by the R43-04 handler,
    crashed after `terminal.json`); returns the overrides of every later invocation.

    R65-01 (DDEBT-01): for `finish_blocked` only the set-up invocation that builds the BLOCKED
    record takes the seam records; every later invocation gets `{}`, so it finishes with `_run`'s
    bound default set.

    The rebindings go through a local MonkeyPatch, undone in `finally`. Then no binding of
    `entry`, `store` or `fixture_run` may differ from the set-up's entry (T-44-75)."""
    before = tuple(dict(vars(module)) for module in SNAPSHOT_MODULES)
    overrides: dict = {}
    patch = pytest.MonkeyPatch()
    try:
        if path == "finish_blocked":
            seam_overrides = {
                "applicability_records": seam_applicability_records(sorted(PINNED_RECORDS))
            }
            patch.setattr(store, "_publish_exclusive", crashing_seam(1, "after", []))
            with pytest.raises(SimulatedCrash):
                _run(
                    roots["store_root"],
                    roots["repository_root"],
                    now="2026-10-17T12:00:07Z",
                    consumed_ids=store.read_consumed_ids(**roots),
                    **seam_overrides,
                )
        elif path == "finish_failed":
            patch.setattr(fixture_run, "build_document", _raise_planted_uncoded_error)
            patch.setattr(store, "_publish_exclusive", crashing_seam(9, "after", []))
            with pytest.raises(SimulatedCrash):
                _run(roots["store_root"], roots["repository_root"], now="2026-10-17T12:00:00Z")
    finally:
        patch.undo()
    assert _rebindings_since(before) == []
    return overrides


def _install_extra_seal_fault(
    path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    """`verify_failed`'s fault, for the sealing invocation only: the rebuild raises an uncoded
    error, so `_verified_rebuild` returns None (R44-27) and the run seals FAILED interrupted."""
    if path == "verify_failed":
        monkeypatch.setattr(fixture_run, "build_document", _raise_planted_uncoded_error)


# The per-table values the generic seal helpers read (the same keys as `SEAL_TABLE`).
EXTRA_SEAL_TABLE: Final[dict] = {
    "starts": EXTRA_SEAL_STARTS,
    "prefix": EXTRA_SEAL_PREFIX,
    "instants": EXTRA_SEAL_INSTANTS,
    "first": FIRST_EXTRA_SEAL_ROW,
    "boundaries": EXPECTED_EXTRA_SEAL_BOUNDARIES,
    "envelopes": EXTRA_SEAL_ENVELOPES,
    "plants": EXTRA_SEAL_PLANTS,
    "set_up": _extra_seal_set_up,
    "fault": _snapshot_then(_install_extra_seal_fault),
    "unfault": _unfault_restore_and_check,
    "empty_consumed": (),
}


def extra_seal_row_problems(row: tuple, observed: dict) -> list[str]:
    """`recovery_row_problems` with every SC5 check run on every row, then: for a row in
    `EXTRA_ACQUIRING_ROWS`, only the "SC5 acq_next" problem dropped (the column is still compared
    exactly); for a row in `SC5_UNRULED_EXCEPTION_ROWS` (R44-56, now empty), `R44_13_RULED_ROWS`
    (R44-13) or `R44_106_FINISHED_ROWS` (R44-106, row 86's problems),
    each named exempted string removed exactly once, and one that is not observed reported; and
    any consumption problem reported."""
    problems = recovery_row_problems(row, {**observed, "consumption_problems": []})
    if row[0] in EXTRA_ACQUIRING_ROWS:
        problems = [problem for problem in problems if not problem.startswith("SC5 acq_next")]
    if row[0] in SC5_UNRULED_EXCEPTION_ROWS:
        exempted: tuple[str, ...] = SC5_UNRULED_EXCEPTION_PROBLEMS
    elif row[0] in R44_13_RULED_ROWS or row[0] in R44_106_FINISHED_ROWS:
        exempted = R44_13_RULED_PROBLEMS
    else:
        exempted = ()
    for text in exempted:
        if text in problems:
            problems.remove(text)
        else:
            problems.append(f"exempted problem not observed: {text}")
    if observed.get("consumption_problems") != []:
        problems.append(f"SC5 consumption: {observed.get('consumption_problems')!r}")
    return problems


def test_every_extra_seal_write_boundary_has_two_rows(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(EXTRA_SEAL_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_EXTRA_SEAL_BOUNDARIES
    assert len(EXTRA_SEAL_ROWS) == 22
    assert seal_matrix_problems(EXTRA_SEAL_TABLE, EXTRA_SEAL_ROWS, observed) == []


def test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped() -> None:
    expected = EXPECTED_EXTRA_SEAL_BOUNDARIES
    assert seal_matrix_problems(EXTRA_SEAL_TABLE, EXTRA_SEAL_ROWS, expected) == []
    for position, row in enumerate(EXTRA_SEAL_ROWS):
        dropped = EXTRA_SEAL_ROWS[:position] + EXTRA_SEAL_ROWS[position + 1 :]
        path, index, name, side = _seal_key(EXTRA_SEAL_TABLE, row)
        assert seal_matrix_problems(EXTRA_SEAL_TABLE, dropped, expected) == [
            f"missing row {path} {index} {name} {side}"
        ], row


@pytest.mark.parametrize("path", list(EXTRA_SEAL_STARTS), ids=list(EXTRA_SEAL_STARTS))
def test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-53, HR44-03: a publish is planted in memory into this source's call site only,
    through the real publish seam. The new check reports both sides of it; the clean-run,
    recovery and VERIFY checks, in the same leg, do not; across all fourteen sources and the
    resume-authorization input only this source shows it."""
    plant = EXTRA_SEAL_PLANTS[path]
    site = EXTRA_SEAL_PLANT_SITES[path]
    install_sited_seal_phantom(plant, site, monkeypatch)
    observed = observed_seal_boundaries(EXTRA_SEAL_TABLE, tmp_path, monkeypatch, paths=[path])
    assert observed[path] == EXTRA_SEAL_PHANTOM_OBSERVED[path], observed
    rows = _rows_of(EXTRA_SEAL_ROWS, (path,))
    problems = seal_matrix_problems(EXTRA_SEAL_TABLE, rows, observed)
    index = EXTRA_SEAL_PHANTOM_INDEX[path]
    assert f"missing row {path} {index} phantom.json before" in problems, problems
    assert f"missing row {path} {index} phantom.json after" in problems, problems
    # With the plant still installed, the clean-run, recovery and VERIFY checks are blind to it.
    clean = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert clean == EXPECTED_BOUNDARIES
    assert matrix_problems(ROWS, clean) == []
    recovered = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert recovered == EXPECTED_RECOVERY_BOUNDARIES
    assert recovery_matrix_problems(RECOVERY_ROWS, recovered) == []
    verified = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert verified == EXPECTED_VERIFY_BOUNDARIES
    assert verify_matrix_problems(VERIFY_ROWS, verified) == []
    monkeypatch.undo()

    everything = observed_every_seal_source(
        (SEAL_TABLE, FRESH_FAILED_TABLE, EXTRA_SEAL_TABLE),
        tmp_path,
        monkeypatch,
        lambda patch: install_sited_seal_phantom(plant, site, patch),
        include_crosstalk=True,
    )
    monkeypatch.undo()
    assert [name for name, names in everything.items() if "phantom.json" in names] == [path]
    expected_all = {
        **EXPECTED_SEAL_BOUNDARIES,
        **EXPECTED_FRESH_FAILED_BOUNDARIES,
        **EXPECTED_EXTRA_SEAL_BOUNDARIES,
    }
    for name, names in everything.items():
        if name not in (path, CROSSTALK_PATH):
            assert names == expected_all[name], (name, everything)
    assert everything[CROSSTALK_PATH] == EXPECTED_CROSSTALK_BOUNDARIES, everything

    restored = observed_seal_boundaries(EXTRA_SEAL_TABLE, tmp_path, monkeypatch, paths=[path])
    monkeypatch.undo()
    assert restored[path] == EXPECTED_EXTRA_SEAL_BOUNDARIES[path]
    assert seal_matrix_problems(EXTRA_SEAL_TABLE, rows, restored) == []


def test_the_extra_seal_rows_are_spelled_by_hand() -> None:
    assert [row[0] for row in EXTRA_SEAL_ROWS] == list(range(83, 105))
    for row in EXTRA_SEAL_ROWS:
        assert len(row) == 12, row
        number, path, name, side, action, end_state, exit_code, stopped_at = row[:8]
        acquisitions, rebuilds, ledger, journal = row[8:]
        assert type(number) is int and type(name) is str, row
        assert side == ("before" if number % 2 else "after"), row
        assert path in EXTRA_SEAL_STARTS, row
        assert action in recovery.ACTIONS, row
        assert end_state in ("SEALED", "BLOCKED", "FAILED", "-"), row
        assert exit_code in (0, 30, 31, 33), row
        assert stopped_at in ("-", "AUTHORIZED", "CONSUMED", "ACQUIRING", "EVALUATING"), row
        assert type(acquisitions) is tuple and len(acquisitions) == 2, row
        assert all(type(count) is int for count in acquisitions), row
        assert all(type(count) is int for count in (rebuilds, ledger, journal)), row

    # By AST: the value bound to EXTRA_SEAL_ROWS holds only tuples and constants -- no call,
    # comprehension, loop, name or operator.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "EXTRA_SEAL_ROWS"
    ]
    assigned = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "EXTRA_SEAL_ROWS"
            for target in node.targets
        )
    ]
    assert len(values) == 1 and assigned == []
    [value] = values
    assert isinstance(value, ast.Tuple) and len(value.elts) == 22
    assert all(isinstance(element, ast.Tuple) for element in value.elts)
    kinds = {type(node) for node in ast.walk(value)}
    assert kinds <= {ast.Tuple, ast.Constant, ast.Load}, kinds


@pytest.mark.parametrize(
    "row", EXTRA_SEAL_ROWS, ids=[_recovery_row_id(row) for row in EXTRA_SEAL_ROWS]
)
def test_extra_seal_matrix_rows(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    driven = drive_seal_row(EXTRA_SEAL_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    assert extra_seal_row_problems(row, observed) == [], (
        extra_seal_row_problems(row, observed),
        observed,
    )
    assert observed["consumed_events"] == EXTRA_SEAL_CONSUMED_EVENTS[row[1]], observed
    published, terminal_sha256, package_sha256, reason = EXTRA_SEAL_NEXT[row[0]]
    assert driven["published"] == published, driven["published"]
    envelope = driven["envelope"]
    assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
    assert envelope["package_sha256"] == package_sha256, envelope
    assert envelope["reason_code"] == reason, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


def test_every_seal_call_site_is_pinned_and_named() -> None:
    """Every `_seal` call site of the entry module, found by AST, is pinned and has a named
    source; every sited plant names a site its own path covers."""
    sites = _seal_call_sites()
    assert set(SEAL_CALL_SITE_SOURCES) == {
        (function, ordinal) for function, found in sites.items() for ordinal in range(len(found))
    }
    assert {
        function: [reason for _first, _last, reason in found] for function, found in sites.items()
    } == EXPECTED_SEAL_CALL_SITES
    assert tuple(sites) == SEAL_CALL_SITE_FUNCTIONS
    named = {
        *SEAL_STARTS,
        *FRESH_FAILED_STARTS,
        *EXTRA_SEAL_STARTS,
        *RECOVERY_PATHS,
        "verify",
        "clean",
    }
    for site, sources in SEAL_CALL_SITE_SOURCES.items():
        assert sources != () and all(source in named for source in sources), (site, sources)
    for path, site in {**SEAL_PLANT_SITES, **EXTRA_SEAL_PLANT_SITES}.items():
        if isinstance(site, tuple):
            assert path in SEAL_CALL_SITE_SOURCES[(site[0], site[1])], (path, site)


@pytest.mark.parametrize("path", EARLIER_SEAL_SOURCES, ids=list(EARLIER_SEAL_SOURCES))
def test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The sited exclusivity matrix, completed: Task 1 shows the 10 earlier sources by the 10
    earlier sources, the extra completeness controls the 4 extra sources by all 14, and this the
    10 earlier sources by the 4 extra."""
    table = _seal_source_table(path)
    observed = observed_every_seal_source(
        (EXTRA_SEAL_TABLE,),
        tmp_path,
        monkeypatch,
        lambda patch: install_sited_seal_phantom(
            table["plants"][path], SEAL_PLANT_SITES[path], patch
        ),
        include_crosstalk=False,
    )
    monkeypatch.undo()
    assert observed == EXPECTED_EXTRA_SEAL_BOUNDARIES


def test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HR44-04's finding for 44-15's `finish` plant, which is state-agnostic at one call site:
    it fires at `finish`, `finish_blocked` and `finish_failed`. Each sited finish plant fires at
    its own source only."""
    observed = observed_every_seal_source(
        (SEAL_TABLE, EXTRA_SEAL_TABLE),
        tmp_path,
        monkeypatch,
        lambda patch: install_seal_phantom(SEAL_TABLE, "finish", patch),
        include_crosstalk=False,
    )
    monkeypatch.undo()
    assert [name for name, names in observed.items() if "phantom.json" in names] == [
        "finish",
        "finish_blocked",
        "finish_failed",
    ]
    states = {
        "finish": SEAL_PLANT_SITES["finish"],
        "finish_blocked": EXTRA_SEAL_PLANT_SITES["finish_blocked"],
        "finish_failed": EXTRA_SEAL_PLANT_SITES["finish_failed"],
    }
    for path, state in states.items():
        sited = observed_every_seal_source(
            (SEAL_TABLE, EXTRA_SEAL_TABLE),
            tmp_path,
            monkeypatch,
            lambda patch, state=state: install_sited_seal_phantom("_finishable", state, patch),
            include_crosstalk=False,
        )
        monkeypatch.undo()
        assert [name for name, names in sited.items() if "phantom.json" in names] == [path], sited


# ---------------------------------------------------------------------------------------------
# Gap closure 44-17: the case tree checked before the restore, and a wide module snapshot
# (R44-57, R44-59)
# ---------------------------------------------------------------------------------------------
#
# R44-57 ruled "Fix in gap plan 44-17" (JR44-01) and R44-59 "Fix all three in 44-17" (JR44-04
# here). 44-16's `_unfault_restore_and_check` restores the case tree and then compares it with
# the snapshot, so its tree assertion cannot fail, and on `EXTRA_SEAL_TABLE` it erases any
# sealing-time write before anything sees it. It is not edited. The hook below measures the tree
# first, against what the fault is entitled to write, and only then calls it. 44-16's
# three-module snapshot is not edited either; the wide snapshot below sits beside it.
# Nothing here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66. SC5 is still not met for rows
# 84-85 (R44-56).

# The entry module and the eight `hayes_verify` modules it binds.
RUN_SERVICE_MODULES: Final[tuple] = (
    entry,
    fixture_run,
    chain,
    lifecycle,
    recovery,
    entry.request_contract,
    store,
    entry.terminal,
    retained,
)
RUN_SERVICE_MODULE_NAMES: Final[tuple[str, ...]] = (
    "hayes_verify.run_service_entry",
    "hayes_verify.demo3_fixture_run",
    "hayes_verify.run_service_chain",
    "hayes_verify.run_service_lifecycle",
    "hayes_verify.run_service_recovery",
    "hayes_verify.run_service_request",
    "hayes_verify.run_service_store",
    "hayes_verify.run_service_terminal",
    "hayes_verify.run_service_retained",
)
# Captured at import (JR44-04), never from the live binding: a stand-in leaked before the fault
# would otherwise make the bound-file check vacuous.
REAL_BOUND_FILES_UNCHANGED: Final[Callable[..., bool]] = entry._bound_files_unchanged
# path: the case repository files the path's fault itself writes. `_install_fresh_failed_fault`'s
# two build-document wrappers are the only faults that write the case tree. The order is the
# 44-15 FAILED order, then `EXTRA_SEAL_STARTS`' order.
FAULT_TREE_ENTITLEMENT: Final[dict[str, list[str]]] = {
    "assembly_changed": ["docs/demo3/CRITERIA_RULING_RECORD.json"],
    "assembly_refused": [],
    "bound_changed": ["docs/demo3/CRITERIA_RULING_RECORD.json"],
    "package_refused": [],
    "raised": [],
    "verify_failed": [],
    "resume": [],
    "finish_blocked": [],
    "finish_failed": [],
}


def _fault_written_bytes(path: str, before: bytes | None) -> bytes | None:
    """The bytes the path's fault leaves in an entitled file whose bytes were `before`. It mirrors
    `_install_fresh_failed_fault`'s two writes: `assembly_changed` writes `b"{}"`, and
    `bound_changed` appends `b"\\n"`."""
    if path == "assembly_changed":
        return b"{}"
    if path == "bound_changed" and before is not None:
        return before + b"\n"
    return None


def _tree_change_problems(path: str, before: dict[str, bytes], now: dict[str, bytes]) -> list[str]:
    """Every way the case tree's change from `before` to `now` differs from exactly what the
    path's fault is entitled to write: a changed file it is not entitled to, an entitled file
    holding other bytes than the fault's own, and an entitled change not made."""
    entitled = FAULT_TREE_ENTITLEMENT[path]
    problems: list[str] = []
    for relative in sorted(set(before) | set(now)):
        if before.get(relative) == now.get(relative):
            continue
        if relative not in entitled:
            problems.append(f"unentitled change: {relative}")
        elif now.get(relative) != _fault_written_bytes(path, before.get(relative)):
            problems.append(f"entitled file holds other bytes: {relative}")
    for relative in entitled:
        if before.get(relative) == now.get(relative):
            problems.append(f"entitled change not made: {relative}")
    return problems


def _rebindings_across(modules: tuple[dict, ...]) -> list[str]:
    """Every name added, removed or bound to another object in `RUN_SERVICE_MODULES` relative to
    `modules`, as `module.name`, sorted per module."""
    rebound: list[str] = []
    for module, before in zip(RUN_SERVICE_MODULES, modules, strict=True):
        after = vars(module)
        for name in sorted(set(before) | set(after)):
            if name not in before or name not in after or before[name] is not after[name]:
                rebound.append(f"{module.__name__}.{name}")
    return rebound


def _run_service_rebindings() -> list[str]:
    return _rebindings_across(FAULT_SNAPSHOT["run_service_modules"])


def _snapshot_wide_then(
    install: Callable[[str, dict[str, Path], pytest.MonkeyPatch], None],
) -> Callable[[str, dict[str, Path], pytest.MonkeyPatch], None]:
    """A fault hook: snapshot every run-service module's bindings before anything is installed,
    then run 44-16's `_snapshot_then` hook (which clears `FAULT_SNAPSHOT`, snapshots its three
    modules and the case tree, and installs the fault), then record the path and the wide
    snapshot."""

    def fault(path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch) -> None:
        wide = tuple(dict(vars(module)) for module in RUN_SERVICE_MODULES)
        _snapshot_then(install)(path, roots, monkeypatch)
        FAULT_SNAPSHOT["path"] = path
        FAULT_SNAPSHOT["run_service_modules"] = wide

    return fault


def _wide_checked_set_up(
    set_up: Callable[[str, dict[str, Path], Path], dict],
) -> Callable[[str, dict[str, Path], Path], dict]:
    """A set-up that checks no binding of any run-service module differs after `set_up` runs
    (JR44-04): 44-16's `_extra_seal_set_up` checks only three modules."""

    def checked_set_up(path: str, roots: dict[str, Path], tmp_path: Path) -> dict:
        before = tuple(dict(vars(module)) for module in RUN_SERVICE_MODULES)
        overrides = set_up(path, roots, tmp_path)
        assert _rebindings_across(before) == []
        return overrides

    return checked_set_up


def _unfault_check_then_restore(monkeypatch: pytest.MonkeyPatch) -> None:
    """The checked `unfault` hook (JR44-01, R44-57). In this order: measure the case tree, record
    what changed in `FAULT_SNAPSHOT["changed"]`, and check the change is exactly the fault's
    entitlement, all before anything restores the tree; then run 44-16's restoring hook; then
    check no run-service module's binding differs from the wide pre-fault snapshot, and that the
    bound-file check captured at import holds over the restored tree."""
    root = Path(FAULT_SNAPSHOT["repository_root"])
    before = FAULT_SNAPSHOT["tree"]
    now = _case_tree_bytes(root)
    FAULT_SNAPSHOT["changed"] = sorted(
        relative for relative in set(before) | set(now) if before.get(relative) != now.get(relative)
    )
    assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
    _unfault_restore_and_check(monkeypatch)
    assert _run_service_rebindings() == []
    assert REAL_BOUND_FILES_UNCHANGED(root) is True


# 44-15's FAILED table and 44-16's extra table with the checked hooks. Neither table is mutated.
FRESH_FAILED_CHECKED_TABLE: Final[dict] = {
    **FRESH_FAILED_TABLE,
    "set_up": _wide_checked_set_up(_fresh_failed_set_up),
    "fault": _snapshot_wide_then(_install_fresh_failed_fault),
    "unfault": _unfault_check_then_restore,
}
EXTRA_SEAL_CHECKED_TABLE: Final[dict] = {
    **EXTRA_SEAL_TABLE,
    "set_up": _wide_checked_set_up(_extra_seal_set_up),
    "fault": _snapshot_wide_then(_install_extra_seal_fault),
    "unfault": _unfault_check_then_restore,
}


def _checked_table(path: str) -> dict:
    """The checked table a faulted source belongs to."""
    if path in FRESH_FAILED_STARTS:
        return FRESH_FAILED_CHECKED_TABLE
    if path in EXTRA_SEAL_STARTS:
        return EXTRA_SEAL_CHECKED_TABLE
    raise KeyError(path)


def test_the_wide_fault_snapshot_covers_every_run_service_module() -> None:
    """JR44-04, R44-59: the wide snapshot covers the entry module and every `hayes_verify` module
    it binds, which are also every `run_service_*.py` module; the bound-file check is the entry
    module's own function, captured at import."""
    names = tuple(module.__name__ for module in RUN_SERVICE_MODULES)
    assert names == RUN_SERVICE_MODULE_NAMES
    bound = {
        value.__name__
        for value in vars(entry).values()
        if isinstance(value, type(entry)) and value.__name__.startswith("hayes_verify.")
    }
    files = {
        f"hayes_verify.{module_path.stem}"
        for module_path in _tracked_run_service_files()
    }
    assert set(RUN_SERVICE_MODULE_NAMES) == {entry.__name__} | bound | files
    assert set(SNAPSHOT_MODULES) <= set(RUN_SERVICE_MODULES)
    assert REAL_BOUND_FILES_UNCHANGED is vars(entry)["_bound_files_unchanged"]
    assert REAL_BOUND_FILES_UNCHANGED.__module__ == entry.__name__
    assert REAL_BOUND_FILES_UNCHANGED.__qualname__ == "_bound_files_unchanged"


@pytest.mark.parametrize("path", list(FAULT_TREE_ENTITLEMENT), ids=list(FAULT_TREE_ENTITLEMENT))
def test_each_fault_changes_only_its_entitled_case_files(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """JR44-01, R44-57: over a full sealing invocation through the checked hook, each faulted
    source changes exactly the case files it is entitled to. The recorded change is taken before
    the restore, so this replaces 44-16's tree comparison, which runs after it. After the restore
    the tree is its start bytes and the bound-file check captured at import holds."""
    table = _checked_table(path)
    roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
    repository = roots["repository_root"]
    before = _case_tree_bytes(repository)
    for relative, data in before.items():
        assert data == (entry_tests.REPO_ROOT / relative).read_bytes(), relative
    _run_sealing(table, path, roots, overrides, REAL_PUBLISH, monkeypatch)
    monkeypatch.undo()
    assert FAULT_SNAPSHOT["path"] == path
    assert FAULT_SNAPSHOT["tree"] == before
    assert FAULT_SNAPSHOT["changed"] == FAULT_TREE_ENTITLEMENT[path]
    assert _case_tree_bytes(repository) == before
    assert REAL_BOUND_FILES_UNCHANGED(repository) is True


def test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(FRESH_FAILED_CHECKED_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
    assert seal_matrix_problems(FRESH_FAILED_CHECKED_TABLE, FRESH_FAILED_ROWS, observed) == []


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_rows_hold_with_the_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """JR44-01 and JR44-04, R44-57 and R44-59: rows 63-82 driven through the checked hooks hold
    every value `test_fresh_failed_rows_hold_over_a_restored_case_tree` pins."""
    driven = drive_seal_row(FRESH_FAILED_CHECKED_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    path = row[1]
    assert seal_row_problems(row, observed, []) == [], observed
    assert observed["consumed_events"] == ["0004-CONSUMED.json"], observed
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    envelope = driven["envelope"]
    _state, reason, _exit, _cause, terminal_sha256, _package = FRESH_FAILED_ENVELOPES[path]
    if (row[2], row[3]) == ("terminal.json", "before"):
        assert envelope["terminal_record_sha256"] == FRESH_FAILED_RESEALED_SHA256[path], envelope
        assert envelope["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", envelope
    else:
        assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
        assert envelope["reason_code"] == reason, envelope
    assert envelope["package_sha256"] is None, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


def test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    observed = observed_seal_boundaries(EXTRA_SEAL_CHECKED_TABLE, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert observed == EXPECTED_EXTRA_SEAL_BOUNDARIES
    assert len(EXTRA_SEAL_ROWS) == 22
    assert seal_matrix_problems(EXTRA_SEAL_CHECKED_TABLE, EXTRA_SEAL_ROWS, observed) == []


@pytest.mark.parametrize(
    "row", EXTRA_SEAL_ROWS, ids=[_recovery_row_id(row) for row in EXTRA_SEAL_ROWS]
)
def test_extra_seal_matrix_rows_with_the_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """JR44-01 and JR44-04, R44-57 and R44-59: rows 83-104 driven through the checked hooks hold
    every value `test_extra_seal_matrix_rows` pins, with the same exemptions through the same
    named constants. Rows 84-85 are no longer exempted under R44-56; row 86 stays under R44-13."""
    driven = drive_seal_row(EXTRA_SEAL_CHECKED_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    observed = driven["observed"]
    assert extra_seal_row_problems(row, observed) == [], (
        extra_seal_row_problems(row, observed),
        observed,
    )
    assert observed["consumed_events"] == EXTRA_SEAL_CONSUMED_EVENTS[row[1]], observed
    published, terminal_sha256, package_sha256, reason = EXTRA_SEAL_NEXT[row[0]]
    assert driven["published"] == published, driven["published"]
    envelope = driven["envelope"]
    assert envelope["terminal_record_sha256"] == terminal_sha256, envelope
    assert envelope["package_sha256"] == package_sha256, envelope
    assert envelope["reason_code"] == reason, envelope
    temporaries = [
        entry_path for entry_path, _data in driven["residue"] if "/.record-" in f"/{entry_path}"
    ]
    if row[3] == "before":
        assert [entry_path.rsplit("/", 1)[-1] for entry_path in temporaries] == [
            f".record-crash{driven['prefix'] + driven['index']}.tmp"
        ]
    else:
        assert temporaries == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-17: every `_seal` reference, the pre-ledger acquisition exemption, and the
# earlier sited plants against the clean, recovery and VERIFY sources (R44-58, R44-59)
# ---------------------------------------------------------------------------------------------
#
# R44-58 ruled "Fix both in 44-17" (JR44-02, JR44-03), and R44-59 "Fix all three in 44-17"
# (JR44-05 here). 44-16's call-site pin counts only `globals()["_seal"](...)` calls inside
# top-level functions, and is not edited; the reference test below counts every `_seal`
# reference a parser can see. A `_seal` name computed at run time is beyond any static check.
# `EXTRA_ACQUIRING_ROWS` is the pre-ledger case (precedent `FIRST_ROW_AFTER_LEDGER`), not an
# exemption under R44-56 or R44-13. Nothing here rules on T-44-53c, T-44-55c, T-44-59c or
# T-44-66. SC5 is still not met for rows 84-85 (R44-56).


def _seal_references(tree: ast.AST) -> dict[str, list[int]]:
    """Every `_seal` reference in `tree`, by kind, as sorted line numbers: a bare name, an
    attribute, an import alias (name or asname), a global or nonlocal declaration, a function or
    class definition, and the string constant `"_seal"`."""
    found: dict[str, list[int]] = {
        "names": [],
        "attributes": [],
        "aliases": [],
        "declarations": [],
        "definitions": [],
        "strings": [],
    }
    definition_types = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == "_seal":
            found["names"].append(node.lineno)
        elif isinstance(node, ast.Attribute) and node.attr == "_seal":
            found["attributes"].append(node.lineno)
        elif isinstance(node, ast.alias) and "_seal" in (node.name, node.asname):
            found["aliases"].append(node.lineno)
        elif isinstance(node, (ast.Global, ast.Nonlocal)) and "_seal" in node.names:
            found["declarations"].append(node.lineno)
        elif isinstance(node, definition_types) and node.name == "_seal":
            found["definitions"].append(node.lineno)
        elif isinstance(node, ast.Constant) and node.value == "_seal":
            found["strings"].append(node.lineno)
    return {kind: sorted(lines) for kind, lines in found.items()}


def test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites() -> None:
    """JR44-02, R44-58: "the call-site pin counts only `globals()["_seal"](...)` calls inside
    top-level functions", so a bare name, an alias, an attribute, `globals().get`, or a call
    inside a class method reaches the seal with no pinned site. Here every `_seal` reference in
    the entry module's AST is counted: the one top-level definition and the 14 string constants
    the pin already names, and nothing else. A name computed at run time is beyond any static
    check."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = _seal_references(tree)
    pinned = sum(len(sites) for sites in _seal_call_sites().values())
    assert found["names"] == [], found
    assert found["attributes"] == [], found
    assert found["aliases"] == [] and found["declarations"] == [], found
    definitions = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_seal"
    ]
    assert len(definitions) == 1, found
    assert len(found["definitions"]) == 1, found
    expected = sum(len(reasons) for reasons in EXPECTED_SEAL_CALL_SITES.values())
    assert len(found["strings"]) == pinned == expected == 14, (found, pinned, expected)


def test_no_other_src_module_refers_to_the_seal() -> None:
    """JR44-02's sweep, R44-58: no `*.py` under `src` other than the entry module refers to
    `_seal` in any form `_seal_references` counts. It reads src and writes nothing."""
    entry_path = Path(entry.__file__).resolve()
    source_root = entry_path.parents[1]
    scanned: list[Path] = []
    references: list[str] = []
    for path in _tracked_src_python_files():
        if path.resolve() == entry_path:
            continue
        scanned.append(path.resolve())
        tree = ast.parse(path.read_text(encoding="utf-8"))
        relative = path.relative_to(source_root).as_posix()
        for kind, lines in _seal_references(tree).items():
            references.extend(f"{relative}:{kind}:{line}" for line in lines)
    siblings = {path.resolve() for path in _tracked_run_service_files()}
    siblings.discard(entry_path)
    assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned))
    assert references == []


def test_the_pre_ledger_acquisition_exemption_is_row_87_only(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """JR44-03, R44-58: row 87 crashes before the resumed run publishes its ledger record
    `RSA-PHASE41-TEST-01.json`, so the next invocation runs RESUME again and acquires once;
    `acq_total` is still at most 1. The precedent is `FIRST_ROW_AFTER_LEDGER`. This is the third
    exemption 44-16 did not name. It is not under R44-56 or R44-13, and it is now pinned to one
    row and one raw problem so it cannot grow."""
    assert EXTRA_ACQUIRING_ROWS == (87,)
    rows = {row[0]: row for row in EXTRA_SEAL_ROWS}
    row = rows[87]
    assert row[1:4] == ("resume", "RSA-PHASE41-TEST-01.json", "before"), row
    assert row[8] == (1, 1), row
    driven = drive_seal_row(EXTRA_SEAL_CHECKED_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    raw = recovery_row_problems(row, {**driven["observed"], "consumption_problems": []})
    assert raw == ["SC5 acq_next: 1 acquisitions in recovery"], raw
    assert extra_seal_row_problems(row, driven["observed"]) == [], driven["observed"]


@pytest.mark.parametrize("path", EARLIER_SEAL_SOURCES, ids=list(EARLIER_SEAL_SOURCES))
def test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """JR44-05, R44-59: under each of the ten earlier sited plants, the clean-run, recovery and
    VERIFY observations equal their expected lists. No `matrix_problems(...) == []` line is
    asserted: each is implied by the equality before it (JR44-05's first point)."""
    table = _seal_source_table(path)
    install_sited_seal_phantom(table["plants"][path], SEAL_PLANT_SITES[path], monkeypatch)
    clean = observed_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert clean == EXPECTED_BOUNDARIES, clean
    recovered = observed_recovery_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert recovered == EXPECTED_RECOVERY_BOUNDARIES, recovered
    verified = observed_verify_boundaries(tmp_path, monkeypatch)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    assert verified == EXPECTED_VERIFY_BOUNDARIES, verified
    monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# Gap closure 44-18: the bound-file chain pinned at import, every reached module's state,
# directories, the next invocation's tree, and the entitlement measured before the restore
# (R44-61, R44-62, R44-65)
# ---------------------------------------------------------------------------------------------
#
# R44-61 ruled "Fix all three in 44-18" (KR44-01 here), R44-62 "Fix all five in 44-18" (KR44-04,
# KR44-05 and KR44-06 here), and R44-65 "Fix in 44-18" (the next invocation's tree). 44-17's
# `REAL_BOUND_FILES_UNCHANGED` is captured at import but reaches entry globals at call time, its
# wide snapshot is identity-only over eight modules, its tree bytes list files only, and nothing
# checked the next invocation's tree. None of 44-17's helpers is edited, and `drive_seal_row` is
# not edited. The pins cover the 15 module pairs, the 12 stdlib entry points and the pin table's
# content; they do not cover stdlib internals, C-level methods or the interpreter. Nothing here
# rules on T-44-53c, T-44-55c, T-44-59c or T-44-66. SC5 is still not met for rows 84-85
# (R44-56).

# The import-time value of a name a module's dict does not hold.
_ABSENT: Final[object] = object()
# The bound-file pins, copied at import (KR44-01): the digest check below reads this copy only.
PINNED_BOUND_AT_IMPORT: Final[dict[str, str]] = dict(entry.PINNED_BOUND_FILE_SHA256S)
# Every `(module, name)` global the bound-file check reaches at call time, derived from source by
# `_bound_chain_globals_derived` and pinned here by hand.
BOUND_CHAIN_GLOBALS: Final[tuple[tuple[str, str], ...]] = (
    ("hayes_verify.run_service_chain", "hashlib"),
    ("hayes_verify.run_service_chain", "sha256_hex"),
    ("hayes_verify.run_service_entry", "OSError"),
    ("hayes_verify.run_service_entry", "PINNED_BOUND_FILE_SHA256S"),
    ("hayes_verify.run_service_entry", "Path"),
    ("hayes_verify.run_service_entry", "TypeError"),
    ("hayes_verify.run_service_entry", "ValueError"),
    ("hayes_verify.run_service_entry", "_RUN_BOUND_FILE_CHECKS"),
    ("hayes_verify.run_service_entry", "_bound_files_pinned"),
    ("hayes_verify.run_service_entry", "_bound_files_unchanged"),
    ("hayes_verify.run_service_entry", "_first_refusal"),
    ("hayes_verify.run_service_entry", "chain"),
    ("hayes_verify.run_service_entry", "dict"),
    ("hayes_verify.run_service_entry", "globals"),
    ("hayes_verify.run_service_entry", "type"),
)
BOUND_CHAIN_AT_IMPORT: Final[dict[tuple[str, str], object]] = {
    pair: vars(sys.modules[pair[0]]).get(pair[1], _ABSENT) for pair in BOUND_CHAIN_GLOBALS
}
# The stdlib entry points the chain and the digest check below call (plan-checker W2). The path
# methods are resolved on `WindowsPath`, the class `Path()` instantiates here (W-C), so an
# override on `Path` or `PurePath` is seen through the MRO.
STDLIB_CHAIN_GLOBALS: Final[tuple[tuple[str, str], ...]] = (
    ("builtins", "OSError"),
    ("builtins", "TypeError"),
    ("builtins", "ValueError"),
    ("builtins", "dict"),
    ("builtins", "globals"),
    ("builtins", "type"),
    ("hashlib", "sha256"),
    ("pathlib", "Path"),
    ("pathlib", "WindowsPath"),
    ("pathlib", "WindowsPath.__truediv__"),
    ("pathlib", "WindowsPath.is_file"),
    ("pathlib", "WindowsPath.read_bytes"),
)


def _resolve(module: str, dotted: str) -> object:
    """The object `dotted` names in `sys.modules[module]`, one `getattr` per part."""
    value: object = sys.modules[module]
    for part in dotted.split("."):
        value = getattr(value, part)
    return value


STDLIB_CHAIN_AT_IMPORT: Final[dict[tuple[str, str], object]] = {
    pair: _resolve(*pair) for pair in STDLIB_CHAIN_GLOBALS
}


def _local_names(node: ast.FunctionDef) -> set[str]:
    """The parameter names of `node`, every name it stores or deletes, and every `except` alias."""
    names = {argument.arg for argument in ast.walk(node.args) if isinstance(argument, ast.arg)}
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name) and isinstance(sub.ctx, (ast.Store, ast.Del)):
            names.add(sub.id)
        elif isinstance(sub, ast.ExceptHandler) and sub.name:
            names.add(sub.name)
    return names


def _bound_chain_globals_derived() -> set[tuple[str, str]]:
    """Every `(module, name)` global the bound-file check reaches, derived from source by an AST
    closure from `_bound_files_unchanged` (KR44-01). It walks each reached function's body and
    collects every name loaded that is not local, every `module.attr` whose base is a
    `hayes_verify` module bound in the function's module, every literal key of `globals()[...]`,
    and each predicate name of a global holding `(code, predicate_name)` string pairs. It recurses
    into each reached function defined in its own module. A new dispatch shape in src (any other
    runtime lookup) needs this derivation extended."""
    import inspect

    module_type = type(entry)

    def is_hayes(value: object) -> bool:
        return isinstance(value, module_type) and (
            value.__name__ == "hayes_verify" or value.__name__.startswith("hayes_verify.")
        )

    found: set[tuple[str, str]] = set()
    seen: set[tuple[str, str]] = set()
    pending: list[tuple[object, str]] = [(entry, "_bound_files_unchanged")]

    def visit(owner: object, reference: str) -> None:
        found.add((owner.__name__, reference))
        value = vars(owner).get(reference, _ABSENT)
        if inspect.isfunction(value) and value.__module__ == owner.__name__:
            pending.append((owner, reference))
        if (
            isinstance(value, tuple)
            and value
            and all(
                isinstance(pair, tuple)
                and len(pair) == 2
                and all(isinstance(text, str) for text in pair)
                for pair in value
            )
        ):
            for _code, predicate in value:
                visit(owner, predicate)

    while pending:
        module, name = pending.pop()
        if (module.__name__, name) in seen:
            continue
        seen.add((module.__name__, name))
        found.add((module.__name__, name))
        tree = ast.parse(Path(module.__file__).read_text(encoding="utf-8"))
        node = next(
            item for item in tree.body if isinstance(item, ast.FunctionDef) and item.name == name
        )
        local = _local_names(node)
        for sub in (inner for statement in node.body for inner in ast.walk(statement)):
            if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load) and sub.id not in local:
                visit(module, sub.id)
            elif isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name):
                target = vars(module).get(sub.value.id)
                if sub.value.id not in local and is_hayes(target):
                    visit(target, sub.attr)
            if (
                isinstance(sub, ast.Subscript)
                and isinstance(sub.value, ast.Call)
                and isinstance(sub.value.func, ast.Name)
                and sub.value.func.id == "globals"
                and isinstance(sub.slice, ast.Constant)
                and isinstance(sub.slice.value, str)
            ):
                visit(module, sub.slice.value)
    return found


def _bound_chain_problems() -> list[str]:
    """Every chain pair and stdlib entry point that is not its import-time object, then whether
    the pin table's content differs from the copy taken at import (KR44-01, KR44-05 K10)."""
    problems = [
        f"{module}.{name}"
        for module, name in BOUND_CHAIN_GLOBALS
        if vars(sys.modules[module]).get(name, _ABSENT) is not BOUND_CHAIN_AT_IMPORT[(module, name)]
    ]
    problems += [
        f"{module}.{dotted}"
        for module, dotted in STDLIB_CHAIN_GLOBALS
        if _resolve(module, dotted) is not STDLIB_CHAIN_AT_IMPORT[(module, dotted)]
    ]
    if vars(entry).get("PINNED_BOUND_FILE_SHA256S") != PINNED_BOUND_AT_IMPORT:
        problems.append("pin table content differs")
    return problems


def _bound_files_match_import_pins(root: Path) -> bool:
    """Whether every bound file under `root` hashes to the digest copied at import. It reads no
    entry global (KR44-01), so no stand-in leaked into the entry module can make it vacuous."""
    import hashlib

    if not PINNED_BOUND_AT_IMPORT:
        return False
    for relative, digest in PINNED_BOUND_AT_IMPORT.items():
        path = Path(root) / relative
        if not path.is_file():
            return False
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            return False
    return True


# The container types whose content the module-state snapshot copies (KR44-05).
_STATE_CONTAINER_TYPES: Final[tuple[type, ...]] = (dict, list, set, bytearray, tuple, frozenset)
# Every `hayes_verify` module the run service reaches, from `RUN_SERVICE_MODULES` through
# module-valued globals and the `__module__` of every function or class a reached module binds.
RUN_SERVICE_REACH_NAMES: Final[tuple[str, ...]] = (
    "hayes_verify.aa4_run_record_sink",
    "hayes_verify.demo1a_assessment_package_writer",
    "hayes_verify.demo1a_contracts",
    "hayes_verify.demo2_evidence_acquisition",
    "hayes_verify.demo2_supplied_artifact_seam",
    "hayes_verify.demo3_comparison_kinds",
    "hayes_verify.demo3_control_collectors",
    "hayes_verify.demo3_control_evaluators",
    "hayes_verify.demo3_fixture_run",
    "hayes_verify.run_service_chain",
    "hayes_verify.run_service_entry",
    "hayes_verify.run_service_lifecycle",
    "hayes_verify.run_service_recovery",
    "hayes_verify.run_service_request",
    "hayes_verify.run_service_retained",
    "hayes_verify.run_service_store",
    "hayes_verify.run_service_terminal",
)
RUN_SERVICE_REACH: Final[tuple] = tuple(sys.modules[name] for name in RUN_SERVICE_REACH_NAMES)


def _run_service_reach_names() -> tuple[str, ...]:
    """The sorted names of the `hayes_verify` modules reachable from `RUN_SERVICE_MODULES`
    through module-valued globals and the `__module__` of every function or class a reached
    module binds (KR44-05)."""
    import inspect

    module_type = type(entry)

    def is_hayes(value: object) -> bool:
        return isinstance(value, module_type) and (
            value.__name__ == "hayes_verify" or value.__name__.startswith("hayes_verify.")
        )

    modules = {module.__name__: module for module in RUN_SERVICE_MODULES}
    pending = list(modules.values())
    while pending:
        module = pending.pop()
        for value in list(vars(module).values()):
            target = None
            if isinstance(value, module_type):
                target = value
            elif inspect.isfunction(value) or inspect.isclass(value):
                target = sys.modules.get(getattr(value, "__module__", None) or "")
            if is_hayes(target) and target.__name__ not in modules:
                modules[target.__name__] = target
                pending.append(target)
    return tuple(sorted(modules))


def _module_state() -> dict:
    """Every reached module's bindings, and a deep copy of every container value it binds."""
    import copy

    bindings = {module.__name__: dict(vars(module)) for module in RUN_SERVICE_REACH}
    contents = {
        (module.__name__, key): copy.deepcopy(value)
        for module in RUN_SERVICE_REACH
        for key, value in vars(module).items()
        if key != "__builtins__" and isinstance(value, _STATE_CONTAINER_TYPES)
    }
    return {"bindings": bindings, "contents": contents}


def _module_state_changes(before: dict) -> list[str]:
    """Every name added, removed or bound to another object in a reached module relative to
    `before`, sorted per module, then every container value whose content differs."""
    changes: list[str] = []
    for module in RUN_SERVICE_REACH:
        name = module.__name__
        then = before["bindings"][name]
        now = vars(module)
        for key in sorted(set(then) | set(now)):
            if key not in then or key not in now or then[key] is not now[key]:
                changes.append(f"{name}.{key}")
    for (name, key), value in before["contents"].items():
        if vars(sys.modules[name]).get(key, _ABSENT) != value:
            changes.append(f"{name}.{key} content")
    return changes


# The five tracked files `_case` copies, and the six directories of a case tree.
CASE_TREE_FILES: Final[tuple[str, ...]] = (
    "docs/demo3/CRITERIA_RULING_RECORD.json",
    "docs/demo3/DESIGN_RULING_RECORD.json",
    "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json",
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
    "docs/demo3/PER_CONTROL_DESIGN_RECORD.json",
)
CASE_TREE_DIRECTORIES: Final[tuple[str, ...]] = (
    ".git/",
    ".planning/",
    "docs/",
    "docs/demo3/",
    "evidence/",
    "generated/",
)
# R44-67: the pristine case tree, the five files at their tracked bytes plus the six directories,
# captured at import. No driver sets it.
PRISTINE_CASE_TREE: Final[dict[str, bytes | None]] = {
    **{relative: (entry_tests.REPO_ROOT / relative).read_bytes() for relative in CASE_TREE_FILES},
    **{directory: None for directory in CASE_TREE_DIRECTORIES},
}


def _case_tree_entries(root: Path) -> dict[str, bytes | None]:
    """Every file under `root` to its bytes and every directory to None under `relative + "/"`,
    keyed by POSIX paths relative to `root` (KR44-04)."""
    entries: dict[str, bytes | None] = {}
    for path in sorted(Path(root).rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_dir():
            entries[relative + "/"] = None
        elif path.is_file():
            entries[relative] = path.read_bytes()
    return entries


def _directory_changes(before: dict, now: dict) -> list[str]:
    """Every directory added to, then removed from, the case tree between `before` and `now`."""
    then = {key for key in before if key.endswith("/")}
    current = {key for key in now if key.endswith("/")}
    added = [f"directory added: {directory}" for directory in sorted(current - then)]
    removed = [f"directory removed: {directory}" for directory in sorted(then - current)]
    return added + removed


def _snapshot_state_then(
    fault_hook: Callable[[str, dict[str, Path], pytest.MonkeyPatch], None],
) -> Callable[[str, dict[str, Path], pytest.MonkeyPatch], None]:
    """A fault hook: take the case tree's entries and the reached modules' state before anything
    is installed, run `fault_hook` (44-17's, which clears `FAULT_SNAPSHOT`), then record both."""

    def fault(path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch) -> None:
        entries = _case_tree_entries(roots["repository_root"])
        state = _module_state()
        fault_hook(path, roots, monkeypatch)
        FAULT_SNAPSHOT["entries"] = entries
        FAULT_SNAPSHOT["state"] = state

    return fault


def _unfault_check_state_then_restore(monkeypatch: pytest.MonkeyPatch) -> None:
    """The `unfault` hook of R44-61 and R44-62. In this order: record the case tree's entries and
    check no directory was added or removed, before anything restores the tree (KR44-04); run
    44-17's hook; check the bound-file chain against its import-time pins and the bound files
    against the digests copied at import (KR44-01); check every reached module's bindings and
    container content against the pre-fault snapshot (KR44-05)."""
    root = Path(FAULT_SNAPSHOT["repository_root"])
    entries = _case_tree_entries(root)
    FAULT_SNAPSHOT["entries_before_restore"] = entries
    assert _directory_changes(FAULT_SNAPSHOT["entries"], entries) == []
    _unfault_check_then_restore(monkeypatch)
    assert _bound_chain_problems() == []
    assert _bound_files_match_import_pins(root) is True
    assert _module_state_changes(FAULT_SNAPSHOT["state"]) == []


# 44-17's checked tables with the state-checked hooks. Neither 44-17 table is mutated.
FRESH_FAILED_STATE_CHECKED_TABLE: Final[dict] = {
    **FRESH_FAILED_CHECKED_TABLE,
    "fault": _snapshot_state_then(_snapshot_wide_then(_install_fresh_failed_fault)),
    "unfault": _unfault_check_state_then_restore,
}
EXTRA_SEAL_STATE_CHECKED_TABLE: Final[dict] = {
    **EXTRA_SEAL_CHECKED_TABLE,
    "fault": _snapshot_state_then(_snapshot_wide_then(_install_extra_seal_fault)),
    "unfault": _unfault_check_state_then_restore,
}


def _state_checked_table(path: str) -> dict:
    """The state-checked table a faulted source belongs to."""
    if path in FRESH_FAILED_STARTS:
        return FRESH_FAILED_STATE_CHECKED_TABLE
    if path in EXTRA_SEAL_STARTS:
        return EXTRA_SEAL_STATE_CHECKED_TABLE
    raise KeyError(path)


# R44-65: the next invocation may change no case-tree file or directory.
NEXT_INVOCATION_ENTITLEMENT: Final[tuple[str, ...]] = ()


def _next_tree_changes(before: dict, now: dict) -> list[str]:
    """Every case-tree entry whose presence or bytes differ between `before` and `now` and that
    is not in `NEXT_INVOCATION_ENTITLEMENT`."""
    return [
        f"unentitled change: {key}"
        for key in sorted(set(before) | set(now))
        if before.get(key, _ABSENT) != now.get(key, _ABSENT)
        and key not in NEXT_INVOCATION_ENTITLEMENT
    ]


def drive_seal_row_with_the_next_tree_checked(
    table: dict, row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict:
    """A checked copy of `drive_seal_row` (R44-65), which is not edited: the same body, with the
    case tree checked pristine before the next invocation (R44-67) and measured around it
    against the empty `NEXT_INVOCATION_ENTITLEMENT`. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
    path, side = row[1], row[3]
    index = _seal_key(table, row)[1]
    prefix = table["prefix"][path]
    counts = _counting_seams(monkeypatch)
    roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
    store_root, repository_root = roots["store_root"], roots["repository_root"]
    with pytest.raises(SimulatedCrash):
        _run_sealing(
            table, path, roots, overrides, crashing_seam(prefix + index, side, []), monkeypatch
        )
    crashed = dict(counts)
    residue = _target_snapshot(store_root)
    before_next = _case_tree_entries(repository_root)
    assert before_next == PRISTINE_CASE_TREE

    recorded = dispatch_recorder(monkeypatch)
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    envelope = _run(
        store_root,
        repository_root,
        **{
            key: value
            for key, value in _seal_arguments(
                table, path, roots, overrides, sealing=False
            ).items()
            # R65-01 (DDEBT-01): rows 46/47 finish with `_run`'s bound default set.
            if not (key == "applicability_records" and row[0] in R65_01_BOUND_FINISH_ROWS)
        },
    )
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    after_next = _case_tree_entries(repository_root)
    assert _next_tree_changes(before_next, after_next) == []

    state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    record = state["record"]
    stopped_at = "-" if record is None or record["stopped_at"] is None else record["stopped_at"]
    observed = {
        "action": dispatched_action(row, recorded),
        "terminal_state": "-" if envelope["terminal_state"] is None else envelope["terminal_state"],
        "reason": envelope["reason_code"],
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
        "prefix": prefix,
    }


def test_the_bound_file_chain_is_pinned_at_import() -> None:
    """KR44-01, R44-61: "The bound-file check "captured at import" still runs through live module
    globals". Here the 15 module pairs it reaches equal their derivation from source, the tracked
    bound files hash to the digests copied at import, no pair or stdlib entry point differs from
    its import-time object, the pin table's content is unchanged, and `Path()` instantiates the
    pinned `WindowsPath`. Boundary: stdlib internals below those entry points, C-level methods
    and the interpreter are not pinned."""
    assert set(BOUND_CHAIN_GLOBALS) == _bound_chain_globals_derived()
    assert _bound_files_match_import_pins(entry_tests.REPO_ROOT) is True
    assert _bound_chain_problems() == []
    assert tuple(sorted(PINNED_BOUND_AT_IMPORT)) == CASE_TREE_FILES
    assert type(Path()) is _platform_path_class()


def test_the_module_state_snapshot_covers_every_module_the_run_service_reaches() -> None:
    """KR44-05, R44-62: the snapshot covers the 17 `hayes_verify` modules the run service
    reaches, a superset of 44-17's eight, and copies the pin table's content."""
    names = tuple(module.__name__ for module in RUN_SERVICE_REACH)
    assert names == RUN_SERVICE_REACH_NAMES
    assert _run_service_reach_names() == RUN_SERVICE_REACH_NAMES
    assert set(RUN_SERVICE_MODULE_NAMES) <= set(RUN_SERVICE_REACH_NAMES)
    state = _module_state()
    assert ("hayes_verify.run_service_entry", "PINNED_BOUND_FILE_SHA256S") in state["contents"]
    assert _module_state_changes(state) == []


@pytest.mark.parametrize("path", list(FAULT_TREE_ENTITLEMENT), ids=list(FAULT_TREE_ENTITLEMENT))
def test_each_fault_changes_only_its_entitlement_measured_before_the_restore(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """KR44-06, R44-62: the start is exactly the five case files at their tracked bytes and the
    six directories, and the tree the state-checked hook recorded before the restore is the start
    plus the fault's literal bytes. Neither `_tree_change_problems` nor `_fault_written_bytes` is
    used, and there is no post-restore line."""
    table = _state_checked_table(path)
    roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
    repository = roots["repository_root"]
    start = _case_tree_entries(repository)
    files = tuple(sorted(relative for relative in start if not relative.endswith("/")))
    assert files == CASE_TREE_FILES, files
    directories = tuple(sorted(relative for relative in start if relative.endswith("/")))
    assert directories == CASE_TREE_DIRECTORIES, directories
    for relative in files:
        assert start[relative] == (entry_tests.REPO_ROOT / relative).read_bytes(), relative
    _run_sealing(table, path, roots, overrides, REAL_PUBLISH, monkeypatch)
    monkeypatch.undo()
    expected = dict(start)
    for relative in FAULT_TREE_ENTITLEMENT[path]:
        if path == "assembly_changed":
            expected[relative] = b"{}"
        else:
            expected[relative] = start[relative] + b"\n"
    # A consistency guard (the record is this run's); no threat row credits it.
    assert FAULT_SNAPSHOT["path"] == path
    assert FAULT_SNAPSHOT["entries_before_restore"] == expected


@pytest.mark.parametrize("row", SEAL_ROWS, ids=[_recovery_row_id(row) for row in SEAL_ROWS])
def test_seal_matrix_rows_with_the_next_invocation_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-65: rows 45-62 driven through the checked copy of `drive_seal_row`: the case tree is
    pristine before the next invocation, which changes no file or directory, and no reached
    module differs after `monkeypatch.undo()` from before the case was built."""
    before = _module_state()
    driven = drive_seal_row_with_the_next_tree_checked(SEAL_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    expected_problems, expected_events = SEAL_CONSUMPTION[row[1]]
    assert seal_row_problems(row, driven["observed"], expected_problems) == [], driven["observed"]
    assert driven["observed"]["consumed_events"] == expected_events, driven["observed"]
    assert driven["published"] == SEAL_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-61, R44-62 and R44-65: rows 63-82 driven through the state-checked table and the
    checked copy of `drive_seal_row`."""
    before = _module_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        FRESH_FAILED_STATE_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert seal_row_problems(row, driven["observed"], []) == [], driven["observed"]
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []


@pytest.mark.parametrize(
    "row", EXTRA_SEAL_ROWS, ids=[_recovery_row_id(row) for row in EXTRA_SEAL_ROWS]
)
def test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-61, R44-62 and R44-65: rows 83-104 driven through the state-checked table and the
    checked copy of `drive_seal_row`, with the same exemptions through `extra_seal_row_problems`.
    Rows 84-85 are no longer exempted under R44-56; row 86 stays under R44-13."""
    before = _module_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        EXTRA_SEAL_STATE_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert extra_seal_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == EXTRA_SEAL_NEXT[row[0]][0], driven["published"]
    assert _module_state_changes(before) == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-18: dynamic name access allowlisted in the entry module and every other src
# module (R44-61)
# ---------------------------------------------------------------------------------------------
#
# R44-61 ruled "Fix all three in 44-18" (KR44-02 here). 44-17's reference test counts literal
# `_seal` references only, and is not edited. 44-17's record said a computed name is "beyond any
# static check"; KR44-02 showed that too strong. The rule below covers the listed builtins
# (called or used as values), the listed name-argument calls, the listed attributes, `getmembers`
# and `builtins`. It does not cover a lookup through any other callable or native code.

# Dynamic builtins matched as bare names only: an attribute match flags `re.compile`.
BUILTIN_DYNAMIC_CALLS: Final[tuple[str, ...]] = (
    "__import__",
    "compile",
    "eval",
    "exec",
    "locals",
    "vars",
)
# Calls that take an attribute name, and the position of that name.
NAME_ARGUMENT_CALLS: Final[dict[str, int]] = {
    "getattr": 1,
    "setattr": 1,
    "delattr": 1,
    "hasattr": 1,
    "getattr_static": 1,
    "attrgetter": 0,
    "methodcaller": 0,
}
ALWAYS_DYNAMIC_CALLS: Final[tuple[str, ...]] = ("import_module", "__getattribute__")
NAMESPACE_ATTRIBUTES: Final[tuple[str, ...]] = ("__dict__", "__globals__", "f_globals")
# W1: these builtins used as a value (aliased, passed, stored) rather than called by name.
DYNAMIC_BUILTIN_NAMES: Final[tuple[str, ...]] = (
    "__import__",
    "compile",
    "delattr",
    "eval",
    "exec",
    "getattr",
    "globals",
    "hasattr",
    "locals",
    "setattr",
    "vars",
)
# W1: names that expose a whole namespace, flagged wherever they occur.
NAMESPACE_NAMES: Final[tuple[str, ...]] = ("getmembers", "builtins", "__builtins__")
# W-D: these names or attributes used as a value rather than called.
DYNAMIC_ATTRIBUTE_NAMES: Final[tuple[str, ...]] = (
    "__getattribute__",
    "attrgetter",
    "getattr_static",
    "import_module",
    "methodcaller",
)
# `namespace = globals()` behind `namespace[predicate_name]` in `_first_refusal`.
ENTRY_DYNAMIC_NAME_ACCESS: Final[tuple[tuple[str, str, str], ...]] = (
    ("_first_refusal", "globals", "globals()"),
)
# Every other src module's dynamic name access: `(relative to src, owner, kind, text)`.
SRC_DYNAMIC_NAME_ACCESS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("hayes_verify/demo0_runtime_gap_matrix.py", "<module>", "globals", "globals()"),
    ("hayes_verify/demo0_summary.py", "resolve_provenance_value", "globals", "globals()"),
    (
        "hayes_verify/demo1a_control_collectors.py",
        "assemble_control_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_control_evaluators.py",
        "_evidence_quality_codes",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_control_evaluators.py",
        "evaluate_control_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_evidence_acquisition.py",
        "acquire_repository_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_profile_approval_gate.py",
        "approved_profile_refusal",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_target_resolution.py",
        "target_resolution_refusal",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1b_evidence_acquisition.py",
        "acquire_live_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1b_live_target_resolution.py",
        "live_target_resolution",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo2_evidence_acquisition.py", "_walk", "globals", "globals()"),
    ("hayes_verify/demo2_evidence_acquisition.py", "_walk_classes", "globals", "globals()"),
    (
        "hayes_verify/demo2_supplied_artifact_seam.py",
        "SuppliedArtifactSeam",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_comparison_kinds.py", "compare", "globals", "globals()"),
    (
        "hayes_verify/demo3_control_collectors.py",
        "collect_every_control",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_applicability_stop_of",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_evaluate_past_applicability",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_control_evaluators.py", "_evaluator_answer", "globals", "globals()"),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_evidence_quality_codes",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "criterion_availability_code",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_fixture_run.py", "_first_output_refusal", "globals", "globals()"),
    (
        "hayes_verify/demo3_fixture_run.py",
        "_identity_reaches_protected",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_fixture_run.py", "_refuse_unless", "globals", "globals()"),
    ("hayes_verify/demo3_fixture_run.py", "seal_document", "globals", "globals()"),
    ("hayes_verify/run_service_request.py", "_first_refusal", "globals", "globals()"),
    ("hayes_verify/run_service_store.py", "_first_refusal", "globals", "globals()"),
    ("hayes_verify/run_service_store.py", "_identity_reaches", "globals", "globals()"),
)


def _dynamic_name_access(tree: ast.Module) -> list[tuple[str, str, str]]:
    """Every dynamic name or namespace access in `tree`, as sorted `(owner, kind, text)` with
    `owner` the enclosing top-level definition's name or `"<module>"` (KR44-02): `call`, a
    bare-name dynamic builtin call or any `import_module`/`__getattribute__` call; `name`, a
    name-argument call whose name is not a string literal; `globals`, a bare `globals()` that is
    not directly subscripted by a string literal; `namespace`, any `__dict__`, `__globals__` or
    `f_globals`; `alias`, a dynamic builtin or attribute name used other than as a call's
    function; `members`, any `getmembers`, `builtins` or `__builtins__`, or an import of them."""

    def is_string(node: ast.AST) -> bool:
        return isinstance(node, ast.Constant) and isinstance(node.value, str)

    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        constant_keyed = {
            id(node.value)
            for node in ast.walk(top)
            if isinstance(node, ast.Subscript) and is_string(node.slice)
        }
        called = {id(node.func) for node in ast.walk(top) if isinstance(node, ast.Call)}
        for node in ast.walk(top):
            if isinstance(node, ast.Call):
                bare = node.func.id if isinstance(node.func, ast.Name) else None
                attribute = node.func.attr if isinstance(node.func, ast.Attribute) else None
                name = bare or attribute
                if bare in BUILTIN_DYNAMIC_CALLS or name in ALWAYS_DYNAMIC_CALLS:
                    found.append((owner, "call", ast.unparse(node)))
                elif name in NAME_ARGUMENT_CALLS:
                    arguments = node.args[NAME_ARGUMENT_CALLS[name] :]
                    if not arguments or not is_string(arguments[0]):
                        found.append((owner, "name", ast.unparse(node)))
                elif bare == "globals" and id(node) not in constant_keyed:
                    found.append((owner, "globals", ast.unparse(node)))
            elif isinstance(node, ast.Attribute) and node.attr in NAMESPACE_ATTRIBUTES:
                found.append((owner, "namespace", ast.unparse(node)))
            if (
                isinstance(node, ast.Name)
                and isinstance(node.ctx, ast.Load)
                and node.id in DYNAMIC_BUILTIN_NAMES
                and id(node) not in called
            ):
                found.append((owner, "alias", node.id))
            if id(node) not in called and (
                (
                    isinstance(node, ast.Name)
                    and isinstance(node.ctx, ast.Load)
                    and node.id in DYNAMIC_ATTRIBUTE_NAMES
                )
                or (
                    isinstance(node, ast.Attribute)
                    and isinstance(node.ctx, ast.Load)
                    and node.attr in DYNAMIC_ATTRIBUTE_NAMES
                )
            ):
                found.append((owner, "alias", ast.unparse(node)))
            if (isinstance(node, ast.Name) and node.id in NAMESPACE_NAMES) or (
                isinstance(node, ast.Attribute) and node.attr in NAMESPACE_NAMES
            ):
                found.append((owner, "members", ast.unparse(node)))
            if isinstance(node, ast.alias) and (
                node.name.split(".")[0] in NAMESPACE_NAMES
                or node.name.split(".")[-1] in NAMESPACE_NAMES
            ):
                found.append((owner, "members", node.name))
    return sorted(found)


def test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one() -> None:
    """KR44-02, R44-61: "entry has one non-constant dictionary key ... so an allowlist check
    would close it". The reviewer's five spellings (a bytes key, `exec` of a literal, `.lower()`,
    an f-string key, `getattr`/`__dict__` in other modules) and every further spelling measured
    now fail here or in the sweep below. Scope: the listed builtins (called or used as values),
    the listed name-argument calls and attributes, `getmembers` and `builtins`; not a lookup
    through any other callable or native code."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = _dynamic_name_access(tree)
    assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
        "update ENTRY_DYNAMIC_NAME_ACCESS deliberately",
        found,
    )


def test_no_other_src_module_has_unlisted_dynamic_name_access() -> None:
    """KR44-02's sweep, R44-61: every other `*.py` under `src` has exactly the pinned dynamic
    name access sites. It is a repo-wide tripwire: any new site in src fails until
    `SRC_DYNAMIC_NAME_ACCESS` is updated on purpose. It reads src and writes nothing."""
    entry_path = Path(entry.__file__).resolve()
    source_root = entry_path.parents[1]
    scanned: list[Path] = []
    found: list[tuple[str, str, str, str]] = []
    for path in _tracked_src_python_files():
        if path.resolve() == entry_path:
            continue
        scanned.append(path.resolve())
        relative = path.relative_to(source_root).as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _dynamic_name_access(tree))
    siblings = {path.resolve() for path in _tracked_run_service_files()}
    siblings.discard(entry_path)
    assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned))
    assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
        "update SRC_DYNAMIC_NAME_ACCESS deliberately",
        found,
    )


# ---------------------------------------------------------------------------------------------
# Gap closure 44-18: the next invocation's case tree for rows 1-44 (R44-66)
# ---------------------------------------------------------------------------------------------
#
# R44-66 ruled "Yes, in 44-18". The three drivers below are checked copies; `drive_row`,
# `drive_recovery_row` and `drive_verify_row` are not edited. The check is the empty-entitlement
# next-tree check above, with R44-67's pristine line. Nothing here rules on T-44-53c, T-44-55c,
# T-44-59c or T-44-66.


def drive_row_with_the_next_tree_checked(
    row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict:
    """A checked copy of `drive_row` (R44-66), which is not edited: the same body, with the case
    tree checked pristine before the next invocation (R44-67) and measured around it against the
    empty `NEXT_INVOCATION_ENTITLEMENT`. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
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

    before_next = _case_tree_entries(repository_root)
    assert before_next == PRISTINE_CASE_TREE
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
    after_next = _case_tree_entries(repository_root)
    assert _next_tree_changes(before_next, after_next) == []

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


def drive_recovery_row_with_the_next_tree_checked(
    row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict:
    """A checked copy of `drive_recovery_row` (R44-66), which is not edited: the same body, with
    the case tree checked pristine before the third invocation (R44-67) and measured around it
    against the empty `NEXT_INVOCATION_ENTITLEMENT`. The rebindings are left for the caller's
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
    before_next = _case_tree_entries(repository_root)
    assert before_next == PRISTINE_CASE_TREE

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
    after_next = _case_tree_entries(repository_root)
    assert _next_tree_changes(before_next, after_next) == []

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


def drive_verify_row_with_the_next_tree_checked(
    row: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> dict:
    """A checked copy of `drive_verify_row` (R44-66), which is not edited: the same body, with
    the case tree checked pristine before the third invocation (R44-67) and measured around it
    against the empty `NEXT_INVOCATION_ENTITLEMENT`. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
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
    before_next = _case_tree_entries(repository_root)
    assert before_next == PRISTINE_CASE_TREE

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
    after_next = _case_tree_entries(repository_root)
    assert _next_tree_changes(before_next, after_next) == []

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


@pytest.mark.parametrize("row", ROWS, ids=[_row_id(row) for row in ROWS])
def test_crash_matrix_rows_with_the_next_invocation_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-66: rows 1-24 driven through the checked copy of `drive_row`."""
    before = _module_state()
    driven = drive_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert row_problems(row, driven["observed"]) == [], driven["observed"]
    assert _module_state_changes(before) == []


@pytest.mark.parametrize("row", RECOVERY_ROWS, ids=[_recovery_row_id(row) for row in RECOVERY_ROWS])
def test_recovery_matrix_rows_with_the_next_invocation_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-66: rows 25-40 driven through the checked copy of `drive_recovery_row`."""
    before = _module_state()
    driven = drive_recovery_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert _module_state_changes(before) == []


@pytest.mark.parametrize("row", VERIFY_ROWS, ids=[_recovery_row_id(row) for row in VERIFY_ROWS])
def test_verify_matrix_rows_with_the_next_invocation_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-66: rows 41-44 driven through the checked copy of `drive_verify_row`."""
    before = _module_state()
    driven = drive_verify_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == VERIFY_THIRD_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-19: tracked src only, the builtins, the `_first_refusal` dispatcher, and the
# checked drivers' windows (R44-68, R44-69)
# ---------------------------------------------------------------------------------------------
#
# R44-68 ruled "Fix all three in 44-19" (LR44-01, LR44-02, LR44-03) and R44-69 "Fix all four in
# 44-19" (LR44-06 here). 44-18's `test_no_other_src_module_has_unlisted_dynamic_name_access`,
# `SRC_DYNAMIC_NAME_ACCESS` and `_dynamic_name_access` are not edited by this commit. 44-18's
# sweep is changed only by 44-19 Task 4 (R44-72) to read tracked src; until then it reads
# untracked files. The new rule does not cover a lookup through `pickle`, `string.Formatter` or
# any other callable or native code. Nothing here rules on T-44-53c, T-44-55c, T-44-59c or
# T-44-66.

# The 27 dynamic name access sites of the tracked src files other than the entry module, in
# `SRC_DYNAMIC_NAME_ACCESS`'s order: `(relative to src, owner, kind, text)` (LR44-01).
TRACKED_SRC_DYNAMIC_NAME_ACCESS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("hayes_verify/demo0_runtime_gap_matrix.py", "<module>", "globals", "globals()"),
    ("hayes_verify/demo0_summary.py", "resolve_provenance_value", "globals", "globals()"),
    (
        "hayes_verify/demo1a_control_collectors.py",
        "assemble_control_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_control_evaluators.py",
        "_evidence_quality_codes",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_control_evaluators.py",
        "evaluate_control_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_evidence_acquisition.py",
        "acquire_repository_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_profile_approval_gate.py",
        "approved_profile_refusal",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1a_target_resolution.py",
        "target_resolution_refusal",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1b_evidence_acquisition.py",
        "acquire_live_evidence",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo1b_live_target_resolution.py",
        "live_target_resolution",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo2_evidence_acquisition.py", "_walk", "globals", "globals()"),
    ("hayes_verify/demo2_evidence_acquisition.py", "_walk_classes", "globals", "globals()"),
    (
        "hayes_verify/demo2_supplied_artifact_seam.py",
        "SuppliedArtifactSeam",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_comparison_kinds.py", "compare", "globals", "globals()"),
    (
        "hayes_verify/demo3_control_collectors.py",
        "collect_every_control",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_applicability_stop_of",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_evaluate_past_applicability",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_control_evaluators.py", "_evaluator_answer", "globals", "globals()"),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "_evidence_quality_codes",
        "globals",
        "globals()",
    ),
    (
        "hayes_verify/demo3_control_evaluators.py",
        "criterion_availability_code",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_fixture_run.py", "_first_output_refusal", "globals", "globals()"),
    (
        "hayes_verify/demo3_fixture_run.py",
        "_identity_reaches_protected",
        "globals",
        "globals()",
    ),
    ("hayes_verify/demo3_fixture_run.py", "_refuse_unless", "globals", "globals()"),
    ("hayes_verify/demo3_fixture_run.py", "seal_document", "globals", "globals()"),
    ("hayes_verify/run_service_request.py", "_first_refusal", "globals", "globals()"),
    ("hayes_verify/run_service_store.py", "_first_refusal", "globals", "globals()"),
    ("hayes_verify/run_service_store.py", "_identity_reaches", "globals", "globals()"),
)


def _tracked_src_python_files() -> list[Path]:
    """LR44-01, R44-68: every `.py` file under `src` that the git index lists, read-only, in the
    shape of `test_lint_line_length_regression.py`'s `git ls-files` call (`GIT_*` dropped from
    the environment). A clean checkout holds exactly these files."""
    import os
    import subprocess

    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", "src"],
        cwd=str(entry_tests.REPO_ROOT),
        capture_output=True,
        check=True,
        timeout=30,
        env=env,
    )
    names = [name for name in result.stdout.decode("utf-8").split("\0") if name.endswith(".py")]
    return [entry_tests.REPO_ROOT / name for name in sorted(names)]


def test_no_tracked_src_module_has_unlisted_dynamic_name_access() -> None:
    """LR44-01, R44-68: "Fix all three in 44-19". Every tracked `.py` file under `src` other
    than the entry module has exactly the pinned dynamic name access sites. It reads only what
    `git ls-files` lists, so it passes on what a clean checkout holds and an untracked file does
    not move it. 44-18's sweep is changed only by 44-19 Task 4 (R44-72) to read tracked src;
    until then it reads untracked files."""
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    resolved = [path.resolve() for path in files]
    assert entry_path in resolved
    siblings = {path.resolve() for path in _tracked_run_service_files()}
    siblings.discard(entry_path)
    assert siblings and siblings <= set(resolved), sorted(siblings - set(resolved))
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _dynamic_name_access(tree))
    assert found == list(TRACKED_SRC_DYNAMIC_NAME_ACCESS), (
        "update TRACKED_SRC_DYNAMIC_NAME_ACCESS deliberately",
        found,
    )


# The six body statements of `_tracked_src_python_files`, docstring excluded, as `ast.unparse`
# writes them (W1).
TRACKED_SRC_LISTING_BODY: Final[tuple[str, ...]] = (
    "import os",
    "import subprocess",
    "env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}",
    (
        "result = subprocess.run(['git', 'ls-files', '-z', '--', 'src'], "
        "cwd=str(entry_tests.REPO_ROOT), capture_output=True, check=True, timeout=30, env=env)"
    ),
    (
        "names = [name for name in result.stdout.decode('utf-8').split('\\x00') "
        "if name.endswith('.py')]"
    ),
    "return [entry_tests.REPO_ROOT / name for name in sorted(names)]",
)


def test_the_tracked_src_listing_runs_only_git_ls_files() -> None:
    """LR44-01 (W1): `subprocess` is imported and used in this file only inside
    `_tracked_src_python_files`, and that function's six body statements are pinned literally,
    the `GIT_*`-dropping `env` statement included."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    imports: list[str] = []
    uses: list[tuple[str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Import) and any(
                alias.name == "subprocess" for alias in node.names
            ):
                imports.append(owner)
            if isinstance(node, ast.ImportFrom) and node.module == "subprocess":
                imports.append(owner)
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "subprocess"
            ):
                uses.append((owner, node.attr))
    assert imports == ["_tracked_src_python_files", "_head_src_python_blobs"]
    assert uses == [("_tracked_src_python_files", "run"), ("_head_src_python_blobs", "run")]
    function = next(
        top
        for top in tree.body
        if isinstance(top, ast.FunctionDef) and top.name == "_tracked_src_python_files"
    )
    body = [ast.unparse(statement) for statement in _without_docstring(function.body)]
    assert body == list(TRACKED_SRC_LISTING_BODY)


# LR44-02: attributes that reach a builtin whatever their base (`compile` is left out: it would
# flag `re.compile`), and the strings that name the builtins or one of them.
BUILTINS_REACH_ATTRIBUTES: Final[tuple[str, ...]] = (
    "__import__",
    "delattr",
    "eval",
    "exec",
    "f_builtins",
    "getattr",
    "globals",
    "hasattr",
    "locals",
    "setattr",
    "vars",
)
BUILTINS_REACH_STRINGS: Final[tuple[str, ...]] = (
    "__builtins__",
    "builtins",
    "__import__",
    "compile",
    "delattr",
    "eval",
    "exec",
    "getattr",
    "globals",
    "hasattr",
    "locals",
    "setattr",
    "vars",
)
ENTRY_BUILTINS_REACH: Final[tuple[tuple[str, str, str], ...]] = ()
TRACKED_SRC_BUILTINS_REACH: Final[tuple[tuple[str, str, str, str], ...]] = ()


def _builtins_reach(tree: ast.Module) -> list[tuple[str, str, str]]:
    """LR44-02, R44-68: every reach of the builtins in `tree`, as sorted `(owner, kind, text)`:
    `attribute`, an attribute in `BUILTINS_REACH_ATTRIBUTES` whatever its base; `modules`, any
    `.modules` attribute; `string`, a string constant in `BUILTINS_REACH_STRINGS`; `import`, a
    `from builtins import ...` or a `from sys import modules`. The six spellings the reviewer
    found (`globals()["__builtins__"]` then `"getattr"`, and `sys.modules["builtins"]` then
    `.globals`, `.vars` or `.eval`, in entry or in another module) each match. `compile` is not
    an attribute match. A lookup through `pickle`, `string.Formatter` or any other callable or
    native code (L6, L7) is the disclosed residue and is not covered."""
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Attribute) and node.attr in BUILTINS_REACH_ATTRIBUTES:
                found.append((owner, "attribute", ast.unparse(node)))
            if isinstance(node, ast.Attribute) and node.attr == "modules":
                found.append((owner, "modules", ast.unparse(node)))
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and node.value in BUILTINS_REACH_STRINGS
            ):
                found.append((owner, "string", node.value))
            if isinstance(node, ast.ImportFrom) and (
                node.module == "builtins"
                or (node.module == "sys" and any(alias.name == "modules" for alias in node.names))
            ):
                found.append((owner, "import", str(node.module)))
    return sorted(found)


def test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites() -> None:
    """LR44-02, R44-68: the entry module reaches the builtins at no site (the allowlist is
    empty): no `sys.modules`, no `"builtins"` or `"__builtins__"` string, no dynamic builtin
    name as a string or an attribute, no `from builtins import`."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = _builtins_reach(tree)
    assert found == list(ENTRY_BUILTINS_REACH), (
        "update ENTRY_BUILTINS_REACH deliberately",
        found,
    )


def test_no_tracked_src_module_reaches_the_builtins_unlisted() -> None:
    """LR44-02, R44-68: no tracked src file other than the entry module reaches the builtins
    (the allowlist is empty). It reads only what `git ls-files` lists."""
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _builtins_reach(tree))
    assert found == list(TRACKED_SRC_BUILTINS_REACH), (
        "update TRACKED_SRC_BUILTINS_REACH deliberately",
        found,
    )


# LR44-03: the seven calls of entry's `_first_refusal`, `(owner, ast.unparse(call))`, sorted.
FIRST_REFUSAL_CALLS: Final[tuple[tuple[str, str], ...]] = (
    ("_bound_files_unchanged", "_first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)"),
    (
        "_run_opened",
        "_first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)",
    ),
    ("_run_opened", "_first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)"),
    ("main", "_first_refusal(_BOUND_FILE_CHECKS, parsed['repository_root'])"),
    ("main", "_first_refusal(_PINNED_CHECKS, data)"),
    (
        "replay",
        "_first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)",
    ),
    ("replay", "_first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)"),
)
# `ast.unparse` of `_first_refusal`'s definition, line by line.
FIRST_REFUSAL_SOURCE: Final[tuple[str, ...]] = (
    "def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:",
    "    namespace = globals()",
    "    for code, predicate_name in checks:",
    "        if not namespace[predicate_name](*arguments):",
    "            return code",
    "    return None",
)
# The four check tables `_first_refusal` is called with, and their predicate names in order.
CHECK_TABLE_PREDICATES: Final[dict[str, tuple[str, ...]]] = {
    "_BOUND_FILE_CHECKS": ("_bound_files_pinned",),
    "_INPUT_CHECKS": ("_applicability_bound", "_fixture_readable", "_corpus_matches"),
    "_PINNED_CHECKS": (
        "_pinned_file_readable",
        "_pinned_file_digest_matches",
        "_pinned_records_bound",
    ),
    "_RUN_BOUND_FILE_CHECKS": ("_bound_files_pinned",),
}


def test_every_first_refusal_call_names_a_pinned_check_table() -> None:
    """LR44-03, R44-68: `_first_refusal` is the allowlisted `globals()` dispatcher, so a call
    with a computed predicate name, an alias of it, or a rebound check table would reach `_seal`
    past every static test. Here its seven calls are pinned by full text, no other load or
    string of it exists in entry, its source is pinned, and each of the four tables is stored
    once, as a module-level literal whose predicate names (in source and live) are pinned and
    never `_seal`."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    called = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    calls: list[tuple[str, str]] = []
    loads: list[tuple[str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "_first_refusal"
            ):
                calls.append((owner, ast.unparse(node)))
            if (
                isinstance(node, ast.Name)
                and node.id == "_first_refusal"
                and id(node) not in called
            ):
                loads.append((owner, ast.unparse(node)))
            if isinstance(node, ast.Constant) and node.value == "_first_refusal":
                loads.append((owner, "string"))
    assert sorted(calls) == list(FIRST_REFUSAL_CALLS), sorted(calls)
    assert loads == []
    definition = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_first_refusal"
    ]
    assert len(definition) == 1
    assert ast.unparse(definition[0]).split("\n") == list(FIRST_REFUSAL_SOURCE)
    for name, predicates in CHECK_TABLE_PREDICATES.items():
        stores = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Name)
            and node.id == name
            and isinstance(node.ctx, (ast.Store, ast.Del))
        ]
        assert len(stores) == 1, name
        assigned = [
            node
            for node in tree.body
            if isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == name
        ]
        assert len(assigned) == 1, name
        value = assigned[0].value
        assert isinstance(value, ast.Tuple), name
        literal: list[object] = []
        for element in value.elts:
            assert isinstance(element, ast.Tuple), name
            assert len(element.elts) == 2, name
            assert isinstance(element.elts[1], ast.Constant), name
            literal.append(element.elts[1].value)
        assert tuple(literal) == predicates, name
        live = tuple(predicate for _code, predicate in vars(entry)[name])
        assert live == predicates, name
        assert "_seal" not in predicates


# W2: the one string site naming `_first_refusal` outside entry (`run_service_store.py`'s own
# constant-keyed `globals()` lookup), and the two modules that define their own.
FIRST_REFUSAL_OTHER_REACH: Final[tuple[tuple[str, str], ...]] = (
    ("hayes_verify/run_service_store.py", "string"),
)
FIRST_REFUSAL_OWN_DEFINITIONS: Final[tuple[str, ...]] = (
    "hayes_verify/run_service_request.py",
    "hayes_verify/run_service_store.py",
)


def test_no_other_tracked_src_module_reaches_the_entry_first_refusal() -> None:
    """LR44-03 (W2), R44-68: no other tracked src file reaches a `_first_refusal` by attribute
    (`entry._first_refusal`), by import or alias, or by a new string. The one string is
    `run_service_store.py`'s own lookup, and only `run_service_request.py` and
    `run_service_store.py` name it, each defining its own."""
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    reach: list[tuple[str, str]] = []
    named: list[str] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and node.attr == "_first_refusal":
                reach.append((relative, "attribute"))
            if isinstance(node, ast.Constant) and node.value == "_first_refusal":
                reach.append((relative, "string"))
            if isinstance(node, ast.alias) and "_first_refusal" in (node.name, node.asname):
                reach.append((relative, "import"))
            if isinstance(node, ast.Name) and node.id == "_first_refusal":
                named.append(relative)
        for top in tree.body:
            if isinstance(top, ast.FunctionDef) and top.name == "_first_refusal":
                named.append(relative)
    assert reach == list(FIRST_REFUSAL_OTHER_REACH)
    assert sorted(set(named)) == list(FIRST_REFUSAL_OWN_DEFINITIONS)


# LR44-06: the statements of each checked driver from `before_next` up to the next invocation,
# as `ast.unparse` writes them.
DRIVER_WINDOWS: Final[dict[str, tuple[str, ...]]] = {
    "drive_seal_row": (
        "before_next = _case_tree_entries(repository_root)",
        "assert before_next == PRISTINE_CASE_TREE",
        "recorded = dispatch_recorder(monkeypatch)",
        "published: list[str] = []",
        "monkeypatch.setattr(store, '_publish_exclusive', recording_seam(published))",
    ),
    "drive_row": (
        "before_next = _case_tree_entries(repository_root)",
        "assert before_next == PRISTINE_CASE_TREE",
        "published: list[str] = []",
        "monkeypatch.setattr(store, '_publish_exclusive', recording_seam(published))",
    ),
    "drive_recovery_row": (
        "before_next = _case_tree_entries(repository_root)",
        "assert before_next == PRISTINE_CASE_TREE",
        "recorded = dispatch_recorder(monkeypatch)",
        "published: list[str] = []",
        "monkeypatch.setattr(store, '_publish_exclusive', recording_seam(published))",
    ),
    "drive_verify_row": (
        "before_next = _case_tree_entries(repository_root)",
        "assert before_next == PRISTINE_CASE_TREE",
        "recorded = dispatch_recorder(monkeypatch)",
        "published: list[str] = []",
        "monkeypatch.setattr(store, '_publish_exclusive', recording_seam(published))",
    ),
}
# The three statements right after the next invocation.
WINDOW_CLOSE: Final[tuple[str, ...]] = (
    "monkeypatch.setattr(store, '_publish_exclusive', REAL_PUBLISH)",
    "after_next = _case_tree_entries(repository_root)",
    "assert _next_tree_changes(before_next, after_next) == []",
)
# The four statements each checked copy inserts into its original.
WINDOW_INSERTED: Final[tuple[str, ...]] = (
    "before_next = _case_tree_entries(repository_root)",
    "assert before_next == PRISTINE_CASE_TREE",
    "after_next = _case_tree_entries(repository_root)",
    "assert _next_tree_changes(before_next, after_next) == []",
)


def _without_docstring(body: list[ast.stmt]) -> list[ast.stmt]:
    """`body` without a leading docstring statement."""
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
        return body[1:]
    return body


def _calls_run(statement: ast.stmt) -> bool:
    """Whether `statement` calls `_run` anywhere."""
    return any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "_run"
        for node in ast.walk(statement)
    )


def _window_copy_problems(
    original: ast.FunctionDef, copy: ast.FunctionDef, window: tuple[str, ...]
) -> list[str]:
    """LR44-06: how `copy` differs from `original` plus the window. With the four
    `WINDOW_INSERTED` statements removed (each present once), its body must equal the original's
    by `ast.dump`; the window must open once, run up to the one `_run`-calling statement after
    it, which is `envelope = _run(...)`, and be closed by the three `WINDOW_CLOSE` statements."""
    problems: list[str] = []
    if ast.dump(copy.args) != ast.dump(original.args):
        problems.append("arguments differ")
    if ast.dump(copy.returns) != ast.dump(original.returns):
        problems.append("return annotation differs")
    copy_body = _without_docstring(copy.body)
    original_body = _without_docstring(original.body)
    texts = [ast.unparse(statement) for statement in copy_body]
    kept = list(copy_body)
    for inserted in WINDOW_INSERTED:
        positions = [k for k, statement in enumerate(kept) if ast.unparse(statement) == inserted]
        if len(positions) != 1:
            problems.append(f"inserted statement not present once: {inserted}")
            continue
        del kept[positions[0]]
    dumped = [ast.dump(statement) for statement in kept]
    expected = [ast.dump(statement) for statement in original_body]
    if dumped != expected:
        first = next(
            (k for k, (a, b) in enumerate(zip(dumped, expected)) if a != b),
            min(len(dumped), len(expected)),
        )
        problems.append(f"body differs at {first}")
    runs = [k for k, statement in enumerate(copy_body) if _calls_run(statement)]
    opened = [k for k, text in enumerate(texts) if text == window[0]]
    if len(opened) != 1 or not runs:
        problems.append("window placement differs: no single window or no _run")
        return problems
    start = opened[0]
    after = [k for k in runs if k > start]
    if len(after) != 1:
        problems.append(f"window placement differs: _run statements after the window {after}")
        return problems
    next_run = after[0]
    if tuple(texts[start:next_run]) != window:
        problems.append("window placement differs: statements before the next invocation")
    if not texts[next_run].startswith("envelope = _run("):
        problems.append("window placement differs: next invocation is not envelope = _run(...)")
    if tuple(texts[next_run + 1 : next_run + 4]) != WINDOW_CLOSE:
        problems.append("window placement differs: statements after the next invocation")
    return problems


def _driver_definitions() -> dict[str, ast.FunctionDef]:
    """The top-level function definitions of this file, by name."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    return {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}


@pytest.mark.parametrize("original", list(DRIVER_WINDOWS), ids=list(DRIVER_WINDOWS))
def test_each_checked_driver_is_its_original_plus_the_window(original: str) -> None:
    """LR44-06, R44-69: each 44-18 checked driver is its original plus the four inserted
    statements, with the window opened immediately before the next invocation and closed
    immediately after it."""
    definitions = _driver_definitions()
    problems = _window_copy_problems(
        definitions[original],
        definitions[f"{original}_with_the_next_tree_checked"],
        DRIVER_WINDOWS[original],
    )
    assert problems == []


def test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant() -> None:
    """LR44-06, R44-69: the committed negative control of the window check. The unmutated copy
    of `drive_row` passes; the copy with its `before_next` pair moved to just before
    `after_next` fails at the placement and not at the body; the copy with one constant changed
    fails at the body."""
    import copy as copying

    definitions = _driver_definitions()
    original = definitions["drive_row"]
    checked = definitions["drive_row_with_the_next_tree_checked"]
    window = DRIVER_WINDOWS["drive_row"]
    assert _window_copy_problems(original, checked, window) == []
    moved = copying.deepcopy(checked)
    texts = [ast.unparse(statement) for statement in moved.body]
    start = texts.index(window[0])
    pair = moved.body[start : start + 2]
    del moved.body[start : start + 2]
    texts = [ast.unparse(statement) for statement in moved.body]
    close = texts.index(WINDOW_CLOSE[1])
    moved.body[close:close] = pair
    moved_problems = _window_copy_problems(original, moved, window)
    placement = [p for p in moved_problems if p.startswith("window placement differs")]
    assert placement != []
    body = [p for p in moved_problems if p.startswith("body differs")]
    assert body == []
    changed = copying.deepcopy(checked)
    constant = next(
        node
        for node in ast.walk(changed)
        if isinstance(node, ast.Constant) and node.value == "_publish_exclusive"
    )
    constant.value = "_publish_exclusive_"
    changed_problems = _window_copy_problems(original, changed, window)
    assert [p for p in changed_problems if p.startswith("body differs")] != []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-19: code objects, the read path, reached classes and the platform's path class
# (R44-69)
# ---------------------------------------------------------------------------------------------
#
# R44-69 ruled "Fix all four in 44-19" (LR44-04 and LR44-07 here). 44-18's pins, hook, tables and
# row tests are not edited by this commit; 44-18's `type(Path()) is ... WindowsPath` line still
# fails off Windows until 44-19 Task 4 (R44-74). The pins below do not cover stdlib internals
# below `open` and `stat`, C code or the interpreter. Nothing here rules on T-44-53c, T-44-55c,
# T-44-59c or T-44-66. SC5 is still not met for rows 84-85 (R44-56).

# The stdlib read path below the bound-file chain (LR44-04 V2): resolved at import, compared by
# identity after the fault and after every row.
STDLIB_READ_PATH_GLOBALS: Final[tuple[tuple[str, str], ...]] = (
    ("builtins", "open"),
    ("io", "open"),
    ("os", "stat"),
    ("pathlib", "WindowsPath.open"),
    ("pathlib", "WindowsPath.stat"),
)
STDLIB_READ_PATH_AT_IMPORT: Final[dict[tuple[str, str], object]] = {
    pair: _resolve(*pair) for pair in STDLIB_READ_PATH_GLOBALS
}
# LR44-07: the class `Path()` instantiates on this platform, and its read-path methods.
PATH_CLASS: Final[type] = type(Path())


def _platform_path_class() -> type:
    """LR44-07, R44-74: the platform's concrete path class, resolved at call time:
    `pathlib.WindowsPath` on win32 and `pathlib.PosixPath` elsewhere."""
    return _resolve("pathlib", "WindowsPath" if sys.platform == "win32" else "PosixPath")


PATH_CLASS_METHODS: Final[tuple[str, ...]] = (
    "__truediv__",
    "is_file",
    "open",
    "read_bytes",
    "stat",
)
PATH_CLASS_AT_IMPORT: Final[dict[str, object]] = {
    name: getattr(PATH_CLASS, name) for name in PATH_CLASS_METHODS
}


def _pinned_function_labels() -> dict[str, object]:
    """LR44-04: every pinned value that is a Python function, labelled `module.dotted` (the
    path-class methods as `module.class.name`; on win32 these coincide with the `WindowsPath`
    labels)."""
    import inspect

    values: dict[str, object] = {}
    for (module, dotted), value in BOUND_CHAIN_AT_IMPORT.items():
        values[f"{module}.{dotted}"] = value
    for (module, dotted), value in STDLIB_CHAIN_AT_IMPORT.items():
        values[f"{module}.{dotted}"] = value
    for (module, dotted), value in STDLIB_READ_PATH_AT_IMPORT.items():
        values[f"{module}.{dotted}"] = value
    for name, value in PATH_CLASS_AT_IMPORT.items():
        values[f"{PATH_CLASS.__module__}.{PATH_CLASS.__name__}.{name}"] = value
    return {label: value for label, value in values.items() if inspect.isfunction(value)}


def _code_of(function: Callable[..., object]) -> tuple[object, object, object]:
    """A function's code object, defaults and a copy of its keyword defaults."""
    kwdefaults = function.__kwdefaults__
    return (
        function.__code__,
        function.__defaults__,
        None if kwdefaults is None else dict(kwdefaults),
    )


FUNCTION_CODE_AT_IMPORT: Final[dict[str, tuple[object, object, object]]] = {
    label: _code_of(function) for label, function in _pinned_function_labels().items()
}


def _function_code_changes() -> list[str]:
    """LR44-04 V1a: every pinned function whose code object or defaults are not the import-time
    objects, or whose keyword defaults differ, so an in-place `__code__` swap that keeps the
    function's identity is seen."""
    changes: list[str] = []
    for label, function in _pinned_function_labels().items():
        code, defaults, kwdefaults = FUNCTION_CODE_AT_IMPORT[label]
        now = _code_of(function)
        if now[0] is not code or now[1] is not defaults or now[2] != kwdefaults:
            changes.append(label)
    return changes


def _read_path_problems() -> list[str]:
    """LR44-04 V2, LR44-07: every read-path entry point or path-class method that is not its
    import-time object, and `Path()` instantiating another class."""
    problems = [
        f"{module}.{dotted}"
        for module, dotted in STDLIB_READ_PATH_GLOBALS
        if _resolve(module, dotted) is not STDLIB_READ_PATH_AT_IMPORT[(module, dotted)]
    ]
    problems += [
        f"{PATH_CLASS.__name__}.{name}"
        for name in PATH_CLASS_METHODS
        if getattr(PATH_CLASS, name) is not PATH_CLASS_AT_IMPORT[name]
    ]
    if type(Path()) is not PATH_CLASS:
        problems.append("Path() class differs")
    return problems


def _reached_classes() -> dict[str, type]:
    """LR44-04 V3: every class bound in a module the run service reaches, keyed
    `module.qualname`, first binding kept."""
    import inspect

    classes: dict[str, type] = {}
    for module in RUN_SERVICE_REACH:
        for value in vars(module).values():
            if inspect.isclass(value):
                classes.setdefault(f"{value.__module__}.{value.__qualname__}", value)
    return classes


REACHED_CLASSES: Final[dict[str, type]] = _reached_classes()


def _class_state() -> dict:
    """Every reached class's dict bindings, and a deep copy of the container values of the
    `hayes_verify` classes only (a copy over all of them differs from itself at once:
    `Draft202012Validator.__attrs_attrs__`)."""
    import copy

    bindings = {label: dict(vars(cls)) for label, cls in REACHED_CLASSES.items()}
    contents = {
        (label, key): copy.deepcopy(value)
        for label, cls in REACHED_CLASSES.items()
        if cls.__module__.startswith("hayes_verify.")
        for key, value in vars(cls).items()
        if isinstance(value, _STATE_CONTAINER_TYPES)
    }
    return {"bindings": bindings, "contents": contents}


def _class_state_changes(before: dict) -> list[str]:
    """Every class key added, removed or rebound since `before`, then every container content
    that differs."""
    changes: list[str] = []
    for label, cls in REACHED_CLASSES.items():
        then = before["bindings"][label]
        now = vars(cls)
        for key in sorted(set(then) | set(now)):
            if key not in then or key not in now or then[key] is not now[key]:
                changes.append(f"{label}.{key}")
    for (label, key), value in before["contents"].items():
        if vars(REACHED_CLASSES[label]).get(key, _ABSENT) != value:
            changes.append(f"{label}.{key} content")
    return changes


def _snapshot_classes_then(
    fault_hook: Callable[[str, dict[str, Path], pytest.MonkeyPatch], None],
) -> Callable[[str, dict[str, Path], pytest.MonkeyPatch], None]:
    """A fault hook: take the reached classes' state before anything is installed, run
    `fault_hook` (44-18's, whose inner 44-17 hook clears `FAULT_SNAPSHOT`), then record it."""

    def fault(path: str, roots: dict[str, Path], monkeypatch: pytest.MonkeyPatch) -> None:
        classes = _class_state()
        fault_hook(path, roots, monkeypatch)
        FAULT_SNAPSHOT["classes"] = classes

    return fault


def _unfault_check_code_classes_and_read_path_then_restore(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """LR44-04, R44-69: the `unfault` hook of the fully checked tables. The read path and the
    pinned functions' code are checked first, before 44-18's hook reads the case tree, so a
    leaked opener or a swapped predicate cannot blind its tree and digest lines; then 44-18's
    hook runs; then every reached class is compared with its pre-fault snapshot."""
    assert _read_path_problems() == []
    assert _function_code_changes() == []
    _unfault_check_state_then_restore(monkeypatch)
    assert _class_state_changes(FAULT_SNAPSHOT["classes"]) == []


# 44-18's state-checked tables with the class snapshot and the new hook. Neither 44-18 table is
# mutated.
FRESH_FAILED_FULLY_CHECKED_TABLE: Final[dict] = {
    **FRESH_FAILED_STATE_CHECKED_TABLE,
    "fault": _snapshot_classes_then(FRESH_FAILED_STATE_CHECKED_TABLE["fault"]),
    "unfault": _unfault_check_code_classes_and_read_path_then_restore,
}
EXTRA_SEAL_FULLY_CHECKED_TABLE: Final[dict] = {
    **EXTRA_SEAL_STATE_CHECKED_TABLE,
    "fault": _snapshot_classes_then(EXTRA_SEAL_STATE_CHECKED_TABLE["fault"]),
    "unfault": _unfault_check_code_classes_and_read_path_then_restore,
}


def test_the_path_class_pins_follow_the_platform() -> None:
    """LR44-07, R44-69: the path-class pins follow the platform: `Path()` instantiates
    `PATH_CLASS`, which is `WindowsPath` on win32 and `PosixPath` elsewhere, and its read-path
    methods are their import-time objects."""
    assert type(Path()) is PATH_CLASS
    expected = "WindowsPath" if sys.platform == "win32" else "PosixPath"
    assert PATH_CLASS.__name__ == expected
    assert PATH_CLASS is _platform_path_class()
    assert _read_path_problems() == []
    if sys.platform == "win32":
        assert PATH_CLASS is STDLIB_CHAIN_AT_IMPORT[("pathlib", "WindowsPath")]


def test_the_code_class_and_read_path_snapshots_cover_the_chain() -> None:
    """LR44-04, R44-69: the code, read-path and class snapshots hold now and cover the chain.
    The label-set and coverage assertions are tautological by construction (plan-checker I2);
    only the literal nine-label set, asserted on win32, has independent force."""
    import inspect

    labels = _pinned_function_labels()
    assert set(labels) == set(FUNCTION_CODE_AT_IMPORT)
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    state = _class_state()
    assert _class_state_changes(state) == []
    assert "hayes_verify.run_service_store.StoreRefusedError" in REACHED_CLASSES
    pinned = [
        value
        for value in (*BOUND_CHAIN_AT_IMPORT.values(), *STDLIB_CHAIN_AT_IMPORT.values())
        if inspect.isfunction(value)
    ]
    labelled = list(labels.values())
    assert all(any(value is other for other in labelled) for value in pinned)
    if sys.platform == "win32":
        assert set(labels) == {
            "hayes_verify.run_service_chain.sha256_hex",
            "hayes_verify.run_service_entry._bound_files_pinned",
            "hayes_verify.run_service_entry._bound_files_unchanged",
            "hayes_verify.run_service_entry._first_refusal",
            "pathlib.WindowsPath.__truediv__",
            "pathlib.WindowsPath.is_file",
            "pathlib.WindowsPath.open",
            "pathlib.WindowsPath.read_bytes",
            "pathlib.WindowsPath.stat",
        }


@pytest.mark.parametrize("row", VERIFY_ROWS, ids=[_recovery_row_id(row) for row in VERIFY_ROWS])
def test_verify_matrix_rows_with_code_classes_and_read_path_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """LR44-04, R44-69, R44-73: rows 41-44 through the checked copy of `drive_verify_row`, with
    44-18's assertions; after `monkeypatch.undo()` no reached module, reached class, pinned code
    object, read-path entry or bound-chain pin differs."""
    before = _module_state()
    classes = _class_state()
    driven = drive_verify_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == VERIFY_THIRD_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


@pytest.mark.parametrize("row", SEAL_ROWS, ids=[_recovery_row_id(row) for row in SEAL_ROWS])
def test_seal_matrix_rows_with_code_classes_and_read_path_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """LR44-04, R44-69, R44-73: rows 45-62 through the checked copy of `drive_seal_row`, with
    44-18's assertions and the five post-undo checks."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(SEAL_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    expected_problems, expected_events = SEAL_CONSUMPTION[row[1]]
    assert seal_row_problems(row, driven["observed"], expected_problems) == [], driven["observed"]
    assert driven["observed"]["consumed_events"] == expected_events, driven["observed"]
    assert driven["published"] == SEAL_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """LR44-04, R44-69, R44-73: rows 63-82 through the fully checked table (the new hook) and
    the checked copy of `drive_seal_row`, with 44-18's assertions and the five post-undo
    checks."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        FRESH_FAILED_FULLY_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert seal_row_problems(row, driven["observed"], []) == [], driven["observed"]
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


@pytest.mark.parametrize(
    "row", EXTRA_SEAL_ROWS, ids=[_recovery_row_id(row) for row in EXTRA_SEAL_ROWS]
)
def test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """LR44-04, R44-69, R44-73: rows 83-104 through the fully checked table (the new hook) and
    the checked copy of `drive_seal_row`, with the same exemptions through
    `extra_seal_row_problems` and the five post-undo checks. Rows 84-85 are no longer exempted under
    R44-56; row 86 stays under R44-13."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        EXTRA_SEAL_FULLY_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert extra_seal_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == EXTRA_SEAL_NEXT[row[0]][0], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-19: rows 1-40's next-invocation publishes (R44-70) and the published == [] check
# for rows 22, 34 and 40 (R44-69)
# ---------------------------------------------------------------------------------------------
#
# R44-70 ruled "Fix in 44-19", in the shape R44-47 gave `VERIFY_THIRD_PUBLISHES`: each row's
# next invocation publishes exactly the list below. The lists were observed through the 44-18
# checked drivers and are written by hand. R44-69 ruled "Fix all four in 44-19" (LR44-05 part 1
# here). The original and 44-18 row tests are not edited. Nothing here rules on T-44-53c,
# T-44-55c, T-44-59c or T-44-66.

# Rows 1-24: the next invocation's publishes through `drive_row_with_the_next_tree_checked`, in
# order.
ROWS_NEXT_PUBLISHES: Final[dict[int, list[str]]] = {
    1: [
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
    ],
    2: [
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
    ],
    3: [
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
    ],
    4: [
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    5: [
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    6: [
        "0003-AUTHORIZED.json",
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    7: [
        "0003-AUTHORIZED.json",
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    8: [
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    9: [
        "RSA-PHASE41-TEST-01.json",
        "0004-CONSUMED.json",
        "0005-ACQUIRING.json",
        "0006-EVALUATING.json",
        "package.json",
        "terminal.json",
        "0007-SEALED.json",
    ],
    10: ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
    11: ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
    12: ["terminal.json", "0005-FAILED.json"],
    13: ["terminal.json", "0005-FAILED.json"],
    14: ["terminal.json", "0006-FAILED.json"],
    15: ["terminal.json", "0006-FAILED.json"],
    16: ["terminal.json", "0007-FAILED.json"],
    17: ["terminal.json", "0007-FAILED.json"],
    18: ["terminal.json", "0007-SEALED.json"],
    19: ["terminal.json", "0007-SEALED.json"],
    20: ["0007-SEALED.json"],
    21: ["0007-SEALED.json"],
    22: [],
    23: ["000001-SVC_REQUEST_NOT_AN_OBJECT.json"],
    24: ["000002-SVC_REQUEST_NOT_AN_OBJECT.json"],
}
# Rows 25-40: the next invocation's publishes through
# `drive_recovery_row_with_the_next_tree_checked`, in order.
RECOVERY_NEXT_PUBLISHES: Final[dict[int, list[str]]] = {
    25: [
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "terminal.json",
        "0004-BLOCKED.json",
    ],
    26: ["0002-VALIDATED.json", "0003-AUTHORIZED.json", "terminal.json", "0004-BLOCKED.json"],
    27: ["0002-VALIDATED.json", "0003-AUTHORIZED.json", "terminal.json", "0004-BLOCKED.json"],
    28: ["0003-AUTHORIZED.json", "terminal.json", "0004-BLOCKED.json"],
    29: ["0003-AUTHORIZED.json", "terminal.json", "0004-BLOCKED.json"],
    30: ["terminal.json", "0004-BLOCKED.json"],
    31: ["terminal.json", "0004-BLOCKED.json"],
    32: ["0004-BLOCKED.json"],
    33: ["0004-BLOCKED.json"],
    34: [],
    35: ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
    36: ["terminal.json", "0005-FAILED.json"],
    37: ["terminal.json", "0005-FAILED.json"],
    38: ["0005-FAILED.json"],
    39: ["0005-FAILED.json"],
    40: [],
}


def test_the_next_publishes_are_pinned_for_rows_1_to_40() -> None:
    """R44-70 (W3): both tables cover exactly rows 1-24 and 25-40, rows 22, 34 and 40 publish
    nothing, and each table is stored once, as one module-level literal of only dict, list and
    constant nodes, so a computed or rebound table fails."""
    assert sorted(ROWS_NEXT_PUBLISHES) == [row[0] for row in ROWS]
    assert sorted(RECOVERY_NEXT_PUBLISHES) == [row[0] for row in RECOVERY_ROWS]
    for value in (*ROWS_NEXT_PUBLISHES.values(), *RECOVERY_NEXT_PUBLISHES.values()):
        assert isinstance(value, list)
        assert all(isinstance(name, str) for name in value)
    assert ROWS_NEXT_PUBLISHES[22] == []
    assert RECOVERY_NEXT_PUBLISHES[34] == []
    assert RECOVERY_NEXT_PUBLISHES[40] == []
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    allowed = (ast.Dict, ast.List, ast.Constant, ast.Load)
    for name in ("ROWS_NEXT_PUBLISHES", "RECOVERY_NEXT_PUBLISHES"):
        stores = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Name)
            and node.id == name
            and isinstance(node.ctx, (ast.Store, ast.Del))
        ]
        assert len(stores) == 1, name
        assigned = [
            node
            for node in tree.body
            if isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == name
        ]
        assert len(assigned) == 1, name
        nodes = list(ast.walk(assigned[0].value))
        kinds = sorted({type(node).__name__ for node in nodes})
        assert all(isinstance(node, allowed) for node in nodes), kinds


@pytest.mark.parametrize("row", ROWS, ids=[_row_id(row) for row in ROWS])
def test_crash_matrix_rows_with_the_next_publishes_pinned(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-70, LR44-05 part 1, R44-73: rows 1-24 through the checked copy of `drive_row`. Row 22
    publishes nothing (its own line, before the table line); each row's next invocation
    publishes exactly its hand-written list; then the five post-undo checks."""
    before = _module_state()
    classes = _class_state()
    driven = drive_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert row_problems(row, driven["observed"]) == [], driven["observed"]
    if row[0] == 22:
        assert driven["published"] == []
    assert driven["published"] == ROWS_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


@pytest.mark.parametrize("row", RECOVERY_ROWS, ids=[_recovery_row_id(row) for row in RECOVERY_ROWS])
def test_recovery_matrix_rows_with_the_next_publishes_pinned(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-70, LR44-05 part 1, R44-73: rows 25-40 through the checked copy of
    `drive_recovery_row`. Rows 34 and 40 publish nothing (their own line, before the table
    line); each row's next invocation publishes exactly its hand-written list; then the five
    post-undo checks."""
    before = _module_state()
    classes = _class_state()
    driven = drive_recovery_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    if row[0] in (34, 40):
        assert driven["published"] == []
    assert driven["published"] == RECOVERY_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []


# The rows on which the reviewer's residue-keyed phantom passed every existing row test.
PHANTOM_ROWS: Final[tuple[int, ...]] = (1, 2, 10, 21, 25, 26, 35, 36)


@pytest.mark.parametrize("number", PHANTOM_ROWS, ids=[str(number) for number in PHANTOM_ROWS])
def test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom(
    number: int, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-70, as R44-47's committed control did for VERIFY: `entry.run` is rebound through
    this test's `monkeypatch` to publish `lr44-phantom.json` into the run directory through the
    publish seam after the next invocation. The driven list is the table entry plus the phantom,
    while the row check stays blind; driven again restored, it is the table entry."""
    crash_row = number in ROWS_NEXT_PUBLISHES
    rows = {row[0]: row for row in (ROWS if crash_row else RECOVERY_ROWS)}
    row = rows[number]
    table = ROWS_NEXT_PUBLISHES if crash_row else RECOVERY_NEXT_PUBLISHES
    target = 2 if crash_row else 3
    driver = (
        drive_row_with_the_next_tree_checked
        if crash_row
        else drive_recovery_row_with_the_next_tree_checked
    )
    problems = row_problems if crash_row else recovery_row_problems
    real_run = entry.run
    calls = {"count": 0}

    def run(*arguments: object, **keywords: object) -> object:
        calls["count"] += 1
        result = real_run(*arguments, **keywords)
        if calls["count"] == target:
            run_directory = Path(str(keywords["store_root"])) / "runs" / BASELINE_RUN_ID
            store._publish_exclusive(b"{}\n", record_path=run_directory / "lr44-phantom.json")
        return result

    planted_root = tmp_path / "planted"
    planted_root.mkdir()
    monkeypatch.setattr(entry, "run", run)
    planted = driver(row, planted_root, monkeypatch)
    monkeypatch.undo()
    assert calls["count"] == target
    assert planted["published"] == table[number] + ["lr44-phantom.json"]
    assert problems(row, planted["observed"]) == [], planted["observed"]
    restored_root = tmp_path / "restored"
    restored_root.mkdir()
    restored = driver(row, restored_root, monkeypatch)
    monkeypatch.undo()
    assert restored["published"] == table[number]


# ---------------------------------------------------------------------------------------------
# Gap closure 44-20: namespace stores, dynamic resolution, cross-module rebinding, the import
# closure, the import-time path class and the tracked run-service files (R44-75, R44-76, R44-77,
# R44-81)
# ---------------------------------------------------------------------------------------------
#
# R44-75 ruled "Fix all three in 44-20", R44-77 "Fix all four in 44-20", R44-76 "Permit the edit
# in 44-20" and R44-81 "Fix in 44-20". No existing line is edited by this commit. The open-ended
# dynamic-resolution class (pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes,
# strings built other than by `+` of literals) is accepted under R44-82 and has no rule. Nothing
# here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66.

# MR44-01: the calls that return a namespace dictionary.
NAMESPACE_CALLS: Final[tuple[str, ...]] = ("globals", "locals", "vars")


def _is_namespace_call(node: ast.AST) -> bool:
    """MR44-01: whether `node` is a call of `globals`, `locals` or `vars` by bare name."""
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in NAMESPACE_CALLS
    )


def _folded_string(node: ast.AST) -> str | None:
    """A `str` constant's value; for an `ast.Add` whose two sides fold, their concatenation;
    otherwise None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _folded_string(node.left)
        right = _folded_string(node.right)
        if left is not None and right is not None:
            return left + right
    return None


# MR44-01: the one namespace site of the entry module, `(owner, kind, text)`.
ENTRY_NAMESPACE_STORES: Final[tuple[tuple[str, str, str], ...]] = (
    ("_first_refusal", "alias", "namespace = globals()"),
)


def _namespace_stores(tree: ast.Module) -> list[tuple[str, str, str]]:
    """MR44-01, R44-75: every namespace site in `tree`, as sorted `(owner, kind, text)` with
    `owner` the enclosing top-level definition's name or `"<module>"`: `alias`, an assignment of
    a `globals()`, `locals()` or `vars()` call; `store`, a subscript store or delete through such
    a call or a name bound to one, whatever its key; `method`, any attribute of such a call or
    alias (`.update`, `.setdefault`, `.__setitem__`); `global`, every `global` declaration."""
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        aliases: set[str] = set()
        for node in ast.walk(top):
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) and _is_namespace_call(
                node.value
            ):
                found.append((owner, "alias", ast.unparse(node)))
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                aliases.update(target.id for target in targets if isinstance(target, ast.Name))

        def through(base: ast.AST, aliases: set[str] = aliases) -> bool:
            return _is_namespace_call(base) or (isinstance(base, ast.Name) and base.id in aliases)

        for node in ast.walk(top):
            if (
                isinstance(node, ast.Subscript)
                and isinstance(node.ctx, (ast.Store, ast.Del))
                and through(node.value)
            ):
                found.append((owner, "store", ast.unparse(node)))
            if isinstance(node, ast.Attribute) and through(node.value):
                found.append((owner, "method", ast.unparse(node)))
            if isinstance(node, ast.Global):
                found.append((owner, "global", ", ".join(node.names)))
    return sorted(found)


def test_the_entry_module_never_stores_through_its_namespace() -> None:
    """MR44-01, R44-75: "Fix all three in 44-20". The entry module's namespace sites are exactly
    `_first_refusal`'s `namespace = globals()`: no subscript store or delete through a
    `globals()`, `locals()` or `vars()` call or alias (any key), no method of one
    (`globals().update(...)` included, with or without a keyword) and no `global` declaration."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = _namespace_stores(tree)
    assert found == list(ENTRY_NAMESPACE_STORES), (
        "update ENTRY_NAMESPACE_STORES deliberately",
        found,
    )


def test_each_check_table_is_bound_once_counting_namespace_stores() -> None:
    """MR44-01, R44-75: each of the four check tables is bound exactly once in the entry module,
    counting `Name` stores and deletes and every subscript store or delete through a namespace
    call or alias whose folded key is the table's name, and no `global` declaration names one.
    A table counted zero times fails the second assertion (W4). `globals().update` with a
    keyword is caught by the namespace test above only."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    aliases: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) and _is_namespace_call(
            node.value
        ):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            aliases.update(target.id for target in targets if isinstance(target, ast.Name))
    bindings = {name: 0 for name in CHECK_TABLE_PREDICATES}
    declarations = {name: 0 for name in CHECK_TABLE_PREDICATES}
    for node in ast.walk(tree):
        stored = isinstance(getattr(node, "ctx", None), (ast.Store, ast.Del))
        if isinstance(node, ast.Name) and stored and node.id in bindings:
            bindings[node.id] += 1
        if isinstance(node, ast.Subscript) and stored:
            base = node.value
            key = _folded_string(node.slice)
            aliased = isinstance(base, ast.Name) and base.id in aliases
            if (_is_namespace_call(base) or aliased) and key in bindings:
                bindings[key] += 1
        if isinstance(node, ast.Global):
            for name in node.names:
                if name in declarations:
                    declarations[name] += 1
    assert declarations == {name: 0 for name in CHECK_TABLE_PREDICATES}, declarations
    assert bindings == {name: 1 for name in CHECK_TABLE_PREDICATES}, bindings


# MR44-02: the modules, callables, name-argument calls, literal names and substrings that
# resolve a name dynamically (the five spellings of `_resolution_reach`).
RESOLUTION_MODULES: Final[tuple[str, ...]] = ("inspect", "pkgutil", "pydoc")
RESOLUTION_CALLABLES: Final[tuple[str, ...]] = (
    "getattr_static",
    "getmembers",
    "getmembers_static",
    "getmodule",
    "locate",
    "resolve_name",
)
RESOLUTION_NAME_CALLS: Final[tuple[str, ...]] = ("delattr", "getattr", "hasattr", "setattr")
RESOLUTION_LITERAL_NAMES: Final[tuple[str, ...]] = (
    "__builtins__",
    "__dict__",
    "__globals__",
    "builtins",
    "f_builtins",
    "f_globals",
    "modules",
    "__import__",
    "compile",
    "delattr",
    "eval",
    "exec",
    "getattr",
    "globals",
    "hasattr",
    "locals",
    "setattr",
    "vars",
)
RESOLUTION_SUBSTRINGS: Final[tuple[str, ...]] = ("builtins", "hayes_verify.run_service_entry")
ENTRY_RESOLUTION_REACH: Final[tuple[tuple[str, str, str], ...]] = ()
TRACKED_SRC_RESOLUTION_REACH: Final[tuple[tuple[str, str, str, str], ...]] = ()


def _docstring_ids(tree: ast.Module) -> set[int]:
    """The `id` of the docstring `ast.Constant` of the module and of every function and class in
    `tree` (I2)."""
    found: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            first = node.body[0] if node.body else None
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                found.add(id(first.value))
    return found


def _resolution_reach(tree: ast.Module) -> list[tuple[str, str, str]]:
    """MR44-02, R44-75: every dynamic-resolution site in `tree`, as sorted `(owner, kind, text)`:
    `import`, an import of `inspect`, `pkgutil` or `pydoc` (every inspect member included);
    `callable`, a name, attribute or imported name in `RESOLUTION_CALLABLES`; `literal-name`, a
    `getattr`, `hasattr`, `setattr` or `delattr` call whose name (a literal or a `+`
    concatenation of literals) is in `RESOLUTION_LITERAL_NAMES`; `string`, any string (folded
    across `+`) containing `builtins` or `hayes_verify.run_service_entry`. Docstrings are
    excluded: the entry module's own docstring names `hayes_verify.run_service_entry`
    (measured). The open-ended remainder (pickle, string.Formatter, operator.attrgetter,
    functools, gc, ctypes, strings built other than by `+` of literals) is accepted under R44-82
    and has no rule."""
    docstrings = _docstring_ids(tree)
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in RESOLUTION_MODULES:
                        found.append((owner, "import", alias.name))
            if (
                isinstance(node, ast.ImportFrom)
                and node.level == 0
                and node.module
                and node.module.split(".")[0] in RESOLUTION_MODULES
            ):
                found.append((owner, "import", node.module))
            if isinstance(node, ast.Name) and node.id in RESOLUTION_CALLABLES:
                found.append((owner, "callable", node.id))
            if isinstance(node, ast.Attribute) and node.attr in RESOLUTION_CALLABLES:
                found.append((owner, "callable", ast.unparse(node)))
            if isinstance(node, ast.alias) and node.name in RESOLUTION_CALLABLES:
                found.append((owner, "callable", node.name))
            if isinstance(node, ast.Call) and len(node.args) >= 2:
                function = node.func
                bare = function.id if isinstance(function, ast.Name) else None
                name = bare or getattr(function, "attr", None)
                named = _folded_string(node.args[1])
                if name in RESOLUTION_NAME_CALLS and named in RESOLUTION_LITERAL_NAMES:
                    found.append((owner, "literal-name", ast.unparse(node)))
            if isinstance(node, (ast.Constant, ast.BinOp)) and id(node) not in docstrings:
                value = _folded_string(node)
                if value is not None and any(part in value for part in RESOLUTION_SUBSTRINGS):
                    found.append((owner, "string", value))
    return sorted(found)


def test_the_entry_module_has_no_dynamic_resolution_reach() -> None:
    """MR44-02, R44-75: the entry module has no dynamic-resolution site (the allowlist is
    empty): no `inspect`, `pkgutil` or `pydoc`, none of the six callables, no literal-name
    `getattr(sys, "modules")`-style call and no string naming the builtins or the entry module.
    The open-ended remainder is accepted under R44-82."""
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = _resolution_reach(tree)
    assert found == list(ENTRY_RESOLUTION_REACH), (
        "update ENTRY_RESOLUTION_REACH deliberately",
        found,
    )


def test_no_tracked_src_module_has_dynamic_resolution_reach() -> None:
    """MR44-02, R44-75: no tracked src file other than the entry module has a dynamic-resolution
    site (the allowlist is empty). It reads only what `git ls-files` lists."""
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _resolution_reach(tree))
    assert found == list(TRACKED_SRC_RESOLUTION_REACH), (
        "update TRACKED_SRC_RESOLUTION_REACH deliberately",
        found,
    )


# R44-81: the entry module's dotted name, the names whose rebinding from another module the
# sweep flags on any base, and the (empty) allowlist.
ENTRY_MODULE_NAME: Final[str] = "hayes_verify.run_service_entry"
ENTRY_REBINDING_NAMES: Final[tuple[str, ...]] = (
    "_BOUND_FILE_CHECKS",
    "_INPUT_CHECKS",
    "_PINNED_CHECKS",
    "_RUN_BOUND_FILE_CHECKS",
    "_first_refusal",
)
TRACKED_SRC_ENTRY_REBINDING: Final[tuple[tuple[str, str, str, str], ...]] = ()


def _entry_rebinding(tree: ast.Module) -> list[tuple[str, str, str]]:
    """R44-81: every site in `tree` that may rebind an entry global from another module, as
    sorted `(owner, kind, text)`. Entry aliases are the names bound by `import
    hayes_verify.run_service_entry as X`, `from hayes_verify import run_service_entry [as X]`,
    `from . import run_service_entry [as X]` and any plain `Y = <alias>` (to a fixed point); the
    dotted `hayes_verify.run_service_entry` counts too. `store`, an attribute store or delete on
    an entry alias (any name) or of a name in `ENTRY_REBINDING_NAMES` on any base; `setattr`, a
    `setattr` or `delattr` whose target is an entry alias or whose folded name is in
    `ENTRY_REBINDING_NAMES`; `dunder`, any attribute named `__setattr__` or `__delattr__` (B1);
    `entry-name`, any non-docstring string (folded across `+`) containing `run_service_entry`
    (W1), so an alias from `getattr`, `importlib.import_module` or `__import__` is flagged at
    its source."""
    aliases: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            aliases.update(
                alias.asname
                for alias in node.names
                if alias.name == ENTRY_MODULE_NAME and alias.asname
            )
        if isinstance(node, ast.ImportFrom):
            absolute = node.level == 0 and node.module == "hayes_verify"
            relative = node.level == 1 and node.module is None
            if absolute or relative:
                aliases.update(
                    alias.asname or alias.name
                    for alias in node.names
                    if alias.name == "run_service_entry"
                )

    def is_entry(node: ast.AST) -> bool:
        return (isinstance(node, ast.Name) and node.id in aliases) or (
            ast.unparse(node) == ENTRY_MODULE_NAME
        )

    while True:
        added = {
            target.id
            for node in ast.walk(tree)
            if isinstance(node, ast.Assign) and is_entry(node.value)
            for target in node.targets
            if isinstance(target, ast.Name) and target.id not in aliases
        }
        if not added:
            break
        aliases |= added
    docstrings = _docstring_ids(tree)
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Attribute):
                if isinstance(node.ctx, (ast.Store, ast.Del)) and (
                    is_entry(node.value) or node.attr in ENTRY_REBINDING_NAMES
                ):
                    found.append((owner, "store", ast.unparse(node)))
                if node.attr in ("__setattr__", "__delattr__"):
                    found.append((owner, "dunder", ast.unparse(node)))
            if isinstance(node, ast.Call) and node.args:
                function = node.func
                bare = function.id if isinstance(function, ast.Name) else None
                name = bare or getattr(function, "attr", None)
                named = _folded_string(node.args[1]) if len(node.args) > 1 else None
                if name in ("setattr", "delattr") and (
                    is_entry(node.args[0]) or named in ENTRY_REBINDING_NAMES
                ):
                    found.append((owner, "setattr", ast.unparse(node)))
            if isinstance(node, (ast.Constant, ast.BinOp)) and id(node) not in docstrings:
                value = _folded_string(node)
                if value is not None and "run_service_entry" in value:
                    found.append((owner, "entry-name", value))
    return sorted(found)


def test_no_other_tracked_src_module_rebinds_an_entry_global() -> None:
    """R44-81: "Fix in 44-20". No tracked src file other than the entry module stores, deletes or
    `setattr`s an entry global through an entry alias, stores or deletes a check table or
    `_first_refusal` on any base, names `__setattr__` or `__delattr__`, or holds a string naming
    `run_service_entry` (the allowlist is empty). `vars(alias)[...]`, `alias.__dict__` and
    non-literal `setattr` names are 44-18's sweep's; `sys.modules` and entry-name strings are
    also `_resolution_reach`'s. It reads only what `git ls-files` lists."""
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _entry_rebinding(tree))
    assert found == list(TRACKED_SRC_ENTRY_REBINDING), (
        "update TRACKED_SRC_ENTRY_REBINDING deliberately",
        found,
    )


# MR44-05: the entry module's static `hayes_verify` import closure, sorted.
RUN_SERVICE_IMPORT_CLOSURE: Final[tuple[str, ...]] = (
    "hayes_verify",
    "hayes_verify.aa4_run_record_sink",
    "hayes_verify.demo1a_assessment_package_writer",
    "hayes_verify.demo1a_contracts",
    "hayes_verify.demo2_evidence_acquisition",
    "hayes_verify.demo2_supplied_artifact_seam",
    "hayes_verify.demo3_comparison_kinds",
    "hayes_verify.demo3_control_collectors",
    "hayes_verify.demo3_control_evaluators",
    "hayes_verify.demo3_fixture_run",
    "hayes_verify.run_service_chain",
    "hayes_verify.run_service_entry",
    "hayes_verify.run_service_lifecycle",
    "hayes_verify.run_service_recovery",
    "hayes_verify.run_service_request",
    "hayes_verify.run_service_retained",
    "hayes_verify.run_service_store",
    "hayes_verify.run_service_terminal",
)


def _hayes_imports(tree: ast.Module, package: str) -> list[str]:
    """MR44-05: every `hayes_verify` module name `tree` imports: each `import` name, and for each
    `from` import its absolute base (a relative one resolved against `package`) and the base
    plus each imported name."""
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                parts = package.split(".")
                parent = ".".join(parts[: len(parts) - node.level + 1])
                base = f"{parent}.{base}" if base else parent
            names.append(base)
            names.extend(f"{base}.{alias.name}" for alias in node.names)
    return [name for name in names if name == "hayes_verify" or name.startswith("hayes_verify.")]


def _run_service_import_closure() -> dict[str, Path]:
    """MR44-05, R44-77: the entry module's static `hayes_verify` import closure, each module name
    to its resolved file, found with `importlib.util.find_spec`. A dynamic import is outside a
    static closure; it is pinned by `TRACKED_SRC_DYNAMIC_NAME_ACCESS`."""
    import importlib.util

    closure: dict[str, Path] = {entry.__name__: Path(entry.__file__).resolve()}
    pending = [entry.__name__]
    while pending:
        name = pending.pop()
        path = closure[name]
        tree = ast.parse(path.read_text(encoding="utf-8"))
        package = name if path.name == "__init__.py" else name.rpartition(".")[0]
        for imported in _hayes_imports(tree, package):
            if imported in closure:
                continue
            try:
                spec = importlib.util.find_spec(imported)
            except ModuleNotFoundError:
                continue
            if spec is None or spec.origin is None or not spec.origin.endswith(".py"):
                continue
            closure[imported] = Path(spec.origin).resolve()
            pending.append(imported)
    return closure


def test_the_run_service_import_closure_holds_only_tracked_src() -> None:
    """MR44-05, R44-77: "Fix all four in 44-20". The run service's static import closure holds
    only files `git ls-files` lists, so the tracked-only sweeps give up no module the run service
    imports. The failure message names the untracked importable files on disk (names only; they
    are never read)."""
    tracked = {path.resolve() for path in _tracked_src_python_files()}
    closure = _run_service_import_closure()
    on_disk = {path.resolve() for path in (entry_tests.REPO_ROOT / "src").rglob("*.py")}
    untracked_importable = sorted(path.name for path in on_disk - tracked)
    assert entry.__name__ in closure
    assert set(RUN_SERVICE_REACH_NAMES) <= set(closure)
    untracked_in_closure = sorted(name for name, path in closure.items() if path not in tracked)
    assert untracked_in_closure == [], (untracked_in_closure, untracked_importable)
    assert all(path in on_disk for path in closure.values())
    assert sorted(closure) == list(RUN_SERVICE_IMPORT_CLOSURE)


def test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class() -> None:
    """MR44-06, R44-77: 44-18's chain test's four first lines, then `os.name` agreeing with
    `sys.platform`, then 44-19's commit D line (not edited there), then two comparisons with the
    import-time `PATH_CLASS`, so a rebinding of `pathlib.WindowsPath` that `Path()` follows
    fails here even with the bound-chain check disarmed."""
    import os

    assert set(BOUND_CHAIN_GLOBALS) == _bound_chain_globals_derived()
    assert _bound_files_match_import_pins(entry_tests.REPO_ROOT) is True
    assert _bound_chain_problems() == []
    assert tuple(sorted(PINNED_BOUND_AT_IMPORT)) == CASE_TREE_FILES
    assert (os.name == "nt") is (sys.platform == "win32")
    assert type(Path()) is _platform_path_class()
    assert type(Path()) is PATH_CLASS
    assert _platform_path_class() is PATH_CLASS


# R44-76: the tracked `run_service_*.py` files beside the entry module, by name.
TRACKED_RUN_SERVICE_FILES: Final[tuple[str, ...]] = (
    "run_service_chain.py",
    "run_service_entry.py",
    "run_service_lifecycle.py",
    "run_service_recovery.py",
    "run_service_request.py",
    "run_service_retained.py",
    "run_service_store.py",
    "run_service_terminal.py",
)


def _tracked_run_service_files() -> list[Path]:
    """R44-76: the paths `_tracked_src_python_files()` lists beside the entry module that match
    `run_service_*.py`. No disk glob."""
    entry_directory = Path(entry.__file__).resolve().parent
    return [
        path
        for path in _tracked_src_python_files()
        if path.resolve().parent == entry_directory and path.match("run_service_*.py")
    ]


def test_the_tracked_run_service_files_are_pinned() -> None:
    """R44-76, R44-79 (Planner's reading 10): once 44-17's, 44-18's and 44-19's sibling sets and
    the wide snapshot's run-service files come from this listing (commit D), each sibling set
    and the scanned set share one tracked listing, so `siblings <= set(scanned)` holds by
    construction and only its non-empty half keeps force. This is the independent pin: the
    eight names literally, their module names against `RUN_SERVICE_MODULE_NAMES`, and each file
    against the imported module's `__file__`."""
    files = _tracked_run_service_files()
    names = [path.name for path in files]
    assert names == list(TRACKED_RUN_SERVICE_FILES)
    expected = sorted(
        name for name in RUN_SERVICE_MODULE_NAMES if name.startswith("hayes_verify.run_service_")
    )
    assert [f"hayes_verify.{path.stem}" for path in files] == expected
    assert all(
        path.resolve() == Path(sys.modules[f"hayes_verify.{path.stem}"].__file__).resolve()
        for path in files
    )


# ---------------------------------------------------------------------------------------------
# Gap closure 44-20: frozen publish tables and the residue-keyed phantom control (R44-77)
# ---------------------------------------------------------------------------------------------
#
# R44-77 ruled "Fix all four in 44-20" (MR44-07 and MR44-08 here). The two publish tables, 44-19's
# table test, `PHANTOM_ROWS` and 44-19's control are not edited. 44-19's control is keyed on the
# invocation count and asserts the row check's blindness (corrected in the SUMMARY); the control
# below is keyed on the residue, and the blindness is its own named pin. Nothing here rules on
# T-44-53c, T-44-55c, T-44-59c or T-44-66.

# MR44-07: the two next-invocation publish tables, by name.
NEXT_PUBLISHES_TABLE_NAMES: Final[tuple[str, ...]] = (
    "ROWS_NEXT_PUBLISHES",
    "RECOVERY_NEXT_PUBLISHES",
)


def _next_publishes_literals(text: str) -> dict[str, dict[int, list[str]]]:
    """MR44-07: each publish table's source literal in `text`, by `ast.literal_eval` of its
    top-level annotated assignment."""
    literals: dict[str, dict[int, list[str]]] = {}
    for node in ast.parse(text).body:
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id in NEXT_PUBLISHES_TABLE_NAMES
        ):
            literals[node.target.id] = ast.literal_eval(node.value)
    return literals


def _frozen_next_publishes() -> object:
    """MR44-07, R44-77: read-only copies of the two publish tables, built at import from this
    file's source literals and never from the live tables: a `types.MappingProxyType` of
    `types.MappingProxyType`s of tuples."""
    import types

    literals = _next_publishes_literals(Path(__file__).read_text(encoding="utf-8"))
    return types.MappingProxyType(
        {
            name: types.MappingProxyType(
                {row: tuple(entry) for row, entry in literals[name].items()}
            )
            for name in NEXT_PUBLISHES_TABLE_NAMES
        }
    )


NEXT_PUBLISHES_FROZEN: Final = _frozen_next_publishes()


def test_the_next_publishes_tables_equal_their_source_literals() -> None:
    """MR44-07, R44-77: "Fix all four in 44-20". The live tables and the frozen copies equal the
    tables' source literals, so an executed in-place or computed mutation of a live table fails
    here; the frozen copies are read-only mappings of tuples with 24 and 16 rows. The `live`
    tuple is this test's only load of the two names."""
    literals = _next_publishes_literals(Path(__file__).read_text(encoding="utf-8"))
    assert sorted(literals) == sorted(NEXT_PUBLISHES_TABLE_NAMES)
    live = (ROWS_NEXT_PUBLISHES, RECOVERY_NEXT_PUBLISHES)
    assert list(live) == [literals[name] for name in NEXT_PUBLISHES_TABLE_NAMES]
    frozen = {
        name: {row: list(entry) for row, entry in NEXT_PUBLISHES_FROZEN[name].items()}
        for name in NEXT_PUBLISHES_TABLE_NAMES
    }
    assert frozen == literals
    assert len(frozen["ROWS_NEXT_PUBLISHES"]) == 24
    assert len(frozen["RECOVERY_NEXT_PUBLISHES"]) == 16
    assert type(NEXT_PUBLISHES_FROZEN).__name__ == "mappingproxy"
    assert all(
        type(NEXT_PUBLISHES_FROZEN[name]).__name__ == "mappingproxy"
        for name in NEXT_PUBLISHES_TABLE_NAMES
    )
    assert all(
        isinstance(entry, tuple)
        for name in NEXT_PUBLISHES_TABLE_NAMES
        for entry in NEXT_PUBLISHES_FROZEN[name].values()
    )


# MR44-07: every load of the two table names in this file, `(owner, ast.unparse(parent))`,
# sorted.
NEXT_PUBLISHES_TABLE_USES: Final[tuple[tuple[str, str], ...]] = (
    ("test_crash_matrix_rows_with_the_next_publishes_pinned", "ROWS_NEXT_PUBLISHES[row[0]]"),
    (
        "test_recovery_matrix_rows_with_the_next_publishes_pinned",
        "RECOVERY_NEXT_PUBLISHES[row[0]]",
    ),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "RECOVERY_NEXT_PUBLISHES.values"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "RECOVERY_NEXT_PUBLISHES[34]"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "RECOVERY_NEXT_PUBLISHES[40]"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "ROWS_NEXT_PUBLISHES.values"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "ROWS_NEXT_PUBLISHES[22]"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "sorted(RECOVERY_NEXT_PUBLISHES)"),
    ("test_the_next_publishes_are_pinned_for_rows_1_to_40", "sorted(ROWS_NEXT_PUBLISHES)"),
    (
        "test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom",
        "ROWS_NEXT_PUBLISHES if crash_row else RECOVERY_NEXT_PUBLISHES",
    ),
    (
        "test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom",
        "ROWS_NEXT_PUBLISHES if crash_row else RECOVERY_NEXT_PUBLISHES",
    ),
    (
        "test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom",
        "number in ROWS_NEXT_PUBLISHES",
    ),
    (
        "test_the_next_publishes_tables_equal_their_source_literals",
        "(ROWS_NEXT_PUBLISHES, RECOVERY_NEXT_PUBLISHES)",
    ),
    (
        "test_the_next_publishes_tables_equal_their_source_literals",
        "(ROWS_NEXT_PUBLISHES, RECOVERY_NEXT_PUBLISHES)",
    ),
)


def test_the_next_publishes_tables_are_used_only_at_the_pinned_sites() -> None:
    """MR44-07, R44-77: the two live tables are loaded in this file only at the 14 pinned sites,
    so a textual mutation (a module-level `ROWS_NEXT_PUBLISHES[1].append(...)`) or a new reader
    fails here. Every new reader uses `NEXT_PUBLISHES_FROZEN`."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    uses: list[tuple[str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for parent in ast.walk(top):
            for child in ast.iter_child_nodes(parent):
                if (
                    isinstance(child, ast.Name)
                    and child.id in NEXT_PUBLISHES_TABLE_NAMES
                    and isinstance(child.ctx, ast.Load)
                ):
                    uses.append((owner, ast.unparse(parent)))
    uses.sort()
    assert uses == list(NEXT_PUBLISHES_TABLE_USES), (
        "update NEXT_PUBLISHES_TABLE_USES deliberately",
        uses,
    )


def _residue_keyed_phantom(fired: list[str]) -> Callable[..., object]:
    """MR44-08, R44-77: an `entry.run` stand-in keyed on the residue, with no invocation count.
    It notes whether the baseline run directory exists before calling the real `run` (resolved
    when the stand-in is made), calls it, and only when the directory existed and the call
    returned publishes `lr44-phantom.json` into it through the publish seam (resolved at call
    time) and records that in `fired`."""
    real_run = entry.run

    def run(*arguments: object, **keywords: object) -> object:
        run_directory = Path(str(keywords["store_root"])) / "runs" / BASELINE_RUN_ID
        residue = run_directory.is_dir()
        result = real_run(*arguments, **keywords)
        if residue:
            store._publish_exclusive(b"{}\n", record_path=run_directory / "lr44-phantom.json")
            fired.append("lr44-phantom.json")
        return result

    return run


@pytest.mark.parametrize("number", PHANTOM_ROWS, ids=[str(number) for number in PHANTOM_ROWS])
def test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue(
    number: int, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-08, R44-77: the residue-keyed control. `entry.run` is rebound through this test's
    `monkeypatch` to publish `lr44-phantom.json` after an invocation that returns and found the
    run directory at its start; it fires exactly once, in the next invocation, and the driven
    list is the frozen table entry plus the phantom. Driven again restored, it is the frozen
    entry. No row-check assertion: the row checks' blindness is its own pin below."""
    crash_row = number in NEXT_PUBLISHES_FROZEN["ROWS_NEXT_PUBLISHES"]
    table = NEXT_PUBLISHES_FROZEN["ROWS_NEXT_PUBLISHES" if crash_row else "RECOVERY_NEXT_PUBLISHES"]
    rows = {row[0]: row for row in (ROWS if crash_row else RECOVERY_ROWS)}
    row = rows[number]
    driver = (
        drive_row_with_the_next_tree_checked
        if crash_row
        else drive_recovery_row_with_the_next_tree_checked
    )
    fired: list[str] = []
    planted_root = tmp_path / "planted"
    planted_root.mkdir()
    monkeypatch.setattr(entry, "run", _residue_keyed_phantom(fired))
    planted = driver(row, planted_root, monkeypatch)
    monkeypatch.undo()
    assert fired == ["lr44-phantom.json"]
    assert planted["published"] == list(table[number]) + ["lr44-phantom.json"]
    restored_root = tmp_path / "restored"
    restored_root.mkdir()
    restored = driver(row, restored_root, monkeypatch)
    monkeypatch.undo()
    assert restored["published"] == list(table[number])


@pytest.mark.parametrize("number", PHANTOM_ROWS, ids=[str(number) for number in PHANTOM_ROWS])
def test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom(
    number: int, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """a pin of a known limitation, not a control (MR44-08, R44-77): the row checks do not see a
    next-invocation phantom; only the publish pin does. If `row_problems` or
    `recovery_row_problems` is strengthened to see it, this node fails: update it deliberately."""
    crash_row = number in NEXT_PUBLISHES_FROZEN["ROWS_NEXT_PUBLISHES"]
    rows = {row[0]: row for row in (ROWS if crash_row else RECOVERY_ROWS)}
    row = rows[number]
    driver = (
        drive_row_with_the_next_tree_checked
        if crash_row
        else drive_recovery_row_with_the_next_tree_checked
    )
    problems = row_problems if crash_row else recovery_row_problems
    fired: list[str] = []
    planted_root = tmp_path / "planted"
    planted_root.mkdir()
    monkeypatch.setattr(entry, "run", _residue_keyed_phantom(fired))
    planted = driver(row, planted_root, monkeypatch)
    monkeypatch.undo()
    assert fired == ["lr44-phantom.json"]
    assert planted["published"][-1] == "lr44-phantom.json"
    assert problems(row, planted["observed"]) == [], planted["observed"]


# ---------------------------------------------------------------------------------------------
# Gap closure 44-20: the case tree's enumeration (R44-75)
# ---------------------------------------------------------------------------------------------
#
# R44-75 ruled "Fix all three in 44-20" (MR44-03 here). `_case_tree_entries` and 44-19's pins,
# hook, tables and successors are not edited. The enumeration entry points, the path class's
# enumeration methods and code, and the pathlib classes' bindings are compared with their
# import-time objects, and the case tree is listed again by a reader built only on the C
# `os.scandir` and `io.open` captured at import. Residual: a change written and removed within
# one invocation, C code and the interpreter. SC5 is still not met for rows 84-85 (R44-56).
# Nothing here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66.

# MR44-03: the stdlib enumeration entry points the case-tree reader reaches, resolved at import.
STDLIB_ENUMERATION_GLOBALS: Final[tuple[tuple[str, str], ...]] = (
    ("builtins", "sorted"),
    ("os", "listdir"),
    ("os", "scandir"),
    ("os", "walk"),
    ("pathlib", "_make_selector"),
)
STDLIB_ENUMERATION_AT_IMPORT: Final[dict[tuple[str, str], object]] = {
    pair: getattr(sys.modules[pair[0]], pair[1], _ABSENT) for pair in STDLIB_ENUMERATION_GLOBALS
}
# MR44-03: the path class's enumeration methods, resolved at import.
PATH_CLASS_ENUMERATION_METHODS: Final[tuple[str, ...]] = (
    "_make_child_relpath",
    "_scandir",
    "glob",
    "is_dir",
    "iterdir",
    "relative_to",
    "rglob",
    "with_segments",
)
PATH_CLASS_ENUMERATION_AT_IMPORT: Final[dict[str, object]] = {
    name: getattr(PATH_CLASS, name, _ABSENT) for name in PATH_CLASS_ENUMERATION_METHODS
}
# MR44-03: the pathlib classes, and each class's own bindings, at import.
PATHLIB_CLASS_NAMES: Final[tuple[str, ...]] = (
    "Path",
    "PosixPath",
    "PurePath",
    "PurePosixPath",
    "PureWindowsPath",
    "WindowsPath",
)
PATHLIB_CLASSES_AT_IMPORT: Final[dict[str, object]] = {
    name: _resolve("pathlib", name) for name in PATHLIB_CLASS_NAMES
}
PATHLIB_CLASS_BINDINGS_AT_IMPORT: Final[dict[str, dict[str, object]]] = {
    name: dict(vars(cls)) for name, cls in PATHLIB_CLASSES_AT_IMPORT.items()
}


def _enumeration_functions() -> dict[str, object]:
    """MR44-03: every import-time enumeration value that is a Python function, labelled
    `module.dotted` (the path-class methods as `module.class.name`)."""
    import inspect

    functions: dict[str, object] = {}
    for (module, dotted), value in STDLIB_ENUMERATION_AT_IMPORT.items():
        if inspect.isfunction(value):
            functions[f"{module}.{dotted}"] = value
    for name, value in PATH_CLASS_ENUMERATION_AT_IMPORT.items():
        if inspect.isfunction(value):
            functions[f"{PATH_CLASS.__module__}.{PATH_CLASS.__name__}.{name}"] = value
    return functions


ENUMERATION_CODE_AT_IMPORT: Final[dict[str, tuple[object, object, object]]] = {
    label: _code_of(function) for label, function in _enumeration_functions().items()
}


def _enumeration_problems() -> list[str]:
    """MR44-03, R44-75: every enumeration entry point or path-class enumeration method that is
    not its import-time object, every pathlib class that is not its import-time class, every key
    added to, removed from or rebound in a pathlib class's own bindings since import, and every
    enumeration function whose code object or defaults are not the import-time objects or whose
    keyword defaults differ."""
    problems = [
        f"{module}.{dotted}"
        for module, dotted in STDLIB_ENUMERATION_GLOBALS
        if _resolve_if_present(module, dotted) is not STDLIB_ENUMERATION_AT_IMPORT[(module, dotted)]
    ]
    problems += [
        f"{PATH_CLASS.__name__}.{name}"
        for name in PATH_CLASS_ENUMERATION_METHODS
        if getattr(PATH_CLASS, name, _ABSENT) is not PATH_CLASS_ENUMERATION_AT_IMPORT[name]
    ]
    problems += [
        f"class pathlib.{name}"
        for name in PATHLIB_CLASS_NAMES
        if _resolve("pathlib", name) is not PATHLIB_CLASSES_AT_IMPORT[name]
    ]
    for name, cls in PATHLIB_CLASSES_AT_IMPORT.items():
        then = PATHLIB_CLASS_BINDINGS_AT_IMPORT[name]
        now = vars(cls)
        problems += [
            f"pathlib.{name}.{key}"
            for key in sorted(set(then) | set(now))
            if key not in then or key not in now or then[key] is not now[key]
        ]
    for label, function in _enumeration_functions().items():
        code, defaults, kwdefaults = ENUMERATION_CODE_AT_IMPORT[label]
        now_code = _code_of(function)
        if now_code[0] is not code or now_code[1] is not defaults or now_code[2] != kwdefaults:
            problems.append(f"code {label}")
    return problems


# MR44-03: the C primitives the independent case-tree reader uses, captured at import.
CASE_TREE_SCANDIR: Final = STDLIB_ENUMERATION_AT_IMPORT[("os", "scandir")]
CASE_TREE_OPEN: Final = STDLIB_READ_PATH_AT_IMPORT[("io", "open")]


def _independent_case_tree(root: Path) -> dict[str, bytes | None]:
    """MR44-03: the same listing as `_case_tree_entries`, built only on the C `os.scandir` and
    `io.open` captured at import and `DirEntry` methods: no `Path` method, no `os` attribute
    and no `sorted`."""
    entries: dict[str, bytes | None] = {}
    stack = [(str(root), "")]
    while stack:
        directory, prefix = stack.pop()
        with CASE_TREE_SCANDIR(directory) as iterator:
            for item in iterator:
                relative = prefix + item.name
                if item.is_dir(follow_symlinks=False):
                    entries[relative + "/"] = None
                    stack.append((item.path, relative + "/"))
                elif item.is_file(follow_symlinks=False):
                    with CASE_TREE_OPEN(item.path, "rb") as handle:
                        entries[relative] = handle.read()
    return entries


def _tree_reader_disagreements(root: Path) -> list[str]:
    """MR44-03: every key on which `_case_tree_entries(root)` and the independent listing of
    `root` differ (a missing key reads as `_ABSENT`), sorted."""
    listed = _case_tree_entries(root)
    independent = _independent_case_tree(root)
    return sorted(
        key
        for key in set(listed) | set(independent)
        if listed.get(key, _ABSENT) != independent.get(key, _ABSENT)
    )


def _unpristine_case_repositories(root: Path) -> list[str]:
    """MR44-03: from the independent listing of `root`, every `.../repo/` directory whose
    entries differ from `PRISTINE_CASE_TREE`; `["no case repository"]` when there is none."""
    tree = _independent_case_tree(root)
    prefixes = sorted(key for key in tree if key.endswith("/repo/"))
    if not prefixes:
        return ["no case repository"]
    problems: list[str] = []
    for prefix in prefixes:
        below = {
            key[len(prefix) :]: value
            for key, value in tree.items()
            if key.startswith(prefix) and key != prefix
        }
        if below != PRISTINE_CASE_TREE:
            difference = sorted(set(below) ^ set(PRISTINE_CASE_TREE))[:4]
            problems.append(f"{prefix} differs: {difference or 'bytes'}")
    return problems


def _unfault_check_enumeration_then_restore(monkeypatch: pytest.MonkeyPatch) -> None:
    """MR44-03, R44-75: the `unfault` hook of the enumeration-checked tables. The enumeration
    pins and the two case-tree readers' agreement are checked first, before 44-19's hook reads
    the case tree; then 44-19's hook runs."""
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(Path(FAULT_SNAPSHOT["repository_root"])) == []
    _unfault_check_code_classes_and_read_path_then_restore(monkeypatch)


# 44-19's fully checked tables with the enumeration hook. Neither 44-19 table is mutated.
FRESH_FAILED_ENUMERATION_CHECKED_TABLE: Final[dict] = {
    **FRESH_FAILED_FULLY_CHECKED_TABLE,
    "unfault": _unfault_check_enumeration_then_restore,
}
EXTRA_SEAL_ENUMERATION_CHECKED_TABLE: Final[dict] = {
    **EXTRA_SEAL_FULLY_CHECKED_TABLE,
    "unfault": _unfault_check_enumeration_then_restore,
}


# D50-05 (T-44-118): the nine enumeration labels measured on win32 CPython 3.12.
ENUMERATION_LABELS_WIN32_312: Final[frozenset[str]] = frozenset(
    {
        "os.walk",
        "pathlib.WindowsPath._make_child_relpath",
        "pathlib.WindowsPath._scandir",
        "pathlib.WindowsPath.glob",
        "pathlib.WindowsPath.is_dir",
        "pathlib.WindowsPath.iterdir",
        "pathlib.WindowsPath.relative_to",
        "pathlib.WindowsPath.rglob",
        "pathlib.WindowsPath.with_segments",
    }
)


def _expected_enumeration_labels(platform: str, version: tuple[int, int]) -> frozenset[str]:
    """D50-05 ("Fail closed (Recommended)"), T-44-118: the enumeration label set measured for
    `(platform, version)`. Only win32 CPython 3.12 is measured; any other pair raises a named
    `AssertionError` rather than passing with no check."""
    if platform == "win32" and tuple(version) == (3, 12):
        return ENUMERATION_LABELS_WIN32_312
    raise AssertionError(f"no measured enumeration label set for {platform} {tuple(version)}")


def test_the_enumeration_pins_and_the_independent_tree_reader_hold(tmp_path: Path) -> None:
    """MR44-03, R44-75: the enumeration pins hold now, the nine enumeration functions are
    labelled as measured on win32 CPython 3.12 (any other platform and version fails by name,
    D50-05), and on a fresh case the independent listing equals
    `PRISTINE_CASE_TREE` and `_case_tree_entries`."""
    assert _enumeration_problems() == []
    expected = _expected_enumeration_labels(sys.platform, sys.version_info[:2])
    assert set(ENUMERATION_CODE_AT_IMPORT) == expected
    _store_root, repository_root = _case(tmp_path)
    tree = _independent_case_tree(repository_root)
    assert tree == PRISTINE_CASE_TREE
    assert tree == _case_tree_entries(repository_root)
    assert _unpristine_case_repositories(tmp_path) == []
    assert _tree_reader_disagreements(tmp_path) == []


def test_the_enumeration_label_set_fails_closed_off_win32_3_12() -> None:
    """D50-05 ("Fail closed (Recommended)"), T-44-118: CPython 3.13, CPython 3.14 and a
    non-win32 platform each get a named failure, not a skipped check; win32 3.12 gets the
    nine. Pure calls only: `sys` is never rebound."""
    for platform, version in (("win32", (3, 13)), ("win32", (3, 14)), ("linux", (3, 12))):
        with pytest.raises(AssertionError, match="no measured enumeration label set"):
            _expected_enumeration_labels(platform, version)
    assert _expected_enumeration_labels("win32", (3, 12)) == ENUMERATION_LABELS_WIN32_312
    assert len(ENUMERATION_LABELS_WIN32_312) == 9


@pytest.mark.parametrize("row", VERIFY_ROWS, ids=[_recovery_row_id(row) for row in VERIFY_ROWS])
def test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75: rows 41-44 as 44-19's successor, then the enumeration pins, the two
    readers' agreement over `tmp_path` and the pristine case repository."""
    before = _module_state()
    classes = _class_state()
    driven = drive_verify_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == VERIFY_THIRD_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


@pytest.mark.parametrize("row", SEAL_ROWS, ids=[_recovery_row_id(row) for row in SEAL_ROWS])
def test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75: rows 45-62 as 44-19's successor, then the three enumeration and
    case-tree lines."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(SEAL_TABLE, row, tmp_path, monkeypatch)
    monkeypatch.undo()
    expected_problems, expected_events = SEAL_CONSUMPTION[row[1]]
    assert seal_row_problems(row, driven["observed"], expected_problems) == [], driven["observed"]
    assert driven["observed"]["consumed_events"] == expected_events, driven["observed"]
    assert driven["published"] == SEAL_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


@pytest.mark.parametrize(
    "row", FRESH_FAILED_ROWS, ids=[_recovery_row_id(row) for row in FRESH_FAILED_ROWS]
)
def test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75: rows 63-82 as 44-19's successor, through the enumeration-checked table
    (the new hook), then the three enumeration and case-tree lines."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        FRESH_FAILED_ENUMERATION_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert seal_row_problems(row, driven["observed"], []) == [], driven["observed"]
    assert driven["published"] == FRESH_FAILED_NEXT_PUBLISHES[row[0]], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


@pytest.mark.parametrize(
    "row", EXTRA_SEAL_ROWS, ids=[_recovery_row_id(row) for row in EXTRA_SEAL_ROWS]
)
def test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75: rows 83-104 as 44-19's successor, through the enumeration-checked table
    (the new hook), then the three enumeration and case-tree lines. Rows 84-85 are no longer
    exempted under R44-56; row 86 stays under R44-13."""
    before = _module_state()
    classes = _class_state()
    driven = drive_seal_row_with_the_next_tree_checked(
        EXTRA_SEAL_ENUMERATION_CHECKED_TABLE, row, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert extra_seal_row_problems(row, driven["observed"]) == [], driven["observed"]
    assert driven["published"] == EXTRA_SEAL_NEXT[row[0]][0], driven["published"]
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


@pytest.mark.parametrize("row", ROWS, ids=[_row_id(row) for row in ROWS])
def test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75, R44-77: rows 1-24 as 44-19's successor, with the publish line read from
    `NEXT_PUBLISHES_FROZEN` (MR44-07), then the three enumeration and case-tree lines."""
    before = _module_state()
    classes = _class_state()
    driven = drive_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert row_problems(row, driven["observed"]) == [], driven["observed"]
    if row[0] == 22:
        assert driven["published"] == []
    assert driven["published"] == list(NEXT_PUBLISHES_FROZEN["ROWS_NEXT_PUBLISHES"][row[0]]), (
        driven["published"]
    )
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


@pytest.mark.parametrize("row", RECOVERY_ROWS, ids=[_recovery_row_id(row) for row in RECOVERY_ROWS])
def test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked(
    row: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """MR44-03, R44-75, R44-77: rows 25-40 as 44-19's successor, with the publish line read from
    `NEXT_PUBLISHES_FROZEN` (MR44-07), then the three enumeration and case-tree lines."""
    before = _module_state()
    classes = _class_state()
    driven = drive_recovery_row_with_the_next_tree_checked(row, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert recovery_row_problems(row, driven["observed"]) == [], driven["observed"]
    if row[0] in (34, 40):
        assert driven["published"] == []
    assert driven["published"] == list(NEXT_PUBLISHES_FROZEN["RECOVERY_NEXT_PUBLISHES"][row[0]]), (
        driven["published"]
    )
    assert _module_state_changes(before) == []
    assert _class_state_changes(classes) == []
    assert _function_code_changes() == []
    assert _read_path_problems() == []
    assert _bound_chain_problems() == []
    assert _enumeration_problems() == []
    assert _tree_reader_disagreements(tmp_path) == []
    assert _unpristine_case_repositories(tmp_path) == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-20: swept src equals HEAD (R44-80)
# ---------------------------------------------------------------------------------------------
#
# R44-80 ruled "Permit an edit in 44-20". Its only non-additive change is the two owner
# assertions of 44-19's `test_the_tracked_src_listing_runs_only_git_ls_files`, which now admit
# `_head_src_python_blobs` as the second `subprocess` owner; that test's docstring now reads
# narrower than the code. `_tracked_src_python_files` and `TRACKED_SRC_LISTING_BODY` are not
# edited. The blob test requires a file's raw bytes to match its HEAD blob, except that the seven
# paths of `CRLF_WORKING_TREE_ALLOWLIST` may match CR-stripped (D50-07; R44-87, R44-91;
# core.autocrlf=false, so git's clean conversion is the identity; seven are CRLF on disk; no file
# has a lone CR after normalising): a CRLF-only change to any other LF-blob file is reported.
# Standing hazard: the blob test fails whenever a tracked src file
# differs from HEAD, staged or not (an uncommitted TDD GREEN step, a Wave 2D edit), so commit src
# before running the crash matrix or gate (a).


def _head_src_python_blobs() -> dict[str, str]:
    """R44-80: every `.py` path under `src` in HEAD's tree to its blob id, read-only, from `git
    ls-tree -r -z HEAD -- src` (`GIT_*` dropped from the environment)."""
    import os
    import subprocess

    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    result = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "HEAD", "--", "src"],
        cwd=str(entry_tests.REPO_ROOT),
        capture_output=True,
        check=True,
        timeout=30,
        env=env,
    )
    records = [
        record.split("\t", 1) for record in result.stdout.decode("utf-8").split("\0") if record
    ]
    return {name: meta.split()[2] for meta, name in records if name.endswith(".py")}


# The six body statements of `_head_src_python_blobs`, docstring excluded, as `ast.unparse`
# writes them.
HEAD_SRC_LISTING_BODY: Final[tuple[str, ...]] = (
    "import os",
    "import subprocess",
    "env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}",
    (
        "result = subprocess.run(['git', 'ls-tree', '-r', '-z', 'HEAD', '--', 'src'], "
        "cwd=str(entry_tests.REPO_ROOT), capture_output=True, check=True, timeout=30, env=env)"
    ),
    (
        "records = [record.split('\\t', 1) for record in "
        "result.stdout.decode('utf-8').split('\\x00') if record]"
    ),
    "return {name: meta.split()[2] for meta, name in records if name.endswith('.py')}",
)


def test_the_head_src_listing_runs_only_git_ls_tree() -> None:
    """R44-80: `_head_src_python_blobs`'s six body statements are pinned literally, the
    `GIT_*`-dropping `env` statement and the read-only `git ls-tree -r -z HEAD -- src` call
    included. 44-19's pin admits it as the second `subprocess` owner."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    function = next(
        top
        for top in tree.body
        if isinstance(top, ast.FunctionDef) and top.name == "_head_src_python_blobs"
    )
    body = [ast.unparse(statement) for statement in _without_docstring(function.body)]
    assert body == list(HEAD_SRC_LISTING_BODY)


def _head_blob_drift(
    root: Path, files: list[Path], blobs: dict[str, str], allowlist: tuple[str, ...]
) -> list[str]:
    """D50-07 ("Allowlist the seven (Recommended)"), T-44-120: the sorted root-relative posix
    paths of `files` whose bytes match their blob in `blobs` neither raw nor, for a path in
    `allowlist` only, with every CRLF read as LF."""
    import hashlib

    drifted: list[str] = []
    for path in files:
        relative = path.relative_to(root).as_posix()
        if blobs[relative] == _raw_blob_id(path):
            continue
        if relative in allowlist:
            data = path.read_bytes().replace(b"\r\n", b"\n")
            digest = hashlib.sha1(
                b"blob %d\0" % len(data) + data, usedforsecurity=False
            ).hexdigest()
            if blobs[relative] == digest:
                continue
        drifted.append(relative)
    return sorted(drifted)


def test_every_swept_src_file_matches_its_head_blob() -> None:
    """R44-80: "Permit an edit in 44-20". The index's `src` `.py` list equals HEAD's, and every
    listed file's working-tree bytes hash to its HEAD blob, so the files every tracked-only sweep
    reads are HEAD's. HEAD rather than the index: a staged edit, a staged add or delete and an
    unstaged edit all fail it. Raw bytes must match the blob; only the seven paths of
    `CRLF_WORKING_TREE_ALLOWLIST` may match CR-stripped (D50-07; R44-87, R44-91;
    core.autocrlf=false): a CRLF-only change to another LF blob is reported; it reads bytes both in
    the comparison and in `_raw_blob_id`. Hazard: fails if a tracked src file differs from HEAD (an
    uncommitted TDD GREEN step, a Wave 2D edit); commit src before running the crash matrix or
    gate (a)."""
    files = _tracked_src_python_files()
    listed = sorted(path.relative_to(entry_tests.REPO_ROOT).as_posix() for path in files)
    blobs = _head_src_python_blobs()
    assert "src/hayes_verify/run_service_entry.py" in listed
    assert listed == sorted(blobs), sorted(set(listed) ^ set(blobs))
    drifted = _head_blob_drift(
        entry_tests.REPO_ROOT, files, blobs, pins.CRLF_WORKING_TREE_ALLOWLIST
    )
    assert drifted == [], drifted


def test_the_head_blob_allowlist_is_load_bearing(tmp_path: Path) -> None:
    """D50-07 ("Allowlist the seven (Recommended)"), T-44-120: under a temporary root, a
    CRLF-only change to an allowlisted path passes `_head_blob_drift` with the real allowlist and
    the same change to a non-allowlisted path is reported; with no allowlist both are reported,
    and with both paths allowlisted (the rule before D50-07) neither is."""
    allowed = "src/hayes_verify/aa4_live_runtime.py"
    planted = "src/hayes_verify/run_service_planted.py"
    assert allowed in pins.CRLF_WORKING_TREE_ALLOWLIST
    assert planted not in pins.CRLF_WORKING_TREE_ALLOWLIST
    source = (entry_tests.REPO_ROOT / allowed).read_bytes().replace(b"\r\n", b"\n")
    files: list[Path] = []
    blobs: dict[str, str] = {}
    for relative in (allowed, planted):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(source)
        blobs[relative] = _raw_blob_id(path)
        path.write_bytes(source.replace(b"\n", b"\r\n"))
        assert _raw_blob_id(path) != blobs[relative], relative
        files.append(path)
    real = pins.CRLF_WORKING_TREE_ALLOWLIST
    assert _head_blob_drift(tmp_path, files, blobs, real) == [planted]
    assert _head_blob_drift(tmp_path, files, blobs, ()) == sorted([allowed, planted])
    assert _head_blob_drift(tmp_path, files, blobs, (allowed, planted)) == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-21: every reach of the entry module, and every entry global store (R44-85)
# ---------------------------------------------------------------------------------------------
#
# R44-85 ruled "Fix in 44-21" (NR44-01). 44-20's `_entry_rebinding` and its test are not edited.
# A name in another tracked module can be bound to the entry module through an annotated alias,
# a parameter, a loop target, a walrus or a package attribute chain; rather than follow each
# binding form, this sweep makes every reach of the module object a site (any import naming
# `run_service_entry`, any attribute or name `run_service_entry`), and every attribute store,
# delete, `setattr` or `delattr` of any entry global (the names the entry module binds at top
# level, pinned equal to its live globals) on any base a site. The allowlist names only the
# console-core import of the entry (D92-02, R92-02). Strings
# naming the module stay `_entry_rebinding`'s; `vars(...)`/`__dict__` access and computed
# `setattr` names stay 44-18's; `sys.modules` and the R44-82 class are unchanged. SC5 is still
# not met for rows 84-85 (R44-56). Nothing here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66.

# NR44-01: the entry module's leaf name, and the allowlist of reach and global stores, which
# names the one console-core import (D92-02).
ENTRY_MODULE_LEAF: Final[str] = "run_service_entry"
# D92-02, R92-02: 88-02 (8a233fc8b7) made the console core import the entry to call
# `entry.main`; this is the one allowed reach. Any other reach still fails the sweep.
TRACKED_SRC_ENTRY_REACH: Final[tuple[tuple[str, str, str, str], ...]] = (
    (
        "hayes_verify/demo6_console.py",
        "<module>",
        "import",
        "from hayes_verify import run_service_entry as entry",
    ),
)


def _entry_global_names(source: str) -> set[str]:
    """NR44-01, R44-85: every name the module `source` binds at top level (a `def` or `class`
    name, a top-level `Name` store, an import's bound name), dunder names excluded."""
    names: set[str] = set()
    for top in ast.parse(source).body:
        if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(top.name)
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                names.add(node.id)
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                names.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
    return {name for name in names if not name.startswith("__")}


def _entry_reach(tree: ast.Module, names: set[str]) -> list[tuple[str, str, str]]:
    """NR44-01, R44-85: every site in `tree` that reaches the entry module object or stores an
    entry global, as sorted `(owner, kind, text)`. `import`, an import naming
    `run_service_entry` in its module or its names, or a star import from `hayes_verify` or a
    relative package; `attribute` and `name`, any attribute or name `run_service_entry`;
    `global-store`, an attribute store or delete of a name in `names` on any base;
    `global-setattr`, a `setattr` or `delattr` whose folded name is in `names`."""
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Import) and any(
                ENTRY_MODULE_LEAF in alias.name.split(".") for alias in node.names
            ):
                found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.ImportFrom):
                parts = (node.module or "").split(".")
                star = any(alias.name == "*" for alias in node.names) and (
                    node.module in (None, "hayes_verify")
                )
                if (
                    ENTRY_MODULE_LEAF in parts
                    or any(alias.name == ENTRY_MODULE_LEAF for alias in node.names)
                    or star
                ):
                    found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.Attribute) and node.attr == ENTRY_MODULE_LEAF:
                found.append((owner, "attribute", ast.unparse(node)))
            if isinstance(node, ast.Name) and node.id == ENTRY_MODULE_LEAF:
                found.append((owner, "name", ast.unparse(node)))
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.ctx, (ast.Store, ast.Del))
                and node.attr in names
            ):
                found.append((owner, "global-store", ast.unparse(node)))
            if isinstance(node, ast.Call) and len(node.args) > 1:
                function = node.func
                bare = function.id if isinstance(function, ast.Name) else None
                callee = bare or getattr(function, "attr", None)
                named = _folded_string(node.args[1])
                if callee in ("setattr", "delattr") and named in names:
                    found.append((owner, "global-setattr", ast.unparse(node)))
    return sorted(found)


def test_the_entry_global_names_are_its_source_bindings() -> None:
    """NR44-01, R44-85: the names `_entry_global_names` derives from the entry module's source
    equal its live non-dunder globals, and include the four check tables, `_first_refusal`, every
    check predicate, `_seal`, `run` and `main`."""
    names = _entry_global_names(Path(entry.__file__).read_text(encoding="utf-8"))
    live = {name for name in vars(entry) if not name.startswith("__")}
    assert names == live, sorted(names ^ live)
    predicates = {name for group in CHECK_TABLE_PREDICATES.values() for name in group}
    assert set(ENTRY_REBINDING_NAMES) | predicates | {"_seal", "main", "run"} <= names


def test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals() -> None:
    """NR44-01, R44-85: "Fix in 44-21". No tracked src file other than the entry module imports
    it, names it as an attribute or a name, star-imports `hayes_verify`, or stores, deletes,
    `setattr`s or `delattr`s any entry global on any base (the allowlist names only the
    console-core import, D92-02). So an
    annotated alias, a parameter, a loop target, a walrus or a package attribute chain cannot
    rebind an entry global unseen. It reads only what `git ls-files` lists."""
    entry_path = Path(entry.__file__).resolve()
    names = _entry_global_names(Path(entry.__file__).read_text(encoding="utf-8"))
    assert set(ENTRY_REBINDING_NAMES) <= names
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _entry_reach(tree, names))
    assert found == list(TRACKED_SRC_ENTRY_REACH), (
        "update TRACKED_SRC_ENTRY_REACH deliberately",
        found,
    )


def test_the_entry_reach_allowlist_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """D92-02, R92-02: in memory only. Emptied, or extended by a phantom row, the allowlist fails
    the sweep; restored, it passes. A reach planted in another module, or another kind or text
    in the console core, is not allowlisted: only the exact console-core import row is."""
    sweep = test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals
    real = TRACKED_SRC_ENTRY_REACH
    assert len(real) == 1
    monkeypatch.setitem(sweep.__globals__, "TRACKED_SRC_ENTRY_REACH", ())
    with pytest.raises(AssertionError):
        sweep()
    monkeypatch.undo()
    sweep()
    phantom = (
        "hayes_verify/other.py",
        "<module>",
        "import",
        "import hayes_verify.run_service_entry",
    )
    monkeypatch.setitem(sweep.__globals__, "TRACKED_SRC_ENTRY_REACH", (*real, phantom))
    with pytest.raises(AssertionError):
        sweep()
    monkeypatch.undo()
    sweep()
    names = _entry_global_names(Path(entry.__file__).read_text(encoding="utf-8"))
    plants = (
        "from hayes_verify import run_service_entry\n",
        "import hayes_verify.run_service_entry as e\n",
        "from hayes_verify import run_service_entry as entry\nentry.main = 1\n",
    )
    allowed_hits: list[tuple[str, str]] = []
    for source in plants:
        for rel in ("hayes_verify/other.py", "hayes_verify/demo6_console.py"):
            sites = [(rel, *site) for site in _entry_reach(ast.parse(source), names)]
            assert sites, (rel, source)
            for row in sites:
                if row == real[0]:
                    allowed_hits.append((rel, source))
                    continue
                assert row not in TRACKED_SRC_ENTRY_REACH, row
    assert allowed_hits == [("hayes_verify/demo6_console.py", plants[2])], allowed_hits


# ---------------------------------------------------------------------------------------------
# Gap closure 44-21: raw or CR-stripped bytes may match the HEAD blob (R44-87)
# ---------------------------------------------------------------------------------------------
#
# R44-87 ruled "Permit the edit in 44-21" (NR44-03), and R44-91 "Permit rewording them". The
# non-additive changes are the comparison line of `test_every_swept_src_file_matches_its_head_blob`,
# which then passed a file whose raw bytes or CR-stripped bytes hashed to its HEAD blob, and two
# lines each of that test's docstring and 44-20's section comment, reworded to say so. D50-07
# limits the CR-stripped match to the seven allowlisted paths. This
# repository sets `core.autocrlf=false`, so git's clean conversion here is the identity: a src
# file committed as it sits on disk in CRLF form is stored as a CRLF blob, and only the raw form
# matches it. CR stripping is not "git's autocrlf clean conversion" (T-44-107b). Raw bytes must
# match, except that the seven allowlisted paths may match CR-stripped (D50-07), so a CRLF-only
# change to any other file committed LF is reported. NR44-05
# (SHA-1 hard-coded) is accepted under R44-88. Standing hazard unchanged: the blob test fails
# whenever a tracked src file differs from HEAD; R44-88's pre-flight runs it alone first.

# NR44-03: a CRLF sample and its blob ids, raw and CR-stripped (git hash-object --no-filters).
RAW_BLOB_SAMPLE: Final[bytes] = b"a\r\nb\n"
RAW_BLOB_SAMPLE_ID: Final[str] = "4565b4dcbbb38e655115621f1fbf039ec31fd3d0"
STRIPPED_BLOB_SAMPLE_ID: Final[str] = "422c2b7ab3b3c668038da977e4e93a5fc623169c"


def _raw_blob_id(path: Path) -> str:
    """NR44-03, R44-87: the git blob id of `path`'s working-tree bytes exactly as read, with no
    line-ending conversion."""
    import hashlib

    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


def test_the_raw_blob_id_hashes_the_bytes_unconverted(tmp_path: Path) -> None:
    """NR44-03, R44-87: `_raw_blob_id` hashes the bytes as read: a CRLF sample gives its raw blob
    id, which is not the CR-stripped one."""
    sample = tmp_path / "sample.txt"
    sample.write_bytes(RAW_BLOB_SAMPLE)
    assert _raw_blob_id(sample) == RAW_BLOB_SAMPLE_ID
    assert _raw_blob_id(sample) != STRIPPED_BLOB_SAMPLE_ID


# ---------------------------------------------------------------------------------------------
# Gap closure 44-21: the enumeration pins on interpreters other than 3.12 (R44-86, NR44-02)
# ---------------------------------------------------------------------------------------------
#
# R44-86 ruled "Fix in 44-21" (NR44-02), and R44-90 "Permit the 5-line edit". 44-20's import-time
# enumeration pins read CPython 3.12 pathlib internals; on 3.13+ `pathlib._make_selector`,
# `Path._make_child_relpath` and `Path._scandir` do not exist (measured on 3.14), and on 3.11
# `Path.with_segments` does not (not measured here). R44-90's five named lines of 44-20 now
# resolve them with `_ABSENT` as the default. Below, a version-gated test asserts
# which internals are absent on the running interpreter and that every public enumeration
# entry point is present. The independent tree reader needs none of the internals.

# NR44-02: the private enumeration internals each interpreter lacks, by `(major, minor)`; any
# version from 3.13 on lacks `ENUMERATION_ABSENT_FROM_3_13`.
ENUMERATION_ABSENT_BY_VERSION: Final[dict[tuple[int, int], tuple[str, ...]]] = {
    (3, 11): ("PATH_CLASS.with_segments",),
    (3, 12): (),
}
ENUMERATION_ABSENT_FROM_3_13: Final[tuple[str, ...]] = (
    "PATH_CLASS._make_child_relpath",
    "PATH_CLASS._scandir",
    "pathlib._make_selector",
)


def _resolve_if_present(module: str, dotted: str) -> object:
    """NR44-02: `_resolve`, or `_ABSENT` when a part is missing."""
    value: object = sys.modules[module]
    for part in dotted.split("."):
        value = getattr(value, part, _ABSENT)
        if value is _ABSENT:
            return _ABSENT
    return value


def _absent_enumeration_internals() -> list[str]:
    """NR44-02: every enumeration pin that resolved to `_ABSENT` at import, sorted."""
    absent = [
        f"{module}.{dotted}"
        for module, dotted in STDLIB_ENUMERATION_GLOBALS
        if STDLIB_ENUMERATION_AT_IMPORT[(module, dotted)] is _ABSENT
    ]
    absent += [
        f"PATH_CLASS.{name}"
        for name in PATH_CLASS_ENUMERATION_METHODS
        if PATH_CLASS_ENUMERATION_AT_IMPORT[name] is _ABSENT
    ]
    return sorted(absent)


def _split_label(label: str) -> tuple[str, str]:
    """NR44-02: `"PATH_CLASS.x"` as `("pathlib", "<PATH_CLASS name>.x")`; `"m.d"` as `(m, d)`."""
    module, dotted = label.split(".", 1)
    if module == "PATH_CLASS":
        return ("pathlib", f"{PATH_CLASS.__name__}.{dotted}")
    return (module, dotted)


def test_the_enumeration_pins_resolve_what_this_interpreter_has() -> None:
    """NR44-02, R44-86: the enumeration pins absent on this interpreter are exactly its
    version's, none appeared or vanished since import, and every public enumeration entry point
    is present."""
    version = sys.version_info[:2]
    expected = ENUMERATION_ABSENT_BY_VERSION.get(version, ENUMERATION_ABSENT_FROM_3_13)
    assert _absent_enumeration_internals() == sorted(expected)
    assert _enumeration_problems() == []
    present = [
        f"{module}.{dotted}"
        for module, dotted in STDLIB_ENUMERATION_GLOBALS
        if f"{module}.{dotted}" not in expected
    ]
    present += [
        f"PATH_CLASS.{name}"
        for name in PATH_CLASS_ENUMERATION_METHODS
        if f"PATH_CLASS.{name}" not in expected
    ]
    missing = [label for label in present if _resolve_if_present(*_split_label(label)) is _ABSENT]
    assert missing == []


# ---------------------------------------------------------------------------------------------
# Gap closure 44-22: listed frame and traceback spellings outside entry (R44-96, R44-100, R44-102)
# ---------------------------------------------------------------------------------------------
#
# R44-96, R44-100 and R44-102 are orchestrator selections under R44-95, not developer rulings.
# `_first_refusal` holds the entry module's globals in a local, `namespace`, and its predicates
# call other tracked modules (`chain.sha256_hex`, `fixture_run.document_kind_of`). Such a module
# could reach a frame above it and store an entry global through `f_locals` without naming the
# entry module, so 44-21's reach sweep cannot see it. This sweep flags the listed spellings of
# frame and traceback introspection in every tracked src module other than entry, with an empty
# allowlist: an attribute or a name in the list, an import of `traceback` or of a listed name,
# a class pattern keyword in the list (`case T(f_locals=...)`), and a call argument (positional
# or keyword) whose folded string has a listed name or `traceback` as a dot-separated part
# (`"f_back.f_locals"`).
# Docstrings, comments and other string constants are never inspected. The sweep also flags an
# import of `pdb` or `bdb`, the name `breakpoint` and `traceback` as an attribute (D50-06).
# Under R50-15 (CR50-W3) it also flags `breakpoint` and `breakpointhook` as attributes, and a
# call argument whose folded string has `pdb`, `bdb` or `breakpoint` as a dot-separated part. A
# field string held in a variable (QR44-04, the R44-82 class) is accepted by D50-06 ("Widen,
# accept the rest"), and any other spelling stays open. `f_globals` stays 44-18's
# (`NAMESPACE_ATTRIBUTES`); `inspect` stays 44-20's. SC5 is still not met for rows 84-85
# (R44-56). Nothing here rules on T-44-53c, T-44-55c, T-44-59c or T-44-66.

# PR44-01: frame and traceback introspection names, the module, and the (empty) allowlist.
FRAME_INTROSPECTION_NAMES: Final[tuple[str, ...]] = (
    "_getframe",
    "f_back",
    "f_locals",
    "tb_frame",
    "tb_next",
    "gi_frame",
    "cr_frame",
    "ag_frame",
    "__traceback__",
    "exc_info",
    "settrace",
    "setprofile",
    "monitoring",
    "call_tracing",
    "_current_frames",
    "_current_exceptions",
    "currentframe",
    "last_traceback",
    "last_exc",
    "settrace_all_threads",
    "setprofile_all_threads",
)
FRAME_INTROSPECTION_MODULE: Final[str] = "traceback"
# D50-06 (T-44-119): the debugger modules, the `breakpoint` name and `traceback` as an attribute.
DEBUGGER_MODULES: Final[tuple[str, ...]] = ("pdb", "bdb")
BREAKPOINT_NAME: Final[str] = "breakpoint"
# CR50-W3, R50-15: `sys.breakpointhook`, flagged as an attribute beside `breakpoint`.
BREAKPOINT_HOOK_NAME: Final[str] = "breakpointhook"
TRACEBACK_ATTRIBUTE: Final[str] = FRAME_INTROSPECTION_MODULE
TRACKED_SRC_FRAME_REACH: Final[tuple[tuple[str, str, str, str], ...]] = ()
# PR44-01: one source per listed name and per site kind; each must give exactly one site.
FRAME_INTROSPECTION_SAMPLES: Final[tuple[tuple[str, str], ...]] = (
    ("_getframe", "sys._getframe(1)"),
    ("f_back", "frame.f_back"),
    ("f_locals", "frame.f_locals"),
    ("tb_frame", "trace.tb_frame"),
    ("tb_next", "trace.tb_next"),
    ("gi_frame", "generator.gi_frame"),
    ("cr_frame", "coroutine.cr_frame"),
    ("ag_frame", "agenerator.ag_frame"),
    ("__traceback__", "error.__traceback__"),
    ("exc_info", "sys.exc_info()"),
    ("settrace", "sys.settrace(None)"),
    ("setprofile", "sys.setprofile(None)"),
    ("monitoring", "sys.monitoring"),
    ("call_tracing", "sys.call_tracing(len, ((),))"),
    ("_current_frames", "sys._current_frames()"),
    ("_current_exceptions", "sys._current_exceptions()"),
    ("currentframe", "logging.currentframe()"),
    ("last_traceback", "sys.last_traceback"),
    ("last_exc", "sys.last_exc"),
    ("settrace_all_threads", "threading.settrace_all_threads(None)"),
    ("setprofile_all_threads", "threading.setprofile_all_threads(None)"),
    ("name", "_getframe(1)"),
    ("from-import", "from sys import _getframe"),
    ("import", "import traceback"),
    ("module-from-import", "from traceback import walk_stack"),
    ("pattern", "match frame:\n    case T(f_locals=space):\n        pass"),
    ("string-argument", 'getattr(frame, "f_" + "locals")'),
    ("dotted-string-argument", 'attrgetter("f_back." + "f_locals")'),
    ("module-string-argument", 'import_module("trace" + "back")'),
    ("keyword-string-argument", 'get_field(field_name="0.f_" + "locals")'),
    ("pdb", "import pdb"),
    ("breakpoint", "breakpoint()"),
    ("traceback-attribute", "logging.traceback.walk_stack(None)"),
)


def _frame_introspection(tree: ast.Module) -> list[tuple[str, str, str]]:
    """PR44-01, R44-96, R44-100, R44-102: every listed frame or traceback spelling in `tree`, as
    sorted `(owner, kind, text)`. `attribute` and `name`, an attribute or a name in
    `FRAME_INTROSPECTION_NAMES`, and also (D50-06, R50-08) `traceback` as an attribute
    (`TRACEBACK_ATTRIBUTE`) and the name `breakpoint` (`BREAKPOINT_NAME`), and also (R50-15,
    CR50-W3) `breakpoint` and `breakpointhook` (`BREAKPOINT_HOOK_NAME`) as attributes;
    `import`, an import of `traceback` or of a listed name, and also (D50-06, R50-08) an
    import of a debugger module in `DEBUGGER_MODULES` (`pdb`, `bdb`) by its first dotted part;
    `pattern`, a class pattern with a listed keyword; `string-argument`, a call argument
    (positional or keyword) whose folded string has a listed name or `traceback` as a
    dot-separated part, and also (R50-15, CR50-W3) `pdb`, `bdb` or `breakpoint`. String
    constants are read only as call arguments, so docstrings are never sites."""
    listed = set(FRAME_INTROSPECTION_NAMES)
    breakpoints = {name for name in (BREAKPOINT_NAME, BREAKPOINT_HOOK_NAME) if name}
    matched = listed | {FRAME_INTROSPECTION_MODULE} | {
        name for name in (*DEBUGGER_MODULES, BREAKPOINT_NAME) if name
    }
    found: list[tuple[str, str, str]] = []
    for top in tree.body:
        owner = getattr(top, "name", "<module>")
        for node in ast.walk(top):
            if isinstance(node, ast.Attribute) and node.attr in listed:
                found.append((owner, "attribute", ast.unparse(node)))
            if isinstance(node, ast.Name) and node.id in listed:
                found.append((owner, "name", ast.unparse(node)))
            if isinstance(node, ast.Import) and any(
                FRAME_INTROSPECTION_MODULE in alias.name.split(".") for alias in node.names
            ):
                found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.ImportFrom) and (
                FRAME_INTROSPECTION_MODULE in (node.module or "").split(".")
                or any(alias.name in listed for alias in node.names)
            ):
                found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.Import) and any(
                alias.name.split(".")[0] in DEBUGGER_MODULES for alias in node.names
            ):
                found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.ImportFrom) and (
                (node.module or "").split(".")[0] in DEBUGGER_MODULES
            ):
                found.append((owner, "import", ast.unparse(node)))
            if isinstance(node, ast.Name) and node.id == BREAKPOINT_NAME:
                found.append((owner, "name", ast.unparse(node)))
            if isinstance(node, ast.Attribute) and node.attr == TRACEBACK_ATTRIBUTE:
                found.append((owner, "attribute", ast.unparse(node)))
            if isinstance(node, ast.Attribute) and node.attr in breakpoints:
                found.append((owner, "attribute", ast.unparse(node)))
            if isinstance(node, ast.MatchClass) and listed & set(node.kwd_attrs):
                found.append((owner, "pattern", ast.unparse(node)))
            if isinstance(node, ast.Call) and any(
                matched & set((_folded_string(argument) or "").split("."))
                for argument in [*node.args, *(keyword.value for keyword in node.keywords)]
            ):
                found.append((owner, "string-argument", ast.unparse(node)))
    return sorted(found)


def test_no_other_tracked_src_module_introspects_frames() -> None:
    """PR44-01, R44-96, R44-100, R44-102 (orchestrator selections under R44-95): no tracked src
    file other than the entry module uses a listed frame or traceback spelling (the allowlist is
    empty). The sweep also flags a `pdb` or `bdb` import, the name `breakpoint` and `traceback`
    as an attribute (D50-06), and (R50-15, CR50-W3) `breakpoint` and `breakpointhook` as
    attributes and a string argument with a `pdb`, `bdb` or `breakpoint` part; a field string
    held in a variable is accepted by D50-06, and any other spelling stays open. Each sample
    gives exactly one site, and
    every listed name has a sample. It reads only what `git ls-files` lists."""
    labels = {label for label, _ in FRAME_INTROSPECTION_SAMPLES}
    assert set(FRAME_INTROSPECTION_NAMES) <= labels
    for label, source in FRAME_INTROSPECTION_SAMPLES:
        assert len(_frame_introspection(ast.parse(source))) == 1, label
    entry_path = Path(entry.__file__).resolve()
    files = _tracked_src_python_files()
    assert entry_path in [path.resolve() for path in files]
    found: list[tuple[str, str, str, str]] = []
    for path in files:
        if path.resolve() == entry_path:
            continue
        relative = path.relative_to(entry_tests.REPO_ROOT / "src").as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found.extend((relative, *item) for item in _frame_introspection(tree))
    assert found == list(TRACKED_SRC_FRAME_REACH), (
        "update TRACKED_SRC_FRAME_REACH deliberately",
        found,
    )


def test_the_widened_frame_rules_are_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """D50-06 ("Widen, accept the rest (Recommended)"), T-44-119: each planted debugger-module
    import, `breakpoint` name and `traceback` attribute gives exactly one site; with the three
    rules' names rebound empty on the module's globals, each gives none."""
    spellings = (
        "import pdb",
        "from bdb import Bdb",
        "from pdb import set_trace",
        "import pdb as debugger",
        "breakpoint()",
        "logging.traceback.walk_stack(None)",
    )
    for source in spellings:
        assert len(_frame_introspection(ast.parse(source))) == 1, source
    namespace = globals()
    monkeypatch.setitem(namespace, "DEBUGGER_MODULES", ())
    monkeypatch.setitem(namespace, "BREAKPOINT_NAME", "")
    monkeypatch.setitem(namespace, "TRACEBACK_ATTRIBUTE", "")
    for source in spellings:
        assert _frame_introspection(ast.parse(source)) == [], source


# CR50-W3, R50-15 ("the five variants become new must-fail cases"): each attribute or
# string-argument spelling of a debugger module, `breakpoint` or `breakpointhook`, with the one
# site it must give.
DEBUGGER_VARIANT_SAMPLES: Final[tuple[tuple[str, tuple[str, str, str]], ...]] = (
    ("builtins.breakpoint()", ("<module>", "attribute", "builtins.breakpoint")),
    (
        'importlib.import_module("pdb").set_trace()',
        ("<module>", "string-argument", "importlib.import_module('pdb')"),
    ),
    ('__import__("pdb").set_trace()', ("<module>", "string-argument", "__import__('pdb')")),
    (
        'getattr(builtins, "breakpoint")()',
        ("<module>", "string-argument", "getattr(builtins, 'breakpoint')"),
    ),
    ("sys.breakpointhook()", ("<module>", "attribute", "sys.breakpointhook")),
)


def test_the_debugger_variant_spellings_are_sites() -> None:
    """CR50-W3, R50-15: each of the five debugger variants gives exactly its one site."""
    for source, site in DEBUGGER_VARIANT_SAMPLES:
        assert _frame_introspection(ast.parse(source)) == [site], source


def test_the_debugger_variant_rules_are_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """CR50-W3, R50-15: each debugger variant gives its one site; with `DEBUGGER_MODULES`,
    `BREAKPOINT_NAME` and `BREAKPOINT_HOOK_NAME` rebound empty on the module's globals, each
    gives none; after the rebinding is undone, each gives its site again."""
    for source, site in DEBUGGER_VARIANT_SAMPLES:
        assert _frame_introspection(ast.parse(source)) == [site], source
    namespace = globals()
    monkeypatch.setitem(namespace, "DEBUGGER_MODULES", ())
    monkeypatch.setitem(namespace, "BREAKPOINT_NAME", "")
    monkeypatch.setitem(namespace, "BREAKPOINT_HOOK_NAME", "")
    for source, _ in DEBUGGER_VARIANT_SAMPLES:
        assert _frame_introspection(ast.parse(source)) == [], source
    monkeypatch.undo()
    for source, site in DEBUGGER_VARIANT_SAMPLES:
        assert _frame_introspection(ast.parse(source)) == [site], source


# ---------------------------------------------------------------------------------------------
# Gap closure 44-22: no swept src file keeps a CR after CRLF stripping (R44-97, PR44-02)
# ---------------------------------------------------------------------------------------------
#
# R44-97 is an orchestrator selection under R44-95 ("Fix additively in 44-22 (Recommended)"),
# not a developer ruling. 44-21's HEAD-blob comparison accepted a file whose CR-stripped bytes
# hashed to its blob. D50-07 limits the CR-stripped match to the seven allowlisted paths.
# If a src file is committed raw with CRLF and every CRLF then becomes CR CR
# LF on disk, the stripped bytes equal the raw blob and that test passes, although the file now
# reads with twice the lines and a different AST. Such a file keeps a CR after stripping. This
# test asserts that no tracked src file does; the blob test is unchanged by 44-22 (T-44-107b);
# D50-07 later limited its CR stripping. A file committed raw with CRLF and unchanged still
# passes both. SC5 is still not met for rows 84-85 (R44-56).


def test_no_swept_src_file_holds_a_cr_after_crlf_stripping() -> None:
    """PR44-02, R44-97 (an orchestrator selection under R44-95): no `.py` file under `src` that
    `git ls-files` lists holds a CR byte once every CRLF is replaced by LF, so the CR-stripped
    branch of `test_every_swept_src_file_matches_its_head_blob` cannot pass a CR CR LF drift of
    a file committed raw with CRLF."""
    files = _tracked_src_python_files()
    assert Path(entry.__file__).resolve() in [path.resolve() for path in files]
    holding = [
        path.relative_to(entry_tests.REPO_ROOT).as_posix()
        for path in files
        if b"\r" in path.read_bytes().replace(b"\r\n", b"\n")
    ]
    assert holding == [], holding


# ---------------------------------------------------------------------------------------------
# Gap closure 44-23: a crash inside the VERIFY FAILED-interrupted seal still ends in its final
# event (R44-106)
# ---------------------------------------------------------------------------------------------
#
# R44-106 ("Fix in a src gap plan", a developer ruling): a crash inside the FAILED-interrupted
# seal of VERIFY_PACKAGE_THEN_SEAL must still end in a final event. Rows 84-85 leave the FAILED
# record durable beside the package the rebuild could not verify; FINISH_SEAL now finishes it
# through `entry._finishable_beside_stray_package`, so the next invocation appends the final
# event the crash cut off. The finished run is byte for byte the run row 86's uncrashed seal
# leaves, so it carries row 86's one seal finding and its duplicate is R44-13's exit 33.
# Comments and docstrings above that say SC5 is not met for rows 84-85 record R44-56 as it stood
# before 44-23; R44-106 supersedes them. 44-16's pin of the R44-56 exemption is replaced by
# `test_no_row_is_exempted_from_the_final_event_check_under_r44_106` below.

R44_106_REFERENCE_ROW_NUMBER: Final[int] = 86


def _r44_106_drive(
    number: int, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[dict[str, Path], dict, dict, list[str]]:
    """Row `number`'s sealing invocation crashed at its boundary, then one ordinary next
    invocation, as `drive_seal_row` does; returns the roots, the next invocation's arguments,
    its envelope and its publishes. The rebindings are left for the caller's
    `monkeypatch.undo()`."""
    [row] = [candidate for candidate in EXTRA_SEAL_ROWS if candidate[0] == number]
    path, side = row[1], row[3]
    index = _seal_key(EXTRA_SEAL_TABLE, row)[1]
    prefix = EXTRA_SEAL_TABLE["prefix"][path]
    roots, overrides = _seal_case(EXTRA_SEAL_TABLE, path, tmp_path, monkeypatch)
    with pytest.raises(SimulatedCrash):
        _run_sealing(
            EXTRA_SEAL_TABLE,
            path,
            roots,
            overrides,
            crashing_seam(prefix + index, side, []),
            monkeypatch,
        )
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    arguments = _seal_arguments(EXTRA_SEAL_TABLE, path, roots, overrides, sealing=False)
    envelope = _run(roots["store_root"], roots["repository_root"], **arguments)
    monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    return roots, arguments, envelope, published


def _r44_106_records(store_root: Path) -> list[tuple[str, bytes | None]]:
    """The store tree without the crash's own temporary files (`.record-*.tmp`)."""
    return [item for item in _target_snapshot(store_root) if "/.record-" not in f"/{item[0]}"]


def test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-106: after a crash inside the VERIFY FAILED-interrupted seal (rows 84, 85), the next
    invocation appends the final event citing the durable record: FAILED
    SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, exit 31, the record's sha256, no package digest, one
    publish. The store then equals, byte for byte, the store row 86 leaves (the seal completed
    before the crash), so the only SC5 finding left is row 86's, under R44-13, and a further
    duplicate is R44-13's exit 33 with nothing written."""
    reference_roots, _arguments, reference, _published = _r44_106_drive(
        R44_106_REFERENCE_ROW_NUMBER, tmp_path, monkeypatch
    )
    monkeypatch.undo()
    assert reference["reason_code"] == "STORE_LOG_NOT_INTACT", reference
    expected_tree = _r44_106_records(reference_roots["store_root"])
    expected_terminal = EXTRA_SEAL_ENVELOPES["verify_failed"][4]
    for number in R44_106_FINISHED_ROWS:
        roots, arguments, envelope, published = _r44_106_drive(number, tmp_path, monkeypatch)
        monkeypatch.undo()
        assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (number, envelope)
        assert envelope["terminal_state"] == lifecycle.FAILED, (number, envelope)
        assert envelope["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", envelope
        assert envelope["terminal_record_sha256"] == expected_terminal, (number, envelope)
        assert envelope["package_sha256"] is None, (number, envelope)
        assert entry.exit_code_of(envelope) == 31, (number, envelope)
        assert published == ["0007-FAILED.json"], (number, published)
        state = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
        assert chain.current_state(state["events"]) == lifecycle.FAILED, number
        assert _checker(state) == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",), number
        assert _r44_106_records(roots["store_root"]) == expected_tree, number
        before = _target_snapshot(roots["store_root"])
        again = _run(roots["store_root"], roots["repository_root"], **arguments)
        assert again["submission"] == "RUN_EXISTS", (number, again)
        assert again["reason_code"] == "STORE_LOG_NOT_INTACT", (number, again)
        assert entry.exit_code_of(again) == 33, (number, again)
        assert _target_snapshot(roots["store_root"]) == before, number


def test_the_stray_package_finish_is_narrow_under_r44_106(tmp_path: Path) -> None:
    """R44-106, R44-110: `_finishable_beside_stray_package` finishes only the shapes below.
    Each residue is built with the store's own functions (44-07's `_residue`): a log at the
    named state, a ledger record naming this run, another run or none, the golden package, and
    a FAILED record with the named reason and `stopped_at`. The last refused leg's record has
    every field the helper reads in its finishable form but is built over a foreign manifest
    (another Hayes code commit), so only the seal predicate refuses it. The two finishable
    shapes, plus the RAISED one, end in `0007-FAILED.json`, exit 31; others: exit 33, store
    unchanged."""
    import test_run_service_resume as resume_tests

    # R44-110: the RAISED leg is a finished leg; a FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN
    # record takes its refused slot. R44-114: every next invocation below runs through
    # `_SpiedResume._next`, and each leg asserts the helper's one answer, so a refusal made
    # before the helper is reached fails the leg.
    consulted: list[bool] = []
    resume_tests = _SpiedResume(resume_tests, consulted)
    interrupted = "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"
    finished = (
        ("EVALUATING", "this", interrupted, "EVALUATING", False),
        ("EVALUATING", None, interrupted, "EVALUATING", False),
        ("EVALUATING", "this", "SVC_RUN_RAISED_UNEXPECTEDLY", "EVALUATING", False),
    )
    refused = (
        ("ACQUIRING", "this", interrupted, "ACQUIRING", False),
        ("EVALUATING", "other", interrupted, "EVALUATING", False),
        ("EVALUATING", "this", "SVC_BOUND_FILES_CHANGED_DURING_RUN", "EVALUATING", False),
        ("EVALUATING", "this", interrupted, "ACQUIRING", False),
        ("EVALUATING", "this", interrupted, "EVALUATING", True),
    )
    for leg in (*finished, *refused):
        last_state, ledger, reason_code, stopped_at, foreign = leg
        consulted.clear()
        store_root, repository_root = _case(tmp_path)
        roots = {"store_root": store_root, "repository_root": repository_root}
        run_id = resume_tests._residue(
            store_root,
            repository_root,
            events=resume_tests.THROUGH[last_state],
            ledger=ledger,
            package=True,
            terminal_state=None if foreign else "FAILED",
            reason_code=reason_code,
            stopped_at=stopped_at,
        )
        assert run_id == BASELINE_RUN_ID, leg
        if foreign:
            manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
            manifest = chain.manifest_document(manifest_bytes)
            other = {**manifest, "hayes_code_commit": "1" * 40}
            assert other != manifest, leg
            record = resume_tests.terminal.terminal_record_for(
                manifest=other,
                manifest_sha256=chain.sha256_hex(chain.record_bytes(other)),
                terminal_state="FAILED",
                stopped_at=stopped_at,
                reason_code=reason_code,
                cause_code=None,
                package=None,
                sealed_at_utc=resume_tests.NOW,
            )
            store.publish_terminal_record(chain.record_bytes(record), run_id=run_id, **roots)
        before = _target_snapshot(store_root)
        envelope = resume_tests._next(store_root, repository_root)
        names = _sealed_state(store_root, repository_root, run_id)["names"]
        if leg in finished:
            assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope)
            assert envelope["reason_code"] == reason_code, (leg, envelope)
            assert entry.exit_code_of(envelope) == 31, (leg, envelope)
            assert names[-1] == "0007-FAILED.json", (leg, names)
            assert consulted == [True], (leg, consulted)
            settled = _target_snapshot(store_root)
            again = resume_tests._next(store_root, repository_root)
            assert again["submission"] == "RUN_EXISTS", (leg, again)
            assert again["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, again)
            assert entry.exit_code_of(again) == 33, (leg, again)
            assert _target_snapshot(store_root) == settled, leg
            assert consulted == [True], (leg, "duplicate", consulted)
        else:
            assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope)
            assert entry.exit_code_of(envelope) == 33, (leg, envelope)
            assert _target_snapshot(store_root) == before, leg
            assert consulted == [False], (leg, consulted)


def test_the_stray_package_finish_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-106, in memory: with `_finishable_beside_stray_package` answering False, row 84's
    next invocation is again STORE_LOG_NOT_INTACT, exit 33, with no final event (the R44-56
    behaviour); restored, it is FAILED, exit 31, ending in its final event."""
    monkeypatch.setattr(entry, "_finishable_beside_stray_package", lambda *_arguments: False)
    roots, _arguments, disarmed, _published = _r44_106_drive(84, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert disarmed["reason_code"] == "STORE_LOG_NOT_INTACT", disarmed
    assert entry.exit_code_of(disarmed) == 33
    state = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
    assert chain.current_state(state["events"]) == lifecycle.EVALUATING
    roots, _arguments, restored, _published = _r44_106_drive(84, tmp_path, monkeypatch)
    monkeypatch.undo()
    assert restored["terminal_state"] == lifecycle.FAILED, restored
    assert entry.exit_code_of(restored) == 31
    state = _sealed_state(roots["store_root"], roots["repository_root"], BASELINE_RUN_ID)
    assert chain.current_state(state["events"]) == lifecycle.FAILED


def test_no_row_is_exempted_from_the_final_event_check_under_r44_106(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-106 replaces 44-16's R44-56 pin. No row is exempted from the final-event check:
    `SC5_UNRULED_EXCEPTION_ROWS` is empty, and rows 84, 85 and 86 each report, before any
    exemption, exactly row 86's one R44-13 problem. The exemptions cannot quietly grow."""
    assert SC5_UNRULED_EXCEPTION_ROWS == ()
    assert R44_106_FINISHED_ROWS == (84, 85)
    assert R44_13_RULED_ROWS == (86,)
    assert R44_13_RULED_PROBLEMS == ("SC5 seal_problems: ('TERMINAL_PACKAGE_PRESENCE_MISMATCH',)",)
    assert set(R44_106_FINISHED_ROWS).isdisjoint(R44_13_RULED_ROWS)
    exempted = {*SC5_UNRULED_EXCEPTION_ROWS, *R44_106_FINISHED_ROWS, *R44_13_RULED_ROWS}
    assert [row[0] for row in EXTRA_SEAL_ROWS if row[0] in exempted] == [84, 85, 86]
    rows = {row[0]: row for row in EXTRA_SEAL_ROWS}
    for number in (84, 85, 86):
        driven = drive_seal_row(EXTRA_SEAL_TABLE, rows[number], tmp_path, monkeypatch)
        monkeypatch.undo()
        raw = recovery_row_problems(
            rows[number], {**driven["observed"], "consumption_problems": []}
        )
        assert raw == list(R44_13_RULED_PROBLEMS), (number, raw)


# ---------------------------------------------------------------------------------------------
# Gap closure 44-24: the stray-package finish widened to the R43-04 handler's record (R44-110);
# the last_state and `stopped_at` pair (R44-113); the helper consulted (R44-114); the R44-56
# branch kept unused (R44-112)
# ---------------------------------------------------------------------------------------------
#
# R44-110 ("Widen in gap plan 44-24 (Recommended)", a developer ruling): in `_run_opened`,
# `package.json` is published before `_seal(SEALED)` runs. If an uncoded exception escapes that
# seal before its terminal publish, the R43-04 handler seals FAILED SVC_RUN_RAISED_UNEXPECTEDLY
# beside the package, and a crash between that record and its final event left a consumed run
# with no final event, exit 33 forever: the class R44-106 fixed for rows 84-85.
# `_finishable_beside_stray_package` now accepts that reason too; its other checks are unchanged.
# Reachability, stated as measured at planning: no row and no earlier plant of this file reaches
# that residue (the `raised` and `finish_failed` paths fault before any package is published),
# and it needs a fault after the publish (44-REVIEW-GAPCLOSURE-11 names a MemoryError, or a
# non-store exception escaping `store.read_run`). The end-to-end test below plants that fault in
# memory, once, at the SEALED seal (`_raise_planted_uncoded_error`'s KeyError), composed with
# `crashing_seam`; everything else, the residue included, is the real `_run_opened`'s.
#
# R44-113 (an orchestrator selection under R44-95, SR44-01): `_sealed_consistent` does not refuse
# a FAILED interrupted record at ACQUIRING or CONSUMED whose `stopped_at` agrees with the log, so
# the helper's last_state and `stopped_at` checks are a jointly load-bearing pair: either alone
# covers the other, and removing both finishes such a record. 44-23's record said otherwise.
#
# R44-114 (an orchestrator selection under R44-95, SR44-03): every leg of
# `test_the_stray_package_finish_is_narrow_under_r44_106` runs its next invocation with a
# delegating spy on the helper and asserts the helper's one answer, so a refusal made before the
# helper is reached fails the leg.
#
# R44-112 ("Reword the 4, keep dead code (Recommended)", a developer ruling):
# `SC5_UNRULED_EXCEPTION_PROBLEMS` and its branch stay, unused, and are pinned so.

# D48-04: the next invocation's publishes after the escape, and its two crashes (publish
# index, side): after `terminal.json`, before `0007-SEALED.json`.
D48_04_NEXT_PUBLISHES: Final[list[str]] = ["terminal.json", "0007-SEALED.json"]
D48_04_NEXT_CRASHES: Final[tuple[tuple[int, str], ...]] = ((1, "after"), (2, "before"))
R44_113_LAST_STATE_CHECK: Final[str] = 'decision["last_state"] != lifecycle.EVALUATING\n        or '
R44_113_STOPPED_AT_CHECK: Final[str] = (
    '\n        and record.get("stopped_at") == lifecycle.EVALUATING'
)
R44_113_FINAL_EVENTS: Final[dict[str, str]] = {
    "ACQUIRING": "0006-FAILED.json",
    "CONSUMED": "0005-FAILED.json",
}


class _SpiedResume:
    """R44-114: `test_run_service_resume` as the narrow-finish test reads it, except that `_next`
    runs with `entry._finishable_beside_stray_package` wrapped in a delegating spy that appends
    each answer to `consulted`. The spy is installed on its own MonkeyPatch for that one call and
    undone in `finally`, so no rebinding outlives the call."""

    def __init__(self, module: object, consulted: list[bool]) -> None:
        self._module = module
        self._consulted = consulted

    def __getattr__(self, name: str) -> object:
        return getattr(self._module, name)

    def _next(self, store_root: Path, repository_root: Path, **overrides: object) -> dict:
        original = entry._finishable_beside_stray_package
        consulted = self._consulted

        def spy(state: dict, event_bytes: bytes, event_name: str) -> bool:
            answer = original(state, event_bytes, event_name)
            consulted.append(answer)
            return answer

        patch = pytest.MonkeyPatch()
        try:
            patch.setattr(entry, "_finishable_beside_stray_package", spy)
            return self._module._next(store_root, repository_root, **overrides)
        finally:
            patch.undo()


def _r44_110_sealed_seal_raising(fired: list[str]) -> Callable[..., dict]:
    """`entry._seal` whose first SEALED call raises `_raise_planted_uncoded_error`'s uncoded
    error before writing anything, as an exception escaping `_seal(SEALED)` after the package
    publish would; every other call is the `_seal` bound when this is built."""
    original = entry._seal

    def sealing(**keywords: object) -> dict:
        if keywords["terminal_state"] == lifecycle.SEALED and not fired:
            fired.append("raised")
            return _raise_planted_uncoded_error(**keywords)
        return original(**keywords)

    return sealing


def test_a_fault_after_the_package_publish_never_seals_raised(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D48-04 (T-44-136, HSEAL-05), the regression guard that replaces R44-110's test: a fresh
    run whose SEALED seal raises an uncoded error after `package.json` is published is never
    sealed RAISED. The error escapes `run()` (through `main` it is one envelope, exit 36), with no
    terminal record, the last event `0006-EVALUATING.json` and the package on disk. The next
    invocation VERIFYs the package and seals it SEALED, exit 0, publishing `terminal.json` and
    `0007-SEALED.json` with the package bytes unchanged; a further duplicate is SEALED, exit 0,
    with nothing written. Crashed after that `terminal.json`, or before its `0007-SEALED.json`,
    one more invocation appends exactly `0007-SEALED.json` and the store then equals, byte for
    byte, the uncrashed one."""
    fault: list[str] = []
    store_root, repository_root = _case(tmp_path)
    monkeypatch.setattr(entry, "_seal", _r44_110_sealed_seal_raising(fault))
    with pytest.raises(KeyError):
        _run(store_root, repository_root)
    monkeypatch.undo()
    assert fault == ["raised"], fault
    residue = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    assert residue["terminal"] is None, residue["names"]
    assert residue["names"][-1] == "0006-EVALUATING.json", residue["names"]
    assert residue["package"] is not None
    package_bytes = residue["package"]
    published: list[str] = []
    monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
    sealed = _run(store_root, repository_root, now=NEXT_NOW)
    monkeypatch.undo()
    assert sealed["terminal_state"] == lifecycle.SEALED, sealed
    assert entry.exit_code_of(sealed) == 0, sealed
    assert published == D48_04_NEXT_PUBLISHES, published
    state = _sealed_state(store_root, repository_root, BASELINE_RUN_ID)
    assert state["package"] == package_bytes
    assert _checker(state) == ()
    expected_tree = _r44_106_records(store_root)
    before = _target_snapshot(store_root)
    again = _run(store_root, repository_root, now=NEXT_NOW)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["terminal_state"] == lifecycle.SEALED, again
    assert entry.exit_code_of(again) == 0, again
    assert _target_snapshot(store_root) == before
    for index, side in D48_04_NEXT_CRASHES:
        crashed: list[str] = []
        store_root, repository_root = _case(tmp_path)
        monkeypatch.setattr(entry, "_seal", _r44_110_sealed_seal_raising(crashed))
        with pytest.raises(KeyError):
            _run(store_root, repository_root)
        monkeypatch.undo()
        assert crashed == ["raised"], (index, crashed)
        log: list[str] = []
        monkeypatch.setattr(store, "_publish_exclusive", crashing_seam(index, side, log))
        with pytest.raises(SimulatedCrash):
            _run(store_root, repository_root, now=NEXT_NOW)
        monkeypatch.undo()
        assert log == D48_04_NEXT_PUBLISHES[:index], (index, log)
        published = []
        monkeypatch.setattr(store, "_publish_exclusive", recording_seam(published))
        envelope = _run(store_root, repository_root, now=NEXT_NOW)
        monkeypatch.undo()
        assert envelope["terminal_state"] == lifecycle.SEALED, (index, envelope)
        assert entry.exit_code_of(envelope) == 0, (index, envelope)
        assert envelope["terminal_record_sha256"] == sealed["terminal_record_sha256"], index
        assert published == ["0007-SEALED.json"], (index, published)
        assert _r44_106_records(store_root) == expected_tree, index


# HSEAL-07 (R48-04): the four `_run_opened` seal sites Design B moved, by source: the 44-15 table
# whose driver reaches each one.
MOVED_RUN_OPENED_SOURCES: Final[dict[str, str]] = {
    "raised": "fresh_failed",
    "bound_changed": "fresh_failed",
    "package_refused": "fresh_failed",
    "resume": "extra",
}


def _disarm_run_opened_site(ordinal: int, monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """`entry._seal` that, called from `_run_opened` inside the AST span of that function's
    `ordinal`-th seal call site, returns a bare RUN_OPENED envelope without writing anything; it
    delegates otherwise. Returns the list of caller lines it skipped."""
    first, last, _reason = _seal_call_sites()["_run_opened"][ordinal]
    original = entry._seal
    skipped: list[int] = []

    def sealing(**keywords: object) -> dict:
        caller = sys._getframe(1)
        if caller.f_code.co_name == "_run_opened" and first <= caller.f_lineno <= last:
            skipped.append(caller.f_lineno)
            return entry._envelope(
                submission=store.SUBMISSION_RUN_OPENED, run_id=keywords["run_id"]
            )
        return original(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing)
    return skipped


@pytest.mark.parametrize("path", list(MOVED_RUN_OPENED_SOURCES), ids=list(MOVED_RUN_OPENED_SOURCES))
def test_each_moved_run_opened_seal_site_is_load_bearing(
    path: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HSEAL-07: each `_run_opened` site Design B moved, disarmed in memory at its pinned ordinal,
    leaves its source's rows reporting the seal publishes that never happened; restored, the same
    driver reads no problem. For `resume` (ordinal 7, shared with `clean`) the clean run's
    publishes stop before `terminal.json` too. Every rebinding is undone (T-44-75)."""
    site = {**SEAL_PLANT_SITES, **EXTRA_SEAL_PLANT_SITES}[path]
    assert isinstance(site, tuple) and site[0] == "_run_opened", site
    ordinal = site[1]
    assert path in SEAL_CALL_SITE_SOURCES[("_run_opened", ordinal)]
    if MOVED_RUN_OPENED_SOURCES[path] == "fresh_failed":
        table, rows = FRESH_FAILED_TABLE, _rows_of(FRESH_FAILED_ROWS, (path,))
    else:
        table, rows = EXTRA_SEAL_TABLE, _rows_of(EXTRA_SEAL_ROWS, (path,))
    roots, overrides = _seal_case(table, path, tmp_path, monkeypatch)
    real_seal = entry._seal
    skipped = _disarm_run_opened_site(ordinal, monkeypatch)
    log: list[str] = []
    _run_sealing(table, path, roots, overrides, recording_seam(log), monkeypatch)
    observed = {path: log[table["prefix"][path] :]}
    clean: list[str] = []
    if path == "resume":
        monkeypatch.setattr(store, "_publish_exclusive", recording_seam(clean))
        store_root, repository_root = _case(tmp_path)
        _run(store_root, repository_root)
        monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)
    monkeypatch.undo()
    assert entry._seal is real_seal
    assert skipped != [], path
    problems = seal_matrix_problems(table, rows, observed)
    assert problems != [], (path, observed)
    assert any("terminal.json" in problem for problem in problems), problems
    if path == "resume":
        assert clean != EXPECTED_BOUNDARIES, clean
        assert clean == EXPECTED_BOUNDARIES[:9], clean
    restored = observed_seal_boundaries(table, tmp_path, monkeypatch, paths=[path])
    monkeypatch.undo()
    assert seal_matrix_problems(table, rows, restored) == [], restored


def _r44_113_helper_without(*checks: str) -> Callable[..., bool]:
    """An exact copy of `_finishable_beside_stray_package` as the entry module's source file
    defines it, with each named check's text removed (each must occur there exactly once),
    compiled into a copy of the entry module's namespace. It is read from the file, so a
    rebinding of the helper cannot change the copy."""
    text = Path(entry.__file__).read_text(encoding="utf-8")
    [node] = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef) and node.name == "_finishable_beside_stray_package"
    ]
    source = ast.get_source_segment(text, node)
    assert source is not None
    for check in checks:
        assert source.count(check) == 1, check
        source = source.replace(check, "")
    namespace = dict(vars(entry))
    exec(compile(source, "<r44-113 copy>", "exec"), namespace)  # noqa: S102 -- R44-113 copy
    return namespace["_finishable_beside_stray_package"]


def test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-113 (SR44-01): a FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION record at ACQUIRING or
    CONSUMED, its `stopped_at` agreeing with the log, beside a package, built with 44-07's
    `_residue`. The helper as bound refuses it (exit 33, store unchanged), and so does an exact
    copy with either the last_state check or the `stopped_at` check removed. An exact copy with
    both removed finishes it (FAILED, exit 31, its final event): `_sealed_consistent` does not
    refuse it, so the pair is jointly load-bearing and neither check is redundant alone."""
    import test_run_service_resume as resume_tests

    variants = (
        ("bound", (), False),
        ("without last_state", (R44_113_LAST_STATE_CHECK,), False),
        ("without stopped_at", (R44_113_STOPPED_AT_CHECK,), False),
        ("without both", (R44_113_LAST_STATE_CHECK, R44_113_STOPPED_AT_CHECK), True),
    )
    for last_state, final_name in R44_113_FINAL_EVENTS.items():
        for label, removed, finishes in variants:
            leg = (last_state, label)
            store_root, repository_root = _case(tmp_path)
            run_id = resume_tests._residue(
                store_root,
                repository_root,
                events=resume_tests.THROUGH[last_state],
                ledger="this",
                package=True,
                terminal_state="FAILED",
                reason_code="SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
            )
            assert run_id == BASELINE_RUN_ID, leg
            if removed:
                stripped = _r44_113_helper_without(*removed)
                monkeypatch.setattr(entry, "_finishable_beside_stray_package", stripped)
            before = _target_snapshot(store_root)
            envelope = resume_tests._next(store_root, repository_root)
            monkeypatch.undo()
            names = _sealed_state(store_root, repository_root, run_id)["names"]
            if finishes:
                assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope)
                assert entry.exit_code_of(envelope) == 31, (leg, envelope)
                assert names[-1] == final_name, (leg, names)
            else:
                assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope)
                assert entry.exit_code_of(envelope) == 33, (leg, envelope)
                assert _target_snapshot(store_root) == before, leg


def test_the_r44_56_exemption_branch_stays_unused_under_r44_112() -> None:
    """R44-112: `SC5_UNRULED_EXCEPTION_PROBLEMS` and its branch in `extra_seal_row_problems` are
    kept, unused. No row is in `SC5_UNRULED_EXCEPTION_ROWS`, and this file reads the problems
    constant exactly once, inside `extra_seal_row_problems`, as the body of the one `if` guarded
    by membership in that empty constant, so the branch cannot run. Re-arming the branch fails
    this pin; the problems constant is then re-pinned in the same edit (SR44-06)."""
    assert SC5_UNRULED_EXCEPTION_ROWS == ()
    assert [row[0] for row in EXTRA_SEAL_ROWS if row[0] in SC5_UNRULED_EXCEPTION_ROWS] == []
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    reads = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Name)
        and node.id == "SC5_UNRULED_EXCEPTION_PROBLEMS"
        and isinstance(node.ctx, ast.Load)
    ]
    assert len(reads) == 1, [node.lineno for node in reads]
    owners = [
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and any(child is reads[0] for child in ast.walk(node))
    ]
    assert owners == ["extra_seal_row_problems"], owners
    guards = [
        ast.unparse(node.test)
        for node in ast.walk(tree)
        if isinstance(node, ast.If)
        and any(child is reads[0] for statement in node.body for child in ast.walk(statement))
    ]
    assert guards == ["row[0] in SC5_UNRULED_EXCEPTION_ROWS"], guards
