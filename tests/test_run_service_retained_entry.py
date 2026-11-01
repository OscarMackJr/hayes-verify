"""D45-01, D45-06, D45-10: the entry takes a retained set at acceptance and runs stage 2 over it.

What this proves.
* A retained replay binds the set's digest in the write-once manifest as `retained_set_sha256`,
  next to `fixture_corpus_sha256`, and a fixture-only run binds null (LIVE-03, T-45-19).
* A request whose repository or commit differs from the retained set's target is refused before a
  run: exit 35 `SVC_FIXTURE_MANIFEST_UNREADABLE`, nothing written (D45-06, T-45-17). A tampered set
  and an absent directory are refused the same way.
* The command takes one optional flag `--retained-set <absolute dir>` and no mode (D45-10,
  T-45-16); every malformed use of it is exit 35 `SVC_ARGUMENTS_REFUSED` with nothing written.
* A retained run seals SEALED through the counted seam over the materialised manifest, with the
  pre-registered package digest, and leaves the retained set byte for byte unchanged (LIVE-02).
* A set changed after acceptance, or replaced by a different but internally valid set, fails the
  run with its own cause (T-45-18).
* `test_the_acceptance_check_is_load_bearing` and `test_the_stage_two_swap_is_load_bearing` (S10):
  each shows refused, then disarmed on a second `pytest.MonkeyPatch()`, then restored in `finally`.
  No tracked file is edited to disarm anything. The disarmed leg of the swap test records only what
  the seam returned and asserts no terminal state, so a later seal check cannot turn it red.

What this does not prove. It does not prove the seal-time check, the rebuild, the replay or the
resume of a retained run (plan 45-04), nor the set verifier itself
(`test_run_service_retained*.py`).
The corpus under every set is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30
synthetic corpus (its own `$comment`: authored for fixture use only, never a live capture). The
origin label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_entry.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import shutil
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_authorization import VALID_REQUEST
from test_run_service_command import ARGUMENTS_REFUSED, _argv, _command_case, _envelope_of, _main
from test_run_service_entry import _case, _files_under, _run

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_retained as retained

SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
BASE_CORPUS_SHA256: Final[str] = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
MATERIALISED_SHA256: Final[str] = "cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395"
RETAINED_PACKAGE_SHA256: Final[str] = (
    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
)
BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
REFUSED_BEFORE_A_RUN: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"


def _set(tmp_path: Path, name: str) -> Path:
    return stage1.build_retained_set(tmp_path / name)["root"]


def _tamper_body(root: Path) -> None:
    body = root / "retained_responses" / "RESP-0004.body"
    body.write_bytes(body.read_bytes() + b"x")


def _tree_digests(root: Path) -> dict[str, str]:
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def _stored(
    envelope: dict, store_root: Path, repository_root: Path
) -> tuple[dict, bytes | None, dict | None]:
    roots = {"store_root": store_root, "repository_root": repository_root}
    manifest_bytes, _events = store.read_run(run_id=envelope["run_id"], **roots)
    package, terminal_bytes = store.read_sealed_files(run_id=envelope["run_id"], **roots)
    terminal = None if terminal_bytes is None else json.loads(terminal_bytes)
    return json.loads(manifest_bytes), package, terminal


def _wrapped_acquisition(
    patch: pytest.MonkeyPatch, *, before=None, returned: list | None = None
) -> None:
    """Rebind the counted seam to one that optionally acts first and records what it returns."""
    original = entry._acquire_document

    def wrapping(**arguments: object) -> object:
        if before is not None:
            before()
        document = original(**arguments)
        if returned is not None:
            returned.append(document)
        return document

    patch.setattr(entry, "_acquire_document", wrapping)


def _append_byte_to_materialised(root: Path):
    def change() -> None:
        target = root / "materialised" / "manifest.json"
        target.write_bytes(target.read_bytes() + b" ")

    return change


def _assert_failed_with(
    envelope: dict, store_root: Path, repository_root: Path, cause: str
) -> None:
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == ASSEMBLY_REFUSED, envelope
    assert envelope["package_sha256"] is None, envelope
    _manifest, package, terminal = _stored(envelope, store_root, repository_root)
    assert package is None
    assert terminal["cause_code"] == cause, terminal


def test_the_manifest_binds_the_retained_set_digest(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    assert envelope["terminal_state"] == "SEALED", envelope
    manifest, _package, _terminal = _stored(envelope, store_root, repository_root)
    assert manifest["retained_set_sha256"] == SET_SHA256
    assert manifest["fixture_corpus_sha256"] == BASE_CORPUS_SHA256
    plain_store, plain_repository = _case(tmp_path)
    plain = _run(plain_store, plain_repository)
    assert plain["terminal_state"] == "SEALED", plain
    plain_manifest, _package, _terminal = _stored(plain, plain_store, plain_repository)
    assert plain_manifest["retained_set_sha256"] is None
    assert plain_manifest["fixture_corpus_sha256"] == BASE_CORPUS_SHA256


def test_a_retained_target_mismatch_is_refused_before_a_run(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    assert entry._retained_acceptance_problem(root, CLEAN_DIRECTORY, VALID_REQUEST) is None
    other_commit = {**copy.deepcopy(VALID_REQUEST), "commit_sha": "0" * 40}
    other_repository = {
        **copy.deepcopy(VALID_REQUEST),
        "target_repository": "https://github.com/oscarmackjr-twg/OtherRepository",
    }
    for name, request in (("commit", other_commit), ("repository", other_repository)):
        assert (
            entry._retained_acceptance_problem(root, CLEAN_DIRECTORY, request)
            == "RETAINED_TARGET_MISMATCH"
        ), name
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, request=request, retained_set_directory=root)
        assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, (name, envelope)
        assert entry.exit_code_of(envelope) == 35
        assert envelope["run_id"] is None and envelope["terminal_state"] is None
        assert _files_under(store_root) == [], name


def test_a_tampered_retained_set_is_refused_before_a_run(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    _tamper_body(root)
    assert (
        entry._retained_acceptance_problem(root, CLEAN_DIRECTORY, VALID_REQUEST)
        == "RETAINED_BODY_DIGEST_MISMATCH"
    )
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, envelope
    assert entry.exit_code_of(envelope) == 35
    assert _files_under(store_root) == []
    absent = tmp_path / "no-such-set"
    assert (
        entry._retained_acceptance_problem(absent, CLEAN_DIRECTORY, VALID_REQUEST)
        == "RETAINED_SET_UNREADABLE"
    )
    envelope = _run(store_root, repository_root, retained_set_directory=absent)
    assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, envelope
    assert _files_under(store_root) == []


def test_the_acceptance_check_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    _tamper_body(root)
    store_root, repository_root = _case(tmp_path)
    refused = _run(store_root, repository_root, retained_set_directory=root)
    assert refused["reason_code"] == REFUSED_BEFORE_A_RUN, refused
    assert _files_under(store_root) == []
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(entry, "_retained_acceptance_problem", lambda *_a, **_k: None)
        disarmed_store, disarmed_repository = _case(tmp_path)
        disarmed = _run(disarmed_store, disarmed_repository, retained_set_directory=root)
        _assert_failed_with(
            disarmed, disarmed_store, disarmed_repository, "RETAINED_BODY_DIGEST_MISMATCH"
        )
    finally:
        patch.undo()
    restored_store, restored_repository = _case(tmp_path)
    restored = _run(restored_store, restored_repository, retained_set_directory=root)
    assert restored["reason_code"] == REFUSED_BEFORE_A_RUN, restored
    assert entry.exit_code_of(restored) == 35
    assert _files_under(restored_store) == []


def test_the_command_takes_one_optional_retained_set_flag(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    root = _set(tmp_path, "set")
    flag = ["--retained-set", str(root)]
    case = _command_case(tmp_path)
    bad: dict[str, list] = {
        "relative_value": [*_argv(case), "--retained-set", "relative/set"],
        "empty_value": [*_argv(case), "--retained-set", ""],
        "flag_twice": [*_argv(case), *flag, *flag],
        "flag_without_value": [*_argv(case), "--retained-set"],
        "value_starting_with_dashes": [*_argv(case), "--retained-set", "--now"],
        "flag_equals_value": [*_argv(case), "--retained-set=" + str(root)],
        "flag_replacing_a_required_flag": [*_argv(case, omitted="--now"), *flag],
        "unknown_second_extra": [*_argv(case), "--live", "x"],
        "mode_like_extra": [*_argv(case), "--mode", "live"],
    }
    for name, argv in bad.items():
        status, out, err = _main(capsys, argv)
        assert (status, err) == (35, ""), (name, status, err)
        assert _envelope_of(out) == ARGUMENTS_REFUSED, (name, out)
        assert _files_under(case["store_root"]) == [], name
    status, out, _err = _main(capsys, [*_argv(case), *flag])
    sealed = _envelope_of(out)
    assert (status, sealed["terminal_state"]) == (0, "SEALED"), sealed
    manifest, _package, _terminal = _stored(sealed, case["store_root"], case["repository_root"])
    assert manifest["retained_set_sha256"] == SET_SHA256
    fixture_only = _command_case(tmp_path)
    status, out, _err = _main(capsys, _argv(fixture_only))
    plain = _envelope_of(out)
    assert (status, plain["terminal_state"]) == (0, "SEALED"), plain
    plain_manifest, _package, _terminal = _stored(
        plain, fixture_only["store_root"], fixture_only["repository_root"]
    )
    assert plain_manifest["retained_set_sha256"] is None
    in_front = _command_case(tmp_path)
    status, out, _err = _main(capsys, [*flag, *_argv(in_front)])
    assert (status, _envelope_of(out)["terminal_state"]) == (0, "SEALED")


def test_a_retained_replay_seals_over_the_materialised_manifest(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    before = _tree_digests(root)
    counted: list[str] = []
    patch = pytest.MonkeyPatch()
    try:
        acquire, rebuild = entry._acquire_document, entry._rebuild_document

        def counting_acquire(**arguments: object) -> object:
            counted.append("acquire")
            return acquire(**arguments)

        def counting_rebuild(**arguments: object) -> object:
            counted.append("rebuild")
            return rebuild(**arguments)

        patch.setattr(entry, "_acquire_document", counting_acquire)
        patch.setattr(entry, "_rebuild_document", counting_rebuild)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["package_sha256"] == RETAINED_PACKAGE_SHA256
    assert counted == ["acquire"]
    manifest, package, _terminal = _stored(envelope, store_root, repository_root)
    assert chain.sha256_hex(package) == RETAINED_PACKAGE_SHA256
    assert json.loads(package)["bindings"]["fixture_corpus_sha256"] == MATERIALISED_SHA256
    assert manifest["retained_set_sha256"] == SET_SHA256
    assert _tree_digests(root) == before


def test_stage_two_refuses_a_set_changed_after_acceptance(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    patch = pytest.MonkeyPatch()
    try:
        _wrapped_acquisition(patch, before=_append_byte_to_materialised(root))
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    _assert_failed_with(
        envelope, store_root, repository_root, "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
    )


def test_the_stage_two_swap_is_load_bearing(tmp_path: Path) -> None:
    def tampered_leg(name: str, patch: pytest.MonkeyPatch, returned: list) -> tuple:
        root = _set(tmp_path, name)
        _wrapped_acquisition(patch, before=_append_byte_to_materialised(root), returned=returned)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
        return envelope, store_root, repository_root

    wrap = pytest.MonkeyPatch()
    try:
        envelope, store_root, repository_root = tampered_leg("refused", wrap, [])
        _assert_failed_with(
            envelope, store_root, repository_root, "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
        )
        wrap.undo()
        disarm = pytest.MonkeyPatch()
        built: list = []
        try:

            def without_stage_two(arguments: dict) -> dict:
                kept = dict(arguments)
                kept.pop("retained_set_directory", None)
                kept.pop("retained_set_sha256", None)
                return kept

            disarm.setattr(entry, "_stage_two_arguments", without_stage_two)
            tampered_leg("disarmed", wrap, built)
        finally:
            disarm.undo()
            wrap.undo()
        assert len(built) == 1
        assert chain.sha256_hex(chain.record_bytes(built[0])) == BASE_PACKAGE_SHA256
        envelope, store_root, repository_root = tampered_leg("restored", wrap, [])
        _assert_failed_with(
            envelope, store_root, repository_root, "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
        )
    finally:
        wrap.undo()


def test_a_consistent_substitute_set_after_acceptance_is_refused(tmp_path: Path) -> None:
    root = _set(tmp_path, "accepted")
    shrink = pytest.MonkeyPatch()
    try:
        # A different but internally valid stage-1 set: the S042 slot stays FIXTURE_SUPPLIED.
        shrink.setattr(stage1, "BINDINGS", stage1.BINDINGS[:2])
        substitute = _set(tmp_path, "substitute")
    finally:
        shrink.undo()
    assert retained.retained_set_sha256(substitute) != retained.retained_set_sha256(root)
    retained.verify_retained_set(substitute, fixture_run.load_fixture(CLEAN_DIRECTORY))

    def replace_every_file() -> None:
        shutil.rmtree(root)
        shutil.copytree(substitute, root)

    patch = pytest.MonkeyPatch()
    try:
        _wrapped_acquisition(patch, before=replace_every_file)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    _assert_failed_with(envelope, store_root, repository_root, "RETAINED_SET_BINDING_DIFFERS")
