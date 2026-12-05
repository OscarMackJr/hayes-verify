"""Phase 72 plan 02, RREC-01 (run side): the v6.7 repository consumption record.

What this proves.
* D72-01: the record is one fixed file under the repository's `.planning/`, published once by
  the store's exclusive publish (mkstemp, os.write, fsync, os.link) and never overwritten; a
  failed write leaves neither a record nor a temporary file.
* D72-04: the store sees either v6.7 close marker (the `.planning/` one or the archived one),
  and the record, as a file or as a dangling link.
* R72-E1 (developer selection "D: v6.7 id only (Recommended)"): the record's publish is the
  store's second `_remove_temporary` caller, and the store gate admits exactly the two named
  callers, each removing its own mkstemp name.
* D72-02 / RREC-01: the run service writes the record at its D44-02 consumption point, after the
  input checks and before the ledger record, whatever the run's outcome after that point; a start
  refused before that point writes nothing. R72-E1: the write happens only for the v6.7
  authorization id of D72-05; a run under any other id writes no record.
* R72-03 / D72-04: once the record or a v6.7 close marker exists, a NEW start (no stored run for
  its run id) is refused under every id, the close marker first (exit 35); a duplicate of the
  consumed run is still answered from its stored files.
* SC2: each refusal clause and the write are load-bearing: disarmed in memory, inside a
  `pytest.MonkeyPatch.context()`, the matching helper raises AssertionError; restored, it holds.

Every repository root here is a directory under `tmp_path`; the real repository root is never
passed. Record and marker names are built from fragments.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v67_consumption_record.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest
import test_run_service_store_gates as store_gates
from test_run_service_authorization import (
    OTHER_AUTHORIZATION_ID,
    VALID_AUTHORIZATION,
    VALID_REQUEST,
)
from test_run_service_entry import _case, _first_call_then, _mismatch_manifest, _run
from test_run_service_store_gates import (
    _CLEAN_STORE,
    _REMOVE_TEMPORARY,
    record_mutation_problems,
)

import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store

RECORD_NAME: Final[str] = "v6.7-RISKMVP-" + "CONSUMPTION" + ".json"
MARKER_NAME: Final[str] = "v6.7-MILESTONE-" + "AUDIT" + ".md"
MARKER_RELATIVE_PATHS: Final[tuple[str, ...]] = (
    ".planning/" + MARKER_NAME,
    ".planning/milestones/" + MARKER_NAME,
)
SRC_STORE: Final[Path] = Path(store.__spec__.origin)


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _store_function(name: str):
    """The store's function `name`, asserted callable so a missing name is an AssertionError."""
    function = getattr(store, name, None)
    assert callable(function), f"store.{name} is not defined"
    return function


def _repository(tmp_path: Path, name: str = "repo") -> Path:
    root = tmp_path / name
    (root / ".planning").mkdir(parents=True)
    return root


def _planning_names(root: Path) -> list[str]:
    return sorted(path.name for path in (root / ".planning").iterdir())


# ---------------------------------------------------------------------------------------------
# D72-01: published once, never overwritten; a failed write leaves nothing
# ---------------------------------------------------------------------------------------------


def test_the_record_is_published_once_and_never_overwritten(tmp_path: Path) -> None:
    publish = _store_function("publish_v67_consumption_record")
    assert getattr(store, "V67_CONSUMPTION_RECORD_NAME", None) == RECORD_NAME
    root = _repository(tmp_path)
    first = b'{"run_id":"first"}\n'
    assert publish(first, repository_root=root) is None
    record = root / ".planning" / RECORD_NAME
    assert record.read_bytes() == first
    assert _planning_names(root) == [RECORD_NAME]
    # The same bytes again (a resumed run of the same id) are idempotent.
    assert publish(first, repository_root=root) is None
    assert record.read_bytes() == first
    with pytest.raises(store.StoreRefusedError) as caught:
        publish(b'{"run_id":"second"}\n', repository_root=root)
    assert caught.value.code == store.STORE_RECORD_EXISTS
    assert record.read_bytes() == first
    assert _planning_names(root) == [RECORD_NAME]


