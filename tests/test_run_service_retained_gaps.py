"""CR45-C1, C2, W1, W3, W4, W6 (R45-05, R45-06): the pre-freeze review gaps of the retained path.

What this proves.
* CR45-C1 and CR45-W6: a fixture-only run whose fixture manifest carries a `fixture:retained/`
  source (`--fixture-dir <set>/materialised` with no `--retained-set`) is refused at acceptance
  with exit 35 `SVC_FIXTURE_MANIFEST_UNREADABLE` and nothing written, and refused again in the
  fixture-only branch of `_stage_two_arguments` with cause `RETAINED_OUTER_RECORD_ABSENT`, so the
  inner document is never sealed without the outer record.
* CR45-C2: replay of a FAILED retained assembly refusal is `REPLAY_CORPUS_MISMATCH` over any set
  other than the bound one, and `()` over the bound set (the stored cause is bound, as T-43-50
  binds the FAILED class).
* CR45-W1: the digest `verify_retained_set` returns is the digest of the bytes it verified; the
  digest bound at acceptance must equal that one view's; and every retained acquisition and
  rebuild re-checks the set's target and digest against the manifest (`RETAINED_TARGET_MISMATCH`).
* CR45-W3: every `FIXTURE_SUPPLIED` index entry must name the base fixture the index names
  (`RETAINED_BASE_FIXTURE_DIFFERS`).
* CR45-W4: a retained response whose provenance `status` is not the int 200, or whose `error` is
  not null, is refused with `RETAINED_SET_UNREADABLE`.
* CR48-01 (R48-11): a VERIFY over a fixture-only run given a retained set refuses 35 and leaves
  the run open, through `run` and `main`; WR48-03 (R48-12): with only the input pre-check
  disarmed, `_verified_rebuild`'s target re-check still seals FAILED interrupted.
* Nine `test_<predicate>_is_load_bearing` tests (S10): the planted case is refused; a second
  `pytest.MonkeyPatch()` rebinds the one predicate and the case is not refused; the patch is
  undone in `finally` and the case is refused again. No tracked file is edited to disarm anything.

What this does not prove. It does not prove the gate tests (`test_run_service_retained_gates.py`,
CR45-W5), the set verifier on a good set (`test_run_service_retained.py`) or the carried findings
CR45-W2 and CR45-I1..I5. It adds no code, count or pin: `RETAINED_CAUSE_CODES` stays 14. The corpus
under every set is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30 synthetic
corpus (its own `$comment`: authored for fixture use only, never a live capture). The origin label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_gaps.py
"""

from __future__ import annotations

import ast
import copy
import json
import shutil
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_command import _argv, _command_case, _envelope_of, _main
from test_run_service_entry import PACKAGE_GOLDEN_PATH, _case, _files_under, _run, _sealed_state
from test_run_service_replay import _replay
from test_run_service_resume import (
    LATER,
    THROUGH,
    _assert_interrupted,
    _assert_refused_and_left_open,
    _assert_sealed_by_the_bound_inputs,
    _next,
    _residue,
    _verify_residue,
)
from test_run_service_retained_entry import (
    _append_byte_to_materialised,
    _stored,
    _wrapped_acquisition,
)
from test_run_service_store import _target_snapshot

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_retained as retained

SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
RETAINED_PACKAGE_SHA256: Final[str] = (
    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
)
REFUSED_BEFORE_A_RUN: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
CORPUS_MISMATCH: Final[tuple[str, ...]] = ("REPLAY_CORPUS_MISMATCH",)
ZERO_COMMIT: Final[str] = "0" * 40


def _set(tmp_path: Path, name: str, bindings: list | None = None) -> Path:
    """A stage-1 set; `bindings` narrows the recorded reads to a different but valid set."""
    if bindings is None:
        return stage1.build_retained_set(tmp_path / name)["root"]
    shrink = pytest.MonkeyPatch()
    try:
        shrink.setattr(stage1, "BINDINGS", bindings)
        return stage1.build_retained_set(tmp_path / name)["root"]
    finally:
        shrink.undo()


