"""Phase 44 plan 04, SC2 / IDEM-02: a duplicate returns the existing record and creates nothing.

What this proves.
* D44-05: once a request passes stage 1, a run already on disk is answered before the fixture is
  read, the applicability records are checked, the authorization is evaluated or anything is
  submitted: an expired instant, a consumed id, mis-cited records and an empty fixture directory
  all give the duplicate, with no journal entry. A request refused at stage 1 is journaled with no
  probe.
* D44-06: the supplied authorization is never read: None, another id and `{}` give the same answer.
* D44-07: the duplicate of a SEALED, BLOCKED or FAILED run carries the stored `run_id`,
  `terminal_state`, `terminal_record_sha256` and `package_sha256` under `RUN_EXISTS`, with the
  original exit 0, 30 or 31.
* SC2 / IDEM-02: the store is byte-identical (bytes and every file's mtime) after a duplicate, no
  exclusive publish is attempted, nothing is acquired or read from the fixture, and no second
  ledger record exists.
* D44-08: a run whose chain, seal, cited package digest or manifest has been tampered with is
  `STORE_LOG_NOT_INTACT`, exit 33, writing nothing; restoring the bytes restores the duplicate.
* The duplicate check is load-bearing (disarmed in memory through the `monkeypatch` fixture
  parameter, then restored), and R44-14 change 1 holds: in the library `run`, a refused store root
  answers 33 before a 34 or 35 refusal of the same call.

What this does not prove. Resume and recovery of runs that are not sealed (D44-09..D44-14) are
proved in `tests/test_run_service_resume.py`; every existing run driven here is sealed.

Every store is a directory under `tmp_path`; tamper plants write only into that store. Expected
codes, tokens and digests are spelled out literally.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_duplicate.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import (
    _case,
    _files_under,
    _first_call_then,
    _mismatch_manifest,
    _planted_unusable_corpus,
    _records,
    _run,
)
from test_run_service_store import _target_snapshot

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_request as request_contract

# kind: (terminal_state, reason_code, exit)
STATES: dict[str, tuple[str, str | None, int]] = {
    "sealed": ("SEALED", None, 0),
    "blocked": ("BLOCKED", "SVC_FIXTURE_CORPUS_MISMATCH", 30),
    "failed_unusable": ("FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED", 31),
    "failed_raised": ("FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY", 31),
}


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _drive_state(kind: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple:
    """A fresh store holding one run sealed in `kind`; every rebinding is undone here."""
    store_root, repository_root = _case(tmp_path)
    overrides: dict = {}
    if kind == "blocked":
        _first_call_then(monkeypatch, _mismatch_manifest)
    elif kind == "failed_unusable":
        overrides["fixture_directory"] = _planted_unusable_corpus(tmp_path)
    elif kind == "failed_raised":

        def raising(**_arguments: object) -> dict:
            raise KeyError("planted uncoded error")

        monkeypatch.setattr(fixture_run, "build_document", raising)
    else:
        assert kind == "sealed", kind
    envelope = _run(store_root, repository_root, **overrides)
    monkeypatch.undo()
    terminal_state, reason_code, _exit = STATES[kind]
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert (envelope["terminal_state"], envelope["reason_code"]) == (
        terminal_state,
        reason_code,
    ), envelope
    return store_root, repository_root, envelope


def _store_state(store_root: Path) -> tuple:
    """Every path's bytes (links never followed) plus every file's `st_mtime_ns`."""
    times = [
        (path.relative_to(store_root).as_posix(), path.stat().st_mtime_ns)
        for path in _files_under(store_root)
    ]
    return _target_snapshot(store_root), times


def _miscited() -> dict:
    records = _records()
    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
    return records


def _empty_directory(tmp_path: Path, name: str) -> Path:
    directory = tmp_path / name
    directory.mkdir()
    return directory


def _flip_one_byte(path: Path) -> bytes:
    """Change exactly one byte in the middle of `path`; returns the original bytes."""
    original = path.read_bytes()
    middle = len(original) // 2
    replacement = b"0" if original[middle : middle + 1] != b"0" else b"1"
    path.write_bytes(original[:middle] + replacement + original[middle + 1 :])
    assert len(path.read_bytes()) == len(original)
    return original


def _rewrite_non_canonically(path: Path) -> bytes:
    """Re-write a JSON record compactly (same content, not canonical); returns the original."""
    original = path.read_bytes()
    compact = json.dumps(json.loads(original), sort_keys=True).encode("utf-8") + b"\n"
    assert compact != original
    path.write_bytes(compact)
    return original


def _record_publishes(monkeypatch: pytest.MonkeyPatch) -> list:
    """Rebind the store's one exclusive-publish primitive to a recorder that delegates."""
    calls: list = []
    original = store._publish_exclusive

    def recording(data: bytes, *, record_path: Path) -> None:
        calls.append(record_path.name)
        original(data, record_path=record_path)

    monkeypatch.setattr(store, "_publish_exclusive", recording)
    return calls


