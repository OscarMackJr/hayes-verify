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

Every repository root here is a directory under `tmp_path`; the real repository root is never
passed. Record and marker names are built from fragments.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v67_consumption_record.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import pytest
import test_run_service_store_gates as store_gates
from test_run_service_store_gates import (
    _CLEAN_STORE,
    _REMOVE_TEMPORARY,
    record_mutation_problems,
)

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