def test_a_record_write_failure_leaves_no_record_and_no_temporary_file(tmp_path: Path) -> None:
    publish = _store_function("publish_v67_consumption_record")
    bare = tmp_path / "bare"
    bare.mkdir()
    with pytest.raises(store.StoreRefusedError) as caught:
        publish(b"{}\n", repository_root=bare)
    assert caught.value.code == store.STORE_WRITE_FAILED
    assert sorted(bare.iterdir()) == []

    root = _repository(tmp_path)

    def refused_link(*_arguments: object, **_keywords: object) -> None:
        raise PermissionError("planted link failure")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(store.os, "link", refused_link)
        with pytest.raises(store.StoreRefusedError) as caught:
            publish(b"{}\n", repository_root=root)
    assert caught.value.code == store.STORE_WRITE_FAILED
    assert _planning_names(root) == []


# ---------------------------------------------------------------------------------------------
# D72-04: the marker and record checks see files and dangling links
# ---------------------------------------------------------------------------------------------


def test_the_close_marker_and_record_checks_see_files_and_dangling_links(tmp_path: Path) -> None:
    marker_exists = _store_function("v67_close_marker_exists")
    record_exists = _store_function("v67_consumption_record_exists")
    assert getattr(store, "V67_CLOSE_MARKER_RELATIVE_PATHS", None) == MARKER_RELATIVE_PATHS
    absent = _repository(tmp_path, "absent")
    assert marker_exists(repository_root=absent) is False
    assert record_exists(repository_root=absent) is False
    for index, relative in enumerate(MARKER_RELATIVE_PATHS):
        root = _repository(tmp_path, f"marker{index}")
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"closed\n")
        assert marker_exists(repository_root=root) is True, relative
        assert record_exists(repository_root=root) is False, relative
    root = _repository(tmp_path, "record")
    (root / ".planning" / RECORD_NAME).write_bytes(b"{}\n")
    assert record_exists(repository_root=root) is True
    assert marker_exists(repository_root=root) is False

    nowhere = tmp_path / "nowhere"
    links = [(relative, marker_exists) for relative in MARKER_RELATIVE_PATHS]
    links.append((".planning/" + RECORD_NAME, record_exists))
    for index, (relative, check) in enumerate(links):
        root = _repository(tmp_path, f"link{index}")
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.symlink_to(nowhere)
        except OSError as exc:
            reason = f"the OS refused to create a symlink: {type(exc).__name__}"
            print(reason)
            pytest.skip(reason)
        assert not path.exists() and path.is_symlink()
        assert check(repository_root=root) is True, relative


# ---------------------------------------------------------------------------------------------
# R72-E1: the `_remove_temporary` caller allowlist admits exactly the two named callers
# ---------------------------------------------------------------------------------------------

_PUBLISH_DEF: Final[str] = "def publish(data, record_path):\n"
_OWN_REMOVE: Final[str] = _REMOVE_TEMPORARY + "(tmp_name)"
_PARAMETER_REMOVE: Final[str] = _REMOVE_TEMPORARY + "(record_path)"


def _two_caller_store(second_name: str, *, first_name: str = "_publish_exclusive") -> str:
    """`_CLEAN_STORE` with `publish` renamed `first_name`, plus `second_name` with its body."""
    assert _CLEAN_STORE.count(_PUBLISH_DEF) == 1
    body = _CLEAN_STORE.split(_PUBLISH_DEF, 1)[1]
    renamed = _CLEAN_STORE.replace(_PUBLISH_DEF, "def " + first_name + "(data, record_path):\n")
    return renamed + "\n\ndef " + second_name + "(data, record_path):\n" + body


def _problems_of(tmp_path: Path, name: str, text: str) -> list[str]:
    planted = tmp_path / f"{name}.py"
    planted.write_bytes(text.encode("utf-8"))
    return record_mutation_problems(planted)


