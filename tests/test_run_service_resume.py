"""Phase 44 plan 05, resume after consumption: a consumed run is never resumed, and every durable
residue gets its terminal outcome on the next invocation of the same request.

What this proves.
* IDEM-05 / D44-13: a run with its own ledger record and no terminal record, stopped at CONSUMED,
  ACQUIRING or EVALUATING, is sealed FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` (exit 31,
  null cause, `stopped_at` the last entered state) by the next invocation, which neither acquires
  nor rebuilds and leaves the one ledger record byte-identical. A crash between the ledger record
  and CONSUMED gets CONSUMED appended first.
* R44-08: a legacy run at CONSUMED with no ledger record is sealed the same way, and no ledger
  record is ever written for it.
* D44-14 / R44-05 / R44-12: a durable package beside no terminal record is re-verified by one
  uncounted rebuild (`_rebuild_document`) and sealed SEALED when the bytes and the run's post-build
  checks match, with or without a ledger record; otherwise FAILED interrupted, and no second
  package is ever written. A durable terminal record without its final event is finished by the
  final event citing it, at the record's own `sealed_at_utc`, never re-sealed; an inconsistent one
  is `STORE_LOG_NOT_INTACT`, exit 33, writing nothing, and that check is load-bearing.
* D48-05 / R48-01: VERIFY inputs that do not bind to the manifest refuse (exit 34 for
  bound-file drift, 35 otherwise) with nothing written and leave the run open; only a bound
  rebuild that differs seals FAILED interrupted. R48-09: an uncoded error in that check is no
  refusal.
* R44-13: a duplicate of a run sealed FAILED interrupted beside an unmatched package reads not
  intact: `RUN_EXISTS`, `STORE_LOG_NOT_INTACT`, exit 33, with the store byte-identical.
* A store refusal during recovery is exit 33 with the run id, and the run is left for the next
  invocation, which seals it.

* Before consumption (D44-09..D44-12, R44-04, R44-06, R44-09, plan 44-07): an unconsumed, unsealed
  run with no ledger record is resumed by the same command: the missing accept events are
  appended, every manifest binding is compared, then the authorization is re-checked at the
  resume instant. Each of the ten changed bindings seals BLOCKED `SVC_RESUME_INPUT_CHANGED` with
  its name upper-cased as the cause (SC4); a refused authorization, another run's ledger record,
  or a lost ledger race seals BLOCKED `SVC_RESUME_AUTHORIZATION_REFUSED` with the stage-3 code; none
  consumes, and each check is load-bearing.

What this does not prove. Real crash residues, produced by interrupting a run rather than built
from the store's own functions, are plans 44-08 and 44-09.

Every residue is built under `tmp_path` with the store's own functions only (`_residue`). Expected
codes, file names and digests are spelled out literally.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_resume.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import shutil
from pathlib import Path
from typing import Final

import pytest
from demo3_fixture_run_corpus import CLEAN_DIRECTORY, MISMATCH_DIRECTORY
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import (
    HAYES_COMMIT,
    PACKAGE_GOLDEN_PATH,
    PINNED_RECORDS,
    _case,
    _checker,
    _files_under,
    _planted_unusable_corpus,
    _run,
    _sealed_state,
)
from test_run_service_store import _target_snapshot

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_terminal as terminal

LATER: Final[str] = "2026-10-17T12:00:07Z"
LATER_STILL: Final[str] = "2026-10-17T12:00:09Z"
RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
OTHER_RUN_ID: Final[str] = "SVC-" + "0" * 64
AUTHORIZATION_ID: Final[str] = VALID_REQUEST["run_authorization_id"]
TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
OTHER_PACKAGE_BYTES: Final[bytes] = chain.record_bytes({"planted": "other canonical bytes"})
THROUGH: Final[dict[str, tuple[str, ...]]] = {
    "AUTHORIZED": ("RECEIVED", "VALIDATED", "AUTHORIZED"),
    "CONSUMED": ("RECEIVED", "VALIDATED", "AUTHORIZED", "CONSUMED"),
    "ACQUIRING": ("RECEIVED", "VALIDATED", "AUTHORIZED", "CONSUMED", "ACQUIRING"),
    "EVALUATING": (
        "RECEIVED",
        "VALIDATED",
        "AUTHORIZED",
        "CONSUMED",
        "ACQUIRING",
        "EVALUATING",
    ),
}


# ---------------------------------------------------------------------------------------------
# Helpers: a residue built with the store's own functions, and the next invocation
# ---------------------------------------------------------------------------------------------


def _residue(
    store_root: Path,
    repository_root: Path,
    *,
    events: tuple[str, ...],
    ledger: str | None,
    package: bool,
    terminal_state: str | None,
    reason_code: str | None = None,
    stopped_at: str | None = None,
) -> str:
    """An on-disk run residue; returns its run id.

    The manifest of the valid request over the clean corpus, one event per state of `events` at
    `NOW`, this run's (`"this"`) or another run's (`"other"`) ledger record or none (None), the
    golden package bytes (True) or none, and a terminal record for `terminal_state` built at `NOW`
    (None for none). A BLOCKED or FAILED record takes `reason_code`, and `stopped_at` defaults to
    the last state of `events`.
    """
    roots = {"store_root": store_root, "repository_root": repository_root}
    clean_digest = fixture_run.fixture_corpus_sha256(fixture_run.load_fixture(CLEAN_DIRECTORY))
    manifest = chain.manifest_for(
        copy.deepcopy(VALID_REQUEST),
        copy.deepcopy(VALID_AUTHORIZATION),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=clean_digest,
    )
    run_id = store._write_manifest(manifest, **roots)
    for state in events:
        store.append_event(run_id=run_id, entered_state=state, entered_at_utc=NOW, **roots)
    manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
    manifest_sha256 = hashlib.sha256(manifest_bytes).hexdigest()
    if ledger is not None:
        record = chain.consumption_record_for(
            authorization_id=AUTHORIZATION_ID,
            run_id=run_id if ledger == "this" else OTHER_RUN_ID,
            manifest_sha256=manifest_sha256,
            consumed_at_utc=NOW,
        )
        store.publish_consumption(
            chain.record_bytes(record), authorization_id=AUTHORIZATION_ID, **roots
        )
    golden = PACKAGE_GOLDEN_PATH.read_bytes()
    if package:
        store.publish_package(golden, run_id=run_id, **roots)
    if terminal_state is not None:
        sealed = terminal_state == "SEALED"
        record = terminal.terminal_record_for(
            manifest=manifest,
            manifest_sha256=manifest_sha256,
            terminal_state=terminal_state,
            stopped_at=None if sealed else (stopped_at or events[-1]),
            reason_code=reason_code,
            cause_code=None,
            package=json.loads(golden) if sealed else None,
            sealed_at_utc=NOW,
        )
        store.publish_terminal_record(chain.record_bytes(record), run_id=run_id, **roots)
    return run_id


def _next(store_root: Path, repository_root: Path, **overrides) -> dict:
    """The next invocation of the same request, at a later instant."""
    return _run(store_root, repository_root, **{"now": LATER, **overrides})


def _stale_read(**_keywords: object) -> frozenset:
    """F5 (D48-06): a ledger read made before the other run's ledger publish."""
    return frozenset()


def _stale_run(store_root: Path, repository_root: Path, **overrides: object) -> dict:
    """`_run` with the stale-read stand-in for this one call (F5), undone in `finally`."""
    stale = pytest.MonkeyPatch()
    try:
        stale.setattr(store, "read_consumed_ids", _stale_read)
        return _run(store_root, repository_root, **overrides)
    finally:
        stale.undo()


def _count(monkeypatch: pytest.MonkeyPatch, name: str) -> list[int]:
    """Rebind one entry seam to a counter that delegates to the original."""
    counted = [0]
    original = getattr(entry, name)

    def counting(**arguments: object) -> object:
        counted[0] += 1
        return original(**arguments)

    monkeypatch.setattr(entry, name, counting)
    return counted


