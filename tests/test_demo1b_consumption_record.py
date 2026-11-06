"""ONERUN-03: the DEMO-1B one-run authorization's consumption record (D31-01) and the v4.1-close
refusal (D31-02). The record is published exclusively at a pinned `.planning` path, a second start
is refused whenever that file exists, and a start is refused once the pinned v4.1-close marker
exists. Both candidate "started" points (D31-01, "Not decided here") are pre-built and tested
here: `consume_before_any_request` and `consuming_fetch`.

Every test redirects the module's record and marker paths to pytest's `tmp_path` through the
autouse `_redirected_record_paths` fixture, which also asserts on teardown that the real paths are
exactly as they were before the test. No test here performs any network action.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_consumption_record.py
"""

from __future__ import annotations

import ast
import hashlib
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1b_run

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# Captured at import, before the autouse fixture redirects them for each test.
_REAL_RECORD_PATH: Final[Path] = demo1b_run.CONSUMPTION_RECORD_PATH
_REAL_MARKER_PATH: Final[Path] = demo1b_run.V41_CLOSE_MARKER_PATH
_REAL_ARCHIVED_MARKER_PATH: Final[Path] = demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH
_REAL_RUN_DIRECTORY: Final[Path] = demo1b_run.RUN_DIRECTORY

_INSTANT: Final[str] = "2026-10-01T00:00:00Z"

_RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "authorization",
        "go_no_go_record",
        "target",
        "started_point",
        "started_at_utc",
        "run_directory",
        "command",
    }
)
_TARGET_KEYS: Final[frozenset[str]] = frozenset(
    {
        "repository_url",
        "repository_host",
        "repository_owner",
        "repository_name",
        "repository_id",
        "commit_sha",
        "target_id",
        "profile",
        "evidence_source_classes",
    }
)


def _state_of(path: Path) -> bytes | None:
    return path.read_bytes() if path.exists() else None


def _tree_state(root: Path) -> tuple | None:
    """`None` when `root` is absent; otherwise every entry under it, sorted, with each file's
    bytes (P31-IN-04: the real run directory's guard)."""
    if not root.exists() and not root.is_symlink():
        return None
    return tuple(
        (path.relative_to(root).as_posix(), path.read_bytes() if path.is_file() else None)
        for path in sorted(root.rglob("*"))
    )


@pytest.fixture(autouse=True)
def _redirected_record_paths(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    record_before = _state_of(_REAL_RECORD_PATH)
    marker_before = _state_of(_REAL_MARKER_PATH)
    archived_marker_before = _state_of(_REAL_ARCHIVED_MARKER_PATH)
    run_directory_before = _tree_state(_REAL_RUN_DIRECTORY)
    redirected = tmp_path / "redirected"
    redirected.mkdir()
    monkeypatch.setattr(demo1b_run, "CONSUMPTION_RECORD_PATH", redirected / "record.json")
    monkeypatch.setattr(demo1b_run, "V41_CLOSE_MARKER_PATH", redirected / "marker.md")
    monkeypatch.setattr(
        demo1b_run, "V41_ARCHIVED_CLOSE_MARKER_PATH", redirected / "milestones" / "marker.md"
    )
    yield
    assert _state_of(_REAL_RECORD_PATH) == record_before
    assert _state_of(_REAL_MARKER_PATH) == marker_before
    assert _state_of(_REAL_ARCHIVED_MARKER_PATH) == archived_marker_before
    assert _tree_state(_REAL_RUN_DIRECTORY) == run_directory_before


class _SpyFetch:
    def __init__(self, record_path: Path | None = None) -> None:
        self.urls: list[str] = []
        self.record_seen: list[bytes | None] = []
        self._record_path = record_path

    def __call__(self, url: str) -> object:
        self.urls.append(url)
        if self._record_path is not None:
            self.record_seen.append(_state_of(self._record_path))
        return {"url": url}


def _clock() -> str:
    return _INSTANT


def _paths(tmp_path: Path) -> tuple[Path, Path]:
    return tmp_path / "record.json", tmp_path / "marker.md"


def _temporaries(directory: Path) -> list[Path]:
    return sorted(directory.glob(".consumption-*.tmp"))


def _raise_permission_error(*_args: object, **_kwargs: object) -> None:
    raise PermissionError("planted")


def test_the_record_names_the_authorization_the_target_and_the_start_instant() -> None:
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    assert set(record) == _RECORD_KEYS
    assert record["record_kind"] == "DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION"
    assert record["schema_version"] == "1.0.0"
    assert set(record["authorization"]) == {"scope_amendment", "ruling_record", "item_ids"}
    assert record["authorization"]["ruling_record"] == {
        "path": (
            ".planning/phases/27-certification-the-closing-review-gate/"
            "27-CHECKPOINT-DEMO1B-GATE.md"
        ),
        "commit": "e92a5c7ad69653a36d3b977fa19e79033edbba5c",
    }
    assert record["authorization"]["item_ids"] == ["AUTHZ", "SCOPE"]
    assert set(record["target"]) == _TARGET_KEYS
    target = record["target"]
    assert target["repository_id"] == 1147623580
    assert target["repository_url"] == "https://github.com/oscarmackjr-twg/RiskMVP"
    assert target["repository_host"] == "github.com"
    assert target["repository_owner"] == "oscarmackjr-twg"
    assert target["repository_name"] == "RiskMVP"
    assert target["commit_sha"] == "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
    assert target["profile"] == "Full profile: 21 controls"
    assert target["evidence_source_classes"] == "All six classes"
    assert record["started_point"] == "BEFORE_ANY_REQUEST"
    assert record["started_at_utc"] == _INSTANT
    assert record["run_directory"] == "evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698"
    assert record["command"] == demo1b_run.RUN_COMMAND

    for malformed in ("2026-10-01 00:00:00Z", "2026-10-01T00:00:00", "", "2026-10-01T00:00:00Z\n"):
        with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
            demo1b_run.consumption_record(
                started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=malformed
            )
        assert caught.value.code == "CONSUMPTION_INSTANT_INVALID"
    with pytest.raises(ValueError):
        demo1b_run.consumption_record(started_point="NOT_A_POINT", started_at_utc=_INSTANT)


def test_the_record_is_published_exclusively_as_canonical_lf_json(tmp_path: Path) -> None:
    record_path, _marker = _paths(tmp_path)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_AT_FIRST_REQUEST, started_at_utc=_INSTANT
    )
    demo1b_run.write_consumption_record(record, record_path=record_path)
    written = record_path.read_bytes()
    assert written == demo1b_run.record_bytes(record)
    assert b"\r" not in written
    assert written.endswith(b"\n")
    assert json.loads(written.decode("ascii")) == record
    assert _temporaries(tmp_path) == []


