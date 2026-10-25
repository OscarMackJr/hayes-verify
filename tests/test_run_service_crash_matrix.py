"""Phase 44 plan 08, the crash matrix: the crash seam, the 24-row table and its completeness test.

What this proves.
* D44-15 / R44-07 / SC5 (completeness half): `ROWS` holds exactly one row per side of every
  exclusive publish a clean run makes (eleven) plus the refused-request journal publish (R44-07),
  24 rows. The required set is derived from a clean run and a refused request through a recording
  seam over `store._publish_exclusive`, never from the table, so dropping a row, or adding a
  publish without a row, fails `test_every_write_boundary_has_two_rows`; both controls are shown.
* D44-16: the crash is `SimulatedCrash`, a test-only `BaseException` subclass that neither the
  entry's single `except Exception` nor any store handler catches. It is raised from a wrapper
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
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest
from test_run_service_entry import _case, _run

import hayes_verify.run_service_store as store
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
    entry's single `except Exception` nor any store handler catches it."""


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
