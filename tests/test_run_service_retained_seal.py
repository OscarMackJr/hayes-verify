"""D45-03 (SC3): the seal never emits an inner document without its outer record.

What this proves.
* A retained-derived package sealed under a manifest that binds no retained set is refused: the run
  seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with cause `RETAINED_OUTER_RECORD_ABSENT`, the
  envelope carries no package digest and the terminal record holds none (T-45-24).
* A package whose corpus binding is not the retained index's is refused the same way, with cause
  `RETAINED_SET_BINDING_DIFFERS` (T-45-25).
* The designed residue: the refusal leaves a package beside a FAILED record, and the next
  invocation answers `STORE_LOG_NOT_INTACT` (exit 33), never SEALED, writing nothing (T-45-31).
* A clean fixture-only run still seals SEALED with the 45-01 terminal digest.
* `test_the_outer_record_check_is_load_bearing` (S10): refused, then disarmed on a second
  `pytest.MonkeyPatch()` (the same run seals SEALED), then restored in `finally`. No tracked file
  is edited to disarm anything.

What this does not prove. It does not prove the rebuild, the replay or the resume of a retained
run (`test_run_service_retained_recovery.py`), nor the acceptance check
(`test_run_service_retained_entry.py`).
The corpus under every set is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30
synthetic corpus (its own `$comment`: authored for fixture use only, never a live capture). The
origin label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_seal.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_entry import _case, _files_under, _records, _run

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain

RETAINED_PACKAGE_SHA256: Final[str] = (
    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
)
BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
FIXTURE_ONLY_TERMINAL_SHA256: Final[str] = (
    "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
)
ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
OUTER_ABSENT: Final[str] = "RETAINED_OUTER_RECORD_ABSENT"
BINDING_DIFFERS: Final[str] = "RETAINED_SET_BINDING_DIFFERS"
NOT_INTACT: Final[str] = "STORE_LOG_NOT_INTACT"


def _set(tmp_path: Path) -> Path:
    return stage1.build_retained_set(tmp_path / "set")["root"]


def _built(directory: Path, repository_root: Path) -> dict:
    return fixture_run.build_document(
        fixture_directory=directory,
        applicability_records=_records(),
        repository_root=repository_root,
    )


def _acquiring(patch: pytest.MonkeyPatch, document: dict) -> None:
    """Rebind the counted seam to one that returns `document`, whatever it is given."""
    patch.setattr(entry, "_acquire_document", lambda **_arguments: document)


def _terminal_of(envelope: dict, store_root: Path, repository_root: Path) -> dict:
    roots = {"store_root": store_root, "repository_root": repository_root}
    _package, terminal_bytes = store.read_sealed_files(run_id=envelope["run_id"], **roots)
    return json.loads(terminal_bytes)


def _assert_refused(envelope: dict, store_root: Path, repository_root: Path, cause: str) -> None:
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == ASSEMBLY_REFUSED, envelope
    assert envelope["package_sha256"] is None, envelope
    terminal = _terminal_of(envelope, store_root, repository_root)
    assert terminal["cause_code"] == cause, terminal
    assert terminal["package_sha256"] is None, terminal


def _outer_record_absent_run(tmp_path: Path, patch: pytest.MonkeyPatch) -> tuple:
    """A fixture-only run whose acquisition returns the retained-derived package."""
    root = _set(tmp_path)
    store_root, repository_root = _case(tmp_path)
    derived = _built(root / "materialised", repository_root)
    assert chain.sha256_hex(chain.record_bytes(derived)) == RETAINED_PACKAGE_SHA256
    _acquiring(patch, derived)
    return store_root, repository_root, _run(store_root, repository_root)


def test_an_inner_document_without_the_outer_record_is_refused(tmp_path: Path) -> None:
    patch = pytest.MonkeyPatch()
    try:
        store_root, repository_root, envelope = _outer_record_absent_run(tmp_path, patch)
    finally:
        patch.undo()
    _assert_refused(envelope, store_root, repository_root, OUTER_ABSENT)


def test_the_outer_record_check_is_load_bearing(tmp_path: Path) -> None:
    patch = pytest.MonkeyPatch()
    try:
        store_root, repository_root, envelope = _outer_record_absent_run(tmp_path, patch)
    finally:
        patch.undo()
    _assert_refused(envelope, store_root, repository_root, OUTER_ABSENT)

    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_retained_package_problem", lambda *_a, **_k: None)
        # A distinct tmp subdirectory so the second run opens its own store.
        _s, _r, disarmed = _outer_record_absent_run(tmp_path / "disarmed", disarm)
    finally:
        disarm.undo()
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert disarmed["package_sha256"] == RETAINED_PACKAGE_SHA256

    again = pytest.MonkeyPatch()
    try:
        store_root, repository_root, restored = _outer_record_absent_run(
            tmp_path / "restored", again
        )
    finally:
        again.undo()
    _assert_refused(restored, store_root, repository_root, OUTER_ABSENT)


def test_a_package_whose_retained_binding_differs_is_failed(tmp_path: Path) -> None:
    root = _set(tmp_path)
    store_root, repository_root = _case(tmp_path)
    clean = _built(CLEAN_DIRECTORY, repository_root)
    assert chain.sha256_hex(chain.record_bytes(clean)) == BASE_PACKAGE_SHA256
    patch = pytest.MonkeyPatch()
    try:
        _acquiring(patch, clean)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    _assert_refused(envelope, store_root, repository_root, BINDING_DIFFERS)


def test_the_next_invocation_after_an_outer_record_refusal_is_not_intact(tmp_path: Path) -> None:
    patch = pytest.MonkeyPatch()
    try:
        store_root, repository_root, first = _outer_record_absent_run(tmp_path, patch)
    finally:
        patch.undo()
    _assert_refused(first, store_root, repository_root, OUTER_ABSENT)
    before = [(p.relative_to(store_root), p.read_bytes()) for p in _files_under(store_root)]
    second = _run(store_root, repository_root)
    after = [(p.relative_to(store_root), p.read_bytes()) for p in _files_under(store_root)]
    assert second["submission"] == "RUN_EXISTS", second
    assert second["reason_code"] == NOT_INTACT, second
    assert second["terminal_state"] != "SEALED", second
    assert entry.exit_code_of(second) == 33
    assert after == before


def test_a_fixture_only_seal_is_unchanged(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["terminal_record_sha256"] == FIXTURE_ONLY_TERMINAL_SHA256
    assert envelope["package_sha256"] == BASE_PACKAGE_SHA256