def _record_publishes(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Rebind the store's one exclusive-publish primitive to a recorder that delegates."""
    names: list[str] = []
    original = store._publish_exclusive

    def recording(data: bytes, *, record_path: Path) -> None:
        names.append(record_path.name)
        original(data, record_path=record_path)

    monkeypatch.setattr(store, "_publish_exclusive", recording)
    return names


def _ledger(store_root: Path) -> list[tuple[str, bytes]]:
    directory = store_root / "consumed"
    return [(path.name, path.read_bytes()) for path in sorted(directory.iterdir())]


def _mtimes(root: Path) -> list[tuple[str, int]]:
    return [
        (path.relative_to(root).as_posix(), path.stat().st_mtime_ns) for path in _files_under(root)
    ]


def _inconsistent(tmp_path: Path) -> tuple[Path, Path, str]:
    """A FAILED record whose `stopped_at` is EVALUATING beside a log at CONSUMED."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["CONSUMED"],
        ledger="this",
        package=False,
        terminal_state="FAILED",
        reason_code="SVC_RUN_RAISED_UNEXPECTEDLY",
        stopped_at="EVALUATING",
    )
    return store_root, repository_root, run_id


def _assert_interrupted(envelope: dict, state: dict, stopped_at: str) -> None:
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["run_id"] == RUN_ID, envelope
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", envelope
    assert envelope["package_sha256"] is None, envelope
    assert entry.exit_code_of(envelope) == 31
    record = state["record"]
    assert record["terminal_state"] == "FAILED"
    assert record["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"
    assert record["cause_code"] is None
    assert record["stopped_at"] == stopped_at
    assert record["sealed_at_utc"] == "2026-10-17T12:00:07Z"
    assert envelope["terminal_record_sha256"] == hashlib.sha256(state["terminal"]).hexdigest()


# ---------------------------------------------------------------------------------------------
# After consumption (D44-13, D44-14, R44-08)
# ---------------------------------------------------------------------------------------------


def test_resume_after_consumption_seals_failed_interrupted_without_acquiring(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for last, final_name in (
        ("CONSUMED", "0005-FAILED.json"),
        ("ACQUIRING", "0006-FAILED.json"),
        ("EVALUATING", "0007-FAILED.json"),
    ):
        store_root, repository_root = _case(tmp_path)
        run_id = _residue(
            store_root,
            repository_root,
            events=THROUGH[last],
            ledger="this",
            package=False,
            terminal_state=None,
        )
        assert run_id == RUN_ID
        ledger_before = _ledger(store_root)
        assert len(ledger_before) == 1
        acquired = _count(monkeypatch, "_acquire_document")
        rebuilt = _count(monkeypatch, "_rebuild_document")
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, run_id)
        _assert_interrupted(envelope, state, last)
        assert state["names"][-1] == final_name, last
        assert state["package"] is None
        assert _checker(state) == ()
        assert acquired == [0], last
        assert rebuilt == [0], last
        assert _ledger(store_root) == ledger_before


def test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first(
    tmp_path: Path,
) -> None:
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["AUTHORIZED"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    envelope = _next(store_root, repository_root)
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"] == [
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "0004-CONSUMED.json",
        "0005-FAILED.json",
    ]
    _assert_interrupted(envelope, state, "CONSUMED")
    assert json.loads(state["events"][3][1])["entered_at_utc"] == "2026-10-17T12:00:07Z"
    assert _checker(state) == ()


def test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["CONSUMED"],
        ledger=None,
        package=False,
        terminal_state=None,
    )
    assert not (store_root / "consumed").exists()
    acquired = _count(monkeypatch, "_acquire_document")
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(envelope, state, "CONSUMED")
    assert state["names"][-1] == "0005-FAILED.json"
    assert _checker(state) == ()
    assert acquired == [0]
    assert not (store_root / "consumed").exists()


def test_a_durable_package_is_verified_by_rebuilding_and_sealed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    golden = PACKAGE_GOLDEN_PATH.read_bytes()
    for ledger in ("this", None):
        store_root, repository_root = _case(tmp_path)
        run_id = _residue(
            store_root,
            repository_root,
            events=THROUGH["EVALUATING"],
            ledger=ledger,
            package=True,
            terminal_state=None,
        )
        ledger_before = _ledger(store_root) if ledger else None
        acquired = _count(monkeypatch, "_acquire_document")
        rebuilt = _count(monkeypatch, "_rebuild_document")
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        assert envelope["submission"] == "RUN_OPENED", envelope
        assert envelope["run_id"] == RUN_ID, envelope
        assert envelope["terminal_state"] == "SEALED", envelope
        assert envelope["reason_code"] is None, envelope
        assert entry.exit_code_of(envelope) == 0
        state = _sealed_state(store_root, repository_root, run_id)
        assert state["package"] == golden
        assert envelope["package_sha256"] == PACKAGE_SHA256, envelope
        assert state["names"][-1] == "0007-SEALED.json"
        assert state["record"]["sealed_at_utc"] == "2026-10-17T12:00:07Z"
        assert _checker(state) == ()
        assert rebuilt == [1], ledger
        assert acquired == [0], ledger
        if ledger is None:
            assert not (store_root / "consumed").exists()
        else:
            assert _ledger(store_root) == ledger_before


def test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    golden = PACKAGE_GOLDEN_PATH.read_bytes()
    unusable = _planted_unusable_corpus(tmp_path)
    for package_bytes, overrides in (
        (OTHER_PACKAGE_BYTES, {}),
        (golden, {"fixture_directory": unusable}),
    ):
        store_root, repository_root = _case(tmp_path)
        run_id = _residue(
            store_root,
            repository_root,
            events=THROUGH["EVALUATING"],
            ledger="this",
            package=False,
            terminal_state=None,
        )
        store.publish_package(
            package_bytes, run_id=run_id, store_root=store_root, repository_root=repository_root
        )
        rebuilt = _count(monkeypatch, "_rebuild_document")
        envelope = _next(store_root, repository_root, **overrides)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, run_id)
        assert state["package"] == package_bytes
        packages = [path for path in _files_under(store_root) if path.name == "package.json"]
        assert len(packages) == 1, packages
        if overrides:
            # D48-05, R48-01: an unbound fixture refuses, and the run is left open.
            assert envelope["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", envelope
            assert entry.exit_code_of(envelope) == 35
            assert rebuilt == [0]
            assert state["terminal"] is None
            assert not [path for path in _files_under(store_root) if path.name == "terminal.json"]
            continue
        _assert_interrupted(envelope, state, "EVALUATING")
        assert rebuilt == [1]
        assert _checker(state) == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)


# ---------------------------------------------------------------------------------------------
# VERIFY_PACKAGE_THEN_SEAL over unbound inputs (D48-05, R48-01, HSEAL-04)
# ---------------------------------------------------------------------------------------------


def _verify_residue(tmp_path: Path) -> tuple[Path, Path, str]:
    """A VERIFY_PACKAGE_THEN_SEAL residue: the golden package at EVALUATING, this run's ledger."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state=None,
    )
    return store_root, repository_root, run_id


def _assert_refused_and_left_open(
    monkeypatch: pytest.MonkeyPatch,
    store_root: Path,
    repository_root: Path,
    run_id: str,
    *,
    code: str,
    exit_code: int,
    **overrides: object,
) -> None:
    """D48-05, R48-01: the unbound inputs refuse; nothing is rebuilt or written; the run is open."""
    before = _target_snapshot(store_root)
    rebuilt = _count(monkeypatch, "_rebuild_document")
    envelope = _next(store_root, repository_root, **overrides)
    monkeypatch.undo()
    assert envelope["reason_code"] == code, envelope
    assert entry.exit_code_of(envelope) == exit_code
    assert envelope["terminal_state"] is None, envelope
    assert envelope["run_id"] is None, envelope
    assert rebuilt == [0]
    assert _target_snapshot(store_root) == before
    assert not [path for path in _files_under(store_root) if path.name == "terminal.json"]
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )


def _assert_sealed_by_the_bound_inputs(
    store_root: Path, repository_root: Path, run_id: str
) -> None:
    """The next invocation with the bound inputs seals SEALED over the unchanged package."""
    envelope = _next(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert entry.exit_code_of(envelope) == 0
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0007-SEALED.json"
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()
    assert _checker(state) == ()


def test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch,
        store_root,
        repository_root,
        run_id,
        code="SVC_FIXTURE_MANIFEST_UNREADABLE",
        exit_code=35,
        fixture_directory=tmp_path / "absent",
    )
    _assert_sealed_by_the_bound_inputs(store_root, repository_root, run_id)