def test_the_remove_temporary_allowlist_admits_only_the_two_named_callers(
    tmp_path: Path,
) -> None:
    allowlist = getattr(store_gates, "REMOVE_TEMPORARY_CALLERS", None)
    assert allowlist == frozenset({"_publish_exclusive", "publish_v67_consumption_record"})
    call_sites_two = _REMOVE_TEMPORARY + " call sites: 2"
    not_mkstemp = _REMOVE_TEMPORARY + " argument is not the mkstemp name"

    admitted = _two_caller_store("publish_v67_consumption_record")
    assert _problems_of(tmp_path, "admitted", admitted) == []

    stray = _two_caller_store("publish_other")
    assert call_sites_two in _problems_of(tmp_path, "stray", stray)

    twice = _two_caller_store("_publish_exclusive")
    assert call_sites_two in _problems_of(tmp_path, "twice", twice)

    head, tail = admitted.rsplit(_OWN_REMOVE, 1)
    wrong_name = head + _PARAMETER_REMOVE + tail
    problems = _problems_of(tmp_path, "wrong_name", wrong_name)
    assert not_mkstemp in problems
    assert call_sites_two not in problems

    assert _problems_of(tmp_path, "clean", _CLEAN_STORE) == []
    assert record_mutation_problems(SRC_STORE) == []


# ---------------------------------------------------------------------------------------------
# Task 2 (entry): new starts refused under every id; the record written for the v6.7 id only
# ---------------------------------------------------------------------------------------------

V67_ID_TEXT: Final[str] = "RSA-V67-" + "RISKMVP-42AA362C"
RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "authorization_id",
        "run_id",
        "manifest_sha256",
        "target_repository",
        "commit_sha",
    }
)


def _entry_name(name: str):
    value = getattr(entry, name, None)
    assert value is not None, f"entry.{name} is not defined"
    return value


def _v67_id() -> str:
    value = getattr(entry, "V67_RUN_AUTHORIZATION_ID", None)
    assert isinstance(value, str), "entry.V67_RUN_AUTHORIZATION_ID is not defined"
    return value


def _inputs_for(authorization_id: str) -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    authorization = copy.deepcopy(VALID_AUTHORIZATION)
    request["run_authorization_id"] = authorization_id
    authorization["authorization_id"] = authorization_id
    return {"request": request, "authorization": authorization}


def _v67_inputs() -> dict:
    return _inputs_for(_v67_id())


def _record_path(repository_root: Path) -> Path:
    return repository_root / ".planning" / RECORD_NAME


def _plant_record(repository_root: Path) -> None:
    publish = _store_function("publish_v67_consumption_record")
    publish(b'{"planted":true}\n', repository_root=repository_root)
    assert _record_path(repository_root).is_file()


def _plant_marker(repository_root: Path, relative: str) -> None:
    path = repository_root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"closed\n")


def _store_listing(store_root: Path) -> list[str]:
    return sorted(path.relative_to(store_root).as_posix() for path in store_root.rglob("*"))


def _assert_refused(envelope: dict, code_name: str) -> None:
    code = _entry_name(code_name)
    assert envelope["reason_code"] == code, envelope
    assert envelope["submission"] is None, envelope
    assert envelope["run_id"] is None, envelope
    assert entry.exit_code_of(envelope) == 35, envelope


def _assert_new_start_refused(case: tuple[Path, Path], code_name: str, **inputs: object) -> None:
    store_root, repository_root = case
    before = _store_listing(store_root)
    envelope = _run(store_root, repository_root, **inputs)
    _assert_refused(envelope, code_name)
    assert _store_listing(store_root) == before


def _sealed_v67_run(tmp_path: Path) -> tuple[Path, Path, dict]:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, **_v67_inputs())
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["terminal_state"] == "SEALED", envelope
    return store_root, repository_root, envelope


def _assert_record_of(repository_root: Path, envelope: dict, authorization_id: str) -> dict:
    data = _record_path(repository_root).read_bytes()
    record = json.loads(data)
    assert set(record) == RECORD_KEYS, sorted(record)
    assert record["record_kind"] == "V67_RISKMVP_CONSUMPTION"
    assert record["schema_version"] == 1
    assert record["run_id"] == envelope["run_id"]
    assert record["authorization_id"] == authorization_id
    assert record["target_repository"] == VALID_REQUEST["target_repository"]
    assert record["commit_sha"] == VALID_REQUEST["commit_sha"]
    assert len(record["manifest_sha256"]) == 64
    assert sorted(path.name for path in (repository_root / ".planning").iterdir()) == [RECORD_NAME]
    return record


