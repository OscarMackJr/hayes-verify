"""Phase 43 plan 01: the corpus-digest binding (D43-02) and the sealed-file store surface (R43-01).

What this file proves:

* D43-02: the run manifest binds an injected `fixture_corpus_sha256`. `manifest_for` binds it
  verbatim and refuses a malformed one; the manifest schema and `manifest_is_well_formed` reject a
  malformed or missing one; `submit_request` refuses a malformed one before anything is written,
  so it is a caller error and never journaled (R42-02 class). A run opened with the clean corpus
  digest has the pre-registered manifest bytes.
* R43-01 / TERM-01: the store's three narrow functions, `publish_package`,
  `publish_terminal_record` and `read_sealed_files`, take required keyword-only roots; each sealed
  file is written once under its fixed name (`package.json`, `terminal.json`) and a second publish
  is refused `STORE_RECORD_EXISTS` with the first bytes unchanged; only an opened run can hold
  one; a refused root and a link below the root are refused; a read failure is
  `STORE_LOG_NOT_INTACT` carrying only the error's type name; and none of the functions reaches
  the manifest writer.

What it does not prove: how the run entry uses this surface. That is plans 43-04 and 43-05.

Every store here is a directory made by the test under `tmp_path`, beside a fake repository root
of its own; nothing is written under the real repository. Every junction a test makes is
registered in this file's `_LINKS` and removed by the autouse `_remove_links` fixture. Expected
codes and file names are spelled out literally, never read from the store's constants.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_store_sealed.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import itertools
import json
import os
import sys
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_store import _make_junction, _remove_registered_links

import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain

REPO_ROOT = Path(__file__).resolve().parent.parent
STORE_SOURCE: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "run_service_store.py"
MANIFEST_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "run_service_manifest.schema.json").read_text(encoding="utf-8")
)

HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 43 stand-in hayes commit").hexdigest()
CLEAN_CORPUS_SHA256: Final[str] = (
    "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
)
MISMATCH_CORPUS_SHA256: Final[str] = (
    "e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f"
)
CLEAN_MANIFEST_SHA256: Final[str] = (
    "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
)
CLEAN_MANIFEST_LENGTH: Final[int] = 1516
BAD_CORPUS_DIGESTS: Final[tuple[object, ...]] = (
    CLEAN_CORPUS_SHA256[:63],
    CLEAN_CORPUS_SHA256.upper(),
    None,
    42,
    CLEAN_CORPUS_SHA256 + "\n",
)
SEALED_FUNCTION_NAMES: Final[tuple[str, ...]] = (
    "publish_package",
    "publish_terminal_record",
    "read_sealed_files",
)

_UNIQUE = itertools.count()
_LINKS: list[Path] = []


@pytest.fixture(autouse=True)
def _remove_links():
    yield
    _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# Helpers: a store and a fake repository under tmp_path
# ---------------------------------------------------------------------------------------------


def _store(tmp_path: Path) -> tuple[Path, Path]:
    """A fresh `(store_root, repository_root)` pair in its own subdirectory of `tmp_path`. The
    fake repository has an empty `.git/`, `docs/`, `evidence/`, `generated/` and `.planning/`;
    the store root is a sibling of it, so it is outside every protected tree."""
    case = tmp_path / f"case{next(_UNIQUE)}"
    store_root = case / "store"
    repository_root = case / "repo"
    store_root.mkdir(parents=True)
    (repository_root / "docs").mkdir(parents=True)
    (repository_root / ".git").mkdir()
    for name in ("evidence", "generated", ".planning"):
        (repository_root / name).mkdir()
    return store_root, repository_root


def _roots(store_root: Path, repository_root: Path) -> dict:
    return {"store_root": store_root, "repository_root": repository_root}


def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)


def _authorization() -> dict:
    return copy.deepcopy(VALID_AUTHORIZATION)


def _manifest(fixture_corpus_sha256: str = CLEAN_CORPUS_SHA256) -> dict:
    return chain.manifest_for(
        _request(),
        _authorization(),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=fixture_corpus_sha256,
    )


def _submit(store_root: Path, repository_root: Path, request: object, corpus: object) -> tuple:
    return store.submit_request(
        request,
        _authorization(),
        consumed_ids=frozenset(),
        now=NOW,
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=corpus,
        **_roots(store_root, repository_root),
    )


def _open_run(store_root: Path, repository_root: Path) -> str:
    outcome, run_id = _submit(store_root, repository_root, _request(), CLEAN_CORPUS_SHA256)
    assert outcome == "RUN_OPENED", outcome
    return run_id


def _tree(root: Path) -> list[tuple[str, bytes | None]]:
    """Every path below `root` as sorted `(relative path, bytes or None for a directory)`."""
    found: list[tuple[str, bytes | None]] = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        found.append((relative, path.read_bytes() if path.is_file() else None))
    return found


def _code_of(call) -> str:
    with pytest.raises(store.StoreRefusedError) as raised:
        call()
    return raised.value.code


def _sealed_calls(run_id: str, roots: dict) -> dict:
    return {
        "publish_package": lambda: store.publish_package(b"package", run_id=run_id, **roots),
        "publish_terminal_record": lambda: store.publish_terminal_record(
            b"terminal", run_id=run_id, **roots
        ),
        "read_sealed_files": lambda: store.read_sealed_files(run_id=run_id, **roots),
    }


# ---------------------------------------------------------------------------------------------
# D43-02: the corpus digest is bound in the manifest
# ---------------------------------------------------------------------------------------------


def test_the_manifest_binds_the_injected_fixture_corpus_digest() -> None:
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    clean = _manifest(CLEAN_CORPUS_SHA256)
    mismatch = _manifest(MISMATCH_CORPUS_SHA256)
    assert clean["fixture_corpus_sha256"] == CLEAN_CORPUS_SHA256
    assert mismatch["fixture_corpus_sha256"] == MISMATCH_CORPUS_SHA256
    clean_digest = hashlib.sha256(chain.record_bytes(clean)).hexdigest()
    mismatch_digest = hashlib.sha256(chain.record_bytes(mismatch)).hexdigest()
    assert clean_digest != mismatch_digest
    for manifest in (clean, mismatch):
        assert validator.is_valid(manifest)
        assert chain.manifest_is_well_formed(manifest) is True
    for bad in BAD_CORPUS_DIGESTS:
        with pytest.raises(ValueError):
            _manifest(bad)  # type: ignore[arg-type]
        planted = copy.deepcopy(clean)
        planted["fixture_corpus_sha256"] = bad
        assert not validator.is_valid(planted), repr(bad)
        assert chain.manifest_is_well_formed(planted) is False, repr(bad)
    removed = copy.deepcopy(clean)
    del removed["fixture_corpus_sha256"]
    assert not validator.is_valid(removed)
    assert chain.manifest_is_well_formed(removed) is False


def test_submit_refuses_a_malformed_fixture_corpus_digest_before_writing(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    for bad in BAD_CORPUS_DIGESTS:
        for request in (_request(), 42):
            with pytest.raises(ValueError):
                _submit(store_root, repository_root, request, bad)
            assert list(store_root.iterdir()) == [], repr(bad)
    assert not (store_root / "runs").exists()
    assert not (store_root / "journal").exists()


def test_an_opened_run_binds_the_corpus_digest_in_its_manifest(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    run_id = _open_run(store_root, repository_root)
    data = (store_root / "runs" / run_id / "manifest.json").read_bytes()
    assert len(data) == CLEAN_MANIFEST_LENGTH
    assert hashlib.sha256(data).hexdigest() == CLEAN_MANIFEST_SHA256
    assert json.loads(data.decode("utf-8"))["fixture_corpus_sha256"] == CLEAN_CORPUS_SHA256


# ---------------------------------------------------------------------------------------------
# R43-01: the sealed-file surface
# ---------------------------------------------------------------------------------------------


def test_the_sealed_file_functions_take_required_keyword_roots() -> None:
    for name in SEALED_FUNCTION_NAMES:
        parameters = inspect.signature(getattr(store, name)).parameters
        for keyword in ("run_id", "store_root", "repository_root"):
            parameter = parameters[keyword]
            assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, (name, keyword)
            assert parameter.default is inspect.Parameter.empty, (name, keyword)
    assert store.PACKAGE_FILE_NAME == "package.json"
    assert store.TERMINAL_FILE_NAME == "terminal.json"


def test_a_sealed_file_is_written_once(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _open_run(store_root, repository_root)
    run_directory = store_root / "runs" / run_id
    cases = (
        (store.publish_package, "package.json", b'{"package": "first"}'),
        (store.publish_terminal_record, "terminal.json", b'{"terminal": "first"}'),
    )
    for publish, file_name, first in cases:
        assert publish(first, run_id=run_id, **roots) == file_name
        path = run_directory / file_name
        assert path.read_bytes() == first
        for second in (first, first + b" "):
            with pytest.raises(store.StoreRefusedError) as raised:
                publish(second, run_id=run_id, **roots)
            assert raised.value.code == "STORE_RECORD_EXISTS"
            assert path.read_bytes() == first
            assert os.stat(path).st_nlink == 1
            leftovers = [p.name for p in run_directory.iterdir() if p.name.startswith(".record-")]
            assert leftovers == []


def test_a_sealed_file_needs_an_opened_run(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    absent_run = "SVC-" + "d" * 64
    found = {label: _code_of(call) for label, call in _sealed_calls(absent_run, roots).items()}
    assert found == {label: "STORE_RUN_ABSENT" for label in SEALED_FUNCTION_NAMES}, found
    assert list(store_root.iterdir()) == []
    for malformed in ("SVC-" + "d" * 63, "svc-" + "d" * 64, 42, None):
        for call in _sealed_calls(malformed, roots).values():  # type: ignore[arg-type]
            with pytest.raises(ValueError):
                call()
    assert list(store_root.iterdir()) == []
    run_id = _open_run(store_root, repository_root)
    before = _tree(store_root)
    for publish in (store.publish_package, store.publish_terminal_record):
        for data in ("text", bytearray(b"bytes")):
            with pytest.raises(TypeError):
                publish(data, run_id=run_id, **roots)  # type: ignore[arg-type]
    assert _tree(store_root) == before
    assert not (store_root / "runs" / run_id / "package.json").exists()
    assert not (store_root / "runs" / run_id / "terminal.json").exists()


def _terminal_run(tmp_path: Path) -> tuple[str, dict, Path]:
    """An opened run that already holds `terminal.json`: `(run_id, roots, run directory)`."""
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _open_run(store_root, repository_root)
    terminal = b'{"terminal": "first"}'
    assert store.publish_terminal_record(terminal, run_id=run_id, **roots) == "terminal.json"
    return run_id, roots, store_root / "runs" / run_id


def test_a_package_cannot_be_published_into_a_run_with_a_terminal_record(tmp_path: Path) -> None:
    """T-43-64 / D49-03: once a run holds `terminal.json`, `publish_package` is refused
    `STORE_RECORD_EXISTS` with the run id as detail and the run directory unchanged.

    The check sits after the run-id, link and manifest checks, so a malformed run id still raises
    ValueError and a run with no manifest still answers `STORE_RUN_ABSENT` even beside a planted
    `terminal.json`. The rule is package-only: a package then a terminal record both publish. The
    window between the check and the exclusive publish is the accepted race, threat row T-49-04.
    """
    run_id, roots, run_directory = _terminal_run(tmp_path)
    before = _tree(run_directory)
    with pytest.raises(store.StoreRefusedError) as raised:
        store.publish_package(b'{"package": "late"}', run_id=run_id, **roots)
    assert raised.value.code == "STORE_RECORD_EXISTS"
    assert raised.value.detail == run_id
    assert _tree(run_directory) == before
    assert not (run_directory / "package.json").exists()

    for malformed in (42, "RUN-" + run_id[4:]):
        with pytest.raises(ValueError):
            store.publish_package(b"package", run_id=malformed, **roots)  # type: ignore[arg-type]
    absent_run = "SVC-" + "d" * 64
    absent_directory = run_directory.parent / absent_run
    absent_directory.mkdir()
    (absent_directory / "terminal.json").write_bytes(b'{"terminal": "planted"}')

    def absent_publish() -> str:
        return store.publish_package(b"package", run_id=absent_run, **roots)

    assert _code_of(absent_publish) == "STORE_RUN_ABSENT"
    assert sorted(path.name for path in absent_directory.iterdir()) == ["terminal.json"]
    assert _tree(run_directory) == before

    store_root, repository_root = _store(tmp_path)
    fresh = _roots(store_root, repository_root)
    fresh_run = _open_run(store_root, repository_root)
    package = b'{"package": "first"}'
    terminal = b'{"terminal": "first"}'
    assert store.publish_package(package, run_id=fresh_run, **fresh) == "package.json"
    assert store.publish_terminal_record(terminal, run_id=fresh_run, **fresh) == "terminal.json"
    assert store.read_sealed_files(run_id=fresh_run, **fresh) == (package, terminal)


def test_the_package_into_terminal_refusal_is_load_bearing(tmp_path: Path) -> None:
    """S9 / D49-03: with `_terminal_record_present` rebound in memory to answer False, a package
    publishes beside the terminal record; restored, a fresh terminal run refuses it again."""
    run_id, roots, run_directory = _terminal_run(tmp_path)
    late = b'{"package": "late"}'

    def publish(target: str, target_roots: dict) -> str:
        return store.publish_package(late, run_id=target, **target_roots)

    assert _code_of(lambda: publish(run_id, roots)) == "STORE_RECORD_EXISTS"
    original = store._terminal_record_present
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(store, "_terminal_record_present", lambda *_arguments: False)
        assert publish(run_id, roots) == "package.json"
        assert (run_directory / "package.json").read_bytes() == late
        assert (run_directory / "terminal.json").is_file()
    finally:
        disarm.undo()
    assert store._terminal_record_present is original
    fresh_run, fresh, fresh_directory = _terminal_run(tmp_path)
    assert _code_of(lambda: publish(fresh_run, fresh)) == "STORE_RECORD_EXISTS"
    assert not (fresh_directory / "package.json").exists()


def test_the_sealed_file_functions_refuse_a_refused_root(tmp_path: Path) -> None:
    _store_root, repository_root = _store(tmp_path)
    under_evidence = repository_root / "evidence" / "store"
    under_planning = repository_root / ".planning" / "store"
    under_evidence.mkdir()
    under_planning.mkdir()
    absent = repository_root.parent / "absent-store"
    cases = (
        (under_evidence, "STORE_ROOT_UNDER_PROTECTED_TREE"),
        (under_planning, "STORE_ROOT_UNDER_PLANNING"),
        (repository_root, "STORE_ROOT_IS_REPOSITORY_ROOT"),
        (absent, "STORE_ROOT_ABSENT"),
    )
    run_id = _manifest()["run_id"]
    before = _tree(repository_root.parent)
    for store_root, expected in cases:
        calls = _sealed_calls(run_id, _roots(store_root, repository_root))
        found = {label: _code_of(call) for label, call in calls.items()}
        assert found == {label: expected for label in SEALED_FUNCTION_NAMES}, (expected, found)
    assert _tree(repository_root.parent) == before
    assert not absent.exists()


def test_the_sealed_file_functions_refuse_a_link_below_the_root(tmp_path: Path) -> None:
    store_a, repository_root = _store(tmp_path)
    run_id = _open_run(store_a, repository_root)
    run_a = store_a / "runs" / run_id
    before_a = _tree(run_a)
    store_b = store_a.parent / "store-b"
    store_b.mkdir()
    _make_junction(store_a / "runs", store_b / "runs", registry=_LINKS)
    calls = _sealed_calls(run_id, _roots(store_b, repository_root))
    found = {label: _code_of(call) for label, call in calls.items()}
    assert found == {label: "STORE_ROOT_IS_A_LINK" for label in SEALED_FUNCTION_NAMES}, found
    assert _tree(run_a) == before_a

    store_c, repository_c = _store(tmp_path)
    run_c = _open_run(store_c, repository_c)
    target = store_c.parent / "junction-target"
    target.mkdir()
    _make_junction(target, store_c / "runs" / run_c / "terminal.json", registry=_LINKS)
    roots_c = _roots(store_c, repository_c)
    found_c = {
        "publish_terminal_record": _code_of(
            lambda: store.publish_terminal_record(b"terminal", run_id=run_c, **roots_c)
        ),
        "read_sealed_files": _code_of(lambda: store.read_sealed_files(run_id=run_c, **roots_c)),
    }
    assert found_c == {
        "publish_terminal_record": "STORE_ROOT_IS_A_LINK",
        "read_sealed_files": "STORE_ROOT_IS_A_LINK",
    }, found_c
    assert list(target.iterdir()) == []


def test_the_sealed_files_read_back_as_written(tmp_path: Path, monkeypatch) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _open_run(store_root, repository_root)
    package = b'{"package": "read back"}'
    terminal = b'{"terminal": "read back"}'
    assert store.read_sealed_files(run_id=run_id, **roots) == (None, None)
    store.publish_package(package, run_id=run_id, **roots)
    assert store.read_sealed_files(run_id=run_id, **roots) == (package, None)
    store.publish_terminal_record(terminal, run_id=run_id, **roots)
    assert store.read_sealed_files(run_id=run_id, **roots) == (package, terminal)

    original_read_bytes = Path.read_bytes
    original_read_failed = store._read_failed
    for failing_name in ("terminal.json", "package.json"):
        recorded: list[tuple[str, OSError, str]] = []

        def failing_read_bytes(self: Path, _name: str = failing_name) -> bytes:
            if self.name == _name:
                raise PermissionError("planted read failure")
            return original_read_bytes(self)

        def recorder(code: str, exc: OSError, _log: list = recorded):
            _log.append((code, exc, sys._getframe(1).f_code.co_name))
            return original_read_failed(code, exc)

        monkeypatch.setattr(Path, "read_bytes", failing_read_bytes)
        monkeypatch.setattr(store, "_read_failed", recorder)
        manifest, _events = store.read_run(run_id=run_id, **roots)
        assert json.loads(manifest.decode("utf-8"))["run_id"] == run_id
        assert recorded == []
        with pytest.raises(store.StoreRefusedError) as raised:
            store.read_sealed_files(run_id=run_id, **roots)
        assert raised.value.code == "STORE_LOG_NOT_INTACT"
        assert "PermissionError" in raised.value.detail
        assert "/" not in raised.value.detail and "\\" not in raised.value.detail
        assert len(recorded) == 1, (failing_name, recorded)
        code, exc, caller = recorded[0]
        assert code == "STORE_LOG_NOT_INTACT"
        assert type(exc) is PermissionError
        assert caller == "read_sealed_files"
        monkeypatch.undo()
        assert store.read_sealed_files(run_id=run_id, **roots) == (package, terminal)


def test_no_sealed_file_function_reaches_the_manifest_writer() -> None:
    tree = ast.parse(STORE_SOURCE.read_text(encoding="utf-8"))
    functions = {
        node.name: node
        for node in tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name in (*SEALED_FUNCTION_NAMES, "_publish_run_file")
    }
    assert sorted(functions) == sorted((*SEALED_FUNCTION_NAMES, "_publish_run_file"))
    forbidden = {"_write_manifest", "mkdir", "os"}
    for name, function in functions.items():
        spelled: set[str] = set()
        for node in ast.walk(function):
            if isinstance(node, ast.Name):
                spelled.add(node.id)
            elif isinstance(node, ast.Attribute):
                spelled.add(node.attr)
        assert spelled & forbidden == set(), (name, sorted(spelled & forbidden))
