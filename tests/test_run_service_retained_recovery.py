"""D45-01, D45-04, D44-10: resume, rebuild and replay of a retained run run stage 2 over its set.

What this proves.
* An unconsumed retained run resumed with a changed set, or with no set, seals BLOCKED
  `SVC_RESUME_INPUT_CHANGED` with cause `RETAINED_SET_SHA256` and zero acquisitions; with the same
  set it seals SEALED (T-45-27).
* A retained run whose terminal publish was refused once leaves a package; the next invocation with
  the same set seals SEALED through VERIFY_PACKAGE_THEN_SEAL with one uncounted rebuild and zero
  acquisitions; with no set or another set it refuses at exit 35
  `SVC_FIXTURE_MANIFEST_UNREADABLE` and leaves the run open (T-45-28, D48-05, R48-01).
* `replay` of a sealed retained run needs its own set: with it the result is `()`, with no set,
  another set or a tampered set it is `("REPLAY_CORPUS_MISMATCH",)` (T-45-29). A FAILED retained
  run needs its bound set too and binds the stored cause (R45-05).
* `test_the_retained_rebuild_compare_is_load_bearing`, `test_resume_retained_digest_is_load_bearing`
  and `test_replay_retained_matches_is_load_bearing` (S10): each shows refused, then disarmed on a
  second `pytest.MonkeyPatch()`, then restored in `finally`. No tracked file is edited to disarm
  anything.

What this does not prove. It does not prove the seal-time check
(`test_run_service_retained_seal.py`), the acceptance check or the swap
(`test_run_service_retained_entry.py`).
The corpus under every set is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30
synthetic corpus (its own `$comment`: authored for fixture use only, never a live capture). The
origin label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_recovery.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from test_run_service_entry import _case, _files_under, _run
from test_run_service_replay import _replay
from test_run_service_resume import _next
from test_run_service_retained_entry import (
    _append_byte_to_materialised,
    _stored,
    _wrapped_acquisition,
)

import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_retained as retained

SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
RETAINED_PACKAGE_SHA256: Final[str] = (
    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
)
SET_DRIFT: Final[str] = "RETAINED_SET_SHA256"
RESUME_CHANGED: Final[str] = "SVC_RESUME_INPUT_CHANGED"
INTERRUPTED: Final[str] = "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"
CORPUS_MISMATCH: Final[tuple[str, ...]] = ("REPLAY_CORPUS_MISMATCH",)


def _set(tmp_path: Path, name: str) -> Path:
    return stage1.build_retained_set(tmp_path / name)["root"]


def _other_set(tmp_path: Path, name: str) -> Path:
    """A different but internally valid set: the S042 slot stays FIXTURE_SUPPLIED."""
    shrink = pytest.MonkeyPatch()
    try:
        shrink.setattr(stage1, "BINDINGS", stage1.BINDINGS[:2])
        return _set(tmp_path, name)
    finally:
        shrink.undo()


def _counted(patch: pytest.MonkeyPatch, counts: dict[str, int]) -> None:
    for name in ("_acquire_document", "_rebuild_document"):
        counts[name] = 0
        original = getattr(entry, name)

        def counting(*, _name: str = name, _original=original, **arguments: object) -> object:
            counts[_name] += 1
            return _original(**arguments)

        patch.setattr(entry, name, counting)


def _unconsumed(tmp_path: Path, root: Path) -> tuple[Path, Path]:
    """A retained run accepted (manifest bound, accept events), stopped before the ledger."""
    store_root, repository_root = _case(tmp_path)
    stop = pytest.MonkeyPatch()
    try:
        stop.setattr(entry, "_run_opened", lambda **_keywords: {})
        _run(store_root, repository_root, retained_set_directory=root)
    finally:
        stop.undo()
    return store_root, repository_root


def _interrupted_after_package(tmp_path: Path, root: Path) -> tuple[Path, Path]:
    """A retained run with its package published and its terminal publish refused once."""

    def refusing(*_arguments: object, **_keywords: object) -> None:
        raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")

    store_root, repository_root = _case(tmp_path)
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(store, "publish_terminal_record", refusing)
        crashed = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert crashed["reason_code"] == "STORE_WRITE_FAILED", crashed
    assert crashed["terminal_state"] is None, crashed
    return store_root, repository_root


def _resumed(tmp_path: Path, root: Path, **overrides: object) -> tuple[dict, dict[str, int]]:
    store_root, repository_root = _unconsumed(tmp_path, root)
    counts: dict[str, int] = {}
    patch = pytest.MonkeyPatch()
    try:
        _counted(patch, counts)
        envelope = _next(store_root, repository_root, **overrides)
    finally:
        patch.undo()
    envelope["_roots"] = (store_root, repository_root)
    return envelope, counts


def _assert_blocked_on_the_set(envelope: dict, counts: dict[str, int]) -> None:
    assert envelope["terminal_state"] == "BLOCKED", envelope
    assert envelope["reason_code"] == RESUME_CHANGED, envelope
    store_root, repository_root = envelope["_roots"]
    record = _stored_terminal(envelope, store_root, repository_root)
    assert record["cause_code"] == SET_DRIFT, record
    assert counts["_acquire_document"] == 0, counts


def _stored_terminal(envelope: dict, store_root: Path, repository_root: Path) -> dict:
    roots = {"store_root": store_root, "repository_root": repository_root}
    _package, terminal_bytes = store.read_sealed_files(run_id=envelope["run_id"], **roots)
    return json.loads(terminal_bytes)


def test_drift_names_the_retained_set_digest(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    changed = _other_set(tmp_path, "changed")
    assert changed != root
    envelope, counts = _resumed(tmp_path, root, retained_set_directory=changed)
    _assert_blocked_on_the_set(envelope, counts)
    envelope, counts = _resumed(tmp_path, root)
    _assert_blocked_on_the_set(envelope, counts)
    envelope, counts = _resumed(tmp_path, root, retained_set_directory=root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["package_sha256"] == RETAINED_PACKAGE_SHA256
    assert counts["_acquire_document"] == 1, counts


def test_a_retained_run_rebuilds_through_the_uncounted_seam(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    store_root, repository_root = _interrupted_after_package(tmp_path, root)
    counts: dict[str, int] = {}
    patch = pytest.MonkeyPatch()
    try:
        _counted(patch, counts)
        envelope = _next(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["package_sha256"] == RETAINED_PACKAGE_SHA256
    assert counts == {"_acquire_document": 0, "_rebuild_document": 1}
    manifest, _package, _terminal = _stored(envelope, store_root, repository_root)
    assert manifest["retained_set_sha256"] == SET_SHA256

    store_root, repository_root = _interrupted_after_package(tmp_path, root)
    counts = {}
    patch = pytest.MonkeyPatch()
    try:
        _counted(patch, counts)
        envelope = _next(store_root, repository_root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] is None, envelope
    assert envelope["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", envelope
    assert entry.exit_code_of(envelope) == 35
    assert counts["_acquire_document"] == 0, counts


def test_verify_with_another_retained_set_refuses_and_leaves_the_run_open(tmp_path: Path) -> None:
    """D48-05, R48-01: a retained run's VERIFY over another set refuses at 35 with nothing
    rebuilt or written, and the run stays open for the bound set, which seals it."""
    root = _set(tmp_path, "set")
    other = _other_set(tmp_path, "other")
    assert retained.retained_set_sha256(root) == SET_SHA256
    assert retained.retained_set_sha256(other) != SET_SHA256
    store_root, repository_root = _interrupted_after_package(tmp_path, root)
    counts: dict[str, int] = {}
    patch = pytest.MonkeyPatch()
    try:
        _counted(patch, counts)
        envelope = _next(store_root, repository_root, retained_set_directory=other)
    finally:
        patch.undo()
    assert envelope["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", envelope
    assert entry.exit_code_of(envelope) == 35
    assert envelope["terminal_state"] is None, envelope
    assert counts == {"_acquire_document": 0, "_rebuild_document": 0}
    assert not [path for path in _files_under(store_root) if path.name == "terminal.json"]
    envelope = _next(store_root, repository_root, retained_set_directory=root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["package_sha256"] == RETAINED_PACKAGE_SHA256


def test_replay_of_a_retained_run_needs_its_retained_set(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    other = _other_set(tmp_path, "other")
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    assert envelope["terminal_state"] == "SEALED", envelope
    run_id = envelope["run_id"]
    assert _replay(store_root, repository_root, run_id, retained_set_directory=root) == ()
    assert _replay(store_root, repository_root, run_id) == CORPUS_MISMATCH
    assert _replay(store_root, repository_root, run_id, retained_set_directory=other) == (
        CORPUS_MISMATCH
    )
    tampered = _set(tmp_path, "tampered")
    _append_byte_to_materialised(tampered)()
    assert _replay(store_root, repository_root, run_id, retained_set_directory=tampered) == (
        CORPUS_MISMATCH
    )


def test_the_retained_rebuild_compare_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")

    def verify_case() -> dict:
        store_root, repository_root = _interrupted_after_package(tmp_path, root)
        return _next(store_root, repository_root, retained_set_directory=root)

    assert verify_case()["terminal_state"] == "SEALED"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(
            entry,
            "_expected_package_corpus",
            lambda manifest, _d: manifest["fixture_corpus_sha256"],
        )
        disarmed = verify_case()
    finally:
        disarm.undo()
    assert disarmed["terminal_state"] == "FAILED", disarmed
    assert disarmed["reason_code"] == INTERRUPTED, disarmed
    assert verify_case()["terminal_state"] == "SEALED"


def test_resume_retained_digest_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    changed = _other_set(tmp_path, "changed")
    envelope, counts = _resumed(tmp_path, root, retained_set_directory=changed)
    _assert_blocked_on_the_set(envelope, counts)
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_resume_retained_digest", lambda _directory: SET_SHA256)
        disarmed, _counts = _resumed(tmp_path, root, retained_set_directory=changed)
    finally:
        disarm.undo()
    cause = None
    if disarmed["terminal_state"] == "BLOCKED":
        store_root, repository_root = disarmed["_roots"]
        cause = _stored_terminal(disarmed, store_root, repository_root)["cause_code"]
    assert cause != SET_DRIFT, disarmed
    envelope, counts = _resumed(tmp_path, root, retained_set_directory=changed)
    _assert_blocked_on_the_set(envelope, counts)


def test_replay_retained_matches_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    other = _other_set(tmp_path, "other")
    store_root, repository_root = _case(tmp_path)
    run_id = _run(store_root, repository_root, retained_set_directory=root)["run_id"]
    found = _replay(store_root, repository_root, run_id, retained_set_directory=other)
    assert found == CORPUS_MISMATCH
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_replay_retained_matches", lambda *_a, **_k: True)
        disarmed = _replay(store_root, repository_root, run_id, retained_set_directory=other)
    finally:
        disarm.undo()
    assert "REPLAY_CORPUS_MISMATCH" not in disarmed, disarmed
    restored = _replay(store_root, repository_root, run_id, retained_set_directory=other)
    assert restored == CORPUS_MISMATCH


def test_replay_of_a_failed_retained_run_keeps_its_bound_cause(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    store_root, repository_root = _case(tmp_path)
    patch = pytest.MonkeyPatch()
    try:
        _wrapped_acquisition(patch, before=_append_byte_to_materialised(root))
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "FAILED", envelope
    record = _stored_terminal(envelope, store_root, repository_root)
    assert record["cause_code"] == "RETAINED_MATERIALISED_MANIFEST_DIFFERS", record
    run_id = envelope["run_id"]
    assert _replay(store_root, repository_root, run_id, retained_set_directory=root) == (
        CORPUS_MISMATCH
    )
    fresh = _set(tmp_path, "fresh")
    assert _replay(store_root, repository_root, run_id, retained_set_directory=fresh) == ()
