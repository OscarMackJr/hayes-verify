"""Phase 44 plan 02, IDEM-03: the run store's write-once consumption ledger (D44-01..D44-03).

What this file proves:

* D44-01: an authorization id is consumed by one write-once record
  `<store_root>/consumed/<authorization_id>.json`, published by the store's exclusive link; a
  second consumption of the same id is `STORE_RECORD_EXISTS` whichever run attempts it, and the
  first record is unchanged.
* The id is checked before any path is built, and the bytes must be the canonical consumption
  record naming that id; a link or junction at `consumed/` or at a record refuses every ledger
  function with `STORE_ROOT_IS_A_LINK` (CR42-01), and that check is load-bearing.
* D44-03: `read_consumed_ids` builds the consumed set from the ledger's file names, creates
  nothing when the ledger is absent, and refuses a malformed, mismatched or unreadable record
  with `STORE_LEDGER_NOT_INTACT`, never skipping it.

What it does not prove: the command's read of the ledger, the duplicate-request path and resume
are later plans of Phase 44.

Every store here lives under `tmp_path` beside a fake repository root of its own; nothing is
written under the real repository. Codes, digests and file names are spelled literally.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_ledger.py
"""

from __future__ import annotations

import ast
import json
from inspect import Parameter, signature
from pathlib import Path
from typing import Final

import pytest
from test_run_service_store import (
    _fake_repository,
    _make_junction,
    _remove_registered_links,
    _target_snapshot,
    public_names_reaching,
)

import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
ZERO_RUN_ID: Final[str] = "SVC-" + "0" * 64
MANIFEST_SHA256: Final[str] = "570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687"
CONSUMED_AT_UTC: Final[str] = "2026-10-17T12:00:00Z"
LATER_UTC: Final[str] = "2026-10-17T12:00:07Z"
LINK: Final[str] = "STORE_ROOT_IS_A_LINK"
# R44-16: 63 characters after `RSA-` is the longest well-formed id; 64 is over-long.
LONGEST_ID: Final[str] = "RSA-" + "A" * 63
LEDGER_FUNCTIONS: Final[tuple[str, ...]] = (
    "publish_consumption",
    "read_consumption",
    "read_consumed_ids",
)

_LINKS: list[Path] = []


@pytest.fixture(autouse=True)
def _remove_ledger_links():
    yield
    _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _record(
    authorization_id: str = AUTHORIZATION_ID,
    *,
    run_id: str = RUN_ID,
    consumed_at_utc: str = CONSUMED_AT_UTC,
) -> bytes:
    return chain.record_bytes(
        chain.consumption_record_for(
            authorization_id=authorization_id,
            run_id=run_id,
            manifest_sha256=MANIFEST_SHA256,
            consumed_at_utc=consumed_at_utc,
        )
    )


def _non_canonical(authorization_id: str) -> bytes:
    document = json.loads(_record(authorization_id).decode("utf-8"))
    return (json.dumps(document, indent=1, sort_keys=True) + "\n").encode("utf-8")


def _store(tmp_path: Path) -> tuple[Path, Path]:
    """A fresh `(store_root, repository_root)`: the store is a sibling of a fake repository."""
    repository = _fake_repository(tmp_path, present=True)
    store_root = repository.parent / "store"
    store_root.mkdir()
    return store_root, repository


def _roots(store_root: Path, repository_root: Path) -> dict:
    return {"store_root": store_root, "repository_root": repository_root}