def _assert_duplicate(envelope: dict, run_id: str, exit_code: int) -> None:
    assert envelope["submission"] == "RUN_EXISTS", envelope
    assert envelope["run_id"] == run_id, envelope
    assert envelope["journal_entry"] is None, envelope
    assert entry.exit_code_of(envelope) == exit_code, envelope


# ---------------------------------------------------------------------------------------------
# D44-07: the duplicate carries the stored outcome
# ---------------------------------------------------------------------------------------------


def test_a_duplicate_of_a_sealed_run_returns_the_existing_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    run_id = first["run_id"]
    run_directory = store_root / "runs" / run_id
    terminal_bytes = (run_directory / "terminal.json").read_bytes()
    package_bytes = (run_directory / "package.json").read_bytes()
    stored = json.loads(terminal_bytes)
    duplicate = _run(store_root, repository_root)
    _assert_duplicate(duplicate, run_id, 0)
    assert duplicate["terminal_state"] == stored["terminal_state"] == "SEALED"
    assert duplicate["reason_code"] is None
    assert duplicate["terminal_record_sha256"] == hashlib.sha256(terminal_bytes).hexdigest()
    assert duplicate["terminal_record_sha256"] == (
        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
    )
    assert duplicate["package_sha256"] == hashlib.sha256(package_bytes).hexdigest()
    assert duplicate["package_sha256"] == stored["package_sha256"]
    assert duplicate["package_sha256"] == (
        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
    )
    assert duplicate["record_kind"] == "RUN_SERVICE_RESULT_ENVELOPE"