def _fresh(tmp_path: Path, name: str) -> tuple[Path, dict]:
    built = stage1.build_retained_set(tmp_path / name)
    return built["root"], built["base_manifest"]


def _cause(root: Path, base: dict) -> str | None:
    try:
        retained.verify_retained_set(root, base)
    except retained.RetainedSetRefusedError as refusal:
        return refusal.code
    return None


def _terminal_of(envelope: dict, store_root: Path, repository_root: Path) -> dict | None:
    _package, terminal_bytes = store.read_sealed_files(
        run_id=envelope["run_id"], store_root=store_root, repository_root=repository_root
    )
    return None if terminal_bytes is None else json.loads(terminal_bytes)


def _forge_fixture_digest(root: Path, *, only_first: bool) -> None:
    index_path = root / retained.INDEX_NAME
    index = json.loads(index_path.read_bytes().decode("utf-8"))
    for item in index["records"]:
        if item["origin"] == retained.ORIGIN_FIXTURE:
            item["fixture_corpus_sha256"] = "f" * 64
            if only_first:
                break
    index_path.write_bytes(chain.record_bytes(index))


def _plant_provenance(root: Path, artifact_id: str, changes: dict) -> None:
    path = root / "retained_responses" / f"{artifact_id}.json"
    record = json.loads(path.read_bytes().decode("utf-8"))
    record.update(changes)
    path.write_bytes((json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8"))


def _mismatched_target() -> tuple[dict, dict]:
    """A request and an authorization that both name a commit the retained set does not hold."""
    request = {**copy.deepcopy(VALID_REQUEST), "commit_sha": ZERO_COMMIT}
    authorization = copy.deepcopy(VALID_AUTHORIZATION)
    authorization["scope"]["commit_sha"] = ZERO_COMMIT
    return request, authorization


def _failed_run(tmp_path: Path) -> tuple[Path, Path, str, Path]:
    """test 7's run: a retained run whose materialised manifest changes before stage 2."""
    root = _set(tmp_path, "set")
    store_root, repository_root = _case(tmp_path)
    patch = pytest.MonkeyPatch()
    try:
        _wrapped_acquisition(patch, before=_append_byte_to_materialised(root))
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "FAILED", envelope
    record = _terminal_of(envelope, store_root, repository_root)
    assert record["cause_code"] == "RETAINED_MATERIALISED_MANIFEST_DIFFERS", record
    return store_root, repository_root, envelope["run_id"], root


# ---------------------------------------------------------------------------------------------
# CR45-W1 (part 1), CR45-C1 predicate, CR45-W3, CR45-W4: the verifier
# ---------------------------------------------------------------------------------------------


def test_the_verified_view_digest_is_the_set_digest(tmp_path: Path) -> None:
    root, base = _fresh(tmp_path, "set")
    view = retained.verify_retained_set(root, base)
    assert view["retained_set_sha256"] == retained.retained_set_sha256(root) == SET_SHA256


def test_carries_retained_alias_reads_the_records(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    assert retained.carries_retained_alias(fixture_run.load_fixture(CLEAN_DIRECTORY)) is False
    materialised = fixture_run.load_fixture(root / "materialised")
    assert retained.carries_retained_alias(materialised) is True
    aliased = [r for r in materialised["records"] if r["source"].startswith("fixture:retained/")]
    assert len(aliased) == 3
    for not_a_manifest in (None, [], {"records": "x"}, {"records": [{"source": 1}]}, {}):
        assert retained.carries_retained_alias(not_a_manifest) is False, not_a_manifest


def test_a_forged_fixture_entry_digest_is_refused(tmp_path: Path) -> None:
    for name, only_first in (("all", False), ("first", True)):
        root, base = _fresh(tmp_path, name)
        assert _cause(root, base) is None
        _forge_fixture_digest(root, only_first=only_first)
        assert _cause(root, base) == "RETAINED_BASE_FIXTURE_DIFFERS", name


def test_fixture_entries_match_is_load_bearing(tmp_path: Path) -> None:
    root, base = _fresh(tmp_path, "set")
    _forge_fixture_digest(root, only_first=True)
    assert _cause(root, base) == "RETAINED_BASE_FIXTURE_DIFFERS"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_fixture_entries_match", lambda _index: True)
        assert _cause(root, base) is None
    finally:
        disarm.undo()
    assert _cause(root, base) == "RETAINED_BASE_FIXTURE_DIFFERS"


def test_a_retained_response_that_did_not_read_is_refused(tmp_path: Path) -> None:
    plants = (
        ("status500+error", {"status": 500, "error": "planted transport error"}, "RESP-0004"),
        ("status500", {"status": 500}, "RESP-0004"),
        ("error_only", {"error": "planted"}, "RESP-0004"),
        ("status_as_text", {"status": "200"}, "RESP-0004"),
        ("status_true", {"status": True}, "RESP-0004"),
        ("status_none", {"status": None}, "RESP-0004"),
        ("repository_read_500", {"status": 500}, "RESP-0001"),
    )
    for name, changes, artifact_id in plants:
        root, base = _fresh(tmp_path, name)
        assert _cause(root, base) is None, name
        _plant_provenance(root, artifact_id, changes)
        assert _cause(root, base) == "RETAINED_SET_UNREADABLE", name


def test_provenance_reads_ok_is_load_bearing(tmp_path: Path) -> None:
    root, base = _fresh(tmp_path, "set")
    _plant_provenance(root, "RESP-0004", {"status": 500, "error": "planted transport error"})
    assert _cause(root, base) == "RETAINED_SET_UNREADABLE"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_provenance_reads_ok", lambda _record: True)
        assert _cause(root, base) is None
    finally:
        disarm.undo()
    assert _cause(root, base) == "RETAINED_SET_UNREADABLE"


# T-45-62, D49-09: the recorded retained responses of the one DEMO-1B run (12 provenance files).
RECORDED_RETAINED_RESPONSES: Final[Path] = (
    Path(__file__).resolve().parent.parent
    / "evidence"
    / "demo1a_runs"
    / "demo1b-riskmvp-42aa362c7698"
    / "retained_responses"
)


def test_a_retained_response_with_a_forged_method_is_refused(tmp_path: Path) -> None:
    """T-45-62, D49-09: a provenance `method` other than the str "GET" is RETAINED_SET_UNREADABLE,
    while every recorded provenance file (12 of 12) carries "GET"."""
    plants = (("post", "POST"), ("lower_get", "get"), ("non_string", None))
    for name, method in plants:
        root, base = _fresh(tmp_path, "method_" + name)
        assert _cause(root, base) is None, name
        _plant_provenance(root, "RESP-0004", {"method": method})
        assert _cause(root, base) == "RETAINED_SET_UNREADABLE", name
    records = sorted(RECORDED_RETAINED_RESPONSES.glob("*.json"))
    assert len(records) == 12, [path.name for path in records]
    for path in records:
        assert json.loads(path.read_bytes().decode("utf-8"))["method"] == "GET", path.name


def test_provenance_method_check_is_load_bearing(tmp_path: Path) -> None:
    """S9: with `_provenance_reads_ok` rebound to its status/error-only body, a "POST" plant
    verifies; restored, it is refused again (D49-09)."""
    root, base = _fresh(tmp_path, "set")
    _plant_provenance(root, "RESP-0004", {"method": "POST"})
    assert _cause(root, base) == "RETAINED_SET_UNREADABLE"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(
            retained,
            "_provenance_reads_ok",
            lambda record: type(record["status"]) is int
            and record["status"] == 200
            and record["error"] is None,
        )
        assert _cause(root, base) is None
    finally:
        disarm.undo()
    assert _cause(root, base) == "RETAINED_SET_UNREADABLE"


def test_a_none_retained_directory_is_a_binding_refusal() -> None:
    """CR45-I3, D49-11: a None `retained_set_directory` at stage two is
    RETAINED_SET_BINDING_DIFFERS, not the TypeError of `Path(None)`."""
    arguments = {"retained_set_directory": None, "fixture_directory": CLEAN_DIRECTORY}
    with pytest.raises(retained.RetainedSetRefusedError) as raised:
        entry._stage_two_arguments(arguments)
    assert raised.value.code == retained.RETAINED_SET_BINDING_DIFFERS


# ---------------------------------------------------------------------------------------------
# CR45-C1 and CR45-W6: a fixture-only run never seals the inner document
# ---------------------------------------------------------------------------------------------


def test_a_fixture_only_run_over_a_materialised_directory_is_refused(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    root = _set(tmp_path, "set")
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, fixture_directory=root / "materialised")
    assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, envelope
    assert envelope["terminal_state"] is None and envelope["run_id"] is None, envelope
    assert entry.exit_code_of(envelope) == 35
    assert _files_under(store_root) == []
    case = _command_case(tmp_path)
    argv = _argv(case, replaced={"--fixture-dir": str(root / "materialised")})
    status, out, err = _main(capsys, argv)
    assert (status, err) == (35, ""), (status, err)
    assert _envelope_of(out)["reason_code"] == REFUSED_BEFORE_A_RUN
    assert _files_under(case["store_root"]) == []


def test_stage_two_refuses_a_retained_alias_in_a_fixture_only_run(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    with pytest.raises(retained.RetainedSetRefusedError) as raised:
        entry._stage_two_arguments({"fixture_directory": root / "materialised"})
    assert raised.value.code == "RETAINED_OUTER_RECORD_ABSENT"
    plain = {"fixture_directory": CLEAN_DIRECTORY}
    assert entry._stage_two_arguments(plain) is plain
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(entry, "_fixture_carries_retained_alias", lambda _directory: False)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, fixture_directory=root / "materialised")
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == ASSEMBLY_REFUSED, envelope
    assert envelope["package_sha256"] is None, envelope
    record = _terminal_of(envelope, store_root, repository_root)
    assert record["cause_code"] == "RETAINED_OUTER_RECORD_ABSENT", record


def test_the_retained_alias_refusal_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    alias = root / "materialised"
    store_root, repository_root = _case(tmp_path)
    refused = _run(store_root, repository_root, fixture_directory=alias)
    assert refused["reason_code"] == REFUSED_BEFORE_A_RUN, refused
    assert entry.exit_code_of(refused) == 35
    assert _files_under(store_root) == []
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "carries_retained_alias", lambda _manifest: False)
        disarmed_store, disarmed_repository = _case(tmp_path)
        disarmed = _run(disarmed_store, disarmed_repository, fixture_directory=alias)
        manifest, _package, _terminal = _stored(disarmed, disarmed_store, disarmed_repository)
    finally:
        disarm.undo()
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert disarmed["package_sha256"] == RETAINED_PACKAGE_SHA256, disarmed
    assert manifest["retained_set_sha256"] is None
    restored_store, restored_repository = _case(tmp_path)
    restored = _run(restored_store, restored_repository, fixture_directory=alias)
    assert restored["reason_code"] == REFUSED_BEFORE_A_RUN, restored
    assert _files_under(restored_store) == []


# ---------------------------------------------------------------------------------------------
# CR45-C2: a FAILED retained run replays clean only over its bound set
# ---------------------------------------------------------------------------------------------


def test_replay_of_a_failed_retained_run_over_another_valid_set_is_a_corpus_mismatch(
    tmp_path: Path,
) -> None:
    root = _set(tmp_path, "set")
    other = _set(tmp_path, "other", stage1.BINDINGS[:2])
    third = _set(tmp_path, "third", stage1.BINDINGS[:1])

    def swap_in_other() -> None:
        shutil.rmtree(root)
        shutil.copytree(other, root)

    store_root, repository_root = _case(tmp_path)
    patch = pytest.MonkeyPatch()
    try:
        _wrapped_acquisition(patch, before=swap_in_other)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    assert envelope["terminal_state"] == "FAILED", envelope
    record = _terminal_of(envelope, store_root, repository_root)
    assert record["cause_code"] == "RETAINED_SET_BINDING_DIFFERS", record
    run_id = envelope["run_id"]
    honest = _set(tmp_path, "honest")
    found = _replay(store_root, repository_root, run_id, retained_set_directory=third)
    assert found == CORPUS_MISMATCH
    found = _replay(store_root, repository_root, run_id, retained_set_directory=root)
    assert found == CORPUS_MISMATCH
    assert _replay(store_root, repository_root, run_id) == CORPUS_MISMATCH
    assert _replay(store_root, repository_root, run_id, retained_set_directory=honest) == ()


def test_the_failed_replay_set_compare_is_load_bearing(tmp_path: Path) -> None:
    store_root, repository_root, run_id, root = _failed_run(tmp_path)
    refused = _replay(store_root, repository_root, run_id, retained_set_directory=root)
    assert refused == CORPUS_MISMATCH
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_replay_retained_matches", lambda *_a, **_k: True)
        disarmed = _replay(store_root, repository_root, run_id, retained_set_directory=root)
    finally:
        disarm.undo()
    assert disarmed == ()
    restored = _replay(store_root, repository_root, run_id, retained_set_directory=root)
    assert restored == CORPUS_MISMATCH


# ---------------------------------------------------------------------------------------------
# CR45-W1: one verified view at acceptance, and the target re-checked at stage 2
# ---------------------------------------------------------------------------------------------


def test_the_acceptance_view_digest_compare_is_load_bearing(tmp_path: Path) -> None:
    def leg(name: str, *, disarmed: bool) -> tuple[dict, Path, Path]:
        root = _set(tmp_path, name)
        other = _set(tmp_path, name + "-other", stage1.BINDINGS[:2])
        original = entry._retained_acceptance_problem
        swapped: list[int] = []

        def swapping(*arguments: object, **keywords: object) -> object:
            if not swapped:
                swapped.append(1)
                shutil.rmtree(root)
                shutil.copytree(other, root)
            return original(*arguments, **keywords)

        plant = pytest.MonkeyPatch()
        disarm = pytest.MonkeyPatch()
        try:
            plant.setattr(entry, "_retained_acceptance_problem", swapping)
            if disarmed:
                disarm.setattr(retained, "_set_digest_matches", lambda *_a: True)
            store_root, repository_root = _case(tmp_path)
            envelope = _run(store_root, repository_root, retained_set_directory=root)
        finally:
            disarm.undo()
            plant.undo()
        return envelope, store_root, repository_root

    refused, refused_store, _repository = leg("refused", disarmed=False)
    assert refused["reason_code"] == REFUSED_BEFORE_A_RUN, refused
    assert refused["terminal_state"] is None and refused["run_id"] is None, refused
    assert _files_under(refused_store) == []
    disarmed, disarmed_store, disarmed_repository = leg("disarmed", disarmed=True)
    assert disarmed["terminal_state"] == "FAILED", disarmed
    assert disarmed["reason_code"] == ASSEMBLY_REFUSED, disarmed
    record = _terminal_of(disarmed, disarmed_store, disarmed_repository)
    assert record["cause_code"] == "RETAINED_SET_BINDING_DIFFERS", record
    assert _files_under(disarmed_store) != []
    restored, restored_store, _repository = leg("restored", disarmed=False)
    assert restored["reason_code"] == REFUSED_BEFORE_A_RUN, restored
    assert _files_under(restored_store) == []


def test_the_stage_two_target_recheck_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    request, authorization = _mismatched_target()

    def leg(*, disarmed: bool) -> tuple[dict, Path, Path]:
        plant = pytest.MonkeyPatch()
        disarm = pytest.MonkeyPatch()
        try:
            # The plant skips the acceptance check, so only the stage-2 re-check can refuse.
            plant.setattr(entry, "_retained_acceptance_problem", lambda *_a, **_k: None)
            if disarmed:
                disarm.setattr(entry, "_retained_target_problem", lambda *_a, **_k: None)
            store_root, repository_root = _case(tmp_path)
            envelope = _run(
                store_root,
                repository_root,
                request=request,
                authorization=authorization,
                retained_set_directory=root,
            )
        finally:
            disarm.undo()
            plant.undo()
        return envelope, store_root, repository_root

    refused, refused_store, refused_repository = leg(disarmed=False)
    assert refused["terminal_state"] == "FAILED", refused
    assert refused["reason_code"] == ASSEMBLY_REFUSED, refused
    record = _terminal_of(refused, refused_store, refused_repository)
    assert record["cause_code"] == "RETAINED_TARGET_MISMATCH", record
    disarmed, _store, _repository = leg(disarmed=True)
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert disarmed["package_sha256"] == RETAINED_PACKAGE_SHA256, disarmed
    restored, restored_store, restored_repository = leg(disarmed=False)
    assert restored["terminal_state"] == "FAILED", restored
    record = _terminal_of(restored, restored_store, restored_repository)
    assert record["cause_code"] == "RETAINED_TARGET_MISMATCH", record
    bound = {
        "retained_set_sha256": retained.retained_set_sha256(root),
        "target_repository": request["target_repository"],
        "commit_sha": request["commit_sha"],
    }
    assert (
        entry._retained_target_problem(bound, root, CLEAN_DIRECTORY) == "RETAINED_TARGET_MISMATCH"
    )
    agreeing = {
        **bound,
        "target_repository": VALID_REQUEST["target_repository"],
        "commit_sha": VALID_REQUEST["commit_sha"],
    }
    assert entry._retained_target_problem(agreeing, root, CLEAN_DIRECTORY) is None
    assert (
        entry._retained_target_problem({"retained_set_sha256": None}, None, CLEAN_DIRECTORY) is None
    )


def test_the_rebuild_target_recheck_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    request, authorization = _mismatched_target()

    def refusing(*_a: object, **_k: object) -> None:
        raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")

    def leg(*, disarmed: bool) -> tuple[dict, dict]:
        store_root, repository_root = _case(tmp_path)
        plant = pytest.MonkeyPatch()
        try:
            # Both entry checks are skipped and the terminal publish is refused once, so the
            # package is left behind for the next invocation to rebuild (the interrupted run).
            plant.setattr(entry, "_retained_acceptance_problem", lambda *_a, **_k: None)
            plant.setattr(entry, "_retained_target_problem", lambda *_a, **_k: None)
            plant.setattr(store, "publish_terminal_record", refusing)
            crashed = _run(
                store_root,
                repository_root,
                request=request,
                authorization=authorization,
                retained_set_directory=root,
            )
        finally:
            plant.undo()
        disarm = pytest.MonkeyPatch()
        try:
            if disarmed:
                disarm.setattr(entry, "_retained_target_problem", lambda *_a, **_k: None)
            following = _next(
                store_root,
                repository_root,
                request=request,
                authorization=authorization,
                retained_set_directory=root,
            )
        finally:
            disarm.undo()
        return crashed, following

    crashed, refused = leg(disarmed=False)
    assert crashed["reason_code"] == "STORE_WRITE_FAILED", crashed
    assert refused["terminal_state"] is None, refused
    assert refused["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", refused
    assert entry.exit_code_of(refused) == 35
    _crashed, disarmed = leg(disarmed=True)
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert disarmed["package_sha256"] == RETAINED_PACKAGE_SHA256, disarmed
    _crashed, restored = leg(disarmed=False)
    assert restored["terminal_state"] is None, restored
    assert restored["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", restored
    assert entry.exit_code_of(restored) == 35


# ---------------------------------------------------------------------------------------------
# CR48-01 (R48-11) and WR48-03 (R48-12)
# ---------------------------------------------------------------------------------------------

CR48_01_BRANCH: Final[str] = (
    '    if manifest.get("retained_set_sha256") is None'
    " and retained_set_directory is not None:\n"
    "        # CR45R2-W3, CR48-01: a set given for a null binding does not bind to the manifest.\n"
    "        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE\n"
)
REBUILD_TARGET_RECHECK: Final[str] = (
    '            problem = globals()["_retained_target_problem"](\n'
    "                manifest, retained_set_directory, fixture_directory\n"
    "            )\n"
    "            if problem is not None:\n"
    "                raise retained.RetainedSetRefusedError("
    'problem, "the set and the manifest differ")\n'
)


def _entry_function_without(name: str, removed: str) -> object:
    """An exact copy of the entry module's top-level function `name` as its source file defines
    it, with the text `removed` (which must occur there exactly once) taken out, compiled into a
    copy of the entry module's namespace (the R44-113 pattern). It is read from the file, so a
    rebinding of the function cannot change the copy."""
    text = Path(entry.__file__).read_text(encoding="utf-8")
    [node] = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    source = ast.get_source_segment(text, node)
    assert source is not None
    assert source.count(removed) == 1, (name, removed)
    namespace = dict(vars(entry))
    copied = compile(source.replace(removed, ""), f"<48-04 copy of {name}>", "exec")
    exec(copied, namespace)  # noqa: S102 -- R44-113 copy
    return namespace[name]


def test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """CR48-01 (R48-11, D48-05, R48-01): a retained set supplied for a fixture-only run's
    VERIFY_PACKAGE_THEN_SEAL does not bind to its null `retained_set_sha256`, so it refuses 35,
    nothing is rebuilt or written, and the run stays open; without the set it seals SEALED over
    the unchanged golden package. Through `run`, then through `main` with `--retained-set`."""
    golden = PACKAGE_GOLDEN_PATH.read_bytes()
    root = _set(tmp_path, "set")
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    manifest_bytes = _sealed_state(store_root, repository_root, run_id)["manifest_bytes"]
    assert json.loads(manifest_bytes)["retained_set_sha256"] is None
    _assert_refused_and_left_open(
        monkeypatch,
        store_root,
        repository_root,
        run_id,
        code="SVC_FIXTURE_MANIFEST_UNREADABLE",
        exit_code=35,
        retained_set_directory=root,
    )
    assert _sealed_state(store_root, repository_root, run_id)["package"] == golden
    _assert_sealed_by_the_bound_inputs(store_root, repository_root, run_id)
    case = _command_case(tmp_path)
    command_run_id = _residue(
        case["store_root"],
        case["repository_root"],
        events=THROUGH["EVALUATING"],
        ledger="this",
        package=True,
        terminal_state=None,
    )
    before = _target_snapshot(case["store_root"])
    argv = _argv(case, replaced={"--now": LATER})
    status, out, err = _main(capsys, [*argv, "--retained-set", str(root)])
    assert (status, err) == (35, ""), (status, err)
    refused = _envelope_of(out)
    assert refused["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", refused
    assert refused["terminal_state"] is None and refused["run_id"] is None, refused
    assert _target_snapshot(case["store_root"]) == before
    status, out, err = _main(capsys, argv)
    assert (status, err) == (0, ""), (status, err)
    assert _envelope_of(out)["terminal_state"] == "SEALED"
    state = _sealed_state(case["store_root"], case["repository_root"], command_run_id)
    assert state["names"][-1] == "0007-SEALED.json"
    assert state["package"] == golden


def test_the_null_binding_set_refusal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """CR48-01 (R48-11): with `_verify_inputs_refusal` replaced by an exact copy without the
    CR48-01 branch, the reproduction's outcome returns: FAILED interrupted, exit 31, beside the
    golden package, then STORE_LOG_NOT_INTACT, exit 33. Restored, it refuses 35 again."""
    root = _set(tmp_path, "set")
    refused = {"code": "SVC_FIXTURE_MANIFEST_UNREADABLE", "exit_code": 35}
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch, store_root, repository_root, run_id, retained_set_directory=root, **refused
    )
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(
            entry,
            "_verify_inputs_refusal",
            _entry_function_without("_verify_inputs_refusal", CR48_01_BRANCH),
        )
        disarmed = _next(store_root, repository_root, retained_set_directory=root)
    finally:
        disarm.undo()
    state = _sealed_state(store_root, repository_root, run_id)
    _assert_interrupted(disarmed, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()
    burned = _next(store_root, repository_root)
    assert burned["submission"] == "RUN_EXISTS", burned
    assert burned["reason_code"] == "STORE_LOG_NOT_INTACT", burned
    assert entry.exit_code_of(burned) == 33
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    _assert_refused_and_left_open(
        monkeypatch, store_root, repository_root, run_id, retained_set_directory=root, **refused
    )


def test_the_rebuild_target_backstop_is_load_bearing(tmp_path: Path) -> None:
    """WR48-03 (R48-12): with only `_verify_inputs_refusal` disarmed, `_verified_rebuild`'s
    retained target re-check still refuses a mismatched-target VERIFY, which seals FAILED
    interrupted (exit 31, null cause). With `_verified_rebuild` also replaced by an exact copy
    without that re-check it seals SEALED, so the re-check is the only guard. Restored, the
    pre-check refuses 35 and the run stays open."""
    root = _set(tmp_path, "set")
    request, authorization = _mismatched_target()

    def refusing(*_a: object, **_k: object) -> None:
        raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")

    def leg(*, pre_check: bool, backstop: bool) -> tuple[dict, dict, Path, Path]:
        store_root, repository_root = _case(tmp_path)
        plant = pytest.MonkeyPatch()
        try:
            # Both entry checks are skipped and the terminal publish is refused once, so the
            # package is left behind for the next invocation to rebuild (the interrupted run).
            plant.setattr(entry, "_retained_acceptance_problem", lambda *_a, **_k: None)
            plant.setattr(entry, "_retained_target_problem", lambda *_a, **_k: None)
            plant.setattr(store, "publish_terminal_record", refusing)
            crashed = _run(
                store_root,
                repository_root,
                request=request,
                authorization=authorization,
                retained_set_directory=root,
            )
        finally:
            plant.undo()
        disarm = pytest.MonkeyPatch()
        try:
            if not pre_check:
                disarm.setattr(entry, "_verify_inputs_refusal", lambda *_a, **_k: None)
            if not backstop:
                disarm.setattr(
                    entry,
                    "_verified_rebuild",
                    _entry_function_without("_verified_rebuild", REBUILD_TARGET_RECHECK),
                )
            following = _next(
                store_root,
                repository_root,
                request=request,
                authorization=authorization,
                retained_set_directory=root,
            )
        finally:
            disarm.undo()
        return crashed, following, store_root, repository_root

    crashed, interrupted, store_root, repository_root = leg(pre_check=False, backstop=True)
    assert crashed["reason_code"] == "STORE_WRITE_FAILED", crashed
    assert interrupted["terminal_state"] == "FAILED", interrupted
    assert interrupted["reason_code"] == "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", interrupted
    assert interrupted["package_sha256"] is None, interrupted
    assert entry.exit_code_of(interrupted) == 31
    record = _terminal_of(interrupted, store_root, repository_root)
    assert record["cause_code"] is None, record
    crashed, sealed, _store, _repository = leg(pre_check=False, backstop=False)
    assert crashed["reason_code"] == "STORE_WRITE_FAILED", crashed
    assert sealed["terminal_state"] == "SEALED", sealed
    assert sealed["package_sha256"] == RETAINED_PACKAGE_SHA256, sealed
    crashed, restored, _store, _repository = leg(pre_check=True, backstop=True)
    assert crashed["reason_code"] == "STORE_WRITE_FAILED", crashed
    assert restored["terminal_state"] is None, restored
    assert restored["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", restored
    assert entry.exit_code_of(restored) == 35