def _listing(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def _code_of(call) -> str:
    try:
        call()
    except store.StoreRefusedError as refused:
        return refused.code
    return "NOT_REFUSED"


def _planted_ledger_link(tmp_path: Path, component: str) -> tuple[Path, Path, Path]:
    """A store whose `consumed` (or whose record) is a junction into `evidence/planted` of the
    fake repository, which holds a byte copy of a published ledger record. Returns
    `(store_root, repository, target)`; the junction is registered for the teardown."""
    store_root, repository = _store(tmp_path)
    source = repository.parent / "source"
    source.mkdir()
    store.publish_consumption(
        _record(), authorization_id=AUTHORIZATION_ID, **_roots(source, repository)
    )
    target = repository / "evidence" / "planted"
    target.mkdir()
    published = source / "consumed" / "RSA-PHASE41-TEST-01.json"
    (target / "RSA-PHASE41-TEST-01.json").write_bytes(published.read_bytes())
    if component == "consumed":
        _make_junction(target, store_root / "consumed", registry=_LINKS)
    else:
        (store_root / "consumed").mkdir()
        link = store_root / "consumed" / "RSA-PHASE41-TEST-01.json"
        _make_junction(target, link, registry=_LINKS)
    return store_root, repository, target


# ---------------------------------------------------------------------------------------------
# Store ledger (D44-01, D44-03)
# ---------------------------------------------------------------------------------------------


def test_the_ledger_functions_take_required_keyword_roots() -> None:
    for function_name in LEDGER_FUNCTIONS:
        parameters = signature(getattr(store, function_name)).parameters
        names = ["store_root", "repository_root"]
        if "authorization_id" in parameters:
            names.append("authorization_id")
        for name in names:
            parameter = parameters[name]
            assert parameter.kind is Parameter.KEYWORD_ONLY, (function_name, name)
            assert parameter.default is Parameter.empty, (function_name, name)
    assert "authorization_id" in signature(store.publish_consumption).parameters
    assert "authorization_id" in signature(store.read_consumption).parameters
    assert store.CONSUMED_DIRECTORY_NAME == "consumed"


def test_a_ledger_record_is_published_once_under_its_authorization_id(tmp_path: Path) -> None:
    store_root, repository = _store(tmp_path)
    data = _record()
    name = store.publish_consumption(
        data, authorization_id="RSA-PHASE41-TEST-01", **_roots(store_root, repository)
    )
    assert name == "RSA-PHASE41-TEST-01.json"
    path = store_root / "consumed" / "RSA-PHASE41-TEST-01.json"
    assert path.read_bytes() == data
    assert path.stat().st_nlink == 1
    assert not any(".record-" in entry for entry in _listing(store_root))


def test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it(
    tmp_path: Path,
) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    first = _record()
    store.publish_consumption(first, authorization_id="RSA-PHASE41-TEST-01", **roots)
    attempts = {
        "same_run": _record(consumed_at_utc=LATER_UTC),
        "another_run": _record(run_id=ZERO_RUN_ID),
    }
    for label, data in attempts.items():
        with pytest.raises(store.StoreRefusedError) as raised:
            store.publish_consumption(data, authorization_id="RSA-PHASE41-TEST-01", **roots)
        assert raised.value.code == "STORE_RECORD_EXISTS", label
    consumed = store_root / "consumed"
    assert (consumed / "RSA-PHASE41-TEST-01.json").read_bytes() == first
    assert sorted(entry.name for entry in consumed.iterdir()) == ["RSA-PHASE41-TEST-01.json"]


PLANTED_IDS: Final[tuple[object, ...]] = (
    "..\\x",
    "RSA-a",
    "RSA-" + "A" * 64,
    "RSA-ABC.",
    "RSA-ABC/..",
    "",
    None,
)


def test_a_planted_authorization_id_is_refused_before_any_path_is_built(tmp_path: Path) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    for planted in PLANTED_IDS:
        with pytest.raises(ValueError):
            store.publish_consumption(_record(), authorization_id=planted, **roots)
        with pytest.raises(ValueError):
            store.read_consumption(authorization_id=planted, **roots)
    assert _listing(store_root) == []
    # R44-16: the longest well-formed id (63 characters after `RSA-`) is accepted.
    other_root, other_repository = _store(tmp_path)
    data = _record(LONGEST_ID)
    other = _roots(other_root, other_repository)
    assert store.publish_consumption(data, authorization_id=LONGEST_ID, **other) == (
        LONGEST_ID + ".json"
    )
    assert store.read_consumption(authorization_id=LONGEST_ID, **other) == data


def test_a_record_that_does_not_name_its_id_is_refused_before_writing(tmp_path: Path) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    with pytest.raises(ValueError):
        store.publish_consumption(_record(), authorization_id="RSA-PHASE44-OTHER", **roots)
    for data in (b"{}\n", _non_canonical("RSA-PHASE41-TEST-01")):
        with pytest.raises(ValueError):
            store.publish_consumption(data, authorization_id="RSA-PHASE41-TEST-01", **roots)
    for data in (_record().decode("utf-8"), bytearray(_record())):
        with pytest.raises(TypeError):
            store.publish_consumption(data, authorization_id="RSA-PHASE41-TEST-01", **roots)
    assert _listing(store_root) == []


def test_read_consumed_ids_creates_nothing_when_absent(tmp_path: Path) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    found = store.read_consumed_ids(**roots)
    assert type(found) is frozenset
    assert found == frozenset()
    assert not (store_root / "consumed").exists()
    assert store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots) is None
    assert _listing(store_root) == []


