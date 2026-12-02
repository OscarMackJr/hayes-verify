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
* D44-02: in a run the ledger record is published after the input checks and immediately before
  CONSUMED, so a run stopped before consumption writes none; acquisition goes through the one
  counted seam `_acquire_document` (R44-05, D44-16); the shared tail `_run_opened` holds the
  entry's one `except Exception` handler.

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
from test_run_service_entry import (
    _case,
    _files_under,
    _first_call_then,
    _mismatch_manifest,
    _records,
    _run,
)
from test_run_service_store import (
    _fake_repository,
    _make_junction,
    _remove_registered_links,
    _target_snapshot,
    public_names_reaching,
)

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
ZERO_RUN_ID: Final[str] = "SVC-" + "0" * 64
MANIFEST_SHA256: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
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


# ---------------------------------------------------------------------------------------------
# The consumption boundary in a run (D44-02)
# ---------------------------------------------------------------------------------------------

CLEAN_RUN_PUBLISHES: Final[list[str]] = [
    "manifest.json",
    "0001-RECEIVED.json",
    "0002-VALIDATED.json",
    "0003-AUTHORIZED.json",
    "RSA-PHASE41-TEST-01.json",
    "0004-CONSUMED.json",
    "0005-ACQUIRING.json",
    "0006-EVALUATING.json",
    "package.json",
    "terminal.json",
    "0007-SEALED.json",
]


def _record_publishes(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Wrap the store's one exclusive publish with a recorder of each published file name."""
    names: list[str] = []
    original = store._publish_exclusive

    def recording(data: bytes, *, record_path: Path) -> None:
        names.append(record_path.name)
        original(data, record_path=record_path)

    monkeypatch.setattr(store, "_publish_exclusive", recording)
    return names


def _sha256(data: bytes) -> str:
    return chain.sha256_hex(data)


def test_a_run_publishes_its_ledger_record_before_consumed(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    names = _record_publishes(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert names == CLEAN_RUN_PUBLISHES, names
    data = (store_root / "consumed" / "RSA-PHASE41-TEST-01.json").read_bytes()
    assert len(data) == 342
    assert _sha256(data) == "37d28c23af69c038451680ba509e42b34c14042993610831d0536c293c95d137"
    document = json.loads(data.decode("utf-8"))
    run_id = envelope["run_id"]
    assert document["run_id"] == run_id
    manifest = (store_root / "runs" / run_id / "manifest.json").read_bytes()
    assert document["manifest_sha256"] == _sha256(manifest)
    assert envelope["terminal_record_sha256"] == (
        "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
    )


def _miscited_records() -> dict:
    records = _records()
    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
    return records


def test_a_run_stopped_before_consumption_writes_no_ledger_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # The BLOCKED corpus mismatch: the run opens, its input checks refuse, nothing is consumed.
    store_root, repository_root = _case(tmp_path)
    _first_call_then(monkeypatch, _mismatch_manifest)
    blocked = _run(store_root, repository_root)
    monkeypatch.undo()
    assert blocked["terminal_state"] == "BLOCKED", blocked
    assert entry.exit_code_of(blocked) == 30
    stops = [(blocked, store_root, repository_root)]
    # A pre-run applicability refusal (exit 34), a journaled request (exit 32) and an absent
    # fixture before a run (exit 35).
    for overrides, exit_code in (
        ({"applicability_records": _miscited_records()}, 34),
        ({"request": 42}, 32),
        ({"fixture_directory": tmp_path / "absent-fixture"}, 35),
    ):
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, **overrides)
        assert entry.exit_code_of(envelope) == exit_code, (exit_code, envelope)
        stops.append((envelope, store_root, repository_root))
    assert _files_under(stops[3][1]) == []
    for envelope, store_root, repository_root in stops:
        assert not (store_root / "consumed").exists(), envelope
        roots = _roots(store_root, repository_root)
        assert store.read_consumed_ids(**roots) == frozenset(), envelope


def _entry_functions_calling_build_document() -> set[str]:
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    callers: set[str] = set()
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        for inner in ast.walk(node):
            if (
                isinstance(inner, ast.Call)
                and isinstance(inner.func, ast.Attribute)
                and inner.func.attr == "build_document"
                and isinstance(inner.func.value, ast.Name)
                and inner.func.value.id == "fixture_run"
            ):
                callers.add(node.name)
    return callers


def _count_acquisitions(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """Wrap the acquisition seam with a counter that delegates to the original."""
    counted = [0]
    original = entry._acquire_document

    def counting(**arguments: object) -> object:
        counted[0] += 1
        return original(**arguments)

    monkeypatch.setattr(entry, "_acquire_document", counting)
    return counted


def test_the_acquisition_seam_is_the_one_counted_build(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    counted = _count_acquisitions(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    sealed = _run(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED", sealed
    assert counted == [1]
    monkeypatch.undo()
    counted = _count_acquisitions(monkeypatch)
    _first_call_then(monkeypatch, _mismatch_manifest)
    store_root, repository_root = _case(tmp_path)
    blocked = _run(store_root, repository_root)
    assert blocked["terminal_state"] == "BLOCKED", blocked
    assert counted == [0]
    monkeypatch.undo()
    counted = _count_acquisitions(monkeypatch)

    def raising(**_arguments: object) -> object:
        raise KeyError("planted")

    monkeypatch.setattr(fixture_run, "build_document", raising)
    store_root, repository_root = _case(tmp_path)
    failed = _run(store_root, repository_root)
    assert failed["terminal_state"] == "FAILED", failed
    assert failed["reason_code"] == "SVC_RUN_RAISED_UNEXPECTEDLY", failed
    assert counted == [1]
    monkeypatch.undo()
    assert _entry_functions_calling_build_document() == {
        "_acquire_document",
        "_rebuild_document",
        "replay",
    }


def test_the_ledger_write_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    names = _record_publishes(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    _run(store_root, repository_root)
    present = "RSA-PHASE41-TEST-01.json" in names
    names.clear()
    monkeypatch.setattr(
        store, "publish_consumption", lambda data, **_keywords: "RSA-PHASE41-TEST-01.json"
    )
    store_root, repository_root = _case(tmp_path)
    _run(store_root, repository_root)
    disarmed = "RSA-PHASE41-TEST-01.json" in names
    monkeypatch.undo()
    names = _record_publishes(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    _run(store_root, repository_root)
    restored = "RSA-PHASE41-TEST-01.json" in names
    assert (present, disarmed, restored) == (True, False, True)


def _exception_handlers(node: ast.AST) -> list[ast.ExceptHandler]:
    return [
        inner
        for inner in ast.walk(node)
        if isinstance(inner, ast.ExceptHandler)
        and isinstance(inner.type, ast.Name)
        and inner.type.id == "Exception"
    ]


def test_the_shared_tail_keeps_one_exception_handler() -> None:
    assert callable(entry._run_opened)
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    # D65.1-02, R65.1-01, R65.1-E4: the fifth is the never-raises except of _applicability_bound.
    assert len(_exception_handlers(tree)) == 5
    assert len(_exception_handlers(functions["_run_opened"])) == 1
    assert _exception_handlers(functions["run"]) == []
    assert len(_exception_handlers(functions["_verified_rebuild"])) == 1