# The three load-bearing helpers: each passes armed and raises AssertionError disarmed.


def _close_marker_refusal_holds(tmp_path: Path) -> None:
    case = _case(tmp_path)
    _plant_marker(case[1], MARKER_RELATIVE_PATHS[0])
    _assert_new_start_refused(case, "SVC_AUTHORIZATION_EXPIRED")


def _record_refusal_holds(tmp_path: Path) -> None:
    case = _case(tmp_path)
    _plant_record(case[1])
    _assert_new_start_refused(case, "SVC_CONSUMPTION_RECORD_EXISTS")


def _record_write_holds(tmp_path: Path) -> None:
    _store_root, repository_root, envelope = _sealed_v67_run(tmp_path)
    assert _record_path(repository_root).is_file(), "no record after a v6.7-id run"
    _assert_record_of(repository_root, envelope, _v67_id())


def _leg(name: str, holds, tmp_path: Path, attribute: str, replacement) -> None:
    holds(tmp_path)
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(store, attribute, replacement)
        with pytest.raises(AssertionError) as caught:
            holds(tmp_path)
    print(f"RED {name} {type(caught.value).__name__}")
    holds(tmp_path)


def _never(**_keywords: object) -> bool:
    return False


def _no_write(_data: bytes, **_keywords: object) -> None:
    return None


# T-72-01 / RREC-01


def test_run_refuses_a_new_start_when_the_record_exists(tmp_path: Path) -> None:
    case = _case(tmp_path)
    _plant_record(case[1])
    _assert_new_start_refused(case, "SVC_CONSUMPTION_RECORD_EXISTS")
    case = _case(tmp_path)
    _plant_record(case[1])
    _assert_new_start_refused(case, "SVC_CONSUMPTION_RECORD_EXISTS", **_v67_inputs())


# D72-04


@pytest.mark.parametrize("relative", MARKER_RELATIVE_PATHS, ids=["planning", "archived"])
def test_run_refuses_a_new_start_after_the_v67_close(tmp_path: Path, relative: str) -> None:
    case = _case(tmp_path)
    _plant_marker(case[1], relative)
    _assert_new_start_refused(case, "SVC_AUTHORIZATION_EXPIRED")
    case = _case(tmp_path)
    _plant_marker(case[1], relative)
    _assert_new_start_refused(case, "SVC_AUTHORIZATION_EXPIRED", **_v67_inputs())


def test_the_close_marker_is_checked_before_the_record(tmp_path: Path) -> None:
    for relative in MARKER_RELATIVE_PATHS:
        case = _case(tmp_path)
        _plant_record(case[1])
        _plant_marker(case[1], relative)
        _assert_new_start_refused(case, "SVC_AUTHORIZATION_EXPIRED")


# D72-02 / RREC-01: written at the consumption point, whatever the outcome


def test_the_record_is_written_once_at_the_consumption_point_whatever_the_outcome(
    tmp_path: Path,
) -> None:
    _store_root, repository_root, sealed = _sealed_v67_run(tmp_path)
    _assert_record_of(repository_root, sealed, _v67_id())

    def raising(**_arguments: object) -> object:
        raise RuntimeError("planted failure after consumption")

    store_root, repository_root = _case(tmp_path)
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(entry, "_acquire_document", raising)
        failed = _run(store_root, repository_root, **_v67_inputs())
    assert failed["submission"] == "RUN_OPENED", failed
    assert (failed["terminal_state"], failed["reason_code"]) == (
        "FAILED",
        "SVC_RUN_RAISED_UNEXPECTEDLY",
    ), failed
    _assert_record_of(repository_root, failed, _v67_id())


# R72-E1 / T-72-63


def test_the_record_is_written_for_the_v67_authorization_id(tmp_path: Path) -> None:
    assert _v67_id() == V67_ID_TEXT
    _store_root, repository_root, envelope = _sealed_v67_run(tmp_path)
    record = _assert_record_of(repository_root, envelope, V67_ID_TEXT)
    assert record["authorization_id"] == _v67_id()


# R72-E1 / T-72-62