def test_read_consumed_ids_returns_every_published_id(tmp_path: Path) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    first = _record("RSA-PHASE41-TEST-01")
    second = _record("RSA-PHASE44-OTHER")
    store.publish_consumption(first, authorization_id="RSA-PHASE41-TEST-01", **roots)
    store.publish_consumption(second, authorization_id="RSA-PHASE44-OTHER", **roots)
    assert store.read_consumed_ids(**roots) == frozenset(
        {"RSA-PHASE41-TEST-01", "RSA-PHASE44-OTHER"}
    )
    assert store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots) == first
    assert store.read_consumption(authorization_id="RSA-PHASE44-OTHER", **roots) == second


LEDGER_PLANTS: Final[tuple[tuple[str, str, bytes], ...]] = (
    ("empty_object", "RSA-PHASE44-PLANT.json", b"{}\n"),
    ("another_ids_record", "RSA-PHASE44-PLANT.json", _record("RSA-PHASE41-TEST-01")),
    ("non_canonical", "RSA-PHASE44-PLANT.json", _non_canonical("RSA-PHASE44-PLANT")),
    ("name_not_an_id", "rsa-lower.json", _record("RSA-PHASE41-TEST-01")),
)


def test_a_malformed_or_mismatched_ledger_file_is_refused_never_skipped(tmp_path: Path) -> None:
    for label, name, planted in LEDGER_PLANTS:
        store_root, repository = _store(tmp_path)
        roots = _roots(store_root, repository)
        store.publish_consumption(_record(), authorization_id="RSA-PHASE41-TEST-01", **roots)
        (store_root / "consumed" / name).write_bytes(planted)
        with pytest.raises(store.StoreRefusedError) as raised:
            store.read_consumed_ids(**roots)
        assert raised.value.code == "STORE_LEDGER_NOT_INTACT", label
        if name == "RSA-PHASE44-PLANT.json":
            with pytest.raises(store.StoreRefusedError) as raised:
                store.read_consumption(authorization_id="RSA-PHASE44-PLANT", **roots)
            assert raised.value.code == "STORE_LEDGER_NOT_INTACT", label
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    store.publish_consumption(_record(), authorization_id="RSA-PHASE41-TEST-01", **roots)
    consumed = store_root / "consumed"
    (consumed / ".record-planted.tmp").write_bytes(b"{}\n")
    (consumed / "notes.txt").write_bytes(b"not a record\n")
    assert store.read_consumed_ids(**roots) == frozenset({"RSA-PHASE41-TEST-01"})
    assert (consumed / ".record-planted.tmp").is_file()
    assert (consumed / "notes.txt").is_file()


def test_the_ledger_read_refuses_a_read_failure_with_its_own_code(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository = _store(tmp_path)
    roots = _roots(store_root, repository)
    data = _record()
    store.publish_consumption(data, authorization_id="RSA-PHASE41-TEST-01", **roots)
    original = Path.read_bytes

    def failing(self: Path) -> bytes:
        if self.parent.name == "consumed":
            raise PermissionError("planted")
        return original(self)

    monkeypatch.setattr(Path, "read_bytes", failing)
    calls = (
        lambda: store.read_consumed_ids(**roots),
        lambda: store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots),
    )
    for call in calls:
        with pytest.raises(store.StoreRefusedError) as raised:
            call()
        assert raised.value.code == "STORE_LEDGER_NOT_INTACT"
        assert "PermissionError" in raised.value.detail
        assert "/" not in raised.value.detail and "\\" not in raised.value.detail
    monkeypatch.undo()
    assert store.read_consumed_ids(**roots) == frozenset({"RSA-PHASE41-TEST-01"})
    assert store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots) == data


