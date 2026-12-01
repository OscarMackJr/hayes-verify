"""D45-03 (SC3): the seal never emits an inner document without its outer record.

What this proves.
* A retained-derived package sealed under a manifest that binds no retained set is refused: the run
  seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with cause `RETAINED_OUTER_RECORD_ABSENT`, the
  envelope carries no package digest and the terminal record holds none (T-45-24).
* A package whose corpus binding is not the retained index's is refused the same way, with cause
  `RETAINED_SET_BINDING_DIFFERS` (T-45-25).
* No package sits beside the FAILED record: the binding is checked before the package is
  published (D48-01), and the next invocation is a FAILED duplicate, exit 31, writing nothing.
  The record is byte-identical to the one the `_seal` backstop writes (R48-05).
* A fixture-only package whose corpus binding differs is refused before publish too, cause
  `RETAINED_OUTER_RECORD_ABSENT` (D48-02, R48-05); its record replays as
  `REPLAY_STOP_DIFFERS` (R48-06).
* `test_the_pre_publish_binding_check_is_load_bearing`: with `_pre_publish_problem` rebound in
  memory to None, the backstop still refuses, but the package returns beside the record.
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

import copy
import json
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import _case, _files_under, _records, _run

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain

RETAINED_PACKAGE_SHA256: Final[str] = (
    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
)
BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
FIXTURE_ONLY_TERMINAL_SHA256: Final[str] = (
    "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
)
ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
OUTER_ABSENT: Final[str] = "RETAINED_OUTER_RECORD_ABSENT"
BINDING_DIFFERS: Final[str] = "RETAINED_SET_BINDING_DIFFERS"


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


def _binding_differs_run(tmp_path: Path, patch: pytest.MonkeyPatch) -> tuple:
    """A retained run whose acquisition returns the clean fixture-only package."""
    root = _set(tmp_path)
    store_root, repository_root = _case(tmp_path)
    clean = _built(CLEAN_DIRECTORY, repository_root)
    assert chain.sha256_hex(chain.record_bytes(clean)) == BASE_PACKAGE_SHA256
    _acquiring(patch, clean)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    return store_root, repository_root, envelope


def _packages(store_root: Path) -> list[Path]:
    return [path for path in _files_under(store_root) if path.name == "package.json"]


def _terminal_bytes(envelope: dict, store_root: Path, repository_root: Path) -> bytes:
    roots = {"store_root": store_root, "repository_root": repository_root}
    return store.read_sealed_files(run_id=envelope["run_id"], **roots)[1]


def _last_state(envelope: dict, store_root: Path, repository_root: Path) -> str:
    roots = {"store_root": store_root, "repository_root": repository_root}
    _manifest_bytes, events = store.read_run(run_id=envelope["run_id"], **roots)
    return chain.current_state(events)


def _refused_case(build: object, tmp_path: Path, *, disarmed: bool) -> tuple:
    """One refused run on its own patch; disarmed, `_pre_publish_problem` answers None."""
    patch = pytest.MonkeyPatch()
    try:
        if disarmed:
            patch.setattr(entry, "_pre_publish_problem", lambda *_a, **_k: None)
        return build(tmp_path, patch)
    finally:
        patch.undo()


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


def test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate(
    tmp_path: Path,
) -> None:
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
    assert second["terminal_state"] == "FAILED", second
    assert second["reason_code"] == ASSEMBLY_REFUSED, second
    assert entry.exit_code_of(second) == 31
    assert after == before


def test_a_retained_binding_refusal_leaves_no_package_beside_its_record(tmp_path: Path) -> None:
    """HSEAL-01 (D48-01, CR45-W2): both causes leave no package beside the FAILED record, and
    the record is byte-identical to the one HEAD's `_seal` backstop wrote (R48-05)."""
    for cause, build in (
        (OUTER_ABSENT, _outer_record_absent_run),
        (BINDING_DIFFERS, _binding_differs_run),
    ):
        store_root, repository_root, envelope = _refused_case(
            build, tmp_path / f"{cause}-armed", disarmed=False
        )
        _assert_refused(envelope, store_root, repository_root, cause)
        roots = {"store_root": store_root, "repository_root": repository_root}
        assert store.read_sealed_files(run_id=envelope["run_id"], **roots)[0] is None
        assert _packages(store_root) == [], cause
        assert _last_state(envelope, store_root, repository_root) == "FAILED", cause
        backstop_store, backstop_repository, backstop = _refused_case(
            build, tmp_path / f"{cause}-backstop", disarmed=True
        )
        _assert_refused(backstop, backstop_store, backstop_repository, cause)
        assert _terminal_bytes(backstop, backstop_store, backstop_repository) == (
            _terminal_bytes(envelope, store_root, repository_root)
        ), cause


def test_the_pre_publish_binding_check_is_load_bearing(tmp_path: Path) -> None:
    """Armed, no package; disarmed in memory, the backstop still refuses but the package sits
    beside the FAILED record; restored, no package again."""
    legs = []
    for name, disarmed in (("armed", False), ("disarmed", True), ("restored", False)):
        store_root, repository_root, envelope = _refused_case(
            _outer_record_absent_run, tmp_path / name, disarmed=disarmed
        )
        _assert_refused(envelope, store_root, repository_root, OUTER_ABSENT)
        assert _last_state(envelope, store_root, repository_root) == "FAILED", name
        legs.append(len(_packages(store_root)))
    assert legs == [0, 1, 0], legs


def test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish(
    tmp_path: Path,
) -> None:
    """HSEAL-02 (D48-02, CR43-08): a fixture-only package whose corpus binding differs from the
    manifest's seals FAILED before publish, with the cause R48-05 keeps."""
    store_root, repository_root = _case(tmp_path)
    document = copy.deepcopy(_built(CLEAN_DIRECTORY, repository_root))
    document["bindings"]["fixture_corpus_sha256"] = "f" * 64
    patch = pytest.MonkeyPatch()
    try:
        _acquiring(patch, document)
        envelope = _run(store_root, repository_root)
    finally:
        patch.undo()
    _assert_refused(envelope, store_root, repository_root, OUTER_ABSENT)
    assert _packages(store_root) == []


def test_a_fixture_only_binding_refusal_replays_as_stop_differs(tmp_path: Path) -> None:
    """R48-06: with no package beside it, the outer-record-absent record replays as
    REPLAY_STOP_DIFFERS (it was REPLAY_SEAL_INCONSISTENT while a package sat beside it)."""
    store_root, repository_root, envelope = _refused_case(
        _outer_record_absent_run, tmp_path, disarmed=False
    )
    _assert_refused(envelope, store_root, repository_root, OUTER_ABSENT)
    findings = entry.replay(
        envelope["run_id"],
        request=copy.deepcopy(VALID_REQUEST),
        authorization=copy.deepcopy(VALID_AUTHORIZATION),
        applicability_records=_records(),
        fixture_directory=CLEAN_DIRECTORY,
        store_root=store_root,
        repository_root=repository_root,
    )
    assert findings == (entry.REPLAY_STOP_DIFFERS,), findings
    assert entry.REPLAY_SEAL_INCONSISTENT not in findings


def test_a_fixture_only_seal_is_unchanged(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["terminal_record_sha256"] == FIXTURE_ONLY_TERMINAL_SHA256
    assert envelope["package_sha256"] == BASE_PACKAGE_SHA256