def test_a_non_v67_id_writes_no_record_and_is_still_refused_once_the_record_exists(
    tmp_path: Path,
) -> None:
    _v67_id()
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["submission"] == "RUN_OPENED", envelope
    assert envelope["terminal_state"] == "SEALED", envelope
    assert sorted((repository_root / ".planning").iterdir()) == []
    _plant_record(repository_root)
    _assert_new_start_refused(
        (store_root, repository_root),
        "SVC_CONSUMPTION_RECORD_EXISTS",
        **_inputs_for(OTHER_AUTHORIZATION_ID),
    )


# D72-02: a start refused before the consumption point consumes nothing


def test_a_start_refused_before_the_consumption_point_writes_no_record(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    with pytest.MonkeyPatch.context() as patch:
        _first_call_then(patch, _mismatch_manifest)
        blocked = _run(store_root, repository_root, **_v67_inputs())
    assert blocked["submission"] == "RUN_OPENED", blocked
    assert (blocked["terminal_state"], blocked["reason_code"]) == (
        "BLOCKED",
        "SVC_FIXTURE_CORPUS_MISMATCH",
    ), blocked
    assert sorted((repository_root / ".planning").iterdir()) == []

    store_root, repository_root = _case(tmp_path)
    empty = tmp_path / "empty_fixture"
    empty.mkdir()
    refused = _run(store_root, repository_root, fixture_directory=empty, **_v67_inputs())
    assert refused["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", refused
    assert sorted((repository_root / ".planning").iterdir()) == []

    # The refused start consumed nothing: the corrected start runs and writes the record.
    sealed = _run(store_root, repository_root, **_v67_inputs())
    assert sealed["terminal_state"] == "SEALED", sealed
    _assert_record_of(repository_root, sealed, _v67_id())


# R72-03: new starts only; the consumed run's duplicate is still answered


def test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered(
    tmp_path: Path,
) -> None:
    store_root, repository_root, first = _sealed_v67_run(tmp_path)
    record_bytes = _record_path(repository_root).read_bytes()
    duplicate = _run(store_root, repository_root, **_v67_inputs())
    assert duplicate["submission"] == "RUN_EXISTS", duplicate
    assert duplicate["run_id"] == first["run_id"], duplicate
    assert duplicate["terminal_state"] == "SEALED", duplicate
    assert duplicate["reason_code"] is None, duplicate
    assert duplicate["terminal_record_sha256"] == first["terminal_record_sha256"], duplicate
    assert entry.exit_code_of(duplicate) == 0
    _assert_new_start_refused((store_root, repository_root), "SVC_CONSUMPTION_RECORD_EXISTS")
    assert _record_path(repository_root).read_bytes() == record_bytes


# T-72-09


def test_the_record_holds_no_absolute_path(tmp_path: Path) -> None:
    store_root, repository_root, envelope = _sealed_v67_run(tmp_path)
    _assert_record_of(repository_root, envelope, _v67_id())
    text = _record_path(repository_root).read_bytes().decode("utf-8")
    for root in (tmp_path, store_root, repository_root):
        for spelling in {str(root), root.as_posix(), str(root).replace("\\", "\\\\")}:
            assert spelling not in text, spelling
    for value in json.loads(text).values():
        if isinstance(value, str):
            assert not value.startswith(("/", "\\")), value
            assert not (len(value) > 1 and value[1] == ":"), value


# SC2 / T-72-02: each refusal clause and the write are load-bearing, in memory


def test_the_close_marker_refusal_is_load_bearing(tmp_path: Path) -> None:
    _leg(
        "test_the_close_marker_refusal_is_load_bearing",
        _close_marker_refusal_holds,
        tmp_path,
        "v67_close_marker_exists",
        _never,
    )


def test_the_record_refusal_is_load_bearing(tmp_path: Path) -> None:
    _leg(
        "test_the_record_refusal_is_load_bearing",
        _record_refusal_holds,
        tmp_path,
        "v67_consumption_record_exists",
        _never,
    )


def test_the_record_write_is_load_bearing(tmp_path: Path) -> None:
    _leg(
        "test_the_record_write_is_load_bearing",
        _record_write_holds,
        tmp_path,
        "publish_v67_consumption_record",
        _no_write,
    )