@pytest.mark.parametrize("component", ("consumed", "record"))
def test_a_link_at_consumed_is_refused_on_every_path(tmp_path: Path, component: str) -> None:
    store_root, repository, target = _planted_ledger_link(tmp_path, component)
    roots = _roots(store_root, repository)
    before = _target_snapshot(target)
    assert before != []
    assert store.store_root_refusal(**roots) is None
    calls = {
        "publish_consumption": lambda: store.publish_consumption(
            _record(), authorization_id="RSA-PHASE41-TEST-01", **roots
        ),
        "read_consumption": lambda: store.read_consumption(
            authorization_id="RSA-PHASE41-TEST-01", **roots
        ),
        "read_consumed_ids": lambda: store.read_consumed_ids(**roots),
    }
    found = {label: _code_of(call) for label, call in calls.items()}
    assert found == {label: "STORE_ROOT_IS_A_LINK" for label in calls}, found
    assert _target_snapshot(target) == before
    assert not any(name.startswith(".record-") for name, _data in _target_snapshot(target))


@pytest.mark.parametrize("component", ("consumed", "record"))
def test_the_consumed_link_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, component: str
) -> None:
    store_root, repository, target = _planted_ledger_link(tmp_path, component)
    roots = _roots(store_root, repository)
    before_state = _target_snapshot(target)

    def outcome() -> str:
        return _code_of(
            lambda: store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots)
        )

    refused = outcome()
    monkeypatch.setattr(store, "_link_free", lambda *_a, **_k: True)
    disarmed = outcome()
    monkeypatch.undo()
    restored = outcome()
    assert (refused, disarmed, restored) == (LINK, "NOT_REFUSED", LINK)
    assert _target_snapshot(target) == before_state


def _ledger_codes(roots: dict) -> list[str]:
    """The outcome of each of the three ledger functions under `roots`."""
    calls = (
        lambda: store.publish_consumption(
            _record(), authorization_id="RSA-PHASE41-TEST-01", **roots
        ),
        lambda: store.read_consumption(authorization_id="RSA-PHASE41-TEST-01", **roots),
        lambda: store.read_consumed_ids(**roots),
    )
    return [_code_of(call) for call in calls]


def test_the_ledger_functions_refuse_a_refused_root(tmp_path: Path) -> None:
    repository = _fake_repository(tmp_path, present=True)
    (repository / "evidence" / "store").mkdir()
    (repository / ".planning" / "store").mkdir()
    refused = (
        ("STORE_ROOT_UNDER_PROTECTED_TREE", repository / "evidence" / "store"),
        ("STORE_ROOT_UNDER_PLANNING", repository / ".planning" / "store"),
        ("STORE_ROOT_IS_REPOSITORY_ROOT", repository),
        ("STORE_ROOT_ABSENT", repository.parent / "absent"),
    )
    before = _listing(tmp_path)
    for code, store_root in refused:
        assert _ledger_codes(_roots(store_root, repository)) == [code] * 3, code
    assert _listing(tmp_path) == before
    assert not (repository.parent / "absent").exists()


def test_the_ledger_refusal_code_is_outside_the_write_codes() -> None:
    assert store.STORE_LEDGER_NOT_INTACT == "STORE_LEDGER_NOT_INTACT"
    assert store.LEDGER_REFUSAL_CODES == ("STORE_LEDGER_NOT_INTACT",)
    assert "STORE_LEDGER_NOT_INTACT" not in store.WRITE_REFUSAL_CODES
    assert "STORE_LEDGER_NOT_INTACT" not in store.ROOT_REFUSAL_CODES
    assert "STORE_LEDGER_NOT_INTACT".startswith("STORE_")
    assert "STORE_LEDGER_NOT_INTACT" not in CONTROL_OUTCOMES
    assert not is_success_shaped("STORE_LEDGER_NOT_INTACT")


def test_no_ledger_function_reaches_the_manifest_writer() -> None:
    tree = ast.parse(Path(store.__file__).read_text(encoding="utf-8"))
    assert public_names_reaching(tree, "_write_manifest") == {"submit_request"}
    wanted = {*LEDGER_FUNCTIONS, "_consumption_path"}
    seen: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in wanted:
            seen.add(node.name)
            named = {inner.id for inner in ast.walk(node) if isinstance(inner, ast.Name)} | {
                inner.value
                for inner in ast.walk(node)
                if isinstance(inner, ast.Constant) and isinstance(inner.value, str)
            }
            assert "_write_manifest" not in named, node.name
    assert seen == wanted