def test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch,
        store_root,
        repository_root,
        run_id,
        code="SVC_FIXTURE_MANIFEST_UNREADABLE",
        exit_code=35,
        fixture_directory=_planted_unusable_corpus(tmp_path),
    )
    _assert_sealed_by_the_bound_inputs(store_root, repository_root, run_id)


def test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    corpus = tmp_path / "different"
    shutil.copytree(CLEAN_DIRECTORY, corpus)
    clean = json.loads((CLEAN_DIRECTORY / "manifest.json").read_bytes().decode("utf-8"))
    changed = copy.deepcopy(clean)
    changed["supplied"][0]["artifact_text"] += " (changed)"
    (corpus / "manifest.json").write_bytes(chain.record_bytes(changed))
    assert len(changed["supplied"]) == len(clean["supplied"])
    bound = json.loads(_sealed_state(store_root, repository_root, run_id)["manifest_bytes"])
    assert fixture_run.fixture_corpus_sha256(changed) != bound["fixture_corpus_sha256"]
    _assert_refused_and_left_open(
        monkeypatch,
        store_root,
        repository_root,
        run_id,
        code="SVC_FIXTURE_MANIFEST_UNREADABLE",
        exit_code=35,
        fixture_directory=corpus,
    )
    _assert_sealed_by_the_bound_inputs(store_root, repository_root, run_id)


def test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    bound_file = repository_root / next(iter(entry.PINNED_BOUND_FILE_SHA256S))
    original = bound_file.read_bytes()
    bound_file.write_bytes(original + b"\n")
    _assert_refused_and_left_open(
        monkeypatch,
        store_root,
        repository_root,
        run_id,
        code="SVC_BOUND_FILE_DIGEST_MISMATCH",
        exit_code=34,
    )
    bound_file.write_bytes(original)
    _assert_sealed_by_the_bound_inputs(store_root, repository_root, run_id)


def test_verify_over_a_bound_rebuild_that_differs_still_seals_failed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    store.publish_package(
        OTHER_PACKAGE_BYTES, run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    rebuilt = _count(monkeypatch, "_rebuild_document")
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(envelope, state, "EVALUATING")
    assert rebuilt == [1]
    assert _checker(state) == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)


def test_verify_over_unbound_applicability_records_still_seals_failed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R48-01: unbound applicability records are not inspected by the pre-check, so they stay
    "a bound rebuild differs" and seal FAILED interrupted (library only)."""
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    records = copy.deepcopy(PINNED_RECORDS)
    # R64-02 (N07): the 2.0.3 rebuild reads no citation, so a miscite alone now seals; the
    # unbound set drops one control instead, which the rebuild sees.
    del records[min(records)]
    rebuilt = _count(monkeypatch, "_rebuild_document")
    envelope = _next(store_root, repository_root, applicability_records=records)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(envelope, state, "EVALUATING")
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()


def test_the_verify_input_binding_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    absent = tmp_path / "absent"
    refused = {"code": "SVC_FIXTURE_MANIFEST_UNREADABLE", "exit_code": 35}
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch, store_root, repository_root, run_id, fixture_directory=absent, **refused
    )
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_verify_inputs_refusal", lambda *_a, **_k: None)
        disarmed = _next(store_root, repository_root, fixture_directory=absent)
    finally:
        disarm.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(disarmed, state, "EVALUATING")
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch, store_root, repository_root, run_id, fixture_directory=absent, **refused
    )


class _PlantedPreCheckError(Exception):
    """R48-09: an uncoded error, outside `_READ_ERRORS`, raised by a planted fixture read."""


def test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R48-09, R48-10: an uncoded error inside the VERIFY input pre-check is no refusal, so the
    existing rebuild runs, and the same error there seals FAILED interrupted, as before D48-05.
    The plant raises in the pre-check (through `_acceptance_digest`) and in the rebuild."""
    golden = PACKAGE_GOLDEN_PATH.read_bytes()
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state=None,
    )
    raised = [0]

    def planted(_fixture_directory: object) -> dict:
        raised[0] += 1
        raise _PlantedPreCheckError("planted uncoded error")

    monkeypatch.setattr(entry, "_fixture_manifest", planted)
    rebuilt = _count(monkeypatch, "_rebuild_document")
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(envelope, state, "EVALUATING")
    assert rebuilt == [1]
    assert raised == [2]
    assert state["package"] == golden
    assert _checker(state) == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)