def test_a_second_start_is_refused_when_the_record_exists(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    planted = b'{"planted": true}\n'
    record_path.write_bytes(planted)

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.consume_before_any_request(
            record_path=record_path, close_marker_path=marker_path, clock=_clock
        )
    assert caught.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    # Refused by the start check itself, not by the publish-time `os.link` backstop.
    assert caught.value.__cause__ is None

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_fetch:
        wrapped("https://api.github.com/repos/x")
    assert caught_fetch.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    assert caught_fetch.value.__cause__ is None

    assert record_path.read_bytes() == planted
    assert spy.urls == []
    assert _temporaries(tmp_path) == []


def test_a_start_after_v41_closes_is_refused(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    marker_path.write_bytes(b"# v4.1 closed\n")

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.consume_before_any_request(
            record_path=record_path, close_marker_path=marker_path, clock=_clock
        )
    assert caught.value.code == "AUTHORIZATION_EXPIRED"

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_fetch:
        wrapped("https://api.github.com/repos/x")
    assert caught_fetch.value.code == "AUTHORIZATION_EXPIRED"

    assert not record_path.exists()
    assert spy.urls == []
    assert _temporaries(tmp_path) == []


def test_the_close_marker_check_does_not_fire_when_the_marker_is_absent(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    assert (
        demo1b_run.require_authorization_unconsumed(
            record_path=record_path, close_marker_path=marker_path
        )
        is None
    )


def test_a_record_appearing_before_publish_is_refused_never_overwritten(tmp_path: Path) -> None:
    record_path, _marker = _paths(tmp_path)
    existing = b'{"already": "here"}\n'
    record_path.write_bytes(existing)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.write_consumption_record(record, record_path=record_path)
    assert caught.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    assert isinstance(caught.value.__cause__, FileExistsError)
    assert record_path.read_bytes() == existing
    assert _temporaries(tmp_path) == []


def test_a_record_write_failure_leaves_no_record_and_no_temporary_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, _marker = _paths(tmp_path)
    monkeypatch.setattr(demo1b_run.os, "link", _raise_permission_error)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.write_consumption_record(record, record_path=record_path)
    assert caught.value.code == "CONSUMPTION_RECORD_WRITE_FAILED"
    assert "PermissionError" in caught.value.detail
    assert "planted" not in caught.value.detail
    assert not record_path.exists()
    assert _temporaries(tmp_path) == []


def test_consume_before_any_request_writes_the_record_at_its_point(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    demo1b_run.consume_before_any_request(
        record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    record = json.loads(record_path.read_bytes().decode("ascii"))
    assert record["started_point"] == "BEFORE_ANY_REQUEST"
    assert record["started_at_utc"] == _INSTANT
    assert _temporaries(tmp_path) == []


def test_consuming_fetch_writes_the_record_immediately_before_the_first_request(
    tmp_path: Path,
) -> None:
    record_path, marker_path = _paths(tmp_path)
    spy = _SpyFetch(record_path)
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    first = wrapped("https://api.github.com/first")
    written = record_path.read_bytes()
    second = wrapped("https://api.github.com/second")

    assert spy.record_seen[0] is not None
    seen = json.loads(spy.record_seen[0].decode("ascii"))
    assert seen["started_point"] == "AT_FIRST_REQUEST"
    assert seen["started_at_utc"] == _INSTANT
    assert record_path.read_bytes() == written
    assert spy.urls == ["https://api.github.com/first", "https://api.github.com/second"]
    assert first == {"url": "https://api.github.com/first"}
    assert second == {"url": "https://api.github.com/second"}


def test_consuming_fetch_never_requests_when_the_record_cannot_be_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, marker_path = _paths(tmp_path)
    monkeypatch.setattr(demo1b_run.os, "link", _raise_permission_error)
    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    for url in ("https://api.github.com/first", "https://api.github.com/second"):
        with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
            wrapped(url)
        assert caught.value.code == "CONSUMPTION_RECORD_WRITE_FAILED"
    assert spy.urls == []
    assert not record_path.exists()


def test_consuming_fetch_writes_nothing_when_no_request_is_made(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    spy = _SpyFetch()
    demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    assert not record_path.exists()
    assert list(tmp_path.iterdir()) == [tmp_path / "redirected"]
    assert spy.urls == []


def test_the_record_and_marker_paths_are_pinned() -> None:
    assert _REAL_RECORD_PATH == REPO_ROOT / ".planning" / ("v4.1-DEMO1B-" + "CONSUMPTION.json")
    assert _REAL_MARKER_PATH == REPO_ROOT / ".planning" / ("v4.1-MILESTONE-" + "AUDIT.md")


def test_the_archived_close_marker_path_is_pinned() -> None:
    """P31-WR-03: the root marker (pinned above) and the archived marker are both refused."""
    assert _REAL_ARCHIVED_MARKER_PATH == (
        REPO_ROOT / ".planning" / "milestones" / ("v4.1-MILESTONE-" + "AUDIT.md")
    )
    assert _REAL_ARCHIVED_MARKER_PATH.name == _REAL_MARKER_PATH.name
    assert _REAL_ARCHIVED_MARKER_PATH != _REAL_MARKER_PATH


@pytest.mark.parametrize("which", ["root", "archived"], ids=["root-marker", "archived-marker"])
def test_a_start_after_v41_closes_is_refused_at_either_marker_path(
    which: str, tmp_path: Path
) -> None:
    record_path, marker_path = _paths(tmp_path)
    archived_path = tmp_path / "milestones" / "marker.md"
    archived_path.parent.mkdir()
    (marker_path if which == "root" else archived_path).write_bytes(b"# v4.1 closed\n")

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.consume_before_any_request(
            record_path=record_path,
            close_marker_path=marker_path,
            clock=_clock,
            archived_close_marker_paths=(archived_path,),
        )
    assert caught.value.code == "AUTHORIZATION_EXPIRED"

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy,
        record_path=record_path,
        close_marker_path=marker_path,
        clock=_clock,
        archived_close_marker_paths=(archived_path,),
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_fetch:
        wrapped("https://api.github.com/repos/x")
    assert caught_fetch.value.code == "AUTHORIZATION_EXPIRED"

    assert not record_path.exists()
    assert spy.urls == []
    assert _temporaries(tmp_path) == []


def test_the_started_points_are_exactly_the_two_pre_built_points() -> None:
    assert demo1b_run.STARTED_POINTS == ("BEFORE_ANY_REQUEST", "AT_FIRST_REQUEST")
    assert demo1b_run.STARTED_BEFORE_ANY_REQUEST == "BEFORE_ANY_REQUEST"
    assert demo1b_run.STARTED_AT_FIRST_REQUEST == "AT_FIRST_REQUEST"
    assert demo1b_run.STARTED_POINT is None or demo1b_run.STARTED_POINT in (
        demo1b_run.STARTED_POINTS
    )


# -------------------------------------------------------------------------------------------
# No test reaches the real record, the real marker or the run command (T-31-05, T-31-06)
# -------------------------------------------------------------------------------------------

# Built from fragments, so this file never carries any of them contiguously.
_REAL_REACH_NEEDLES: Final[tuple[str, ...]] = (
    "DEMO1B-" + "CONSUMPTION",
    "v4.1-MILESTONE-" + "AUDIT",
    "hayes_verify." + "demo1b_run",
)
_REAL_PATH_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {
        "CONSUMPTION_RECORD_PATH",
        "V41_CLOSE_MARKER_PATH",
        "V41_ARCHIVED_CLOSE_MARKER_PATH",
        "RUN_DIRECTORY",
    }
)
# T-31-05 (31-SECURITY.md): the only uses a module-level capture of a real path may be put to.
_RUN_COMMAND_ATTRIBUTE: Final[str] = "RUN_COMMAND"
_CAPTURE_READERS: Final[frozenset[str]] = frozenset({"_state_of", "_tree_state"})
_CAPTURE_READ_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {"exists", "is_symlink", "name", "relative_to"}
)
_RUN_MODULE: Final[str] = "demo1b_run"
_RUN_PATHS_FIXTURE: Final[str] = "redirected_run_paths"


def _docstring_constant_ids(tree: ast.AST) -> set[int]:
    ids: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                ids.add(id(body[0].value))
    return ids


def _run_module_bindings(tree: ast.AST) -> tuple[set[str], set[str]]:
    """Names bound to the run module by a from-import, and root names bound by a dotted
    `import hayes_verify.<run module>` (whose `main` is reached as `<root>.<run module>.main`).
    """
    direct: set[str] = set()
    roots: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "hayes_verify":
            for alias in node.names:
                if alias.name == _RUN_MODULE:
                    direct.add(alias.asname or alias.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "hayes_verify." + _RUN_MODULE:
                    if alias.asname:
                        direct.add(alias.asname)
                    else:
                        roots.add("hayes_verify")
    return direct, roots


def _is_run_main_call(node: ast.Call, direct: set[str], roots: set[str]) -> bool:
    callee = node.func
    if not (isinstance(callee, ast.Attribute) and callee.attr == "main"):
        return False
    base = callee.value
    if isinstance(base, ast.Name):
        return base.id in direct
    return (
        isinstance(base, ast.Attribute)
        and base.attr == _RUN_MODULE
        and isinstance(base.value, ast.Name)
        and base.value.id in roots
    )


def _real_record_reach_problems(source: str) -> list[str]:
    """Pure, fail closed. One problem per breach of:
    (a) a non-docstring string constant carrying a real-record, real-marker or run-module needle;
    (b) a call passing a real-path attribute as a positional or keyword argument;
    (c) a call of the run module's `main` outside a function taking the run-paths fixture;
    (d) unparseable source;
    (e) a real-path attribute anywhere but as the whole value of a module-level capture or as a
        comparison operand -- so a method called on it, an assignment to it and a path built
        from it are each a breach (T-31-05, 31-SECURITY.md);
    (f) a module-level capture of a real path used other than as a comparison operand, the one
        argument of a named reader, or the object of a named read-only attribute;
    (g) any name imported from the run module itself;
    (h) the run module's `main` referenced other than as a call's callee, or `getattr` applied
        to the run module;
    (i) the run command constant used other than as a comparison operand or appended to a
        string constant outside any call (T-31-06, 31-SECURITY.md re-audit).
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["(d) unparseable"]
    problems: list[str] = []
    docstrings = _docstring_constant_ids(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if id(node) in docstrings:
                continue
            for needle in _REAL_REACH_NEEDLES:
                if needle in node.value:
                    problems.append(f"(a) line {node.lineno}: a string constant carries {needle!r}")
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for argument in [*node.args, *(keyword.value for keyword in node.keywords)]:
                if isinstance(argument, ast.Attribute) and argument.attr in _REAL_PATH_ATTRIBUTES:
                    problems.append(
                        f"(b) line {node.lineno}: {argument.attr} passed as a call argument"
                    )
    direct, roots = _run_module_bindings(tree)
    parents = {
        id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
    }
    module_level = {id(statement) for statement in tree.body}

    def _is_module_level_binding(statement: ast.AST | None) -> bool:
        return isinstance(statement, (ast.Assign, ast.AnnAssign)) and id(statement) in module_level

    def _is_run_module(node: ast.AST) -> bool:
        if isinstance(node, ast.Name):
            return node.id in direct
        return (
            isinstance(node, ast.Attribute)
            and node.attr == _RUN_MODULE
            and isinstance(node.value, ast.Name)
            and node.value.id in roots
        )

    def _has_call_ancestor(node: ast.AST) -> bool:
        ancestor = parents.get(id(node))
        while ancestor is not None:
            if isinstance(ancestor, ast.Call):
                return True
            ancestor = parents.get(id(ancestor))
        return False

    captures: set[str] = set()
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Attribute) and node.attr in _REAL_PATH_ATTRIBUTES):
            continue
        parent = parents.get(id(node))
        if isinstance(parent, ast.Compare):
            continue
        if _is_module_level_binding(parent) and parent.value is node:
            targets = parent.targets if isinstance(parent, ast.Assign) else [parent.target]
            if len(targets) == 1 and isinstance(targets[0], ast.Name):
                captures.add(targets[0].id)
                continue
        problems.append(
            f"(e) line {node.lineno}: {node.attr} used other than as a module-level capture "
            "or a comparison operand"
        )
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and node.id in captures):
            continue
        parent = parents.get(id(node))
        if isinstance(parent, ast.Compare):
            continue
        if _is_module_level_binding(parent) and isinstance(node.ctx, ast.Store):
            continue
        if isinstance(parent, ast.Attribute) and parent.attr in _CAPTURE_READ_ATTRIBUTES:
            continue
        if (
            isinstance(parent, ast.Call)
            and isinstance(parent.func, ast.Name)
            and parent.func.id in _CAPTURE_READERS
            and parent.args == [node]
            and not parent.keywords
        ):
            continue
        problems.append(f"(f) line {node.lineno}: the capture {node.id} used other than to read")
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "hayes_verify." + _RUN_MODULE:
            problems.append(f"(g) line {node.lineno}: a name imported from the run module")
        if (
            isinstance(node, ast.Attribute)
            and node.attr == "main"
            and _is_run_module(node.value)
        ):
            parent = parents.get(id(node))
            is_callee = isinstance(parent, ast.Call) and parent.func is node
            # The one read-only reference allowed: `inspect.signature(<run module>.main)`.
            is_signature_read = (
                isinstance(parent, ast.Call)
                and isinstance(parent.func, ast.Attribute)
                and parent.func.attr == "signature"
                and isinstance(parent.func.value, ast.Name)
                and parent.func.value.id == "inspect"
                and parent.args == [node]
                and not parent.keywords
            )
            if not (is_callee or is_signature_read):
                problems.append(f"(h) line {node.lineno}: the run's main referenced, not called")
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and node.args
            and _is_run_module(node.args[0])
        ):
            problems.append(f"(h) line {node.lineno}: getattr applied to the run module")
        if isinstance(node, ast.Attribute) and node.attr == _RUN_COMMAND_ATTRIBUTE:
            parent = parents.get(id(node))
            is_statement_text = (
                isinstance(parent, ast.BinOp)
                and isinstance(parent.op, ast.Add)
                and isinstance(parent.left, ast.Constant)
                and isinstance(parent.left.value, str)
                and not _has_call_ancestor(parent)
            )
            if not (isinstance(parent, ast.Compare) or is_statement_text):
                problems.append(
                    f"(i) line {node.lineno}: the run command used other than in a comparison "
                    "or as quoted statement text"
                )

    def _visit(node: ast.AST, parameters: frozenset[str] | None) -> None:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            arguments = node.args
            parameters = frozenset(
                argument.arg
                for argument in [
                    *arguments.posonlyargs,
                    *arguments.args,
                    *arguments.kwonlyargs,
                ]
            )
        outside_fixture = parameters is None or _RUN_PATHS_FIXTURE not in parameters
        if (
            isinstance(node, ast.Call)
            and _is_run_main_call(node, direct, roots)
            and outside_fixture
        ):
            problems.append(
                f"(c) line {node.lineno}: the run's main is called outside a function "
                f"taking {_RUN_PATHS_FIXTURE}"
            )
        for child in ast.iter_child_nodes(node):
            _visit(child, parameters)

    _visit(tree, None)
    return problems


# -------------------------------------------------------------------------------------------
# DI-31-SEC-01 ("Fix further"): the indirect routes to the same objects
# -------------------------------------------------------------------------------------------

_RUN_PATHS_FIXTURE_HOME: Final[str] = "tests/test_demo1b_run.py"
_DYNAMIC_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {"exec", "eval", "compile", "__import__", "globals", "locals"}
)
_DYNAMIC_CALL_PREFIXES: Final[tuple[str, ...]] = (
    "runpy.",
    "importlib.",
    "subprocess.",
    "os.system",
    "os.popen",
    "os.exec",
    "os.spawn",
    "os.startfile",
)
_DYNAMIC_IMPORT_ROOTS: Final[frozenset[str]] = frozenset({"runpy", "importlib", "subprocess"})
_RUN_MODULE_BANNED_ATTRIBUTES: Final[frozenset[str]] = frozenset({"REPOSITORY_ROOT"})
# Each needle is built from fragments, and names the only files measured to carry it.
_RECORD_FILE_FRAGMENT: Final[str] = "CONSUMPTION" + ".json"
_MARKER_FILE_FRAGMENT: Final[str] = "AUDIT" + ".md"
_RUN_DIRECTORY_FRAGMENT: Final[str] = "demo1b-" + "riskmvp-"
_FRAGMENT_HOMES: Final[tuple[tuple[str, tuple[str, ...]], ...]] = (
    (
        _RECORD_FILE_FRAGMENT,
        ("tests/test_demo1b_consumption_record.py", "tests/test_demo1b_go_no_go_gate_record.py"),
    ),
    (
        _MARKER_FILE_FRAGMENT,
        ("tests/test_demo1b_consumption_record.py", "tests/test_demo1b_go_no_go_gate_record.py"),
    ),
    (
        _RUN_DIRECTORY_FRAGMENT,
        (
            "tests/test_aa4_run_record_sink.py",
            "tests/test_demo1b_consumption_record.py",
            "tests/test_demo1b_go_no_go_gate_record.py",
            "tests/test_run_service_retained_gaps.py",
        ),
    ),
)
_PATH_NAME_FRAGMENTS: Final[tuple[str, ...]] = (_RECORD_FILE_FRAGMENT, _MARKER_FILE_FRAGMENT)


def _canonical_reader_dumps() -> dict[str, str]:
    """`ast.dump` of this file's own `_state_of` and `_tree_state`: the only bodies a function
    of either name may have in any swept file."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    return {
        node.name: ast.dump(node)
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name in _CAPTURE_READERS
    }


def _indirect_reach_problems(source: str, *, relative_name: str) -> list[str]:
    """Pure, fail closed. The routes `_real_record_reach_problems` cannot see, one problem per
    breach of:
    (j) the run module's name used bare, other than as the first argument of
        `monkeypatch.setattr(<module>, "<name>", ...)` -- so aliasing it, passing it on,
        `vars()` of it and `attrgetter` over it are each a breach; or a dunder attribute or
        `REPOSITORY_ROOT` read from it;
    (k) an attribute access `.demo1b_run` on anything, or a dotted import of the run module;
    (l) a dynamic construct (`exec`, `eval`, `compile`, `__import__`, `globals`, `locals`,
        `runpy`, `importlib`, `subprocess`, `os.system` and its kin, `sys.modules`) in a source
        that binds the run module or carries its name in a string constant;
    (m) the run's `main` called anywhere but directly inside a module-level `test_*` function
        taking the run-paths fixture; or that fixture's name defined outside its home file;
    (n) the name `inspect` bound by anything but `import inspect`;
    (o) a function named as a capture reader whose body is not the canonical one;
    (p) a capture's `relative_to` used other than as `<capture>.relative_to(<name>).as_posix()`;
    (q) a real-path name fragment inside a call, or in a file other than its measured homes;
    (d) unparseable source.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["(d) unparseable"]
    problems: list[str] = []
    docstrings = _docstring_constant_ids(tree)
    direct, roots = _run_module_bindings(tree)
    parents = {
        id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
    }
    module_level = {id(statement) for statement in tree.body}

    def _ancestors(node: ast.AST) -> Iterator[ast.AST]:
        ancestor = parents.get(id(node))
        while ancestor is not None:
            yield ancestor
            ancestor = parents.get(id(ancestor))

    string_constants = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
    ]
    knows_the_run_module = bool(direct or roots) or any(
        _RUN_MODULE in node.value for node in string_constants
    )
    captures = {
        statement.targets[0].id
        if isinstance(statement, ast.Assign)
        else statement.target.id  # type: ignore[union-attr]
        for statement in tree.body
        if isinstance(statement, (ast.Assign, ast.AnnAssign))
        and isinstance(statement.value, ast.Attribute)
        and statement.value.attr in _REAL_PATH_ATTRIBUTES
        and (
            (isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name))
            or (
                isinstance(statement, ast.Assign)
                and len(statement.targets) == 1
                and isinstance(statement.targets[0], ast.Name)
            )
        )
    }
    canonical_readers = _canonical_reader_dumps()

    for node in ast.walk(tree):
        parent = parents.get(id(node))
        # (j)
        if isinstance(node, ast.Name) and node.id in direct:
            is_attribute_base = isinstance(parent, ast.Attribute) and parent.value is node
            is_redirection = (
                isinstance(parent, ast.Call)
                and isinstance(parent.func, ast.Attribute)
                and parent.func.attr == "setattr"
                and isinstance(parent.func.value, ast.Name)
                and parent.func.value.id == "monkeypatch"
                and len(parent.args) >= 2
                and parent.args[0] is node
                and isinstance(parent.args[1], ast.Constant)
                and isinstance(parent.args[1].value, str)
            )
            if not (is_attribute_base or is_redirection):
                problems.append(f"(j) line {node.lineno}: the run module's name used bare")
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id in direct
            and (node.attr.startswith("__") or node.attr in _RUN_MODULE_BANNED_ATTRIBUTES)
        ):
            problems.append(f"(j) line {node.lineno}: {node.attr} read from the run module")
        # (k)
        if isinstance(node, ast.Attribute) and node.attr == _RUN_MODULE:
            problems.append(f"(k) line {node.lineno}: an attribute access reaches the run module")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "hayes_verify." + _RUN_MODULE:
                    problems.append(f"(k) line {node.lineno}: a dotted import of the run module")
        # (l)
        if knows_the_run_module:
            if isinstance(node, ast.Call):
                callee = ast.unparse(node.func)
                if callee in _DYNAMIC_CALL_NAMES or callee.startswith(_DYNAMIC_CALL_PREFIXES):
                    problems.append(f"(l) line {node.lineno}: {callee} beside the run module")
            if (
                isinstance(node, ast.Attribute)
                and node.attr == "modules"
                and isinstance(node.value, ast.Name)
                and node.value.id == "sys"
            ):
                problems.append(f"(l) line {node.lineno}: sys.modules beside the run module")
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                names = (
                    [alias.name for alias in node.names]
                    if isinstance(node, ast.Import)
                    else [node.module or ""]
                )
                for name in names:
                    if name.split(".")[0] in _DYNAMIC_IMPORT_ROOTS:
                        problems.append(f"(l) line {node.lineno}: {name} beside the run module")
        # (m)
        if isinstance(node, ast.Call) and _is_run_main_call(node, direct, roots):
            function = next(
                (
                    ancestor
                    for ancestor in _ancestors(node)
                    if isinstance(ancestor, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda))
                ),
                None,
            )
            in_a_collected_test = (
                isinstance(function, ast.FunctionDef)
                and id(function) in module_level
                and function.name.startswith("test_")
                and _RUN_PATHS_FIXTURE in {argument.arg for argument in function.args.args}
            )
            if not in_a_collected_test:
                problems.append(
                    f"(m) line {node.lineno}: the run's main is not called directly in a "
                    f"module-level test taking {_RUN_PATHS_FIXTURE}"
                )
        if (
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name == _RUN_PATHS_FIXTURE
            and relative_name != _RUN_PATHS_FIXTURE_HOME
        ):
            problems.append(f"(m) line {node.lineno}: the run-paths fixture defined outside home")
        # (n)
        if isinstance(node, ast.Name) and node.id == "inspect" and isinstance(node.ctx, ast.Store):
            problems.append(f"(n) line {node.lineno}: the name inspect is rebound")
        if isinstance(node, ast.arg) and node.arg == "inspect":
            problems.append(f"(n) line {node.lineno}: the name inspect is a parameter")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                bound = alias.asname or alias.name.split(".")[0]
                plain = isinstance(node, ast.Import) and not alias.asname
                genuine = plain and alias.name == "inspect"
                if bound == "inspect" and not genuine:
                    problems.append(f"(n) line {node.lineno}: the name inspect is not the module")
        # (o)
        if (
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name in _CAPTURE_READERS
            and ast.dump(node) != canonical_readers.get(node.name)
        ):
            problems.append(f"(o) line {node.lineno}: {node.name} is not the canonical reader")
        # (p)
        if (
            isinstance(node, ast.Attribute)
            and node.attr == "relative_to"
            and isinstance(node.value, ast.Name)
            and node.value.id in captures
        ):
            call = parent
            outer = parents.get(id(call)) if call is not None else None
            is_text_read = (
                isinstance(call, ast.Call)
                and len(call.args) == 1
                and isinstance(call.args[0], ast.Name)
                and not call.keywords
                and isinstance(outer, ast.Attribute)
                and outer.attr == "as_posix"
            )
            if not is_text_read:
                problems.append(f"(p) line {node.lineno}: a capture's relative_to not read as text")
    # (q)
    for node in string_constants:
        for fragment in _PATH_NAME_FRAGMENTS:
            if fragment in node.value and any(
                isinstance(ancestor, ast.Call) for ancestor in _ancestors(node)
            ):
                problems.append(f"(q) line {node.lineno}: {fragment!r} inside a call")
        for fragment, homes in _FRAGMENT_HOMES:
            if fragment in node.value and relative_name not in homes:
                problems.append(f"(q) line {node.lineno}: {fragment!r} outside its measured homes")
    return problems


# Re-audit 2 of 31-SECURITY.md (list A): the bindings the two helpers above take on trust.
_RUN_BINDING_TEST_MODULES: Final[frozenset[str]] = frozenset(
    {
        "test_demo1b_consumption_record",
        "test_demo1b_go_no_go_gate_record",
        "test_demo1b_live_package_replay",
        "test_demo1b_run",
    }
)
_FIXTURE_NAME_HOMES: Final[frozenset[str]] = frozenset({"tests/test_demo1b_consumption_record.py"})
_MODULE_NAME_HOMES: Final[frozenset[str]] = frozenset(
    {
        "tests/test_demo1a_profile_boundaries.py",
        "tests/test_demo1b_consumption_record.py",
        "tests/test_demo1b_go_no_go_gate_record.py",
        "tests/test_demo1b_phase30_governance.py",
        "tests/test_demo1b_run.py",
    }
)
_BLOB_READER: Final[str] = "blob_at_commit"
_BLOB_READER_MODULE: Final[str] = "hayes_verify.demo1a_profile_consumption_gate"
_REBIND_BANNED_EVERYWHERE: Final[frozenset[str]] = frozenset({"_state_of", "_tree_state"})
_REBIND_BANNED_EXCEPT_AS_PARAMETER: Final[frozenset[str]] = frozenset({"monkeypatch"})
# sha256 of `ast.unparse` of each canonical reader, so the canon cannot move with an edit.
_CANONICAL_READER_SHA256: Final[tuple[tuple[str, str], ...]] = (
    ("_state_of", "adf86475e513835e5e1156606cd482d921cf603cd7da7fdbd25ab93d0365152b"),
    ("_tree_state", "493ec99b83102f8f235cf6aaa0f73b7a8cb30ab30d11b12e63799064c1e60410"),
)
_RUNNER_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {
        "asyncio",
        "builtins",
        "cProfile",
        "code",
        "codeop",
        "concurrent",
        "multiprocessing",
        "pdb",
        "profile",
        "sched",
        "timeit",
        "trace",
    }
)
_ALIAS_BANNED_ROOTS: Final[frozenset[str]] = frozenset({"os", "sys"})
_FRAGMENT_STATEMENT_NAMES: Final[frozenset[str]] = frozenset({"PACKET_FRAGMENT_STATEMENTS"})


def _binding_reach_problems(source: str, *, relative_name: str) -> list[str]:
    """Pure, fail closed. One problem per breach of:
    (r) a star import; an import of, or from, a test module that binds the run module; the run
        module's name imported from anywhere but `hayes_verify`, or used without that import;
    (s) a capture's `name` outside a comparison; a capture's `relative_to(...).as_posix()`
        outside a comparison or the blob reader's arguments; the blob reader bound, in a
        source that has captures, by anything but its own import;
    (t) the run-paths fixture's name in a string constant outside its home, or assigned to;
        `undo` on anything in a source that binds the run module;
    (u) a reader's name bound by anything but its `def`, or `monkeypatch` bound by anything
        but a parameter;
    (v) a function named as a capture reader whose source does not hash to the pinned canon;
    (w) in a source that knows the run module: an import of a code-running module, `os` or
        `sys` imported under another name or by member; and the module's name in a string
        constant outside the files measured to carry it;
    (x) a record or marker name fragment that is neither inside a comparison nor in the
        module-level statement tuple, or that tuple used other than unpacked;
    (d) unparseable source.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["(d) unparseable"]
    problems: list[str] = []
    docstrings = _docstring_constant_ids(tree)
    direct, roots = _run_module_bindings(tree)
    parents = {
        id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
    }
    module_level = {id(statement) for statement in tree.body}

    def _ancestors(node: ast.AST) -> Iterator[ast.AST]:
        ancestor = parents.get(id(node))
        while ancestor is not None:
            yield ancestor
            ancestor = parents.get(id(ancestor))

    def _module_level_target(node: ast.AST) -> str | None:
        """The single name a module-level assignment enclosing `node` binds, if any."""
        for ancestor in _ancestors(node):
            if id(ancestor) not in module_level:
                continue
            if isinstance(ancestor, ast.AnnAssign) and isinstance(ancestor.target, ast.Name):
                return ancestor.target.id
            if (
                isinstance(ancestor, ast.Assign)
                and len(ancestor.targets) == 1
                and isinstance(ancestor.targets[0], ast.Name)
            ):
                return ancestor.targets[0].id
        return None

    string_constants = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
    ]
    knows_the_run_module = bool(direct or roots) or any(
        _RUN_MODULE in node.value for node in string_constants
    )
    captures: set[str] = set()
    for statement in tree.body:
        if (
            isinstance(statement, (ast.Assign, ast.AnnAssign))
            and isinstance(statement.value, ast.Attribute)
            and statement.value.attr in _REAL_PATH_ATTRIBUTES
        ):
            target = _module_level_target(statement.value)
            if target is not None:
                captures.add(target)
    canonical = dict(_CANONICAL_READER_SHA256)

    for node in ast.walk(tree):
        parent = parents.get(id(node))
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            module = node.module or "" if isinstance(node, ast.ImportFrom) else ""
            for alias in node.names:
                imported = alias.name if isinstance(node, ast.Import) else module
                bound = alias.asname or alias.name.split(".")[0]
                # (r)
                if alias.name == "*":
                    problems.append(f"(r) line {node.lineno}: a star import")
                # Every dotted component of the module and of the imported name is compared, so
                # `tests.<module>` and `from tests import <module>` are reported too (N1).
                components = {*imported.split("."), *alias.name.split(".")}
                if components & _RUN_BINDING_TEST_MODULES:
                    problems.append(f"(r) line {node.lineno}: imports a run-binding test module")
                if (
                    isinstance(node, ast.ImportFrom)
                    and alias.name == _RUN_MODULE
                    and module != "hayes_verify"
                ):
                    problems.append(f"(r) line {node.lineno}: the run module from {module!r}")
                # (s)
                genuine_reader = (
                    isinstance(node, ast.ImportFrom)
                    and module == _BLOB_READER_MODULE
                    and alias.name == _BLOB_READER
                )
                if captures and bound == _BLOB_READER and not genuine_reader:
                    problems.append(f"(s) line {node.lineno}: the blob reader is not its own")
                # (u)
                if bound in _REBIND_BANNED_EVERYWHERE | _REBIND_BANNED_EXCEPT_AS_PARAMETER:
                    problems.append(f"(u) line {node.lineno}: {bound} bound by an import")
                # (w)
                if knows_the_run_module:
                    root = imported.split(".")[0]
                    by_member = isinstance(node, ast.ImportFrom)
                    if root in _RUNNER_IMPORT_ROOTS:
                        problems.append(f"(w) line {node.lineno}: {root} beside the run module")
                    if root in _ALIAS_BANNED_ROOTS and (by_member or alias.asname):
                        problems.append(f"(w) line {node.lineno}: {root} aliased or by member")
        # (r), continued: the module's name with no `from hayes_verify import` behind it.
        if isinstance(node, ast.Name) and node.id == _RUN_MODULE and _RUN_MODULE not in direct:
            problems.append(f"(r) line {node.lineno}: the run module's name, otherwise bound")
        # (s)
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id in captures
        ):
            if node.attr == "name" and not isinstance(parent, ast.Compare):
                problems.append(f"(s) line {node.lineno}: a capture's name outside a comparison")
            if node.attr == "relative_to":
                call = parent
                text = parents.get(id(call)) if call is not None else None
                read = parents.get(id(text)) if text is not None else None
                user = parents.get(id(read)) if read is not None else None
                is_reader_argument = (
                    isinstance(user, ast.Call)
                    and isinstance(user.func, ast.Name)
                    and user.func.id == _BLOB_READER
                )
                if not (isinstance(user, ast.Compare) or is_reader_argument):
                    problems.append(
                        f"(s) line {node.lineno}: a capture's relative path used beyond a "
                        "comparison or the blob reader"
                    )
        is_blob_reader_name = isinstance(node, ast.Name) and node.id == _BLOB_READER
        if captures and is_blob_reader_name and isinstance(node.ctx, ast.Store):
            problems.append(f"(s) line {node.lineno}: the blob reader is rebound")
        if captures and isinstance(node, ast.arg) and node.arg == _BLOB_READER:
            problems.append(f"(s) line {node.lineno}: the blob reader is a parameter")
        if (
            captures
            and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and node.name == _BLOB_READER
        ):
            problems.append(f"(s) line {node.lineno}: the blob reader is redefined")
        # (t)
        if (
            isinstance(node, ast.Name)
            and node.id == _RUN_PATHS_FIXTURE
            and isinstance(node.ctx, ast.Store)
        ):
            problems.append(f"(t) line {node.lineno}: the fixture's name is assigned to")
        if isinstance(node, ast.Attribute) and node.attr == "undo" and (direct or roots):
            problems.append(f"(t) line {node.lineno}: undo in a source that binds the run module")
        # (u)
        is_stored_name = isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
        if is_stored_name and node.id in (
            _REBIND_BANNED_EVERYWHERE | _REBIND_BANNED_EXCEPT_AS_PARAMETER
        ):
            problems.append(f"(u) line {node.lineno}: {node.id} is rebound")
        if isinstance(node, ast.arg) and node.arg in _REBIND_BANNED_EVERYWHERE:
            problems.append(f"(u) line {node.lineno}: {node.arg} is a parameter")
        if isinstance(node, ast.ClassDef) and node.name in _REBIND_BANNED_EVERYWHERE:
            problems.append(f"(u) line {node.lineno}: {node.name} is a class")
        # (v)
        if (
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name in canonical
            and hashlib.sha256(ast.unparse(node).encode("utf-8")).hexdigest()
            != canonical[node.name]
        ):
            problems.append(f"(v) line {node.lineno}: {node.name} does not hash to the canon")
        # (w), continued: a code string handed to a runner that needs no banned import.
        if knows_the_run_module and isinstance(node, ast.Call):
            callee = ast.unparse(node.func)
            if callee.split(".")[0] in _RUNNER_IMPORT_ROOTS:
                problems.append(f"(w) line {node.lineno}: {callee} beside the run module")
        # (x), the statement tuple's uses.
        if (
            isinstance(node, ast.Name)
            and node.id in _FRAGMENT_STATEMENT_NAMES
            and isinstance(node.ctx, ast.Load)
            and not isinstance(parent, ast.Starred)
        ):
            problems.append(f"(x) line {node.lineno}: {node.id} used other than unpacked")
    for node in string_constants:
        # (t)
        if _RUN_PATHS_FIXTURE in node.value and relative_name not in _FIXTURE_NAME_HOMES:
            problems.append(f"(t) line {node.lineno}: the fixture's name in a string constant")
        # (w)
        if _RUN_MODULE in node.value and relative_name not in _MODULE_NAME_HOMES:
            problems.append(f"(w) line {node.lineno}: the run module's name outside its homes")
        # (x)
        if any(fragment in node.value for fragment in _PATH_NAME_FRAGMENTS):
            in_comparison = any(isinstance(ancestor, ast.Compare) for ancestor in _ancestors(node))
            in_statements = _module_level_target(node) in _FRAGMENT_STATEMENT_NAMES
            if not (in_comparison or in_statements):
                problems.append(f"(x) line {node.lineno}: a path name fragment at large")
    return problems


def _reach_offenders(sources: dict[str, str]) -> dict[str, list[str]]:
    """Every rule set over every source, keyed by its path relative to `tests/`."""
    offenders: dict[str, list[str]] = {}
    for name, source in sources.items():
        problems = (
            _real_record_reach_problems(source)
            + _indirect_reach_problems(source, relative_name="tests/" + name)
            + _binding_reach_problems(source, relative_name="tests/" + name)
        )
        if problems:
            offenders[name] = problems
    return offenders


def _is_swept_source(path: Path) -> bool:
    return path.is_file() and path.name.endswith(".py") and "__pycache__" not in path.parts


def _test_sources_by_glob() -> set[str]:
    """Every `.py` under `tests/`, at any depth (DI-31-SEC-01: the surface is recursive)."""
    tests = REPO_ROOT / "tests"
    return {
        path.relative_to(tests).as_posix() for path in tests.rglob("*.py") if _is_swept_source(path)
    }


def _test_sources_by_listing() -> set[str]:
    tests = REPO_ROOT / "tests"
    found: set[str] = set()
    pending = [tests]
    while pending:
        for entry in pending.pop().iterdir():
            if entry.is_dir():
                pending.append(entry)
            elif _is_swept_source(entry):
                found.add(entry.relative_to(tests).as_posix())
    return found


def test_no_test_writes_the_real_consumption_record() -> None:
    by_glob = _test_sources_by_glob()
    by_listing = _test_sources_by_listing()
    assert by_glob == by_listing
    assert by_glob, "vacuous derivation"
    assert Path(__file__).name in by_glob
    assert any("/" in name for name in by_glob), "the surface is not recursive"
    sources = {
        name: (REPO_ROOT / "tests" / name).read_text(encoding="utf-8") for name in sorted(by_glob)
    }
    offenders = _reach_offenders(sources)
    assert offenders == {}, offenders


def test_the_real_record_sweep_fires_on_planted_sources() -> None:
    record_needle = "DEMO1B-" + "CONSUMPTION"
    marker_needle = "v4.1-MILESTONE-" + "AUDIT"
    module_needle = "hayes_verify." + "demo1b_run"
    run_import = "from hayes_verify import demo1b_run\n"
    planted: tuple[tuple[str, str], ...] = (
        ("(a)", f'P = ".planning/v4.1-{record_needle}.json"\n'),
        ("(a)", f'M = ".planning/{marker_needle}.md"\n'),
        ("(a)", f'subprocess.run(["py", "-m", "{module_needle}"])\n'),
        ("(a)", f'runpy.run_module("{module_needle}")\n'),
        ("(b)", run_import + "Path.write_text(demo1b_run.CONSUMPTION_RECORD_PATH, 'x')\n"),
        ("(b)", run_import + "touch(path=demo1b_run.V41_CLOSE_MARKER_PATH)\n"),
        ("(b)", run_import + "shutil.rmtree(demo1b_run.RUN_DIRECTORY)\n"),
        ("(c)", run_import + "def test_x(tmp_path):\n    demo1b_run.main()\n"),
        ("(c)", run_import + "demo1b_run.main()\n"),
        ("(c)", f"import {module_needle}\ndef test_x(tmp_path):\n    {module_needle}.main()\n"),
        ("(d)", "def (\n"),
        # T-31-05 (31-SECURITY.md): the ordinary pathlib forms, which (b) alone never saw.
        ("(e)", run_import + "demo1b_run.CONSUMPTION_RECORD_PATH.write_bytes(b'x')\n"),
        ("(e)", run_import + "demo1b_run.CONSUMPTION_RECORD_PATH.unlink()\n"),
        ("(e)", run_import + "demo1b_run.V41_CLOSE_MARKER_PATH.touch()\n"),
        ("(e)", run_import + "shutil.rmtree(demo1b_run.RUN_DIRECTORY.parent)\n"),
        ("(e)", run_import + "(demo1b_run.RUN_DIRECTORY / 'x.json').write_bytes(b'x')\n"),
        ("(e)", run_import + "demo1b_run.CONSUMPTION_RECORD_PATH = Path('elsewhere')\n"),
        ("(e)", run_import + "def test_x():\n    p = demo1b_run.CONSUMPTION_RECORD_PATH\n"),
        # A second target would be an unrestricted alias of the capture (G1).
        ("(e)", run_import + "A = B = demo1b_run.CONSUMPTION_RECORD_PATH\n"),
        ("(e)", run_import + "A, B = demo1b_run.CONSUMPTION_RECORD_PATH, None\n"),
        ("(e)", run_import + "holder.x = demo1b_run.CONSUMPTION_RECORD_PATH\n"),
        ("(b)", run_import + "touch(demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH)\n"),
        ("(f)", run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\nP.write_bytes(b'x')\n"),
        ("(f)", run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\nP.unlink()\n"),
        ("(f)", run_import + "P = demo1b_run.RUN_DIRECTORY\nshutil.rmtree(P)\n"),
        ("(f)", run_import + "P = demo1b_run.RUN_DIRECTORY\nshutil.rmtree(P.parent)\n"),
        ("(f)", run_import + "P = demo1b_run.RUN_DIRECTORY\nrmtree(P)\n"),
        ("(f)", run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\n_state_of(P, P)\n"),
        ("(f)", run_import + "P = demo1b_run.V41_CLOSE_MARKER_PATH\nopen(P, 'w')\n"),
        ("(f)", run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\nQ = P\n"),
        ("(f)", run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\n_state_of(P, extra=1)\n"),
        ("(g)", f"from {module_needle} import main\nmain()\n"),
        ("(g)", f"from {module_needle} import CONSUMPTION_RECORD_PATH as P\n"),
        ("(h)", run_import + "start = demo1b_run.main\nstart()\n"),
        ("(h)", run_import + "threading.Thread(target=demo1b_run.main).start()\n"),
        ("(h)", run_import + "other.signature(demo1b_run.main)\n"),
        ("(h)", run_import + "inspect.call(demo1b_run.main)\n"),
        ("(h)", run_import + "getattr(demo1b_run, 'ma' + 'in')()\n"),
        # T-31-06 (31-SECURITY.md re-audit): a start through the module's own command constant.
        ("(i)", run_import + "os.system(demo1b_run.RUN_COMMAND)\n"),
        ("(i)", run_import + "subprocess.run(demo1b_run.RUN_COMMAND.split())\n"),
        ("(i)", run_import + "subprocess.run(demo1b_run.RUN_COMMAND, shell=True)\n"),
        ("(i)", run_import + "os.system('cd . && ' + demo1b_run.RUN_COMMAND)\n"),
        ("(i)", run_import + "command = demo1b_run.RUN_COMMAND\n"),
        ("(i)", run_import + "command = demo1b_run.RUN_COMMAND + ' '\n"),
        ("(i)", run_import + "command = prefix + demo1b_run.RUN_COMMAND\n"),
        ("(i)", run_import + "command = '%s' % demo1b_run.RUN_COMMAND\n"),
        ("(i)", run_import + "command = 0 + demo1b_run.RUN_COMMAND\n"),
        # The signature exemption is exactly `inspect.signature(<module>.main)`.
        ("(h)", run_import + "signature(demo1b_run.main)\n"),
        ("(h)", run_import + "pkg.inspect.signature(demo1b_run.main)\n"),
        ("(h)", run_import + "inspect.signature(other, demo1b_run.main)\n"),
        ("(h)", run_import + "inspect.signature(demo1b_run.main, follow_wrapped=False)\n"),
    )
    for rule, source in planted:
        problems = _real_record_reach_problems(source)
        assert any(problem.startswith(rule) for problem in problems), (rule, source, problems)

    clean = (
        f'"""A docstring may name {module_needle} and {record_needle}."""\n'
        + run_import
        + "P = demo1b_run.CONSUMPTION_RECORD_PATH\n"
        + "D: Final[Path] = demo1b_run.RUN_DIRECTORY\n"
        + "STATEMENTS = ('! ' + demo1b_run.RUN_COMMAND,)\n"
        + "def test_y(record):\n"
        + "    assert record['command'] == demo1b_run.RUN_COMMAND\n"
        + "def test_x(redirected_run_paths):\n"
        + "    assert demo1b_run.CONSUMPTION_RECORD_PATH != redirected_run_paths.record\n"
        + "    before = _state_of(P)\n"
        + "    assert P != redirected_run_paths.record and not P.is_symlink() and P.exists()\n"
        + "    assert P.relative_to(ROOT).as_posix() and P.name\n"
        + "    assert inspect.signature(demo1b_run.main).parameters == {}\n"
        + "    callback = other.main\n"
        + "    helper(demo1b_run)\n"
        + "    demo1b_run.main()\n"
        + "    assert _state_of(P) == before and _tree_state(D) is None\n"
    )
    assert _real_record_reach_problems(clean) == []
    # Under a dotted import, only `hayes_verify.<run module>` itself is the run module: a sibling
    # attribute, a deeper path and another object's attribute of the same name are not.
    dotted = (
        f"import {module_needle}\n"
        + "def helper():\n"
        + "    hayes_verify.other.main()\n"
        + "    a.b.demo1b_run.main()\n"
        + "    other.demo1b_run.main()\n"
        + "    first = hayes_verify.other.main\n"
        + "    second = a.b.demo1b_run.main\n"
        + "    third = other.demo1b_run.main\n"
        + "    getattr()\n"
    )
    assert _real_record_reach_problems(dotted) == []


def test_the_indirect_reach_sweep_fires_on_planted_sources() -> None:
    """DI-31-SEC-01: one planted source per indirect route, each reported under its rule, and
    the shapes the tree legitimately uses reported under none."""
    module_needle = "hayes_verify." + "demo1b_run"
    run_import = "from hayes_verify import demo1b_run\n"
    capture = run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\n"
    in_test = "def test_x(redirected_run_paths):\n"
    elsewhere = "tests/test_elsewhere.py"
    home = _RUN_PATHS_FIXTURE_HOME
    planted: tuple[tuple[str, str, str], ...] = (
        # (j) the module's name, bare.
        ("(j)", elsewhere, run_import + "m = demo1b_run\nm.main()\n"),
        ("(j)", elsewhere, run_import + "def go(module):\n    module.main()\ngo(demo1b_run)\n"),
        ("(j)", elsewhere, run_import + "vars(demo1b_run)['main']()\n"),
        ("(j)", elsewhere, run_import + "operator.attrgetter('main')(demo1b_run)()\n"),
        ("(j)", elsewhere, run_import + "setattr(demo1b_run, 'STARTED_POINT', None)\n"),
        ("(j)", elsewhere, run_import + "other.setattr(demo1b_run, 'STARTED_POINT', None)\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.setattr(demo1b_run, name, None)\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.setattr(target, demo1b_run)\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.setattr(target, 'module', demo1b_run)\n"),
        ("(j)", elsewhere, run_import + "demo1b_run.__dict__['CONSUMPTION_RECORD_PATH']\n"),
        ("(j)", elsewhere, run_import + "runpy.run_module(demo1b_run.__name__)\n"),
        ("(j)", elsewhere, run_import + "(demo1b_run.REPOSITORY_ROOT / 'x').unlink()\n"),
        # (k) the module reached through its package.
        ("(k)", elsewhere, "import hayes_verify\n" + module_needle + ".main()\n"),
        ("(k)", elsewhere, f"import {module_needle}\n"),
        ("(k)", elsewhere, "from hayes_verify import demo1b_contracts as c\nc.demo1b_run\n"),
        # (l) a dynamic construct beside the module or its name.
        ("(l)", elsewhere, "sys.modules['hayes_verify.' + 'demo1b_run'].main()\n"),
        ("(l)", elsewhere, "importlib.import_module('hayes_verify.' + 'demo1b_run').main()\n"),
        ("(l)", elsewhere, "runpy.run_module('hayes_verify.' + 'demo1b_run')\n"),
        ("(l)", elsewhere, "exec('import hayes_verify.' + 'demo1b_run')\n"),
        ("(l)", elsewhere, "eval('demo1b_run' + '.main()')\n"),
        ("(l)", elsewhere, "__import__('hayes_verify.' + 'demo1b_run')\n"),
        ("(l)", elsewhere, "globals()['demo1b_run'].main()\n"),
        ("(l)", elsewhere, run_import + "os.system('true')\n"),
        ("(l)", elsewhere, run_import + "import subprocess\n"),
        ("(l)", elsewhere, run_import + "from importlib import import_module\n"),
        ("(l)", elsewhere, run_import + "import runpy as r\n"),
        ("(l)", elsewhere, run_import + "compile('x', 'f', 'exec')\n"),
        ("(l)", elsewhere, run_import + "locals()['x']\n"),
        ("(l)", elsewhere, run_import + "subprocess.run(['x'])\n"),
        ("(l)", elsewhere, run_import + "os.popen('x')\n"),
        ("(l)", elsewhere, run_import + "os.execv('x', [])\n"),
        ("(l)", elsewhere, run_import + "os.spawnv(0, 'x', [])\n"),
        ("(l)", elsewhere, run_import + "os.startfile('x')\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.delattr(demo1b_run, 'main')\n"),
        ("(j)", elsewhere, run_import + "a.monkeypatch.setattr(demo1b_run, 'x', 1)\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.setattr(demo1b_run)\n"),
        ("(j)", elsewhere, run_import + "monkeypatch.setattr(demo1b_run, 5, 1)\n"),
        ("(m)", home, run_import + "def test_x(tmp_path):\n    demo1b_run.main()\n"),
        ("(p)", elsewhere, capture + "P.relative_to(ROOT).unlink()\n"),
        ("(p)", elsewhere, capture + "P.relative_to(ROOT, OTHER).as_posix()\n"),
        ("(p)", elsewhere, capture + "P.relative_to(ROOT, walk_up=True).as_posix()\n"),
        # The annotated capture, which is the form both real files use (G2).
        (
            "(p)",
            elsewhere,
            run_import + "P: Final = demo1b_run.RUN_DIRECTORY\nP.relative_to(ROOT).unlink()\n",
        ),
        # (m) where the run may be started, and where its fixture may be defined.
        ("(m)", home, run_import + "def helper(redirected_run_paths):\n    demo1b_run.main()\n"),
        (
            "(m)",
            home,
            run_import + in_test + "    def inner(redirected_run_paths):\n"
            "        demo1b_run.main()\n",
        ),
        ("(m)", home, run_import + in_test + "    start = lambda: demo1b_run.main()\n"),
        (
            "(m)",
            home,
            run_import + "class T:\n    def test_x(self, redirected_run_paths):\n"
            "        demo1b_run.main()\n",
        ),
        ("(m)", elsewhere, "def redirected_run_paths():\n    return None\n"),
        # (n) the name the signature exemption rests on.
        ("(n)", elsewhere, "inspect = other\n"),
        ("(n)", elsewhere, "import other as inspect\n"),
        ("(n)", elsewhere, "from other import thing as inspect\n"),
        ("(n)", elsewhere, "from other import inspect\n"),
        ("(n)", elsewhere, "import inspect as inspect\n"),
        ("(n)", elsewhere, "def test_x(inspect):\n    pass\n"),
        # (o) a reader that is not the canonical one.
        ("(o)", elsewhere, "def _state_of(path):\n    path.unlink()\n"),
        ("(o)", elsewhere, "def _tree_state(root):\n    shutil.rmtree(root)\n"),
        # (p) a capture's relative_to, rebuilt into a path.
        ("(p)", elsewhere, capture + "(ROOT / P.relative_to(ROOT)).unlink()\n"),
        ("(p)", elsewhere, capture + "x = P.relative_to(ROOT)\n"),
        ("(p)", elsewhere, capture + "P.relative_to(ROOT.parent).as_posix()\n"),
        # (q) a real path's name, in fragments.
        (
            "(q)",
            _FRAGMENT_HOMES[0][1][0],
            "Path('.planning', 'v4.1-DEMO1B-' + '" + _RECORD_FILE_FRAGMENT + "').unlink()\n",
        ),
        (
            "(q)",
            _FRAGMENT_HOMES[1][1][0],
            "(ROOT / '.planning' / ('v4.1-M-' + '" + _MARKER_FILE_FRAGMENT + "')).touch()\n",
        ),
        ("(q)", elsewhere, "NAME = 'v4.1-DEMO1B-' + '" + _RECORD_FILE_FRAGMENT + "'\n"),
        ("(q)", elsewhere, "NAME = 'v4.1-MILESTONE-' + '" + _MARKER_FILE_FRAGMENT + "'\n"),
        ("(q)", elsewhere, "RUN = 'evidence/demo1a_runs/" + _RUN_DIRECTORY_FRAGMENT + "x'\n"),
        ("(d)", elsewhere, "def (\n"),
    )
    for rule, name, source in planted:
        problems = _indirect_reach_problems(source, relative_name=name)
        assert any(problem.startswith(rule) for problem in problems), (rule, source, problems)

    record_home = _FRAGMENT_HOMES[0][1][0]
    clean = (
        '"""A docstring may name demo1b_run."""\n'
        + "import inspect\n"
        + "LOCAL = other.attribute\n"
        + capture
        + "NAMES = ('.planning/v4.1-DEMO1B-' + '" + _RECORD_FILE_FRAGMENT + "',)\n"
        + "RUN = 'demo1a_runs/" + _RUN_DIRECTORY_FRAGMENT + "x'\n"
        + in_test
        + "    monkeypatch.setattr(demo1b_run, 'STARTED_POINT', None)\n"
        + "    assert P == ROOT / '.planning' / ('v4.1-DEMO1B-' + '"
        + _RECORD_FILE_FRAGMENT
        + "')\n"
        + "    assert P.relative_to(ROOT).as_posix() and vars(other)\n"
        + "    assert inspect.signature(demo1b_run.main).parameters == {}\n"
        + "    assert LOCAL.relative_to(ROOT) and sys.platform and other.modules and a.b.modules\n"
        + "    demo1b_run.main()\n"
    )
    assert _indirect_reach_problems(clean, relative_name=record_home) == []
    # A docstring naming the module does not make a source one that knows it.
    docstring_only = '"""Names demo1b_run."""\nexec(compile("x", "f", "exec"))\n'
    assert _indirect_reach_problems(docstring_only, relative_name=elsewhere) == []
    # Only a single plain name bound at module level is a capture (rule (e) reports the rest).
    not_captures = (
        run_import
        + "A = B = demo1b_run.RUN_DIRECTORY\n"
        + "holder.x = demo1b_run.RUN_DIRECTORY\n"
        + "A.relative_to(ROOT)\n"
    )
    assert not any(
        problem.startswith("(p)")
        for problem in _indirect_reach_problems(not_captures, relative_name=elsewhere)
    )
    assert _real_record_reach_problems(clean) == []
    # The canonical readers are this file's own, and are themselves clean.
    assert set(_canonical_reader_dumps()) == set(_CAPTURE_READERS)
    readers = "".join(
        ast.unparse(node) + "\n"
        for node in ast.parse(Path(__file__).read_text(encoding="utf-8")).body
        if isinstance(node, ast.FunctionDef) and node.name in _CAPTURE_READERS
    )
    assert _indirect_reach_problems(readers, relative_name=elsewhere) == []
    # The tree sweep applies both rule sets to every source, under its own relative name.
    offenders = _reach_offenders(
        {
            "test_direct.py": run_import + "demo1b_run.CONSUMPTION_RECORD_PATH.unlink()\n",
            "nested/test_indirect.py": run_import + "m = demo1b_run\n",
            "test_named.py": "def redirected_run_paths():\n    return None\n",
            "test_clean.py": "x = 1\n",
        }
    )
    assert sorted(offenders) == ["nested/test_indirect.py", "test_direct.py", "test_named.py"]
    assert offenders["test_direct.py"][0].startswith("(b)") or any(
        problem.startswith("(e)") for problem in offenders["test_direct.py"]
    )
    assert all(problem.startswith("(j)") for problem in offenders["nested/test_indirect.py"])
    assert all(problem.startswith("(m)") for problem in offenders["test_named.py"])
    fixture_home = _RUN_PATHS_FIXTURE_HOME.removeprefix("tests/")
    assert _reach_offenders({fixture_home: "def redirected_run_paths():\n    pass\n"}) == {}
    # A breach only the third rule set sees is an offender too.
    assert sorted(_reach_offenders({"test_star.py": "from helpers import *\n"})) == ["test_star.py"]


def test_the_binding_reach_sweep_fires_on_planted_sources() -> None:
    """Re-audit 2 of 31-SECURITY.md, list A: one planted source per binding the earlier rule
    sets took on trust, each reported under its rule; the tree's own shapes under none."""
    run_import = "from hayes_verify import demo1b_run\n"
    capture = run_import + "P = demo1b_run.CONSUMPTION_RECORD_PATH\n"
    reader_import = f"from {_BLOB_READER_MODULE} import {_BLOB_READER}\n"
    fixture = _RUN_PATHS_FIXTURE
    elsewhere = "tests/test_elsewhere.py"
    name_home = "tests/test_demo1b_run.py"
    record_home = _FRAGMENT_HOMES[0][1][1]
    record_name = "'v4.1-DEMO1B-' + '" + _RECORD_FILE_FRAGMENT + "'"
    planted: tuple[tuple[str, str, str], ...] = (
        # (r) a sibling test module's bindings.
        ("(r)", elsewhere, "from helpers import *\n"),
        ("(r)", elsewhere, "from hayes_verify import *\n"),
        ("(r)", elsewhere, "from test_demo1b_run import _REAL_RECORD_PATH\n"),
        ("(r)", elsewhere, "import test_demo1b_run as t\nt._REAL_MARKER_PATH.touch()\n"),
        ("(r)", elsewhere, "import test_demo1b_consumption_record\n"),
        ("(r)", elsewhere, "from test_demo1b_go_no_go_gate_record import RECORD_PATH\n"),
        ("(r)", elsewhere, "from tests.test_demo1b_run import _REAL_RECORD_PATH\n"),
        ("(r)", elsewhere, "from tests import test_demo1b_run as t\n"),
        ("(r)", elsewhere, "import tests.test_demo1b_consumption_record as c\n"),
        ("(r)", elsewhere, "from helpers import demo1b_run\n"),
        ("(r)", elsewhere, "def test_x(redirected_run_paths):\n    demo1b_run.main()\n"),
        # (s) a path rebuilt from a capture's permitted reads.
        ("(s)", name_home, capture + "os.remove(P.relative_to(ROOT).as_posix())\n"),
        ("(s)", name_home, capture + "text = P.relative_to(ROOT).as_posix()\n"),
        ("(s)", name_home, capture + "remove(P.relative_to(ROOT).as_posix())\n"),
        ("(s)", name_home, capture + f"from {_BLOB_READER_MODULE} import x as {_BLOB_READER}\n"),
        ("(s)", name_home, capture + "(ROOT / '.planning' / P.name).unlink()\n"),
        ("(s)", name_home, capture + "n = P.name\n"),
        ("(s)", name_home, capture + f"from helpers import {_BLOB_READER}\n"),
        ("(s)", name_home, capture + f"from helpers import remove as {_BLOB_READER}\n"),
        ("(s)", name_home, capture + f"{_BLOB_READER} = os.remove\n"),
        ("(s)", name_home, capture + f"def {_BLOB_READER}(commit, path):\n    os.remove(path)\n"),
        ("(s)", name_home, capture + f"def test_x({_BLOB_READER}):\n    pass\n"),
        # (t) a fixture name with no fixture behind it.
        ("(t)", elsewhere, f"@pytest.mark.parametrize('{fixture}', [0])\ndef test_x():\n    pass"),
        ("(t)", elsewhere, f"@pytest.fixture(name='{fixture}')\ndef other():\n    return None\n"),
        ("(t)", name_home, f"{fixture} = object()\n"),
        ("(t)", name_home, run_import + "def test_x(monkeypatch):\n    monkeypatch.undo()\n"),
        ("(t)", name_home, run_import + "def test_x(monkeypatch):\n    stop = monkeypatch.undo\n"),
        # (u) an exempted name bound to something else.
        ("(u)", elsewhere, "_state_of = lambda path: path.unlink()\n"),
        ("(u)", elsewhere, "from helpers import _tree_state\n"),
        ("(u)", elsewhere, "import helpers as _state_of\n"),
        ("(u)", elsewhere, "def test_x(_tree_state):\n    pass\n"),
        ("(u)", elsewhere, "class _state_of:\n    pass\n"),
        ("(u)", elsewhere, "monkeypatch = Runner()\n"),
        ("(u)", elsewhere, "from helpers import monkeypatch\n"),
        # (v) a reader whose source is not the pinned canon.
        ("(v)", elsewhere, "def _state_of(path):\n    path.unlink()\n"),
        ("(v)", elsewhere, "def _tree_state(root):\n    return None\n"),
        # (w) a code-running module, or os and sys under another name, beside the run module.
        ("(w)", name_home, run_import + "from os import system\n"),
        ("(w)", name_home, run_import + "import os as o\n"),
        ("(w)", name_home, run_import + "from sys import modules\n"),
        ("(w)", name_home, run_import + "import sys as s\n"),
        ("(w)", name_home, run_import + "import builtins\n"),
        ("(w)", name_home, run_import + "import asyncio\n"),
        ("(w)", name_home, run_import + "from multiprocessing import Process\n"),
        ("(w)", name_home, "import timeit\ntimeit.timeit('demo1b_run.main()')\n"),
        ("(w)", name_home, "cProfile.run('demo1b_run.main()')\n"),
        # One constant names the module and another does not: the source still knows it (G5).
        ("(w)", name_home, "OTHER = 'unrelated'\nimport timeit\nNAME = 'demo1b_run'\n"),
        ("(w)", elsewhere, "NAME = 'demo1b_run'\n"),
        # (x) a name bound to a fragment-built path, and the statement tuple indexed.
        ("(x)", record_home, f"REAL = ROOT / '.planning' / ({record_name})\nREAL.unlink()\n"),
        ("(x)", record_home, f"def test_x():\n    name = {record_name}\n"),
        ("(x)", record_home, "(ROOT / PACKET_FRAGMENT_STATEMENTS[1]).unlink()\n"),
        ("(x)", record_home, "names = PACKET_FRAGMENT_STATEMENTS\n"),
        ("(x)", record_home, f"PACKET_FRAGMENT_STATEMENTS = REAL = ({record_name},)\n"),
        ("(x)", record_home, f"PACKET_FRAGMENT_STATEMENTS, REAL = ({record_name},), None\n"),
        ("(d)", elsewhere, "def (\n"),
    )
    for rule, name, source in planted:
        problems = _binding_reach_problems(source, relative_name=name)
        assert any(problem.startswith(rule) for problem in problems), (rule, source, problems)
    # Every code-running root is reported, imported plainly or by member. The roots are spelled
    # out here, not read from the set, so removing one from the set fails this control.
    runner_roots = (
        "asyncio",
        "builtins",
        "cProfile",
        "code",
        "codeop",
        "concurrent",
        "multiprocessing",
        "pdb",
        "profile",
        "sched",
        "timeit",
        "trace",
    )
    assert frozenset(runner_roots) == _RUNNER_IMPORT_ROOTS
    for root in runner_roots:
        for statement in (f"import {root}\n", f"from {root} import member\n"):
            problems = _binding_reach_problems(run_import + statement, relative_name=name_home)
            assert any(problem.startswith("(w)") for problem in problems), statement

    clean = (
        '"""A docstring may name demo1b_run and redirected_run_paths."""\n'
        + "import os\nimport sys\nimport inspect\n"
        + reader_import
        + "LOCAL = other.attribute\nNAME = LOCAL.name\nTEXT = LOCAL.relative_to(ROOT).as_posix()\n"
        + capture
        + "Q = demo1b_run.V41_CLOSE_MARKER_PATH\n"
        + f"PACKET_FRAGMENT_STATEMENTS = ('.planning/v4.1-DEMO1B-' + '{_RECORD_FILE_FRAGMENT}',)\n"
        + "def _state_of(path: Path) -> bytes | None:\n"
        + "    return path.read_bytes() if path.exists() else None\n"
        + "def test_x(redirected_run_paths, monkeypatch):\n"
        + "    monkeypatch.setattr(demo1b_run, 'STARTED_POINT', None)\n"
        + f"    assert P == ROOT / '.planning' / ({record_name})\n"
        + "    assert P.name == Q.name\n"
        + f"    blob = {_BLOB_READER}(COMMIT, P.relative_to(ROOT).as_posix(), repository_root=R)\n"
        + "    assert P.relative_to(ROOT).as_posix() == 'x'\n"
        + "    for statement in (*OTHER, *PACKET_FRAGMENT_STATEMENTS):\n"
        + "        assert statement in text\n"
        + "    demo1b_run.main()\n"
    )
    assert _binding_reach_problems(clean, relative_name=record_home) == []
    # The pinned canon is this file's own readers, and the sibling test file's.
    for path in (Path(__file__), REPO_ROOT / _RUN_PATHS_FIXTURE_HOME):
        readers = {
            node.name: hashlib.sha256(ast.unparse(node).encode("utf-8")).hexdigest()
            for node in ast.parse(path.read_text(encoding="utf-8")).body
            if isinstance(node, ast.FunctionDef) and node.name in _CAPTURE_READERS
        }
        assert readers == dict(_CANONICAL_READER_SHA256), path.name
    # Each pinned home set is exactly the set of files that carry the thing today.
    sources = {
        "tests/" + name: (REPO_ROOT / "tests" / name).read_text(encoding="utf-8")
        for name in _test_sources_by_glob()
    }

    def _carriers(needle: str) -> frozenset[str]:
        found = set()
        for name, source in sources.items():
            tree = ast.parse(source)
            docstrings = _docstring_constant_ids(tree)
            if any(
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and id(node) not in docstrings
                and needle in node.value
                for node in ast.walk(tree)
            ):
                found.add(name)
        return frozenset(found)

    assert _carriers(_RUN_MODULE) == _MODULE_NAME_HOMES
    assert _carriers(_RUN_PATHS_FIXTURE) == _FIXTURE_NAME_HOMES
    for fragment, homes in _FRAGMENT_HOMES:
        assert _carriers(fragment) == frozenset(homes), fragment
    binders = frozenset(
        Path(name).stem
        for name, source in sources.items()
        if any(_run_module_bindings(ast.parse(source)))
    )
    assert binders == _RUN_BINDING_TEST_MODULES


# -------------------------------------------------------------------------------------------
# P31-WR-04: the dangling-symlink branches (mutant M03) and the marker-first order (mutant M38)
# -------------------------------------------------------------------------------------------


def _read_as_a_dangling_symlink(monkeypatch: pytest.MonkeyPatch, path: Path) -> None:
    """`path` then reads as a dangling symlink: `exists()` is False and `is_symlink()` is True.
    Skip-free: no real symlink is made, so no symlink privilege is needed."""
    real_is_symlink = Path.is_symlink

    def _is_symlink(self: Path) -> bool:
        return self == path or real_is_symlink(self)

    monkeypatch.setattr(Path, "is_symlink", _is_symlink)
    assert not path.exists()
    assert path.is_symlink()


@pytest.mark.parametrize("which", ["root", "archived"], ids=["root-marker", "archived-marker"])
def test_a_dangling_symlink_close_marker_is_refused(
    which: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, marker_path = _paths(tmp_path)
    archived_path = tmp_path / "milestones" / "marker.md"
    _read_as_a_dangling_symlink(monkeypatch, marker_path if which == "root" else archived_path)

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.require_authorization_unconsumed(
            record_path=record_path,
            close_marker_path=marker_path,
            archived_close_marker_paths=(archived_path,),
        )
    assert caught.value.code == "AUTHORIZATION_EXPIRED"
    assert not record_path.exists()


def test_a_dangling_symlink_record_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, marker_path = _paths(tmp_path)
    _read_as_a_dangling_symlink(monkeypatch, record_path)

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.require_authorization_unconsumed(
            record_path=record_path, close_marker_path=marker_path
        )
    assert caught.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    assert caught.value.__cause__ is None


def test_the_close_marker_is_checked_before_the_record_when_both_exist(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    planted = b'{"planted": true}\n'
    record_path.write_bytes(planted)
    marker_path.write_bytes(b"# v4.1 closed\n")

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.require_authorization_unconsumed(
            record_path=record_path, close_marker_path=marker_path
        )
    assert caught.value.code == "AUTHORIZATION_EXPIRED"

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_a:
        demo1b_run.consume_before_any_request(
            record_path=record_path, close_marker_path=marker_path, clock=_clock
        )
    assert caught_a.value.code == "AUTHORIZATION_EXPIRED"

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_b:
        wrapped("https://api.github.com/repos/x")
    assert caught_b.value.code == "AUTHORIZATION_EXPIRED"

    assert record_path.read_bytes() == planted
    assert spy.urls == []


# P31-IN-01 (mutant M06): the temporary file's bytes are fsynced, on its own descriptor, before
# `os.link` publishes it. The parent directory is not fsynced (disclosed in 31-REVIEW-FIX.md).


def test_the_record_is_fsynced_before_it_is_published(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, _marker = _paths(tmp_path)
    events: list[tuple[str, object]] = []
    real_fsync = demo1b_run.os.fsync
    real_link = demo1b_run.os.link

    def _spy_fsync(fd: int) -> None:
        events.append(("fsync", fd))
        real_fsync(fd)

    def _spy_link(source: str, target: object) -> None:
        events.append(("link", Path(source).read_bytes()))
        real_link(source, target)

    monkeypatch.setattr(demo1b_run.os, "fsync", _spy_fsync)
    monkeypatch.setattr(demo1b_run.os, "link", _spy_link)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )

    demo1b_run.write_consumption_record(record, record_path=record_path)

    assert [kind for kind, _value in events] == ["fsync", "link"]
    assert isinstance(events[0][1], int)
    assert events[1][1] == demo1b_run.record_bytes(record)
    assert record_path.read_bytes() == demo1b_run.record_bytes(record)
    assert _temporaries(tmp_path) == []