def test_a_duplicate_of_a_blocked_or_failed_run_returns_its_original_exit(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    legs = (
        ("blocked", "BLOCKED", "SVC_FIXTURE_CORPUS_MISMATCH", 30),
        ("failed_unusable", "FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED", 31),
        ("failed_raised", "FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY", 31),
    )
    for kind, terminal_state, reason_code, exit_code in legs:
        store_root, repository_root, first = _drive_state(kind, tmp_path, monkeypatch)
        run_id = first["run_id"]
        terminal_bytes = (store_root / "runs" / run_id / "terminal.json").read_bytes()
        stored = json.loads(terminal_bytes)
        duplicate = _run(store_root, repository_root)
        _assert_duplicate(duplicate, run_id, exit_code)
        assert duplicate["terminal_state"] == stored["terminal_state"] == terminal_state, kind
        assert duplicate["reason_code"] == stored["reason_code"] == reason_code, kind
        assert duplicate["terminal_record_sha256"] == hashlib.sha256(terminal_bytes).hexdigest()
        assert duplicate["terminal_record_sha256"] == first["terminal_record_sha256"], kind
        assert duplicate["package_sha256"] is None, kind


# ---------------------------------------------------------------------------------------------
# SC2 / IDEM-02: nothing is written, acquired, read from the fixture or consumed again
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("kind", ["sealed", "blocked", "failed_unusable"])
def test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing(
    kind: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state(kind, tmp_path, monkeypatch)
    before = _store_state(store_root)
    consumed_before = sorted(
        path.name for path in (store_root / "consumed").glob("*") if path.is_file()
    )
    publishes = _record_publishes(monkeypatch)
    counted = {"_acquire_document": 0, "_fixture_manifest": 0}
    for name in counted:
        original = getattr(entry, name)

        def counting(*arguments: object, _name: str = name, _original=original, **keywords):
            counted[_name] += 1
            return _original(*arguments, **keywords)

        monkeypatch.setattr(entry, name, counting)
    duplicate = _run(store_root, repository_root)
    monkeypatch.undo()
    _assert_duplicate(duplicate, first["run_id"], STATES[kind][2])
    assert _store_state(store_root) == before, kind
    assert publishes == [], kind
    assert counted == {"_acquire_document": 0, "_fixture_manifest": 0}, kind
    if kind == "blocked":
        assert consumed_before == []
        assert not (store_root / "consumed").exists()
    else:
        assert consumed_before == ["RSA-PHASE41-TEST-01.json"]
    assert sorted(path.name for path in (store_root / "runs").iterdir()) == [first["run_id"]]
    assert not (store_root / "journal").exists()


# ---------------------------------------------------------------------------------------------
# D44-08: a tampered run is refused, exit 33, and nothing is written
# ---------------------------------------------------------------------------------------------


def test_a_duplicate_of_a_tampered_run_is_refused_with_exit_33(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    run_id = first["run_id"]
    run_directory = store_root / "runs" / run_id
    plants = (
        ("chain", run_directory / "events" / "0004-CONSUMED.json", _flip_one_byte),
        ("seal", run_directory / "terminal.json", _flip_one_byte),
        ("package", run_directory / "package.json", _flip_one_byte),
        ("manifest", run_directory / "manifest.json", _rewrite_non_canonically),
    )
    for name, path, plant in plants:
        original = plant(path)
        planted = _target_snapshot(store_root)
        publishes = _record_publishes(monkeypatch)
        refused = _run(store_root, repository_root)
        monkeypatch.undo()
        assert refused["submission"] == "RUN_EXISTS", (name, refused)
        assert refused["run_id"] == run_id, (name, refused)
        assert refused["reason_code"] == "STORE_LOG_NOT_INTACT", (name, refused)
        assert refused["terminal_state"] is None, (name, refused)
        assert entry.exit_code_of(refused) == 33, name
        assert _target_snapshot(store_root) == planted, name
        assert publishes == [], name
        path.write_bytes(original)
        restored = _run(store_root, repository_root)
        _assert_duplicate(restored, run_id, 0)
        assert restored["terminal_state"] == "SEALED", name


# ---------------------------------------------------------------------------------------------
# D44-05 and D44-06: the probe runs first and never reads the authorization
# ---------------------------------------------------------------------------------------------


def test_the_duplicate_check_runs_before_evaluation(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    legs = (
        ("expired", {"now": "2026-11-02T00:00:00Z"}),
        ("consumed", {"consumed_ids": frozenset({"RSA-PHASE41-TEST-01"})}),
        ("miscited", {"applicability_records": _miscited()}),
        ("empty_fixture", {"fixture_directory": _empty_directory(tmp_path, "empty_fixture")}),
    )
    for name, overrides in legs:
        before = _target_snapshot(store_root)
        duplicate = _run(store_root, repository_root, **overrides)
        _assert_duplicate(duplicate, first["run_id"], 0)
        assert duplicate["terminal_state"] == "SEALED", name
        assert not (store_root / "journal").exists(), name
        assert _target_snapshot(store_root) == before, name


def test_a_duplicate_ignores_the_supplied_authorization(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    other = copy.deepcopy(VALID_AUTHORIZATION)
    other["authorization_id"] = "RSA-PHASE44-OTHER-01"
    for authorization in (None, other, {}):
        before = _target_snapshot(store_root)
        duplicate = _run(store_root, repository_root, authorization=authorization)
        _assert_duplicate(duplicate, first["run_id"], 0)
        assert duplicate["terminal_record_sha256"] == first["terminal_record_sha256"]
        assert _target_snapshot(store_root) == before


def test_a_reordered_request_is_a_duplicate_of_its_sealed_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    reordered = copy.deepcopy(VALID_REQUEST)
    reordered["control_ids"] = list(reversed(reordered["control_ids"]))
    assert reordered["control_ids"] != VALID_REQUEST["control_ids"]
    assert request_contract.run_id_for(reordered) == first["run_id"]
    duplicate = _run(store_root, repository_root, request=reordered)
    _assert_duplicate(duplicate, first["run_id"], 0)
    assert duplicate["terminal_state"] == "SEALED"


def test_a_request_refused_at_stage_one_is_journaled_without_a_probe(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    probes: list = []
    original = entry._on_disk_state

    def recording(**keywords: object) -> dict | None:
        probes.append(keywords["run_id"])
        return original(**keywords)

    monkeypatch.setattr(entry, "_on_disk_state", recording)
    store_root, repository_root = _case(tmp_path)
    journaled = _run(store_root, repository_root, request=42)
    assert journaled["submission"] == "REQUEST_JOURNALED", journaled
    assert journaled["reason_code"] == "SVC_REQUEST_NOT_AN_OBJECT", journaled
    assert entry.exit_code_of(journaled) == 32
    assert probes == []
    # Control: a stage-1-valid request reaches the probe once, and the recorder sees it.
    sealed = _run(store_root, repository_root)
    monkeypatch.undo()
    assert sealed["terminal_state"] == "SEALED", sealed
    assert probes == [sealed["run_id"]]


def test_the_duplicate_path_calls_no_store_writer(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)

    def forbidden(*_arguments: object, **_keywords: object) -> None:
        raise AssertionError("a store writer was called on the duplicate path")

    for name in (
        "submit_request",
        "append_event",
        "publish_package",
        "publish_terminal_record",
        "publish_consumption",
    ):
        monkeypatch.setattr(store, name, forbidden)
    duplicate = _run(store_root, repository_root)
    monkeypatch.undo()
    _assert_duplicate(duplicate, first["run_id"], 0)
    assert duplicate["terminal_state"] == "SEALED"


def test_the_duplicate_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, first = _drive_state("sealed", tmp_path, monkeypatch)
    before = _target_snapshot(store_root)
    armed = _run(store_root, repository_root)
    _assert_duplicate(armed, first["run_id"], 0)
    monkeypatch.setattr(entry, "_existing_run", lambda *_arguments, **_keywords: None)
    # R48-07 (F5-style, D48-06): a stale ledger read for this one call, so the stale set still
    # reaches the store's manifest refusal.
    stale = pytest.MonkeyPatch()
    try:
        stale.setattr(store, "read_consumed_ids", lambda **_keywords: frozenset())
        disarmed = _run(store_root, repository_root)
    finally:
        stale.undo()
    monkeypatch.undo()
    assert disarmed["reason_code"] == "STORE_RECORD_EXISTS", disarmed
    assert disarmed["submission"] is None, disarmed
    assert entry.exit_code_of(disarmed) == 33
    assert _target_snapshot(store_root) == before
    restored = _run(store_root, repository_root)
    _assert_duplicate(restored, first["run_id"], 0)
    assert _target_snapshot(store_root) == before


# ---------------------------------------------------------------------------------------------
# R44-14, change 1: the probe reads the store root first
# ---------------------------------------------------------------------------------------------


def test_a_refused_store_root_answers_33_before_a_34_or_35_refusal(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    absent = tmp_path / "absent_store_root"
    empty_fixture = _empty_directory(tmp_path, "empty_fixture")
    legs = (
        ({"applicability_records": _miscited()}, 34, "SVC_APPLICABILITY_NOT_BOUND"),
        ({"fixture_directory": empty_fixture}, 35, "SVC_FIXTURE_MANIFEST_UNREADABLE"),
    )
    for overrides, fresh_exit, fresh_code in legs:
        refused = _run(absent, repository_root, **overrides)
        assert refused["reason_code"] == "STORE_ROOT_ABSENT", refused
        assert refused["submission"] is None and refused["run_id"] is None, refused
        assert entry.exit_code_of(refused) == 33
        assert not absent.exists()
        control = _run(store_root, repository_root, **overrides)
        assert control["reason_code"] == fresh_code, control
        assert entry.exit_code_of(control) == fresh_exit
        assert _files_under(store_root) == []