def test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    store.publish_package(
        OTHER_PACKAGE_BYTES, run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    sealed = _next(store_root, repository_root)
    assert sealed["terminal_state"] == "FAILED", sealed
    assert sealed["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", sealed
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    names = _record_publishes(monkeypatch)
    again = _next(store_root, repository_root, now=LATER_STILL)
    monkeypatch.undo()
    assert again["submission"] == "RUN_EXISTS", again
    assert again["run_id"] == RUN_ID, again
    assert again["reason_code"] == "STORE_LOG_NOT_INTACT", again
    assert again["terminal_state"] is None, again
    assert entry.exit_code_of(again) == 33
    assert names == []
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes


def test_a_terminal_record_without_its_final_event_is_finished(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state="SEALED",
    )
    terminal_before = _sealed_state(store_root, repository_root, run_id)["terminal"]
    assert hashlib.sha256(terminal_before).hexdigest() == TERMINAL_SHA256
    rebuilt = _count(monkeypatch, "_rebuild_document")
    acquired = _count(monkeypatch, "_acquire_document")
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["terminal_record_sha256"] == TERMINAL_SHA256, envelope
    assert envelope["package_sha256"] == PACKAGE_SHA256, envelope
    assert entry.exit_code_of(envelope) == 0
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["terminal"] == terminal_before
    assert state["names"][-1] == "0007-SEALED.json"
    final_event = json.loads(state["events"][-1][1])
    assert final_event["entered_at_utc"] == "2026-10-17T12:00:00Z"
    assert final_event["terminal_record_sha256"] == TERMINAL_SHA256
    assert _checker(state) == ()
    assert (rebuilt, acquired) == ([0], [0])

    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["CONSUMED"],
        ledger="this",
        package=False,
        terminal_state="FAILED",
        reason_code="SVC_RUN_RAISED_UNEXPECTEDLY",
    )
    terminal_before = _sealed_state(store_root, repository_root, run_id)["terminal"]
    envelope = _next(store_root, repository_root)
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == "SVC_RUN_RAISED_UNEXPECTEDLY", envelope
    assert envelope["package_sha256"] is None, envelope
    assert entry.exit_code_of(envelope) == 31
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["terminal"] == terminal_before
    assert envelope["terminal_record_sha256"] == hashlib.sha256(terminal_before).hexdigest()
    assert state["names"][-1] == "0005-FAILED.json"
    assert json.loads(state["events"][-1][1])["entered_at_utc"] == "2026-10-17T12:00:00Z"
    assert state["record"]["stopped_at"] == "CONSUMED"
    assert _checker(state) == ()


def test_an_inconsistent_terminal_record_is_refused_not_finished(tmp_path: Path) -> None:
    store_root, repository_root, run_id = _inconsistent(tmp_path)
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    envelope = _next(store_root, repository_root)
    assert envelope["run_id"] == RUN_ID, envelope
    assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", envelope
    assert envelope["terminal_state"] is None, envelope
    assert entry.exit_code_of(envelope) == 33
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0004-CONSUMED.json"


def test_the_finish_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    # Refused.
    store_root, repository_root, run_id = _inconsistent(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert entry.exit_code_of(refused) == 33
    # Disarmed: the final event is appended and the run reads sealed-looking but inconsistent.
    monkeypatch.setattr(entry, "_finishable", lambda *_arguments: True)
    store_root, repository_root, run_id = _inconsistent(tmp_path)
    disarmed = _next(store_root, repository_root)
    assert disarmed["terminal_state"] == "FAILED", disarmed
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0005-FAILED.json"
    assert _checker(state) != ()
    assert _checker(state) == ("TERMINAL_STOPPED_AT_MISMATCH",)
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, run_id = _inconsistent(tmp_path)
    before = _target_snapshot(store_root)
    restored = _next(store_root, repository_root)
    assert restored["reason_code"] == "STORE_LOG_NOT_INTACT", restored
    assert entry.exit_code_of(restored) == 33
    assert _target_snapshot(store_root) == before


def test_a_recovery_store_refusal_is_exit_33_and_left_for_the_next_invocation(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def refusing(**_keywords: object) -> str:
        raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")

    # A residue at AUTHORIZED: the CONSUMED append is refused and nothing is written.
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["AUTHORIZED"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    before = _target_snapshot(store_root)
    monkeypatch.setattr(store, "append_event", refusing)
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["run_id"] == RUN_ID, envelope
    assert envelope["reason_code"] == "STORE_WRITE_FAILED", envelope
    assert envelope["terminal_state"] is None, envelope
    assert entry.exit_code_of(envelope) == 33
    assert _target_snapshot(store_root) == before
    sealed = _next(store_root, repository_root, now=LATER_STILL)
    state = _sealed_state(store_root, repository_root, run_id)
    assert sealed["terminal_state"] == "FAILED", sealed
    assert sealed["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", sealed
    assert entry.exit_code_of(sealed) == 31
    assert state["names"][-2:] == ["0004-CONSUMED.json", "0005-FAILED.json"]
    assert _checker(state) == ()

    # A residue at CONSUMED: the terminal record is published, its final event refused; the
    # run stays unsealed and the next invocation finishes it from that record.
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["CONSUMED"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    monkeypatch.setattr(store, "append_event", refusing)
    envelope = _next(store_root, repository_root)
    monkeypatch.undo()
    assert envelope["reason_code"] == "STORE_WRITE_FAILED", envelope
    assert entry.exit_code_of(envelope) == 33
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0004-CONSUMED.json"
    assert _checker(state) == ("TERMINAL_RECORD_ORPHANED",)
    sealed = _next(store_root, repository_root, now=LATER_STILL)
    state = _sealed_state(store_root, repository_root, run_id)
    assert sealed["terminal_state"] == "FAILED", sealed
    assert sealed["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", sealed
    assert entry.exit_code_of(sealed) == 31
    assert state["names"][-1] == "0005-FAILED.json"
    assert _checker(state) == ()


def test_no_recovery_path_writes_a_second_package_or_rewrites_a_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for terminal_state in (None, "SEALED"):
        store_root, repository_root = _case(tmp_path)
        _residue(
            store_root,
            repository_root,
            events=THROUGH["EVALUATING"],
            ledger="this",
            package=True,
            terminal_state=terminal_state,
        )
        on_disk = {path.name for path in _files_under(store_root)}
        assert "package.json" in on_disk
        names = _record_publishes(monkeypatch)
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        assert envelope["terminal_state"] == "SEALED", envelope
        assert names, terminal_state
        assert "0007-SEALED.json" in names
        assert set(names).isdisjoint(on_disk), (names, sorted(on_disk))


# ---------------------------------------------------------------------------------------------
# Before consumption (D44-09..D44-12, R44-04, R44-06, R44-09)
# ---------------------------------------------------------------------------------------------

OTHER_HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 44 other hayes commit").hexdigest()
EXPIRED: Final[str] = "2026-11-02T00:00:00Z"
ACCEPT_NAMES: Final[list[str]] = [
    "0001-RECEIVED.json",
    "0002-VALIDATED.json",
    "0003-AUTHORIZED.json",
]
SEALED_NAMES: Final[list[str]] = [
    *ACCEPT_NAMES,
    "0004-CONSUMED.json",
    "0005-ACQUIRING.json",
    "0006-EVALUATING.json",
    "0007-SEALED.json",
]
REAL_DRIFTS: Final[tuple[str, ...]] = (
    "request_record_sha256",
    "authorization_record_sha256",
    "hayes_code_commit",
    "fixture_corpus_sha256",
)
PLANTED_DRIFTS: Final[dict[str, object]] = {
    "request_digest": "1" * 64,
    "profile_document_sha256": "2" * 64,
    "ems_authority_pin": {
        "authority_blob": "3" * 40,
        "authority_path": "planted/authority.json",
        "ems_commit": "4" * 40,
    },
    "control_ids": ["EMS-CTRL-999"],
    "target_repository": "planted/elsewhere",
    "commit_sha": "5" * 40,
}


def _unconsumed(tmp_path: Path, events: tuple[str, ...], ledger: str | None = None) -> tuple:
    """A fresh `(store_root, repository_root, run_id)` holding an unconsumed, unsealed run."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=events,
        ledger=ledger,
        package=False,
        terminal_state=None,
    )
    assert run_id == RUN_ID
    return store_root, repository_root, run_id


def _consumed_ids(store_root: Path, repository_root: Path) -> frozenset:
    return store.read_consumed_ids(store_root=store_root, repository_root=repository_root)


def _assert_resume_blocked(envelope: dict, state: dict, reason_code: str, cause_code: str) -> None:
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["run_id"] == RUN_ID, envelope
    assert envelope["terminal_state"] == "BLOCKED", envelope
    assert envelope["reason_code"] == reason_code, envelope
    assert envelope["package_sha256"] is None, envelope
    assert entry.exit_code_of(envelope) == 30
    record = state["record"]
    assert record["terminal_state"] == "BLOCKED"
    assert record["reason_code"] == reason_code
    assert record["cause_code"] == cause_code
    assert record["stopped_at"] == "AUTHORIZED"
    assert state["names"] == [*ACCEPT_NAMES, "0004-BLOCKED.json"]
    assert state["package"] is None
    assert _checker(state) == ()
    assert envelope["terminal_record_sha256"] == hashlib.sha256(state["terminal"]).hexdigest()


def _changed_authorization() -> dict:
    authorization = copy.deepcopy(VALID_AUTHORIZATION)
    authorization["window_end_utc"] = "2026-11-01T00:00:01Z"
    return authorization


def _reversed_request() -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    request["control_ids"] = list(reversed(request["control_ids"]))
    return request


def test_resume_continues_an_unconsumed_run_to_its_seal(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for events in (
        (),
        ("RECEIVED",),
        ("RECEIVED", "VALIDATED"),
        ("RECEIVED", "VALIDATED", "AUTHORIZED"),
    ):
        store_root, repository_root, run_id = _unconsumed(tmp_path, events)
        assert not (store_root / "consumed").exists()
        acquired = _count(monkeypatch, "_acquire_document")
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        assert envelope["submission"] == "RUN_OPENED", envelope
        assert envelope["run_id"] == RUN_ID, envelope
        assert envelope["terminal_state"] == "SEALED", envelope
        assert envelope["reason_code"] is None, envelope
        assert entry.exit_code_of(envelope) == 0
        state = _sealed_state(store_root, repository_root, run_id)
        assert state["names"] == SEALED_NAMES, events
        assert _checker(state) == ()
        assert acquired == [1], events
        assert [name for name, _data in _ledger(store_root)] == ["RSA-PHASE41-TEST-01.json"]
        ledger_document = json.loads(_ledger(store_root)[0][1])
        assert ledger_document["run_id"] == RUN_ID


def test_resume_appends_then_compares_then_rechecks_the_authorization(tmp_path: Path) -> None:
    for overrides, cause in (
        ({"hayes_code_commit": OTHER_HAYES_COMMIT}, "HAYES_CODE_COMMIT"),
        ({"now": EXPIRED}, "SVC_AUTHORIZATION_EXPIRED"),
        ({"hayes_code_commit": OTHER_HAYES_COMMIT, "now": EXPIRED}, "HAYES_CODE_COMMIT"),
    ):
        store_root, repository_root, run_id = _unconsumed(tmp_path, ("RECEIVED",))
        envelope = _next(store_root, repository_root, **overrides)
        state = _sealed_state(store_root, repository_root, run_id)
        reason = (
            "SVC_RESUME_INPUT_CHANGED"
            if cause == "HAYES_CODE_COMMIT"
            else "SVC_RESUME_AUTHORIZATION_REFUSED"
        )
        _assert_resume_blocked(envelope, state, reason, cause)
        assert not (store_root / "consumed").exists()


@pytest.mark.parametrize("binding", REAL_DRIFTS + tuple(PLANTED_DRIFTS))
def test_resume_refuses_a_changed_binding(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, binding: str
) -> None:
    store_root, repository_root, run_id = _unconsumed(
        tmp_path, ("RECEIVED", "VALIDATED", "AUTHORIZED")
    )
    overrides: dict = {}
    if binding == "request_record_sha256":
        overrides["request"] = _reversed_request()
    elif binding == "authorization_record_sha256":
        overrides["authorization"] = _changed_authorization()
    elif binding == "hayes_code_commit":
        overrides["hayes_code_commit"] = OTHER_HAYES_COMMIT
    elif binding == "fixture_corpus_sha256":
        overrides["fixture_directory"] = MISMATCH_DIRECTORY
    else:
        original = chain.manifest_for

        def drifted(*arguments: object, **keywords: object) -> dict:
            manifest = original(*arguments, **keywords)
            manifest[binding] = copy.deepcopy(PLANTED_DRIFTS[binding])
            return manifest

        monkeypatch.setattr(chain, "manifest_for", drifted)
    acquired = _count(monkeypatch, "_acquire_document")
    envelope = _next(store_root, repository_root, **overrides)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_resume_blocked(envelope, state, "SVC_RESUME_INPUT_CHANGED", binding.upper())
    assert _consumed_ids(store_root, repository_root) == frozenset()
    assert acquired == [0]


def test_the_drift_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    # Refused.
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    refused = _next(store_root, repository_root, hayes_code_commit=OTHER_HAYES_COMMIT)
    assert refused["terminal_state"] == "BLOCKED", refused
    assert refused["reason_code"] == "SVC_RESUME_INPUT_CHANGED", refused
    # Disarmed: the changed commit is no longer seen and the run continues to its seal.
    monkeypatch.setattr(entry, "_resume_drift", lambda *_arguments, **_keywords: None)
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    disarmed = _next(store_root, repository_root, hayes_code_commit=OTHER_HAYES_COMMIT)
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert entry.exit_code_of(disarmed) == 0
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    restored = _next(store_root, repository_root, hayes_code_commit=OTHER_HAYES_COMMIT)
    assert restored["terminal_state"] == "BLOCKED", restored
    assert restored["reason_code"] == "SVC_RESUME_INPUT_CHANGED", restored
    assert entry.exit_code_of(restored) == 30


def test_resume_rechecks_the_authorization_at_the_resume_instant(tmp_path: Path) -> None:
    for overrides, cause in (
        ({"now": EXPIRED}, "SVC_AUTHORIZATION_EXPIRED"),
        (
            {"consumed_ids": frozenset({"RSA-PHASE41-TEST-01"})},
            "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        ),
    ):
        store_root, repository_root, run_id = _unconsumed(
            tmp_path, ("RECEIVED", "VALIDATED", "AUTHORIZED")
        )
        envelope = _next(store_root, repository_root, **overrides)
        state = _sealed_state(store_root, repository_root, run_id)
        _assert_resume_blocked(envelope, state, "SVC_RESUME_AUTHORIZATION_REFUSED", cause)
        assert not (store_root / "consumed").exists()


def test_the_resume_authorization_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Refused.
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    refused = _next(store_root, repository_root, now=EXPIRED)
    assert refused["terminal_state"] == "BLOCKED", refused
    assert refused["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED", refused
    # Disarmed: the expired window is no longer seen and the run continues to its seal.
    monkeypatch.setattr(entry, "_resume_authorization_refusal", lambda *_arguments: None)
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    disarmed = _next(store_root, repository_root, now=EXPIRED)
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert entry.exit_code_of(disarmed) == 0
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    restored = _next(store_root, repository_root, now=EXPIRED)
    assert restored["terminal_state"] == "BLOCKED", restored
    assert restored["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED", restored
    assert entry.exit_code_of(restored) == 30


def test_a_run_whose_authorization_another_run_spent_seals_blocked_at_resume(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for events in (("RECEIVED", "VALIDATED", "AUTHORIZED"), ("RECEIVED",)):
        store_root, repository_root, run_id = _unconsumed(tmp_path, events, ledger="other")
        ledger_before = _ledger(store_root)
        assert json.loads(ledger_before[0][1])["run_id"] == OTHER_RUN_ID
        acquired = _count(monkeypatch, "_acquire_document")
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, run_id)
        _assert_resume_blocked(
            envelope,
            state,
            "SVC_RESUME_AUTHORIZATION_REFUSED",
            "SVC_AUTHORIZATION_ALREADY_CONSUMED",
        )
        assert acquired == [0], events
        assert _ledger(store_root) == ledger_before


def _store_spent_by_another_run(tmp_path: Path) -> tuple[Path, Path, list]:
    """A fresh store holding only another run's ledger record for the valid authorization."""
    store_root, repository_root = _case(tmp_path)
    record = chain.consumption_record_for(
        authorization_id="RSA-PHASE41-TEST-01",
        run_id=OTHER_RUN_ID,
        manifest_sha256="6" * 64,
        consumed_at_utc=NOW,
    )
    store.publish_consumption(
        chain.record_bytes(record),
        authorization_id="RSA-PHASE41-TEST-01",
        store_root=store_root,
        repository_root=repository_root,
    )
    assert not (store_root / "runs").exists()
    return store_root, repository_root, _ledger(store_root)


def test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, ledger_before = _store_spent_by_another_run(tmp_path)
    acquired = _count(monkeypatch, "_acquire_document")
    envelope = _stale_run(store_root, repository_root, consumed_ids=frozenset())
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, RUN_ID)
    _assert_resume_blocked(
        envelope, state, "SVC_RESUME_AUTHORIZATION_REFUSED", "SVC_AUTHORIZATION_ALREADY_CONSUMED"
    )
    assert "0004-CONSUMED.json" not in state["names"]
    assert acquired == [0]
    assert _ledger(store_root) == ledger_before


def test_the_race_loser_seal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Refused (sealed BLOCKED at once).
    store_root, repository_root, ledger_before = _store_spent_by_another_run(tmp_path)
    refused = _stale_run(store_root, repository_root, consumed_ids=frozenset())
    assert refused["terminal_state"] == "BLOCKED", refused
    assert entry.exit_code_of(refused) == 30
    # Disarmed: the lost publish is answered as the tail's store refusal and the run stays open.
    monkeypatch.setattr(entry, "_spent_by_another_run", lambda **_keywords: False)
    store_root, repository_root, ledger_before = _store_spent_by_another_run(tmp_path)
    disarmed = _stale_run(store_root, repository_root, consumed_ids=frozenset())
    assert disarmed["terminal_state"] is None, disarmed
    assert disarmed["reason_code"] == "STORE_RECORD_EXISTS", disarmed
    assert entry.exit_code_of(disarmed) == 33
    state = _sealed_state(store_root, repository_root, RUN_ID)
    assert state["names"] == ACCEPT_NAMES
    assert state["terminal"] is None
    assert _ledger(store_root) == ledger_before
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, ledger_before = _store_spent_by_another_run(tmp_path)
    restored = _stale_run(store_root, repository_root, consumed_ids=frozenset())
    assert restored["terminal_state"] == "BLOCKED", restored
    assert restored["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED", restored
    assert entry.exit_code_of(restored) == 30
    assert _ledger(store_root) == ledger_before


# HSEAL-03 for the existing-run path (W2): `_existing_run` ordinals 3, 4 and 5, by
# `(terminal_state, reason_code)`.
EXISTING_RUN_SEAL_TARGETS: Final[dict[str, tuple[str, str | None]]] = {
    "verify_sealed": ("SEALED", None),
    "verify_failed": ("FAILED", "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"),
    "interrupted": ("FAILED", "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"),
}


@pytest.mark.parametrize("seal", tuple(EXISTING_RUN_SEAL_TARGETS))
def test_a_failure_in_each_existing_run_seal_is_never_recoded_raised(
    seal: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HSEAL-03 (W2): a failure planted in an existing-run seal, before it writes, escapes
    `run()`; no seal carries SVC_RUN_RAISED_UNEXPECTEDLY and no terminal record is written.
    It asserts today's behaviour: these seals sit in a `try` that catches only
    `StoreRefusedError`."""
    store_root, repository_root = _case(tmp_path)
    roots = {"store_root": store_root, "repository_root": repository_root}
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=seal == "verify_sealed",
        terminal_state=None,
    )
    if seal == "verify_failed":
        store.publish_package(OTHER_PACKAGE_BYTES, run_id=run_id, **roots)
    target = EXISTING_RUN_SEAL_TARGETS[seal]
    original = entry._seal
    calls: list[tuple] = []

    def sealing(**keywords: object) -> dict:
        key = (keywords["terminal_state"], keywords["reason_code"])
        calls.append(key)
        if key == target:
            raise KeyError("planted seal failure")
        return original(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing)
    with pytest.raises(KeyError):
        _next(store_root, repository_root)
    monkeypatch.undo()
    assert calls.count(target) == 1, calls
    assert all(reason != "SVC_RUN_RAISED_UNEXPECTEDLY" for _state, reason in calls), calls
    assert [path for path in _files_under(store_root) if path.name == "terminal.json"] == []


def test_resume_raises_the_same_caller_errors_before_writing(tmp_path: Path) -> None:
    store_root, repository_root, run_id = _unconsumed(tmp_path, ("RECEIVED",))
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    with pytest.raises(TypeError):
        _next(store_root, repository_root, consumed_ids=set())
    assert _target_snapshot(store_root) == before
    with pytest.raises(ValueError):
        _next(store_root, repository_root, hayes_code_commit="x")
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes
    assert _sealed_state(store_root, repository_root, run_id)["names"] == ["0001-RECEIVED.json"]


def test_a_blocked_resume_is_final_and_its_duplicate_returns_30(tmp_path: Path) -> None:
    store_root, repository_root, _run_id = _unconsumed(tmp_path, ("RECEIVED",))
    sealed = _next(store_root, repository_root, hayes_code_commit=OTHER_HAYES_COMMIT)
    assert sealed["reason_code"] == "SVC_RESUME_INPUT_CHANGED", sealed
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    again = _next(store_root, repository_root, now=LATER_STILL)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["run_id"] == RUN_ID, again
    assert again["terminal_state"] == "BLOCKED", again
    assert again["reason_code"] == "SVC_RESUME_INPUT_CHANGED", again
    assert again["terminal_record_sha256"] == sealed["terminal_record_sha256"], again
    assert entry.exit_code_of(again) == 30
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes


# ---------------------------------------------------------------------------------------------
# CR44-01: no finish over an unmatched package (R44-25)
# ---------------------------------------------------------------------------------------------


def _unmatched(tmp_path: Path) -> tuple[Path, Path, str]:
    """A SEALED record citing the golden package's digest, a log at EVALUATING without its final
    event, and a `package.json` holding other bytes. The package is published first and the
    record `_residue` would write second, since a package into a terminal run is refused (D49-03,
    R49-01 F1); the store tree is the same."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=False,
        terminal_state=None,
    )
    store.publish_package(
        OTHER_PACKAGE_BYTES, run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    manifest_bytes, _events = store.read_run(
        run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    record = terminal.terminal_record_for(
        manifest=json.loads(manifest_bytes),
        manifest_sha256=hashlib.sha256(manifest_bytes).hexdigest(),
        terminal_state="SEALED",
        stopped_at=None,
        reason_code=None,
        cause_code=None,
        package=json.loads(PACKAGE_GOLDEN_PATH.read_bytes()),
        sealed_at_utc=NOW,
    )
    store.publish_terminal_record(
        chain.record_bytes(record),
        run_id=run_id,
        store_root=store_root,
        repository_root=repository_root,
    )
    return store_root, repository_root, run_id


def test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _unmatched(tmp_path)
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    names = _record_publishes(monkeypatch)
    refused = _next(store_root, repository_root)
    monkeypatch.undo()
    assert refused["submission"] == "RUN_EXISTS", refused
    assert refused["run_id"] == RUN_ID, refused
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert refused["package_sha256"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert names == []
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0006-EVALUATING.json"
    assert state["package"] == OTHER_PACKAGE_BYTES
    # A later call gives the same answer, and still writes nothing (D44-08).
    again = _next(store_root, repository_root, now=LATER_STILL)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["run_id"] == RUN_ID, again
    assert again["reason_code"] == "STORE_LOG_NOT_INTACT", again
    assert again["terminal_state"] is None, again
    assert again["package_sha256"] is None, again
    assert entry.exit_code_of(again) == 33
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes


def test_the_finish_digest_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def pre_fix(state: dict, event_bytes: bytes, event_name: str) -> bool:
        # The stand-in keeps the pre-D44-08 body, minus the D49-06 finding, so the leg still
        # shows the entry's own digest check is what refuses (R49-01 F3).
        findings = terminal.seal_problems(
            manifest_bytes=state["manifest_bytes"],
            events=(*state["events"], (event_name, event_bytes)),
            terminal_bytes=state["terminal"],
            package_bytes=state["package"],
        )
        content = terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH
        return tuple(code for code in findings if code != content) == ()

    # Refused.
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert entry.exit_code_of(refused) == 33
    # Disarmed: the pre-fix body finishes over the unmatched package, then reads not intact.
    monkeypatch.setattr(entry, "_finishable", pre_fix)
    store_root, repository_root, run_id = _unmatched(tmp_path)
    disarmed = _next(store_root, repository_root)
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert entry.exit_code_of(disarmed) == 0
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == "0007-SEALED.json"
    later = _next(store_root, repository_root, now=LATER_STILL)
    assert later["reason_code"] == "STORE_LOG_NOT_INTACT", later
    assert entry.exit_code_of(later) == 33
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, run_id = _unmatched(tmp_path)
    before = _target_snapshot(store_root)
    restored = _next(store_root, repository_root)
    assert restored["reason_code"] == "STORE_LOG_NOT_INTACT", restored
    assert entry.exit_code_of(restored) == 33
    assert _target_snapshot(store_root) == before


# ---------------------------------------------------------------------------------------------
# Gap closure 44-11: one seal predicate, ledger manifest binding, resume fixture refusal
# (R44-36, R44-33, R44-28)
# ---------------------------------------------------------------------------------------------


def _finishable_residue(tmp_path: Path) -> tuple[Path, Path, str]:
    """A golden SEALED record and package beside a log at EVALUATING without its final event."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state="SEALED",
    )
    return store_root, repository_root, run_id


def _misbound(
    tmp_path: Path, events: tuple[str, ...], *, terminal_state: str | None = None
) -> tuple[Path, Path, str]:
    """A run whose ledger record names it but binds another manifest's sha256 ("7" * 64).

    A SEALED residue also gets its final event citing the terminal record, at `NOW`, so it is a
    complete sealed run.
    """
    store_root, repository_root = _case(tmp_path)
    roots = {"store_root": store_root, "repository_root": repository_root}
    run_id = _residue(
        store_root,
        repository_root,
        events=events,
        ledger=None,
        package=terminal_state == "SEALED",
        terminal_state=terminal_state,
    )
    record = chain.consumption_record_for(
        authorization_id=AUTHORIZATION_ID,
        run_id=run_id,
        manifest_sha256="7" * 64,
        consumed_at_utc=NOW,
    )
    store.publish_consumption(
        chain.record_bytes(record), authorization_id=AUTHORIZATION_ID, **roots
    )
    if terminal_state == "SEALED":
        _package, terminal_bytes = store.read_sealed_files(run_id=run_id, **roots)
        store.append_event(
            run_id=run_id,
            entered_state="SEALED",
            entered_at_utc=NOW,
            terminal_record_sha256=hashlib.sha256(terminal_bytes).hexdigest(),
            **roots,
        )
    return store_root, repository_root, run_id


def test_finish_and_duplicate_share_one_seal_predicate(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Armed: the residue is finished, and its duplicate is answered from the stored files.
    store_root, repository_root, run_id = _finishable_residue(tmp_path)
    finished = _next(store_root, repository_root)
    assert finished["submission"] == "RUN_OPENED", finished
    assert finished["terminal_state"] == "SEALED", finished
    assert entry.exit_code_of(finished) == 0
    duplicate = _next(store_root, repository_root, now=LATER_STILL)
    assert duplicate["submission"] == "RUN_EXISTS", duplicate
    assert duplicate["terminal_state"] == "SEALED", duplicate
    assert entry.exit_code_of(duplicate) == 0
    # Disarmed: one rebinding of the shared predicate reaches the finish and the duplicate.
    monkeypatch.setattr(entry, "_sealed_consistent", lambda **_keywords: False, raising=False)
    fresh_store, fresh_repository, fresh_id = _finishable_residue(tmp_path)
    refused = _next(fresh_store, fresh_repository)
    assert refused["submission"] == "RUN_EXISTS", refused
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    names = _sealed_state(fresh_store, fresh_repository, fresh_id)["names"]
    assert "0007-SEALED.json" not in names
    again = _next(store_root, repository_root, now=LATER_STILL)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["reason_code"] == "STORE_LOG_NOT_INTACT", again
    assert again["terminal_state"] is None, again
    assert entry.exit_code_of(again) == 33
    # Restored.
    monkeypatch.undo()
    fresh_store, fresh_repository, fresh_id = _finishable_residue(tmp_path)
    restored = _next(fresh_store, fresh_repository)
    assert restored["terminal_state"] == "SEALED", restored
    assert entry.exit_code_of(restored) == 0
    names = _sealed_state(fresh_store, fresh_repository, fresh_id)["names"]
    assert names[-1] == "0007-SEALED.json"
    again = _next(store_root, repository_root, now=LATER_STILL)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["terminal_state"] == "SEALED", again
    assert entry.exit_code_of(again) == 0
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == "0007-SEALED.json"


def test_finishable_equals_the_post_append_seal_intact(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    verdicts: list[bool] = []
    intact: list[bool] = []
    for build in (_finishable_residue, _unmatched, _inconsistent):
        store_root, repository_root, run_id = build(tmp_path)
        assert run_id == RUN_ID
        original = entry._finishable

        def recording(
            state: dict, event_bytes: bytes, event_name: str, original: object = original
        ) -> bool:
            verdicts.append(original(state, event_bytes, event_name))
            return True

        monkeypatch.setattr(entry, "_finishable", recording)
        _next(store_root, repository_root)
        monkeypatch.undo()
        found = entry._on_disk_state(
            run_id=RUN_ID,
            authorization_id=AUTHORIZATION_ID,
            store_root=store_root,
            repository_root=repository_root,
        )
        intact.append(found["decision"]["seal_intact"])
        assert len(verdicts) == len(intact), build.__name__
        assert verdicts[-1] == intact[-1], build.__name__
    assert verdicts == [True, False, False]
    assert intact == [True, False, False]


def test_a_ledger_record_with_another_manifest_digest_is_not_intact(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for events, terminal_state in (
        (THROUGH["EVALUATING"], None),
        (THROUGH["AUTHORIZED"], None),
        (THROUGH["EVALUATING"], "SEALED"),
    ):
        leg = (events[-1], terminal_state)
        store_root, repository_root, run_id = _misbound(
            tmp_path, events, terminal_state=terminal_state
        )
        assert run_id == RUN_ID
        before = _target_snapshot(store_root)
        before_mtimes = _mtimes(store_root)
        ledger_before = _ledger(store_root)
        names = _record_publishes(monkeypatch)
        envelope = _next(store_root, repository_root)
        monkeypatch.undo()
        assert envelope["submission"] == "RUN_EXISTS", (leg, envelope)
        assert envelope["run_id"] == RUN_ID, (leg, envelope)
        assert envelope["reason_code"] == "STORE_LEDGER_NOT_INTACT", (leg, envelope)
        assert envelope["terminal_state"] is None, (leg, envelope)
        assert entry.exit_code_of(envelope) == 33, leg
        assert names == [], leg
        assert _target_snapshot(store_root) == before, leg
        assert _mtimes(store_root) == before_mtimes, leg
        assert _ledger(store_root) == ledger_before, leg


def test_the_ledger_manifest_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def pre_fix(ledger_bytes: bytes | None, *, run_id: str, manifest_bytes: bytes) -> str:
        if ledger_bytes is None:
            return "LEDGER_ABSENT"
        if chain.consumption_document(ledger_bytes)["run_id"] == run_id:
            return "LEDGER_THIS_RUN"
        return "LEDGER_OTHER_RUN"

    # Refused.
    store_root, repository_root, _run_id = _misbound(tmp_path, THROUGH["EVALUATING"])
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LEDGER_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    # Disarmed: the record is trusted as this run's own, and the run seals FAILED interrupted.
    monkeypatch.setattr(entry, "_ledger_class", pre_fix, raising=False)
    store_root, repository_root, run_id = _misbound(tmp_path, THROUGH["EVALUATING"])
    disarmed = _next(store_root, repository_root)
    assert disarmed["submission"] == "RUN_OPENED", disarmed
    assert disarmed["terminal_state"] == "FAILED", disarmed
    assert disarmed["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", disarmed
    assert entry.exit_code_of(disarmed) == 31
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == "0007-FAILED.json"
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, _run_id = _misbound(tmp_path, THROUGH["EVALUATING"])
    before = _target_snapshot(store_root)
    restored = _next(store_root, repository_root)
    assert restored["reason_code"] == "STORE_LEDGER_NOT_INTACT", restored
    assert restored["terminal_state"] is None, restored
    assert entry.exit_code_of(restored) == 33
    assert _target_snapshot(store_root) == before


def test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    empty = tmp_path / "fixture-empty"
    empty.mkdir()
    absent = tmp_path / "fixture-absent"
    not_an_object = tmp_path / "fixture-list"
    not_an_object.mkdir()
    (not_an_object / "manifest.json").write_bytes(b"[]\n")
    for fixture_directory in (empty, absent, not_an_object):
        leg = fixture_directory.name
        store_root, repository_root, run_id = _unconsumed(tmp_path, ("RECEIVED",))
        before = _target_snapshot(store_root)
        before_mtimes = _mtimes(store_root)
        names = _record_publishes(monkeypatch)
        envelope = _next(store_root, repository_root, fixture_directory=fixture_directory)
        monkeypatch.undo()
        assert envelope["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", (leg, envelope)
        assert envelope["submission"] is None, (leg, envelope)
        assert envelope["run_id"] is None, (leg, envelope)
        assert envelope["terminal_state"] is None, (leg, envelope)
        assert entry.exit_code_of(envelope) == 35, leg
        assert names == [], leg
        assert _target_snapshot(store_root) == before, leg
        assert _mtimes(store_root) == before_mtimes, leg
        state = _sealed_state(store_root, repository_root, run_id)
        assert state["names"] == ["0001-RECEIVED.json"], leg
        # The run was not burned: the clean fixture resumes it to its seal.
        resumed = _next(store_root, repository_root)
        assert resumed["submission"] == "RUN_OPENED", (leg, resumed)
        assert resumed["run_id"] == RUN_ID, (leg, resumed)
        assert resumed["terminal_state"] == "SEALED", (leg, resumed)
        assert entry.exit_code_of(resumed) == 0, leg


# ---------------------------------------------------------------------------------------------
# Gap closure 44-11: no uncoded escape from the rebuild path (R44-27)
# ---------------------------------------------------------------------------------------------


class _PlantedHalt(BaseException):
    """A test-only hard stop: not an `Exception`, so no handler of uncoded errors catches it."""


def _durable_package(tmp_path: Path) -> tuple[Path, Path, str]:
    """The golden package beside no terminal record, at EVALUATING with this run's ledger."""
    store_root, repository_root = _case(tmp_path)
    run_id = _residue(
        store_root,
        repository_root,
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state=None,
    )
    assert run_id == RUN_ID
    return store_root, repository_root, run_id


def _outcome(callable_: object, *arguments: object, **keywords: object) -> tuple:
    """`("raised", repr(exc))` for any `Exception` the call raises, else `("envelope", ...)`."""
    try:
        return ("envelope", callable_(*arguments, **keywords))
    except Exception as exc:  # noqa: BLE001 -- the escape is the observed outcome
        return ("raised", repr(exc))


def _raising(error: BaseException) -> object:
    def planted(**_arguments: object) -> object:
        raise error

    return planted


def _sealed_record_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    """Rebind the terminal record builder to raise ValueError for SEALED and delegate else."""
    original = terminal.terminal_record_for

    def refusing(**arguments: object) -> dict:
        if arguments["terminal_state"] == "SEALED":
            raise ValueError("planted SEALED record refusal")
        return original(**arguments)

    monkeypatch.setattr(terminal, "terminal_record_for", refusing)


def _assert_rebuild_error_sealed(
    monkeypatch: pytest.MonkeyPatch, outcome: tuple, store_root: Path, repository_root: Path
) -> None:
    assert outcome[0] == "envelope", outcome
    envelope = outcome[1]
    state = _sealed_state(store_root, repository_root, RUN_ID)
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()
    assert _checker(state) == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)
    before = _target_snapshot(store_root)
    before_mtimes = _mtimes(store_root)
    names = _record_publishes(monkeypatch)
    later = _next(store_root, repository_root, now=LATER_STILL)
    monkeypatch.undo()
    assert later["submission"] == "RUN_EXISTS", later
    assert later["run_id"] == RUN_ID, later
    assert later["reason_code"] == "STORE_LOG_NOT_INTACT", later
    assert later["terminal_state"] is None, later
    assert entry.exit_code_of(later) == 33
    assert names == []
    assert _target_snapshot(store_root) == before
    assert _mtimes(store_root) == before_mtimes


def test_an_uncoded_rebuild_error_is_sealed_not_raised(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for error in (
        KeyError("planted rebuild KeyError"),
        OSError("planted rebuild OSError"),
        TypeError("planted rebuild TypeError"),
        AttributeError("planted rebuild AttributeError"),
    ):
        store_root, repository_root, _run_id = _durable_package(tmp_path)
        monkeypatch.setattr(entry, "_rebuild_document", _raising(error))
        outcome = _outcome(_next, store_root, repository_root)
        monkeypatch.undo()
        _assert_rebuild_error_sealed(monkeypatch, outcome, store_root, repository_root)

    # The SEALED record build refuses: the pre-check catches it before any seal.
    store_root, repository_root, _run_id = _durable_package(tmp_path)
    _sealed_record_refused(monkeypatch)
    outcome = _outcome(_next, store_root, repository_root)
    monkeypatch.undo()
    _assert_rebuild_error_sealed(monkeypatch, outcome, store_root, repository_root)

    # A BaseException is never caught (R43-04, D44-16): it propagates and nothing is sealed.
    store_root, repository_root, run_id = _durable_package(tmp_path)
    monkeypatch.setattr(entry, "_rebuild_document", _raising(_PlantedHalt("planted halt")))
    with pytest.raises(_PlantedHalt):
        _next(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["terminal"] is None
    assert state["names"][-1] == "0006-EVALUATING.json"


def test_the_rebuild_error_guard_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def pre_fix(
        *,
        found: dict,
        manifest: dict,
        manifest_bytes: bytes,
        now: str,
        fixture_directory: object,
        applicability_records: object,
        repository_root: Path,
    ) -> object:
        try:
            rebuilt = entry._rebuild_document(
                fixture_directory=fixture_directory,
                applicability_records=applicability_records,
                repository_root=repository_root,
            )
        except fixture_run.FixtureRunRefusedError:
            return None
        bindings = rebuilt.get("bindings") if isinstance(rebuilt, dict) else None
        if (
            isinstance(bindings, dict)
            and chain.record_bytes(rebuilt) == found["package"]
            and bindings.get("fixture_corpus_sha256") == manifest["fixture_corpus_sha256"]
            and entry._bound_files_unchanged(repository_root)
            and entry._document_bindings_pinned(rebuilt)
        ):
            return rebuilt
        return None

    planted = _raising(KeyError("planted rebuild KeyError"))
    # Refused: the uncoded error seals FAILED interrupted.
    store_root, repository_root, _run_id = _durable_package(tmp_path)
    monkeypatch.setattr(entry, "_rebuild_document", planted)
    refused = _outcome(_next, store_root, repository_root)
    monkeypatch.undo()
    assert refused[0] == "envelope", refused
    assert refused[1]["terminal_state"] == "FAILED", refused
    assert refused[1]["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", refused
    assert entry.exit_code_of(refused[1]) == 31
    # Disarmed: the KeyError escapes run(), and the consumed run stays unsealed at every call.
    store_root, repository_root, run_id = _durable_package(tmp_path)
    monkeypatch.setattr(entry, "_rebuild_document", planted)
    monkeypatch.setattr(entry, "_verified_rebuild", pre_fix, raising=False)
    disarmed = _outcome(_next, store_root, repository_root)
    assert disarmed[0] == "raised", disarmed
    assert disarmed[1].startswith("KeyError("), disarmed
    assert _sealed_state(store_root, repository_root, run_id)["terminal"] is None
    again = _outcome(_next, store_root, repository_root, now=LATER_STILL)
    assert again[0] == "raised", again
    assert again[1].startswith("KeyError("), again
    assert _sealed_state(store_root, repository_root, run_id)["terminal"] is None
    # Restored.
    monkeypatch.undo()
    store_root, repository_root, _run_id = _durable_package(tmp_path)
    monkeypatch.setattr(entry, "_rebuild_document", planted)
    restored = _outcome(_next, store_root, repository_root)
    monkeypatch.undo()
    assert restored[0] == "envelope", restored
    assert restored[1]["terminal_state"] == "FAILED", restored
    assert restored[1]["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", restored
    assert entry.exit_code_of(restored[1]) == 31


# ---------------------------------------------------------------------------------------------
# WR2 / KWR-02: each seal check refuses alone (Q10, D53-06)
# ---------------------------------------------------------------------------------------------

_WR2_DIGEST_CLAUSE: Final[str] = 'record.get("package_sha256") == chain.sha256_hex(package)'


def _sealed_consistent_without_the_digest_check():
    """An exact copy of `_sealed_consistent` as the entry module's source file defines it, with
    the D44-08 digest clause (which must occur there exactly once) replaced by `True`, compiled
    into a copy of the entry module's namespace (the `_r44_113_helper_without` precedent). It is
    read from the file, so it tracks src rather than a hand-written stand-in (KWR-02, D53-06)."""
    import ast

    text = Path(entry.__file__).read_text(encoding="utf-8")
    [node] = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef) and node.name == "_sealed_consistent"
    ]
    source = ast.get_source_segment(text, node)
    assert source is not None
    assert source.count(_WR2_DIGEST_CLAUSE) == 1, _WR2_DIGEST_CLAUSE
    source = source.replace(_WR2_DIGEST_CLAUSE, "True")
    namespace = dict(vars(entry))
    exec(compile(source, "<wr2 copy>", "exec"), namespace)  # noqa: S102 -- KWR-02 copy
    return namespace["_sealed_consistent"]


def test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """KWR-02, Q10 "Keep both, prove each (Recommended)", D53-06 (tests only): with the Phase 49
    content check (`terminal._package_content_ok`) disarmed, the Phase 44 digest clause of
    `entry._sealed_consistent` still refuses the unmatched package. Leg (3) disarms both and the
    fixture seals, which proves the leg-(2) refusal came from the digest check, not a third."""
    # (1) Armed.
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )
    # (2) Content check disarmed only: the digest check refuses alone.
    monkeypatch.setattr(terminal, "_package_content_ok", lambda *_arguments: True)
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )
    # (3) Both disarmed: the fixture seals, exit 0.
    monkeypatch.setattr(entry, "_sealed_consistent", _sealed_consistent_without_the_digest_check())
    store_root, repository_root, run_id = _unmatched(tmp_path)
    sealed = _next(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED", sealed
    assert entry.exit_code_of(sealed) == 0
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == "0007-SEALED.json"
    # (4) Restored.
    monkeypatch.undo()
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )


def test_the_content_check_refuses_alone_with_the_entry_digest_check_disarmed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """KWR-02, Q10 "Keep both, prove each (Recommended)", D53-06 (tests only): with the Phase 44
    digest clause of `entry._sealed_consistent` disarmed (a copy derived from the src text), the
    Phase 49 content check (`terminal._package_content_ok`) still refuses the unmatched package.
    Leg (3) disarms both and the fixture seals, which proves the leg-(2) refusal came from the
    content check, not a third."""
    # (1) Armed.
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )
    # (2) Digest clause disarmed only: the content check refuses alone.
    monkeypatch.setattr(entry, "_sealed_consistent", _sealed_consistent_without_the_digest_check())
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )
    # (3) Both disarmed: the fixture seals, exit 0.
    monkeypatch.setattr(terminal, "_package_content_ok", lambda *_arguments: True)
    store_root, repository_root, run_id = _unmatched(tmp_path)
    sealed = _next(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED", sealed
    assert entry.exit_code_of(sealed) == 0
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == "0007-SEALED.json"
    # (4) Restored.
    monkeypatch.undo()
    store_root, repository_root, run_id = _unmatched(tmp_path)
    refused = _next(store_root, repository_root)
    assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", refused
    assert refused["terminal_state"] is None, refused
    assert entry.exit_code_of(refused) == 33
    assert _sealed_state(store_root, repository_root, run_id)["names"][-1] == (
        "0006-EVALUATING.json"
    )
