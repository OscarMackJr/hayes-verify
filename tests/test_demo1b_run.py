"""D31-03 / D31-04: the one no-argument DEMO-1B run command, `src/hayes_verify/demo1b_run.py`.

The command pins every run input in code: the frozen, gate-approved live target contract (WR-01,
Phase 29 ruling commit 9674daa5e1), the registry built on the real repository id recorded in
`.planning/v4.1-RISKMVP-REPOSITORY-ID.md` (D31-04), the Phase 23 profile route, the acquisition
paths that mirror the demo1a fixture evidence shape (start ruling Q6), the run directory and the
EMS root. These tests prove each pin against its source of record, and prove that the command
reaches `run_live_assessment` only through `build_run_inputs` and `assess`.

Task 2 drives `main` itself. Every test that calls it takes the `redirected_run_paths` fixture,
which moves the record, the marker and the run directory under `tmp_path`, sets the credential
variable to the synthetic token, and hands the real `make_fetch` a `RecordedOpener` over
`_preflight_corpus()` -- the frozen corpus rebuilt in memory around the real repository id and the
Q6 acquisition paths -- so the real `github_get` and its token validation still run.

An autouse fixture snapshots the real consumption record and v4.1-close marker paths and asserts
on teardown that neither changed. No test here performs any network action.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_run.py
"""

from __future__ import annotations

import ast
import base64
import copy
import hashlib
import inspect
import json
import re
import tempfile
import traceback
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest

from hayes_verify import demo1a_git_reader as git_reader
from hayes_verify import demo1a_profile_approval_gate as profile_gate
from hayes_verify import demo1b_contracts as contracts
from hayes_verify import demo1b_evidence_acquisition as acquisition
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_target_resolution as live_target_resolution
from hayes_verify import demo1b_run
from hayes_verify.demo1a_git_reader import read_blob_bytes
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MODULE_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1b_run.py"

# Captured at import, before any test redirects them.
_REAL_RECORD_PATH: Final[Path] = demo1b_run.CONSUMPTION_RECORD_PATH
_REAL_MARKER_PATH: Final[Path] = demo1b_run.V41_CLOSE_MARKER_PATH
_REAL_ARCHIVED_MARKER_PATH: Final[Path] = demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH
_REAL_RUN_DIRECTORY: Final[Path] = demo1b_run.RUN_DIRECTORY

_REPOSITORY_ID_RECORD: Final[Path] = REPO_ROOT / ".planning" / "v4.1-RISKMVP-REPOSITORY-ID.md"

_LIVE_TARGET_CONTRACT_RELATIVE: Final[str] = (
    "tests/fixtures/demo1b/contracts/live_target_contract.valid.json"
)
_FROZEN_CONTRACT_SHA256: Final[str] = (
    "5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2"
)
# The Phase 29 contract gate's "Approve" ruling commit (tests/test_demo1b_review_gate_record.py).
_APPROVAL_COMMIT: Final[str] = "9674daa5e1dd840ca81d33225881b3cb5c2b2020"

_FIXTURE_REPOSITORIES: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "target_repositories"
    / "fixture_target_repositories.json"
)
_FIXTURE_REPOSITORY_NAME: Final[str] = "demo1a-fixture-repository"


def _state_of(path: Path) -> bytes | None:
    return path.read_bytes() if path.exists() else None


# DI-31-SUITE-01. The real record was absent until the developer's one authorized run wrote it;
# it was committed alone at this commit. It is published exclusively and never overwritten, and
# it is tracked, so from then on the real record is exactly these bytes. Absence is not accepted
# (P31R5-WR-07): a deleted record is the one state in which the consumed authorization would
# read as unconsumed.
_AUTHORIZED_RECORD_COMMIT: Final[str] = "a0117dfbeb998b9ab98c88c49b53ba5a0414d120"
_AUTHORIZED_RECORD_SHA256: Final[str] = (
    "5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec"
)


def _is_the_authorized_record(state: bytes | None) -> bool:
    return state is not None and hashlib.sha256(state).hexdigest() == _AUTHORIZED_RECORD_SHA256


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
def _real_paths_unchanged() -> Iterator[None]:
    record_before = _state_of(_REAL_RECORD_PATH)
    marker_before = _state_of(_REAL_MARKER_PATH)
    archived_marker_before = _state_of(_REAL_ARCHIVED_MARKER_PATH)
    run_directory_before = _tree_state(_REAL_RUN_DIRECTORY)
    yield
    assert _state_of(_REAL_RECORD_PATH) == record_before
    assert _state_of(_REAL_MARKER_PATH) == marker_before
    assert _state_of(_REAL_ARCHIVED_MARKER_PATH) == archived_marker_before
    assert _tree_state(_REAL_RUN_DIRECTORY) == run_directory_before


def _module_tree() -> ast.Module:
    return ast.parse(MODULE_PATH.read_text(encoding="utf-8"))


def _top_level_functions(tree: ast.Module) -> dict[str, ast.FunctionDef]:
    return {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}


def _enclosing_top_level_function(tree: ast.Module, target: ast.AST) -> str | None:
    for name, function in _top_level_functions(tree).items():
        if any(node is target for node in ast.walk(function)):
            return name
    return None


def _references_to(tree: ast.Module, name: str) -> list[ast.AST]:
    return [
        node
        for node in ast.walk(tree)
        if (isinstance(node, ast.Name) and node.id == name)
        or (isinstance(node, ast.Attribute) and node.attr == name)
    ]


def _calls_to(function: ast.FunctionDef, name: str) -> int:
    return sum(
        1
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    )


def _fixture_repository_entry() -> dict:
    document = json.loads(_FIXTURE_REPOSITORIES.read_bytes().decode("utf-8"))
    entries = [
        entry
        for entry in document["repositories"]
        if entry["repository_name"] == _FIXTURE_REPOSITORY_NAME
    ]
    assert len(entries) == 1, entries
    return entries[0]


def _never_fetch(url: str) -> object:
    raise AssertionError(f"no request may be made here: {url}")


def _never_clock() -> str:
    raise AssertionError("no clock reading may be taken here")


# ---------------------------------------------------------------------------------------------
# Task 1: the pinned run inputs
# ---------------------------------------------------------------------------------------------


def test_the_repository_id_is_the_recorded_value() -> None:
    text = _REPOSITORY_ID_RECORD.read_text(encoding="utf-8")
    quoted = re.findall(r"^> ([0-9]+)\s*$", text, flags=re.MULTILINE)
    rows = re.findall(
        r"^\| GitHub repository `id` \| `([0-9]+)` \|\s*$", text, flags=re.MULTILINE
    )
    assert len(quoted) == 1, quoted
    assert len(rows) == 1, rows
    assert int(quoted[0]) == demo1b_run.REPOSITORY_ID
    assert int(rows[0]) == demo1b_run.REPOSITORY_ID


def test_the_live_target_contract_is_the_frozen_approved_bytes() -> None:
    path = REPO_ROOT / _LIVE_TARGET_CONTRACT_RELATIVE
    assert demo1b_run.LIVE_TARGET_CONTRACT_PATH == path
    current = hashlib.sha256(path.read_bytes()).hexdigest()
    assert current == demo1b_run.LIVE_TARGET_CONTRACT_SHA256 == _FROZEN_CONTRACT_SHA256

    blob = blob_at_commit(
        _APPROVAL_COMMIT, _LIVE_TARGET_CONTRACT_RELATIVE, repository_root=REPO_ROOT
    )
    assert blob is not None
    approved = hashlib.sha256(read_blob_bytes(blob, repository_root=REPO_ROOT)).hexdigest()
    assert approved == _FROZEN_CONTRACT_SHA256


def test_the_pinned_target_and_authorization_match_the_frozen_contract() -> None:
    contract = json.loads(
        (REPO_ROOT / _LIVE_TARGET_CONTRACT_RELATIVE).read_bytes().decode("utf-8")
    )
    repository = contract["repository"]
    assert repository["commit_sha"] == demo1b_run.TARGET_COMMIT_SHA
    assert (
        repository["repository_host"],
        repository["repository_owner"],
        repository["repository_name"],
    ) == (transport.REPOSITORY_HOST, transport.REPOSITORY_OWNER, transport.REPOSITORY_NAME)
    assert demo1b_run.TARGET_REPOSITORY_URL == (
        f"https://{transport.REPOSITORY_HOST}/{transport.REPOSITORY_OWNER}/"
        f"{transport.REPOSITORY_NAME}"
    )
    assert contract["target_id"] == demo1b_run.TARGET_ID

    authorization = contract["run_authorization"]
    assert authorization["ruling_record"] == {
        "path": demo1b_run.AUTHORIZATION_RULING_RECORD_PATH,
        "commit": demo1b_run.AUTHORIZATION_RULING_RECORD_COMMIT,
    }
    assert tuple(authorization["item_ids"]) == demo1b_run.AUTHORIZATION_ITEM_IDS


def test_build_run_inputs_supplies_exactly_the_eight_run_parameters(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    inputs = demo1b_run.build_run_inputs(fetch=_never_fetch, clock=_never_clock, run_root=run_root)

    parameters = inspect.signature(acquisition.run_live_assessment).parameters
    keyword_only = {
        name
        for name, parameter in parameters.items()
        if parameter.kind is inspect.Parameter.KEYWORD_ONLY
    }
    assert len(keyword_only) == 8
    assert set(inputs) == keyword_only

    host, owner, name = (
        transport.REPOSITORY_HOST,
        transport.REPOSITORY_OWNER,
        transport.REPOSITORY_NAME,
    )
    assert inputs["registry"] == {
        (host, owner, name): live_target_resolution.LiveTargetRegistration(
            host, owner, name, demo1b_run.REPOSITORY_ID
        )
    }
    assert inputs["repository_acquisition_paths"] == (
        "README.md",
        "SECURITY.md",
        "CODEOWNERS",
        ".github/workflows/ci.yml",
    )
    assert inputs["repository_acquisition_paths"] == demo1b_run.REPOSITORY_ACQUISITION_PATHS
    assert inputs["ems_repository_root"] == REPO_ROOT.parent / "ems"
    assert inputs["target_contract"] == json.loads(
        (REPO_ROOT / _LIVE_TARGET_CONTRACT_RELATIVE).read_bytes().decode("utf-8")
    )
    assert isinstance(inputs["profile"], dict) and inputs["profile"]
    assert inputs["fetch"] is _never_fetch
    assert inputs["clock"] is _never_clock
    assert inputs["run_root"] is run_root
    assert not run_root.exists()


def test_main_reaches_the_run_only_through_build_run_inputs_and_assess() -> None:
    tree = _module_tree()
    references = _references_to(tree, "run_live_assessment")
    assert len(references) == 1, [getattr(node, "lineno", None) for node in references]
    assert _enclosing_top_level_function(tree, references[0]) == "assess"

    functions = _top_level_functions(tree)
    main = functions["main"]
    assert _calls_to(main, "build_run_inputs") == 1
    assert _calls_to(main, "assess") == 1
    make_fetch_references = _references_to(tree, "make_fetch")
    assert make_fetch_references
    for node in make_fetch_references:
        assert _enclosing_top_level_function(tree, node) == "main", node.lineno


def test_the_entry_exit_codes_are_disjoint_from_the_run_exit_codes() -> None:
    entry_codes = (
        demo1b_run.EXIT_AUTHORIZATION_EXPIRED,
        demo1b_run.EXIT_AUTHORIZATION_CONSUMED,
        demo1b_run.EXIT_STARTED_POINT_NOT_RULED,
        demo1b_run.EXIT_CREDENTIAL_ABSENT,
        demo1b_run.EXIT_RUN_DIRECTORY_PRESENT,
        demo1b_run.EXIT_RUN_INPUT_REFUSED,
        demo1b_run.EXIT_CONSUMPTION_RECORD_FAILED,
    )
    assert entry_codes == (20, 21, 22, 23, 24, 25, 26)
    assert len(set(entry_codes)) == 7
    run_codes = {
        value
        for name, value in vars(acquisition).items()
        if name.startswith("EXIT_") and isinstance(value, int)
    }
    assert 0 in run_codes and len(run_codes) >= 2, run_codes
    assert set(entry_codes).isdisjoint(run_codes), set(entry_codes) & run_codes


def test_the_acquisition_paths_mirror_the_fixture_evidence_shape() -> None:
    entry = _fixture_repository_entry()
    assert tuple(entry["evidence_paths"]) == demo1b_run.REPOSITORY_ACQUISITION_PATHS
    last_commit_files = entry["commits"][-1]["files"]
    for path in demo1b_run.REPOSITORY_ACQUISITION_PATHS:
        assert path in last_commit_files, path


# ---------------------------------------------------------------------------------------------
# Task 2: main -- the redirected run paths, the preflight corpus and the token sweep
# ---------------------------------------------------------------------------------------------

_TOKEN_SHAPE_RE: Final[re.Pattern[str]] = re.compile(
    r"github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}"
)

_CHANGED_TARGET_ID: Final[tuple[bytes, bytes]] = (
    b'"TARGET-riskmvp-live"',
    b'"TARGET-riskmvp-livf"',
)


def _git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def _preflight_corpus() -> dict:
    """The frozen corpus, rebuilt in memory at call time (D31-04, start ruling Q6): the repository
    response carries the real repository id, and every Q6 acquisition path the frozen tree lacks
    is added as a blob entry with its content taken from the demo1a fixture repository's last
    commit. The frozen corpus file, the demo1a fixture and the recorded-github helper are only
    read."""
    corpus = double.deep_copy_corpus()
    repository_entries = [
        entry for entry in corpus["responses"] if entry["url"] == transport.repository_url()
    ]
    assert len(repository_entries) == 1
    assert repository_entries[0]["body"]["id"] == double.REPOSITORY_ID
    repository_entries[0]["body"]["id"] = demo1b_run.REPOSITORY_ID

    tree_url = transport.tree_url(tree_sha=double.TREE_SHA)
    tree_entries = [entry for entry in corpus["responses"] if entry["url"] == tree_url]
    assert len(tree_entries) == 1
    tree = tree_entries[0]["body"]["tree"]
    listed = {item["path"] for item in tree if item["type"] == "blob"}
    files = _fixture_repository_entry()["commits"][-1]["files"]
    for path in demo1b_run.REPOSITORY_ACQUISITION_PATHS:
        if path in listed:
            continue
        data = files[path].encode("utf-8")
        sha = _git_blob_id(data)
        tree.append({"path": path, "type": "blob", "sha": sha, "mode": "100644"})
        corpus["responses"].append(
            {
                "url": transport.blob_url(blob_sha=sha),
                "status": 200,
                "headers": [],
                "body": {
                    "sha": sha,
                    "encoding": "base64",
                    "size": len(data),
                    "content": base64.b64encode(data).decode("ascii"),
                },
            }
        )
    return corpus


def _corpus_without(corpus: dict, path: str) -> dict:
    """A deep copy of `corpus` whose tree listing omits `path` (its blob response may stay)."""
    trimmed = copy.deepcopy(corpus)
    tree_url = transport.tree_url(tree_sha=double.TREE_SHA)
    for entry in trimmed["responses"]:
        if entry["url"] == tree_url:
            entry["body"]["tree"] = [item for item in entry["body"]["tree"] if item["path"] != path]
    return trimmed


class _ObservingOpener:
    """Delegates to a `RecordedOpener` and records, at every request, the record file's bytes (or
    `None`) -- so a test can see whether the record existed when each request was issued."""

    def __init__(self, inner: double.RecordedOpener, record_path: Path) -> None:
        self.inner = inner
        self.record_path = record_path
        self.record_seen: list[bytes | None] = []

    @property
    def requests(self) -> list[tuple[str, str, str | None]]:
        return self.inner.requests

    def __call__(self, request: object) -> transport.RawReply:
        self.record_seen.append(_state_of(self.record_path))
        return self.inner(request)


class _RunPaths:
    def __init__(self, root: Path) -> None:
        self.record_path = root / "planning" / "record.json"
        self.marker_path = root / "planning" / "marker.md"
        # P31-WR-03: not created; a test that plants it creates its parent.
        self.archived_marker_path = root / "milestones" / "marker.md"
        self.run_directory = root / "evidence" / "run"
        self.package_path = self.run_directory / "package.json"
        self.record_path.parent.mkdir(parents=True)
        self.run_directory.parent.mkdir(parents=True)
        self.opener = _ObservingOpener(double.RecordedOpener(_preflight_corpus()), self.record_path)

    def use_corpus(self, corpus: dict, *, overrides: dict | None = None) -> None:
        """Swap the opener's corpus; call before `main`."""
        self.opener = _ObservingOpener(
            double.RecordedOpener(corpus, overrides=overrides), self.record_path
        )


@pytest.fixture
def redirected_run_paths(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[_RunPaths]:
    paths = _RunPaths(tmp_path / "redirected")
    monkeypatch.setattr(demo1b_run, "CONSUMPTION_RECORD_PATH", paths.record_path)
    monkeypatch.setattr(demo1b_run, "V41_CLOSE_MARKER_PATH", paths.marker_path)
    monkeypatch.setattr(demo1b_run, "V41_ARCHIVED_CLOSE_MARKER_PATH", paths.archived_marker_path)
    monkeypatch.setattr(demo1b_run, "RUN_DIRECTORY", paths.run_directory)
    real_make_fetch = transport.make_fetch

    def _make_fetch(
        *,
        token_provider: Callable[[], str],
        clock: Callable[[], str],
        opener: object = None,
    ) -> Callable[[str], object]:
        assert opener is None, "the entry must not choose its own opener"
        return real_make_fetch(token_provider=token_provider, clock=clock, opener=paths.opener)

    monkeypatch.setattr(transport, "make_fetch", _make_fetch)
    monkeypatch.setenv(transport.CREDENTIAL_ENV_VAR_NAME, double.SYNTHETIC_FINE_GRAINED_TOKEN)
    yield paths


def _token_findings(text: str, *, token: str = double.SYNTHETIC_FINE_GRAINED_TOKEN) -> list[str]:
    findings: list[str] = []
    if token in text:
        findings.append("token")
    if _TOKEN_SHAPE_RE.search(text):
        findings.append("token shape")
    return findings


def _directory_token_findings(root: Path) -> list[str]:
    findings: list[str] = []
    if not root.exists():
        return findings
    for path in sorted(root.rglob("*")):
        if path.is_file():
            text = path.read_bytes().decode("utf-8", errors="replace")
            findings.extend(f"{path.name}: {finding}" for finding in _token_findings(text))
    return findings


def _record_of(paths: _RunPaths) -> dict:
    return json.loads(paths.record_path.read_bytes().decode("utf-8"))


def _assert_refused_before_anything(paths: _RunPaths, stdout: str, code: str) -> None:
    lines = stdout.splitlines()
    assert lines[0] == f"refusal: {code}", lines
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


def _changed_contract(tmp_path: Path) -> Path:
    data = (REPO_ROOT / _LIVE_TARGET_CONTRACT_RELATIVE).read_bytes()
    old, new = _CHANGED_TARGET_ID
    assert data.count(old) == 1
    changed = tmp_path / "changed_contract.json"
    changed.write_bytes(data.replace(old, new))
    return changed


def _malformed_clock() -> str:
    return "not-an-instant"


def _displayed(path: Path) -> str:
    """The report's path rule: repo-relative POSIX inside this repository (pytest's basetemp may
    be in-repo), absolute POSIX otherwise."""
    if path.is_relative_to(REPO_ROOT):
        return path.relative_to(REPO_ROOT).as_posix()
    return path.as_posix()


# ---------------------------------------------------------------------------------------------
# Task 2 tests
# ---------------------------------------------------------------------------------------------


def test_the_token_is_read_only_in_main_from_the_named_variable() -> None:
    tree = _module_tree()
    parents: dict[int, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[id(child)] = parent

    environ_names = [
        node for node in ast.walk(tree) if isinstance(node, ast.Name) and node.id == "environ"
    ]
    environ_attributes = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute) and node.attr == "environ"
    ]
    assert environ_names == []
    assert len(environ_attributes) == 1
    environ = environ_attributes[0]
    assert _enclosing_top_level_function(tree, environ) == "main"
    get = parents[id(environ)]
    assert isinstance(get, ast.Attribute) and get.attr == "get"
    call = parents[id(get)]
    assert isinstance(call, ast.Call) and call.func is get
    assert call.keywords == []
    assert len(call.args) == 1
    argument = call.args[0]
    assert isinstance(argument, ast.Attribute)
    assert argument.attr == "CREDENTIAL_ENV_VAR_NAME"
    assert isinstance(argument.value, ast.Name)
    assert argument.value.id == "demo1b_github_transport"

    for banned in ("getenv", "putenv"):
        assert _references_to(tree, banned) == [], banned
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name.split(".")[0] != "logging" for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] != "logging"


def test_the_command_takes_no_arguments_and_has_no_mode() -> None:
    assert inspect.signature(demo1b_run.main).parameters == {}
    tree = _module_tree()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name.split(".")[0] != "argparse" for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] != "argparse"
    assert _references_to(tree, "argv") == []


def test_an_expired_authorization_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    paths.marker_path.write_text("closed\n", encoding="utf-8")

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_AUTHORIZATION_EXPIRED == 20
    _assert_refused_before_anything(paths, capsys.readouterr().out, "AUTHORIZATION_EXPIRED")
    assert not paths.record_path.exists()


def test_a_consumed_authorization_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    planted = b'{"planted": true}\n'
    paths.record_path.write_bytes(planted)
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_AUTHORIZATION_CONSUMED == 21
    _assert_refused_before_anything(
        paths, capsys.readouterr().out, "CONSUMPTION_RECORD_ALREADY_EXISTS"
    )
    assert paths.record_path.read_bytes() == planted

    # A record that appears after step 1 is still refused at step 7 (the publish backstop), before
    # any request, and the planted bytes are never overwritten.
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    monkeypatch.setattr(demo1b_run, "require_authorization_unconsumed", lambda **_kwargs: None)

    exit_code = demo1b_run.main()

    assert exit_code == 21
    _assert_refused_before_anything(
        paths, capsys.readouterr().out, "CONSUMPTION_RECORD_ALREADY_EXISTS"
    )
    assert paths.record_path.read_bytes() == planted


def test_an_unruled_started_point_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", None)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_STARTED_POINT_NOT_RULED == 22
    _assert_refused_before_anything(paths, capsys.readouterr().out, "STARTED_POINT_NOT_RULED")
    assert not paths.record_path.exists()


def test_an_absent_credential_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    monkeypatch.delenv(transport.CREDENTIAL_ENV_VAR_NAME, raising=False)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_CREDENTIAL_ABSENT == 23
    _assert_refused_before_anything(paths, capsys.readouterr().out, "CREDENTIAL_ABSENT")
    assert not paths.record_path.exists()

    monkeypatch.setenv(transport.CREDENTIAL_ENV_VAR_NAME, "")

    exit_code = demo1b_run.main()

    assert exit_code == 23
    _assert_refused_before_anything(paths, capsys.readouterr().out, "CREDENTIAL_ABSENT")
    assert not paths.record_path.exists()


def test_a_present_run_directory_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    paths.run_directory.mkdir()

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_RUN_DIRECTORY_PRESENT == 24
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "refusal: RUN_DIRECTORY_PRESENT", lines
    assert paths.opener.requests == []
    assert not paths.record_path.exists()
    assert list(paths.run_directory.iterdir()) == []


def test_a_changed_target_contract_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    monkeypatch.setattr(demo1b_run, "LIVE_TARGET_CONTRACT_PATH", _changed_contract(tmp_path))

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    _assert_refused_before_anything(paths, capsys.readouterr().out, "RUN_INPUT_REFUSED")
    assert not paths.record_path.exists()


def test_main_consumes_before_any_request_at_the_entry_point(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)

    exit_code = demo1b_run.main()

    assert exit_code == 0
    assert paths.opener.requests, "the run made no request"
    first_seen = paths.opener.record_seen[0]
    assert first_seen is not None, "the record was absent at the first request"
    assert first_seen == paths.record_path.read_bytes()
    assert _record_of(paths)["started_point"] == "BEFORE_ANY_REQUEST"
    assert paths.package_path.is_file()


def test_main_consumes_at_the_first_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    real_assess = demo1b_run.assess
    record_at_handover: list[bytes | None] = []

    def _observing_assess(run_inputs: dict) -> dict:
        record_at_handover.append(_state_of(paths.record_path))
        return real_assess(run_inputs)

    monkeypatch.setattr(demo1b_run, "assess", _observing_assess)

    exit_code = demo1b_run.main()

    assert exit_code == 0
    assert record_at_handover == [None]
    assert paths.opener.requests, "the run made no request"
    first_seen = paths.opener.record_seen[0]
    assert first_seen is not None, "the record was absent at the first request"
    assert first_seen == paths.record_path.read_bytes()
    assert _record_of(paths)["started_point"] == "AT_FIRST_REQUEST"
    assert paths.package_path.is_file()


def test_a_first_request_start_is_not_consumed_by_a_pre_request_refusal(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    monkeypatch.setattr(demo1b_run, "utc_clock", _malformed_clock)

    exit_code = demo1b_run.main()

    assert exit_code == 10
    assert paths.opener.requests == []
    assert not paths.record_path.exists()
    lines = capsys.readouterr().out.splitlines()
    assert lines[-1].endswith(" (not written)"), lines


def test_the_record_survives_a_run_refused_after_its_first_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    paths.use_corpus(
        _preflight_corpus(),
        overrides={transport.repository_url(): transport.RawReply(404, (), b"", None)},
    )

    exit_code = demo1b_run.main()

    assert exit_code != 0
    assert paths.opener.requests, "the run made no request"
    first_seen = paths.opener.record_seen[0]
    assert first_seen is not None, "the record was absent at the first request"
    assert paths.record_path.read_bytes() == first_seen
    assert _record_of(paths)["started_point"] == "AT_FIRST_REQUEST"


def test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    real_assess = demo1b_run.assess
    results: list[dict] = []

    def _capturing_assess(run_inputs: dict) -> dict:
        results.append(real_assess(run_inputs))
        return results[-1]

    monkeypatch.setattr(demo1b_run, "assess", _capturing_assess)

    exit_code = demo1b_run.main()

    assert len(results) == 1
    result = results[0]
    assert exit_code == result["exit_code"] == 0
    digest = hashlib.sha256(paths.package_path.read_bytes()).hexdigest()
    assert result["package_sha256"] == digest
    assert capsys.readouterr().out.splitlines() == [
        "exit_code: 0",
        f"package: {_displayed(paths.package_path)}",
        f"package_sha256: {digest}",
        f"consumption_record: {_displayed(paths.record_path)} (written)",
    ]


_EXIT_PATH_IDS: Final[tuple[str, ...]] = (
    "ok-before-any-request",
    "ok-first-request",
    "expired",
    "consumed",
    "unruled",
    "no-credential",
    "run-directory",
    "contract",
    "pre-request-refusal",
)


def _arrange_exit_path(
    scenario: str, paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> int:
    """Set up one exit path and return the exit code it must produce."""
    before = demo1b_run.STARTED_BEFORE_ANY_REQUEST
    first = demo1b_run.STARTED_AT_FIRST_REQUEST
    point = {"ok-first-request": first, "expired": first, "consumed": first}.get(scenario, before)
    point = {"unruled": None, "pre-request-refusal": first}.get(scenario, point)
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    if scenario == "expired":
        paths.marker_path.write_text("closed\n", encoding="utf-8")
    elif scenario == "consumed":
        paths.record_path.write_bytes(b'{"planted": true}\n')
    elif scenario == "no-credential":
        monkeypatch.delenv(transport.CREDENTIAL_ENV_VAR_NAME, raising=False)
    elif scenario == "run-directory":
        paths.run_directory.mkdir()
    elif scenario == "contract":
        monkeypatch.setattr(demo1b_run, "LIVE_TARGET_CONTRACT_PATH", _changed_contract(tmp_path))
    elif scenario == "pre-request-refusal":
        monkeypatch.setattr(demo1b_run, "utc_clock", _malformed_clock)
    return {
        "expired": 20,
        "consumed": 21,
        "unruled": 22,
        "no-credential": 23,
        "run-directory": 24,
        "contract": 25,
        "pre-request-refusal": 10,
    }.get(scenario, 0)


@pytest.mark.parametrize("scenario", _EXIT_PATH_IDS, ids=_EXIT_PATH_IDS)
def test_no_exit_path_prints_or_writes_the_token(
    scenario: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys,
) -> None:
    paths = redirected_run_paths
    expected_exit = _arrange_exit_path(scenario, paths, monkeypatch, tmp_path)

    exit_code = demo1b_run.main()

    assert exit_code == expected_exit
    captured = capsys.readouterr()
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []
    if paths.record_path.exists():
        record_text = paths.record_path.read_bytes().decode("utf-8", errors="replace")
        assert _token_findings(record_text) == []
    assert _directory_token_findings(paths.run_directory) == []
    if scenario.startswith("ok-"):
        assert paths.package_path.is_file()
        assert any(
            authorization == f"Bearer {double.SYNTHETIC_FINE_GRAINED_TOKEN}"
            for _method, _url, authorization in paths.opener.requests
        ), "positive control: no request carried the synthetic token"


def test_the_token_sweep_fires_on_a_planted_token(tmp_path: Path) -> None:
    token = double.SYNTHETIC_FINE_GRAINED_TOKEN
    assert _token_findings("exit_code: 0\n") == []
    assert _token_findings(f"exit_code: 0\n{token}\n") != []

    record = tmp_path / "record.json"
    record.write_text(json.dumps({"leak": token}), encoding="utf-8")
    assert _token_findings(record.read_bytes().decode("utf-8")) != []

    run_directory = tmp_path / "run"
    run_directory.mkdir()
    assert _directory_token_findings(run_directory) == []
    (run_directory / "package.json").write_text(f'{{"leak": "{token}"}}', encoding="utf-8")
    assert _directory_token_findings(run_directory) != []

    shaped = "ghp_" + "A" * 24
    assert _token_findings(f"other: {shaped}") != []


def test_an_unexpected_exception_propagates_without_the_token(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)

    def _raising_assess(run_inputs: dict) -> dict:
        raise RuntimeError("boom")

    monkeypatch.setattr(demo1b_run, "assess", _raising_assess)

    with pytest.raises(RuntimeError, match="boom") as raised:
        demo1b_run.main()

    formatted = "".join(traceback.format_exception(raised.value))
    for text in (str(raised.value), repr(raised.value), formatted):
        assert _token_findings(text) == []
    captured = capsys.readouterr()
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []
    assert paths.opener.requests == []


# ---------------------------------------------------------------------------------------------
# 31-03: the network-free preflight (D31-05, ONERUN-01) and the absent evidence paths
# ---------------------------------------------------------------------------------------------

_TEST_FILE_PATH: Final[Path] = Path(__file__).resolve()
_PREDICTION_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1b" / "DEMO_1B_W1_PREDICTION.json"
_PREDICTION_SHA256: Final[str] = (
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
)
_FROZEN_CORPUS_SHA256: Final[str] = (
    "378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9"
)
_PREFLIGHT_TEST_NAME: Final[str] = (
    "test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization"
)
_ALL_STATES_ZERO: Final[dict[str, int]] = {
    "AUTHORITY_GAP": 0,
    "FAIL": 0,
    "HUMAN_REVIEW_REQUIRED": 0,
    "NOT_APPLICABLE": 0,
    "PASS": 0,
}
_TWENTY_ONE_UNSUPPORTED: Final[dict[str, int]] = {**_ALL_STATES_ZERO, "UNSUPPORTED": 21}
_FIXED_START_INSTANT: Final[str] = "2026-09-30T00:00:00Z"


def _redirect_the_authorization(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    """The preflight's isolation: record and marker under `tmp_path`, no credential variable."""
    record_path = tmp_path / "planning" / "record.json"
    monkeypatch.setattr(demo1b_run, "CONSUMPTION_RECORD_PATH", record_path)
    monkeypatch.setattr(demo1b_run, "V41_CLOSE_MARKER_PATH", tmp_path / "planning" / "marker.md")
    monkeypatch.setattr(
        demo1b_run, "V41_ARCHIVED_CLOSE_MARKER_PATH", tmp_path / "milestones" / "marker.md"
    )
    monkeypatch.delenv(transport.CREDENTIAL_ENV_VAR_NAME, raising=False)
    return record_path


def _run_the_preflight_route(
    corpus: dict | None, tmp_path: Path
) -> tuple[double.RecordedFetch, dict, dict]:
    """The route `main` takes -- `build_run_inputs` then `assess` -- over a `RecordedFetch`."""
    fetch = double.RecordedFetch(corpus)
    run_inputs = demo1b_run.build_run_inputs(
        fetch=fetch, clock=double.fixed_clock, run_root=tmp_path / "run"
    )
    return fetch, run_inputs, demo1b_run.assess(run_inputs)


def _leaf_differences(left: object, right: object, path: tuple = ()) -> list[tuple]:
    """Every leaf path at which two JSON values differ (a type or length mismatch is a leaf)."""
    if isinstance(left, dict) and isinstance(right, dict):
        if set(left) != set(right):
            return [path]
        return [
            difference
            for key in sorted(left)
            for difference in _leaf_differences(left[key], right[key], (*path, key))
        ]
    if isinstance(left, list) and isinstance(right, list):
        if len(left) != len(right):
            return [path]
        return [
            difference
            for index, (a, b) in enumerate(zip(left, right, strict=True))
            for difference in _leaf_differences(a, b, (*path, index))
        ]
    if type(left) is not type(right) or left != right:
        return [path]
    return []


_BANNED_SKIP_NAMES: Final[frozenset[str]] = frozenset({"skip", "skipif", "xfail", "importorskip"})
_MODULE_MARK_NAME: Final[str] = "pytestmark"


def _conditional_forms(source: str, test_name: str) -> list[str]:
    """Pure: every skip/xfail form anywhere in `source`, and every `if`, `try`, conditional
    expression, comprehension filter or `return` inside the body of the function `test_name`."""
    tree = ast.parse(source)
    findings: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr in _BANNED_SKIP_NAMES:
            findings.append(f"skip form: .{node.attr} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in _BANNED_SKIP_NAMES:
            findings.append(f"skip form: {node.id} at line {node.lineno}")
        elif isinstance(node, ast.alias) and node.name in _BANNED_SKIP_NAMES:
            findings.append(f"skip form: import {node.name}")
        elif isinstance(node, ast.Name) and node.id == _MODULE_MARK_NAME:
            findings.append(f"module mark at line {node.lineno}")
    functions = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name == test_name
    ]
    if len(functions) != 1:
        return [*findings, f"{test_name} defined {len(functions)} times"]
    conditional_types = (ast.If, ast.Try, ast.TryStar, ast.IfExp, ast.Return, ast.Match)
    for node in ast.walk(functions[0]):
        if isinstance(node, conditional_types):
            findings.append(f"{type(node).__name__} in {test_name} at line {node.lineno}")
        elif isinstance(node, ast.comprehension) and node.ifs:
            findings.append(f"comprehension filter in {test_name}")
    return findings


def test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    record_path = _redirect_the_authorization(monkeypatch, tmp_path)
    fetch = double.RecordedFetch(_preflight_corpus())

    run_inputs = demo1b_run.build_run_inputs(
        fetch=fetch, clock=double.fixed_clock, run_root=tmp_path / "run"
    )
    result = demo1b_run.assess(run_inputs)

    assert result["exit_code"] == 0
    assert result["written"] is True
    package = result["package"]
    assert contracts.live_assessment_package_problems(package) == []
    assert len(package["control_results"]) == 21
    assert package["per_state_counts"] == _TWENTY_ONE_UNSUPPORTED
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    assert fetch.urls[0] == transport.repository_url()
    assert len(fetch.urls) == 13
    records = package["evidence_records"]
    assert sorted(record["evidence_record_id"] for record in records) == [
        "EV-0001",
        "EV-0002",
        "EV-0003",
        "EV-0004",
        "EV-1001",
        "EV-1002",
    ]
    for path in demo1b_run.REPOSITORY_ACQUISITION_PATHS:
        repository_records_for_path = sum(
            record["evidence_record_id"].startswith("EV-0")
            and record["source"].endswith(":" + path)
            for record in records
        )
        assert repository_records_for_path == 1, path
    assert not record_path.exists()
    assert not record_path.is_symlink()
    assert [registration.repository_id for registration in run_inputs["registry"].values()] == [
        demo1b_run.REPOSITORY_ID
    ]
    assert demo1b_run.REPOSITORY_ID == 1147623580
    assert run_inputs["repository_acquisition_paths"] == demo1b_run.REPOSITORY_ACQUISITION_PATHS


def test_the_preflight_matches_the_pre_registered_prediction(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    prediction_bytes = _PREDICTION_PATH.read_bytes()
    assert hashlib.sha256(prediction_bytes).hexdigest() == _PREDICTION_SHA256
    prediction = json.loads(prediction_bytes.decode("utf-8"))
    predicted = {
        control["control_id"]: control["predicted_outcome"] for control in prediction["controls"]
    }
    assert len(predicted) == len(prediction["controls"]) == 21

    record_path = _redirect_the_authorization(monkeypatch, tmp_path)
    _fetch, _run_inputs, result = _run_the_preflight_route(_preflight_corpus(), tmp_path)

    package = result["package"]
    actual = {
        control["control_id"]: control["outcome"] for control in package["control_results"]
    }
    assert len(actual) == len(package["control_results"]) == 21
    assert set(actual) == set(predicted)
    for control_id, predicted_outcome in predicted.items():
        assert actual[control_id] == predicted_outcome, control_id
    assert {
        "exit_code": result["exit_code"],
        "per_state_counts": package["per_state_counts"],
        "run_status": package["run_status"],
    } == prediction["run"]
    assert not record_path.exists()


def test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths(
) -> None:
    frozen_bytes = double.CORPUS_PATH.read_bytes()
    assert hashlib.sha256(frozen_bytes).hexdigest() == _FROZEN_CORPUS_SHA256
    frozen = double.load_corpus()
    preflight = _preflight_corpus()

    count = len(frozen["responses"])
    added_responses = preflight["responses"][count:]
    tree_url = transport.tree_url(tree_sha=double.TREE_SHA)
    tree_positions = [
        index for index, entry in enumerate(preflight["responses"]) if entry["url"] == tree_url
    ]
    assert len(tree_positions) == 1
    preflight_tree = preflight["responses"][tree_positions[0]]["body"]["tree"]
    frozen_tree_length = len(frozen["responses"][tree_positions[0]]["body"]["tree"])
    added_entries = preflight_tree[frozen_tree_length:]
    assert [entry["path"] for entry in added_entries] == ["SECURITY.md", "CODEOWNERS"]
    assert len(added_responses) == 2

    remainder = copy.deepcopy(preflight)
    del remainder["responses"][count:]
    del remainder["responses"][tree_positions[0]]["body"]["tree"][frozen_tree_length:]
    differences = _leaf_differences(frozen, remainder)
    repository_positions = [
        index
        for index, entry in enumerate(frozen["responses"])
        if entry["url"] == transport.repository_url()
    ]
    assert len(repository_positions) == 1
    id_leaf = ("responses", repository_positions[0], "body", "id")
    assert differences == [id_leaf]
    assert frozen["responses"][repository_positions[0]]["body"]["id"] == 999999999
    assert remainder["responses"][repository_positions[0]]["body"]["id"] == 1147623580

    files = _fixture_repository_entry()["commits"][-1]["files"]
    for entry, response in zip(added_entries, added_responses, strict=True):
        assert entry["type"] == "blob"
        assert response["url"] == transport.blob_url(blob_sha=entry["sha"])
        assert response["status"] == 200
        body = response["body"]
        assert body["encoding"] == "base64"
        decoded = base64.b64decode(body["content"])
        assert decoded == files[entry["path"]].encode("utf-8")
        assert _git_blob_id(decoded) == body["sha"] == entry["sha"]
        assert body["size"] == len(decoded)


def test_the_preflight_refuses_a_substituted_repository_id(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    record_path = _redirect_the_authorization(monkeypatch, tmp_path)
    _fetch, _run_inputs, result = _run_the_preflight_route(None, tmp_path)

    assert result["exit_code"] == 6
    assert result["stage_refusal"] == live_target_resolution.TARGET_REPOSITORY_SUBSTITUTED
    assert not record_path.exists()
    assert not record_path.is_symlink()


_PLANTED_CONDITIONAL_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("skip call", "import pytest\ndef test_x():\n    pytest.skip('x')\n"),
    ("xfail call", "import pytest\ndef test_x():\n    pytest.xfail('x')\n"),
    ("importorskip", "import pytest\nthing = pytest.importorskip('x')\ndef test_x():\n    pass\n"),
    ("skip mark", "import pytest\n@pytest.mark.skip\ndef test_x():\n    pass\n"),
    (
        "skipif mark",
        "import pytest\n@pytest.mark.skipif(False, reason='x')\ndef test_x():\n    pass\n",
    ),
    ("xfail mark", "import pytest\n@pytest.mark.xfail\ndef test_x():\n    pass\n"),
    (
        "module mark",
        "import pytest\n" + _MODULE_MARK_NAME + " = []\ndef test_x():\n    pass\n",
    ),
    ("if", "def test_x():\n    if True:\n        pass\n"),
    ("try", "def test_x():\n    try:\n        pass\n    finally:\n        pass\n"),
    ("conditional expression", "def test_x():\n    y = 1 if True else 2\n"),
    ("return", "def test_x():\n    return None\n"),
    ("comprehension filter", "def test_x():\n    y = [a for a in () if a]\n"),
)


def test_the_preflight_is_unconditional() -> None:
    source = _TEST_FILE_PATH.read_text(encoding="utf-8")
    assert _conditional_forms(source, _PREFLIGHT_TEST_NAME) == []

    assert _conditional_forms("def test_x():\n    assert True\n", "test_x") == []
    for label, planted in _PLANTED_CONDITIONAL_SOURCES:
        assert _conditional_forms(planted, "test_x") != [], label
    assert _conditional_forms("def test_y():\n    pass\n", "test_x") != []


def _preflight_blob_url(path: str) -> str:
    tree_url = transport.tree_url(tree_sha=double.TREE_SHA)
    corpus = _preflight_corpus()
    (tree_entry,) = [entry for entry in corpus["responses"] if entry["url"] == tree_url]
    (item,) = [item for item in tree_entry["body"]["tree"] if item["path"] == path]
    return transport.blob_url(blob_sha=item["sha"])


_ABSENT_PATH_CASES: Final[tuple[tuple[str, tuple[str, ...], int, tuple[str, ...]], ...]] = (
    (
        "readme",
        ("README.md",),
        12,
        ("EV-0001", "EV-0002", "EV-0003", "EV-1001", "EV-1002"),
    ),
    (
        "security",
        ("SECURITY.md",),
        12,
        ("EV-0001", "EV-0002", "EV-0003", "EV-1001", "EV-1002"),
    ),
    (
        "codeowners",
        ("CODEOWNERS",),
        12,
        ("EV-0001", "EV-0002", "EV-0003", "EV-1001", "EV-1002"),
    ),
    (
        "ci-workflow",
        (".github/workflows/ci.yml",),
        11,
        ("EV-0001", "EV-0002", "EV-0003", "EV-1001"),
    ),
    (
        "none-of-four",
        ("README.md", "SECURITY.md", "CODEOWNERS", ".github/workflows/ci.yml"),
        8,
        ("EV-1001",),
    ),
)


@pytest.mark.parametrize(
    ("omitted", "get_count", "record_ids"),
    [case[1:] for case in _ABSENT_PATH_CASES],
    ids=[case[0] for case in _ABSENT_PATH_CASES],
)
def test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes(
    omitted: tuple[str, ...],
    get_count: int,
    record_ids: tuple[str, ...],
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    record_path = _redirect_the_authorization(monkeypatch, tmp_path)
    corpus = _preflight_corpus()
    omitted_blob_urls = {_preflight_blob_url(path) for path in omitted}
    for path in omitted:
        corpus = _corpus_without(corpus, path)

    fetch, _run_inputs, result = _run_the_preflight_route(corpus, tmp_path)

    assert result["exit_code"] == 0
    assert result["written"] is True
    assert result["stage_refusal"] is None
    assert result["acquisition_primary_reason"] is None
    package = result["package"]
    assert contracts.live_assessment_package_problems(package) == []
    assert package["per_state_counts"] == _TWENTY_ONE_UNSUPPORTED
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    assert len(fetch.urls) == get_count
    records = package["evidence_records"]
    assert tuple(sorted(record["evidence_record_id"] for record in records)) == record_ids
    for record in records:
        for path in omitted:
            assert not record["source"].endswith(":" + path), (record["source"], path)
    assert len(omitted_blob_urls) == len(omitted)
    assert omitted_blob_urls.isdisjoint(fetch.urls)
    assert not record_path.exists()
    assert not record_path.is_symlink()


_STARTED_POINT_IDS: Final[tuple[str, ...]] = ("before-any-request", "at-first-request")


@pytest.mark.parametrize(
    "point",
    [demo1b_run.STARTED_BEFORE_ANY_REQUEST, demo1b_run.STARTED_AT_FIRST_REQUEST],
    ids=_STARTED_POINT_IDS,
)
def test_the_preflight_absent_path_makes_no_consumption_difference(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    paths.use_corpus(_corpus_without(_preflight_corpus(), "CODEOWNERS"))
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    monkeypatch.setattr(demo1b_run, "utc_clock", lambda: _FIXED_START_INSTANT)

    exit_code = demo1b_run.main()

    assert exit_code == 0
    assert sorted(item.name for item in paths.record_path.parent.iterdir()) == [
        paths.record_path.name
    ]
    expected = demo1b_run.record_bytes(
        demo1b_run.consumption_record(started_point=point, started_at_utc=_FIXED_START_INSTANT)
    )
    assert paths.record_path.read_bytes() == expected
    assert paths.opener.requests, "the run made no request"
    assert paths.opener.record_seen[0] == expected
    lines = capsys.readouterr().out.splitlines()
    assert lines[-1].endswith(" (written)"), lines


# ---------------------------------------------------------------------------------------------
# Code review fix round 1 (31-REVIEW.md, P31- findings)
# ---------------------------------------------------------------------------------------------

_BOTH_STARTED_POINTS: Final[tuple[str, ...]] = (
    demo1b_run.STARTED_BEFORE_ANY_REQUEST,
    demo1b_run.STARTED_AT_FIRST_REQUEST,
)

# P31-CR-01: each suffix makes a present credential that the transport's own rule refuses. The
# non-ASCII character is built at runtime (this file stays ASCII).
_MALFORMED_TOKEN_SUFFIXES: Final[tuple[tuple[str, str], ...]] = (
    ("trailing-space", " "),
    ("cr", "\r"),
    ("lf", "\n"),
    ("crlf", "\r\n"),
    ("tab", "\t"),
    ("non-ascii", chr(0xE9)),
)


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize(
    "suffix",
    [suffix for _label, suffix in _MALFORMED_TOKEN_SUFFIXES],
    ids=[label for label, _suffix in _MALFORMED_TOKEN_SUFFIXES],
)
def test_a_malformed_credential_is_refused_before_any_record_or_request(
    suffix: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    malformed = double.SYNTHETIC_FINE_GRAINED_TOKEN + suffix
    monkeypatch.setenv(transport.CREDENTIAL_ENV_VAR_NAME, malformed)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_CREDENTIAL_MALFORMED == 27
    assert exit_code != demo1b_run.EXIT_CREDENTIAL_ABSENT
    assert demo1b_run.CREDENTIAL_MALFORMED != demo1b_run.CREDENTIAL_ABSENT
    captured = capsys.readouterr()
    _assert_refused_before_anything(paths, captured.out, "CREDENTIAL_MALFORMED")
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    for text in (captured.out, captured.err):
        assert _token_findings(text) == []
        assert _token_findings(text, token=malformed) == []


def _token_rule_inputs() -> list[object]:
    token = double.SYNTHETIC_FINE_GRAINED_TOKEN
    inputs: list[object] = [None, b"bytes", 7, "", token]
    for code_point in range(0x0300):
        character = chr(code_point)
        inputs.extend([character, token + character, character + token])
    inputs.extend([token + suffix for _label, suffix in _MALFORMED_TOKEN_SUFFIXES])
    inputs.extend([token[:5] + chr(0x2028) + token[5:], token + chr(0x3000), token + chr(0xFEFF)])
    return inputs


def _transport_accepts(value: object) -> bool:
    try:
        transport._require_valid_token(value)
    except transport.TransportPreconditionError:
        return False
    return True


def test_the_entry_token_rule_is_the_transport_token_rule() -> None:
    inputs = _token_rule_inputs()
    verdicts = [
        (_transport_accepts(value), demo1b_run._token_is_well_formed(value)) for value in inputs
    ]
    disagreements = [
        repr(value)
        for value, (theirs, ours) in zip(inputs, verdicts, strict=True)
        if theirs != ours
    ]
    assert disagreements == []
    # Both verdicts occur, so the comparison is not vacuous.
    assert {ours for _theirs, ours in verdicts} == {True, False}
    assert demo1b_run._token_is_well_formed(double.SYNTHETIC_FINE_GRAINED_TOKEN) is True


def test_the_malformed_credential_exit_code_is_disjoint_from_every_other_exit_code() -> None:
    other_entry_codes = {
        demo1b_run.EXIT_AUTHORIZATION_EXPIRED,
        demo1b_run.EXIT_AUTHORIZATION_CONSUMED,
        demo1b_run.EXIT_STARTED_POINT_NOT_RULED,
        demo1b_run.EXIT_CREDENTIAL_ABSENT,
        demo1b_run.EXIT_RUN_DIRECTORY_PRESENT,
        demo1b_run.EXIT_RUN_INPUT_REFUSED,
        demo1b_run.EXIT_CONSUMPTION_RECORD_FAILED,
    }
    run_codes = {
        value
        for name, value in vars(acquisition).items()
        if name.startswith("EXIT_") and isinstance(value, int)
    }
    assert demo1b_run.EXIT_CREDENTIAL_MALFORMED == 27
    assert demo1b_run.EXIT_CREDENTIAL_MALFORMED not in other_entry_codes
    assert demo1b_run.EXIT_CREDENTIAL_MALFORMED not in run_codes


# P31-CR-02: every network-free check `run_live_assessment` makes before its first GET, made to
# fail. At either started point: the run's own exit code, no record and no request.
_PRE_REQUEST_FAILURES: Final[tuple[str, ...]] = (
    "start-clock-raises",
    "start-clock-malformed",
    "contract-errors",
    "run-root-not-empty",
    "head-commit",
    "profile",
    "acquisition-paths",
    "ems-root-missing",
)


def _raise_after_the_first_call(real: Callable, error: BaseException) -> Callable:
    """`real` on the first call (the entry's own input load), `error` on every later call (the
    run's own call of the same function)."""
    calls: list[int] = []

    def _wrapped(*args: object, **kwargs: object) -> object:
        calls.append(1)
        if len(calls) > 1:
            raise error
        return real(*args, **kwargs)

    return _wrapped


def _raising_clock() -> str:
    raise RuntimeError("planted clock failure")


def _arrange_pre_request_failure(
    check: str, paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> int:
    """Make one pre-request check fail; return the run's own exit code for it."""
    if check == "start-clock-raises":
        monkeypatch.setattr(demo1b_run, "utc_clock", _raising_clock)
        return acquisition.EXIT_RUN_FAILED
    if check == "start-clock-malformed":
        monkeypatch.setattr(demo1b_run, "utc_clock", _malformed_clock)
        return acquisition.EXIT_RUN_CLOCK_REFUSED
    if check == "contract-errors":
        monkeypatch.setattr(contracts, "live_target_contract_errors", lambda _contract: ["x"])
        return acquisition.EXIT_CONTRACT_INVALID
    if check == "run-root-not-empty":
        real_build = demo1b_run.build_run_inputs

        def _build_then_plant(**kwargs: object) -> dict:
            inputs = real_build(**kwargs)
            paths.run_directory.mkdir()
            (paths.run_directory / "planted.txt").write_text("planted\n", encoding="utf-8")
            return inputs

        monkeypatch.setattr(demo1b_run, "build_run_inputs", _build_then_plant)
        return acquisition.EXIT_SEAL_REFUSED
    if check == "head-commit":
        failing = _raise_after_the_first_call(
            git_reader.resolve_head_commit, git_reader.GitReadError("planted")
        )
        monkeypatch.setattr(git_reader, "resolve_head_commit", failing)
        return acquisition.EXIT_RUN_FAILED
    if check == "profile":
        failing = _raise_after_the_first_call(
            profile_gate.require_approved_profile,
            profile_gate.ProfileApprovalRefusedError("PLANTED_REFUSAL", detail="planted"),
        )
        monkeypatch.setattr(profile_gate, "require_approved_profile", failing)
        return acquisition.EXIT_PROFILE_REFUSED
    if check == "acquisition-paths":
        monkeypatch.setattr(demo1b_run, "REPOSITORY_ACQUISITION_PATHS", ("README.md", "README.md"))
        return acquisition.EXIT_RUN_FAILED
    assert check == "ems-root-missing"
    monkeypatch.setattr(demo1b_run, "EMS_REPOSITORY_ROOT", tmp_path / "no-ems")
    return acquisition.EXIT_RUN_FAILED


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize("check", _PRE_REQUEST_FAILURES, ids=_PRE_REQUEST_FAILURES)
def test_a_failing_pre_request_check_is_refused_before_any_record_or_request(
    check: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    expected_exit = _arrange_pre_request_failure(check, paths, monkeypatch, tmp_path)

    exit_code = demo1b_run.main()

    assert exit_code == expected_exit
    assert exit_code != 0
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == f"exit_code: {expected_exit}", lines
    assert lines[-1].endswith(" (not written)"), lines


def test_a_missing_ems_root_is_refused_before_any_record_or_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The reviewer's probe (31-REVIEW.md, P31-CR-02), at the before-any-request point."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    monkeypatch.setattr(demo1b_run, "EMS_REPOSITORY_ROOT", tmp_path / "no-ems")

    exit_code = demo1b_run.main()

    assert exit_code == acquisition.EXIT_RUN_FAILED == 14
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
    assert not paths.package_path.exists()


# P31-WR-01: at the first-request point, a refused record stops the run before request 1 with its
# own exit code; nothing is written to the run directory, so a later start is not refused with 24.


def _raise_permission_error(*_args: object, **_kwargs: object) -> None:
    raise PermissionError("planted")


def test_a_first_request_record_write_failure_exits_26_and_leaves_the_authorization_unconsumed(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    real_link = demo1b_run.os.link
    monkeypatch.setattr(demo1b_run.os, "link", _raise_permission_error)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_CONSUMPTION_RECORD_FAILED == 26
    _assert_refused_before_anything(
        paths, capsys.readouterr().out, "CONSUMPTION_RECORD_WRITE_FAILED"
    )
    assert not paths.record_path.exists()
    assert sorted(item.name for item in paths.record_path.parent.iterdir()) == []

    # Nothing was consumed, so the next start is not refused (no exit 24): it runs and consumes.
    monkeypatch.setattr(demo1b_run.os, "link", real_link)

    second_exit_code = demo1b_run.main()

    assert second_exit_code == 0
    assert second_exit_code != demo1b_run.EXIT_RUN_DIRECTORY_PRESENT
    assert _record_of(paths)["started_point"] == "AT_FIRST_REQUEST"
    assert paths.opener.requests, "the second start made no request"
    assert paths.opener.record_seen[0] == paths.record_path.read_bytes()
    assert paths.package_path.is_file()


@pytest.mark.parametrize(
    ("planted", "code", "expected_exit"),
    [
        ("record", "CONSUMPTION_RECORD_ALREADY_EXISTS", 21),
        ("marker", "AUTHORIZATION_EXPIRED", 20),
    ],
    ids=["record-appears", "marker-appears"],
)
def test_a_first_request_refusal_after_the_entry_checks_is_classified_not_swallowed(
    planted: str,
    code: str,
    expected_exit: int,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    planted_path = paths.record_path if planted == "record" else paths.marker_path
    planted_bytes = b'{"planted": true}\n'
    real_assess = demo1b_run.assess

    def _plant_then_assess(run_inputs: dict) -> dict:
        planted_path.write_bytes(planted_bytes)
        return real_assess(run_inputs)

    monkeypatch.setattr(demo1b_run, "assess", _plant_then_assess)

    exit_code = demo1b_run.main()

    assert exit_code == expected_exit
    _assert_refused_before_anything(paths, capsys.readouterr().out, code)
    assert planted_path.read_bytes() == planted_bytes
    assert not paths.package_path.exists()


# P31-WR-02: a failed HEAD read at the entry's own input load is the input refusal (exit 25).


def _raise_git_read_error(**_kwargs: object) -> str:
    raise git_reader.GitReadError("planted")


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
def test_a_failed_head_read_is_refused_as_a_run_input_before_any_record_or_request(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    monkeypatch.setattr(git_reader, "resolve_head_commit", _raise_git_read_error)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    captured = capsys.readouterr()
    _assert_refused_before_anything(paths, captured.out, "RUN_INPUT_REFUSED")
    assert captured.out.splitlines()[-1].endswith(" (not written)")
    assert not paths.record_path.exists()
    assert paths.opener.requests == []


# P31-WR-03: v4.1 is closed when its audit is at the root or archived under `milestones/`.


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize("marker", ["root", "archived"], ids=["root-marker", "archived-marker"])
def test_a_start_after_v41_closes_is_refused_at_either_marker_path(
    marker: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    marker_path = paths.marker_path if marker == "root" else paths.archived_marker_path
    marker_path.parent.mkdir(parents=True, exist_ok=True)
    marker_path.write_text("closed\n", encoding="utf-8")

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_AUTHORIZATION_EXPIRED == 20
    _assert_refused_before_anything(paths, capsys.readouterr().out, "AUTHORIZATION_EXPIRED")
    assert not paths.record_path.exists()


# P31-WR-04: after the run, once v4.1 closes, both files exist; the refusal is the expiry (20).


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
def test_a_start_with_both_the_record_and_the_close_marker_is_refused_as_expired(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    planted = b'{"planted": true}\n'
    paths.record_path.write_bytes(planted)
    paths.marker_path.write_text("closed\n", encoding="utf-8")

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_AUTHORIZATION_EXPIRED == 20
    _assert_refused_before_anything(paths, capsys.readouterr().out, "AUTHORIZATION_EXPIRED")
    assert paths.record_path.read_bytes() == planted


# P31-WR-05: the preflight's "without consuming the authorization" claim, made non-vacuous. `main`
# itself runs the full pipeline at each started point, through the real `make_fetch` and
# `github_get` over the recorded opener (no network: every run takes `-p
# tests.aa4_suite_netblock`), and consumes the redirected record only.


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
def test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    real_record_before = _state_of(_REAL_RECORD_PATH)
    # Read `assert real_record_before is None` until the one authorized run (DI-31-SUITE-01).
    assert _is_the_authorized_record(real_record_before)
    assert not _REAL_RECORD_PATH.is_symlink()
    assert demo1b_run.CONSUMPTION_RECORD_PATH == paths.record_path
    assert paths.record_path != _REAL_RECORD_PATH
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)

    exit_code = demo1b_run.main()

    assert exit_code == 0
    package = json.loads(paths.package_path.read_bytes().decode("utf-8"))
    assert contracts.live_assessment_package_problems(package) == []
    assert len(package["control_results"]) == 21
    assert package["per_state_counts"] == _TWENTY_ONE_UNSUPPORTED
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    # The real transport built every request: 13 GETs, each carrying the synthetic token.
    assert len(paths.opener.requests) == 13
    assert all(
        authorization == f"Bearer {double.SYNTHETIC_FINE_GRAINED_TOKEN}"
        for _method, _url, authorization in paths.opener.requests
    )
    # Consumed: the redirected record, present at the first request, at this point.
    assert _record_of(paths)["started_point"] == point
    assert paths.opener.record_seen[0] == paths.record_path.read_bytes()
    assert sorted(item.name for item in paths.record_path.parent.iterdir()) == [
        paths.record_path.name
    ]
    # Not consumed: the real record. The second line read `assert not _REAL_RECORD_PATH.exists()`
    # until the one authorized run (DI-31-SUITE-01).
    assert _state_of(_REAL_RECORD_PATH) == real_record_before
    assert _is_the_authorized_record(_state_of(_REAL_RECORD_PATH))
    assert not _REAL_RECORD_PATH.is_symlink()
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "exit_code: 0", lines
    assert lines[-1].endswith(" (written)"), lines


def test_the_real_record_check_accepts_only_the_authorized_bytes() -> None:
    """DI-31-SUITE-01's control: the predicate the test above applies to the real record rejects
    absence and every other content, and its pinned digest is the blob the record's own commit
    holds."""
    assert not _is_the_authorized_record(None)
    assert not _is_the_authorized_record(b"")
    assert not _is_the_authorized_record(b'{"planted": true}\n')

    blob = blob_at_commit(
        _AUTHORIZED_RECORD_COMMIT,
        _REAL_RECORD_PATH.relative_to(REPO_ROOT).as_posix(),
        repository_root=REPO_ROOT,
    )
    assert blob is not None
    committed = read_blob_bytes(blob, repository_root=REPO_ROOT)
    assert hashlib.sha256(committed).hexdigest() == _AUTHORIZED_RECORD_SHA256
    assert _is_the_authorized_record(committed)
    assert not _is_the_authorized_record(committed + b"\n")
    assert not _is_the_authorized_record(committed.replace(b"BEFORE", b"before"))


# P31-IN-03: the record line reports whether this run wrote the record, not whether it exists.


def test_the_record_line_reports_authorship_not_existence(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    record_line = f"consumption_record: {_displayed(paths.record_path)}"
    planted = b'{"planted": true}\n'

    # A record another start wrote, present at step 1: refused, and not reported as written.
    paths.record_path.write_bytes(planted)
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)

    assert demo1b_run.main() == 21
    lines = capsys.readouterr().out.splitlines()
    assert lines[-1] == f"{record_line} (present, not written by this run)", lines

    # A record that appears during a run refused before its first request: the run reports, and
    # the record it did not write is not reported as written.
    paths.record_path.unlink()
    monkeypatch.setattr(demo1b_run, "utc_clock", _malformed_clock)
    real_assess = demo1b_run.assess

    def _plant_then_assess(run_inputs: dict) -> dict:
        paths.record_path.write_bytes(planted)
        return real_assess(run_inputs)

    monkeypatch.setattr(demo1b_run, "assess", _plant_then_assess)

    assert demo1b_run.main() == acquisition.EXIT_RUN_CLOCK_REFUSED
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == f"exit_code: {acquisition.EXIT_RUN_CLOCK_REFUSED}", lines
    assert lines[-1] == f"{record_line} (present, not written by this run)", lines
    assert paths.record_path.read_bytes() == planted
    assert paths.opener.requests == []


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
def test_the_record_line_says_written_when_this_run_wrote_it(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)

    assert demo1b_run.main() == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[-1] == f"consumption_record: {_displayed(paths.record_path)} (written)", lines
    assert _record_of(paths)["started_point"] == point


# Step 1 is checked before every other entry check. With P31-WR-01 and P31-CR-02 the consumption
# functions' own re-checks also refuse a closed or consumed start before any request, so only a
# start that would fail a later entry check too tells step 1 apart from those backstops.


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize(
    ("planted", "code", "expected_exit"),
    [
        ("marker", "AUTHORIZATION_EXPIRED", 20),
        ("record", "CONSUMPTION_RECORD_ALREADY_EXISTS", 21),
    ],
    ids=["expired", "consumed"],
)
def test_the_authorization_checks_come_before_every_other_entry_check(
    planted: str,
    code: str,
    expected_exit: int,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    (paths.marker_path if planted == "marker" else paths.record_path).write_bytes(b"planted\n")
    monkeypatch.delenv(transport.CREDENTIAL_ENV_VAR_NAME, raising=False)

    exit_code = demo1b_run.main()

    assert exit_code == expected_exit
    assert exit_code != demo1b_run.EXIT_CREDENTIAL_ABSENT
    _assert_refused_before_anything(paths, capsys.readouterr().out, code)


# P31R2-CR-01, a DISCLOSED RESIDUAL. These tests document current behaviour; they do not endorse
# it. At the before-any-request point the run's own pre-request checks run twice: once in
# `pre_request_refusal`, before the record, and once more inside the run, after it. At the
# first-request point they run once, before the record. The packet states this in § Command and
# § STARTED; if the behaviour changes, these tests fail and the packet must be re-read.


def _fail_on_call(
    real: Callable, number: int, error: BaseException
) -> tuple[Callable, list[int]]:
    """`real` on every call except call `number`, which raises `error`; and the call log."""
    calls: list[int] = []

    def _wrapped(*args: object, **kwargs: object) -> object:
        calls.append(1)
        if len(calls) == number:
            raise error
        return real(*args, **kwargs)

    return _wrapped, calls


def test_a_check_failing_only_in_the_run_consumes_with_no_request(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """The disclosed residual (P31R2-CR-01), documented as current behaviour, not endorsed.

    At "Before any request" this repository's HEAD is read three times: by the entry's input
    load, by the pre-check and by the run itself. The first two reads pass and the third fails,
    as a change or a transient git failure between the pre-check and the run would. The result
    is exit 14 with the record written and no request made: the authorization is consumed."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    failing, calls = _fail_on_call(
        git_reader.resolve_head_commit, 3, git_reader.GitReadError("planted")
    )
    monkeypatch.setattr(git_reader, "resolve_head_commit", failing)

    exit_code = demo1b_run.main()

    assert len(calls) == 3
    assert exit_code == acquisition.EXIT_RUN_FAILED == 14
    assert _record_of(paths)["started_point"] == "BEFORE_ANY_REQUEST"
    assert paths.opener.requests == []
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "exit_code: 14", lines
    assert lines[-1].endswith(" (written)"), lines


@pytest.mark.parametrize(
    ("point", "head_reads"),
    [(demo1b_run.STARTED_BEFORE_ANY_REQUEST, 3), (demo1b_run.STARTED_AT_FIRST_REQUEST, 2)],
    ids=_STARTED_POINT_IDS,
)
def test_the_run_checks_execute_twice_before_any_request_and_once_at_first_request(
    point: str,
    head_reads: int,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The asymmetry the packet states (P31R2-CR-01), documented as current behaviour: the HEAD
    reads of a completed run are the entry's one plus one per execution of the run's checks."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    counting, calls = _fail_on_call(git_reader.resolve_head_commit, 0, AssertionError("never"))
    monkeypatch.setattr(git_reader, "resolve_head_commit", counting)

    assert demo1b_run.main() == 0

    assert len(calls) == head_reads
    assert _record_of(paths)["started_point"] == point
    assert len(paths.opener.requests) == 13


# P31R2-WR-01: the pre-check runs against a scratch run root, never the real run directory, so a
# pre-check refusal that the run reports with a governed package (exit 7 here) leaves nothing in
# the run directory, and the next start is not refused with 24.


def test_a_pre_check_refusal_leaves_the_run_directory_absent_and_the_next_start_runs(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    real_gate = profile_gate.require_approved_profile
    # Call 1 is the entry's input load; call 2 is the pre-check's run.
    failing, gate_calls = _fail_on_call(
        real_gate, 2, profile_gate.ProfileApprovalRefusedError("PLANTED_REFUSAL", detail="x")
    )
    monkeypatch.setattr(profile_gate, "require_approved_profile", failing)
    real_assess = demo1b_run.assess
    run_roots: list[Path] = []
    results: list[dict] = []

    def _observing_assess(run_inputs: dict) -> dict:
        run_roots.append(Path(run_inputs["run_root"]))
        results.append(real_assess(run_inputs))
        return results[-1]

    monkeypatch.setattr(demo1b_run, "assess", _observing_assess)

    exit_code = demo1b_run.main()

    assert len(gate_calls) == 2
    assert exit_code == acquisition.EXIT_PROFILE_REFUSED == 7
    # The run reported its governed package, written to the scratch root, which is now removed.
    assert len(results) == 1 and results[0]["written"] is True
    assert len(run_roots) == 1
    assert run_roots[0] != paths.run_directory
    assert not run_roots[0].exists()
    assert run_roots[0].parent == Path(tempfile.gettempdir())
    assert not paths.run_directory.exists()
    assert not paths.run_directory.is_symlink()
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
    assert capsys.readouterr().out.splitlines() == [
        "exit_code: 7",
        "package: none",
        "package_sha256: none",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]

    # Nothing was consumed and the run directory is still absent, so the next start runs.
    monkeypatch.setattr(profile_gate, "require_approved_profile", real_gate)

    second_exit_code = demo1b_run.main()

    assert second_exit_code == 0
    assert second_exit_code != demo1b_run.EXIT_RUN_DIRECTORY_PRESENT
    assert _record_of(paths)["started_point"] == "BEFORE_ANY_REQUEST"
    assert len(paths.opener.requests) == 13
    assert paths.package_path.is_file()


def test_a_run_directory_appearing_after_step_3_is_refused_by_the_pre_check_unwritten(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """An empty run directory made after step 3 is still refused before the record: the
    pre-check's scratch root is made non-empty, and the real directory is left as it was."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    real_build = demo1b_run.build_run_inputs

    def _build_then_make_empty(**kwargs: object) -> dict:
        inputs = real_build(**kwargs)
        paths.run_directory.mkdir()
        return inputs

    monkeypatch.setattr(demo1b_run, "build_run_inputs", _build_then_make_empty)

    exit_code = demo1b_run.main()

    assert exit_code == acquisition.EXIT_SEAL_REFUSED == 8
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
    assert list(paths.run_directory.iterdir()) == []
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "exit_code: 8", lines
    assert lines[1] == "package: none", lines
    assert lines[-1].endswith(" (not written)"), lines


def test_at_first_request_a_packaged_pre_request_refusal_leaves_its_package_and_no_record(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """Documents current behaviour at "At first request", disclosed in the packet (§ Command step
    7, exit 24 row), not endorsed: there is no pre-check there, so a pre-request refusal the run
    reports with a governed package (exit 7 here) writes it into the run directory with no
    record, and the next start is refused with 24."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    real_gate = profile_gate.require_approved_profile
    # Call 1 is the entry's input load; call 2 is the run's own.
    failing, gate_calls = _fail_on_call(
        real_gate, 2, profile_gate.ProfileApprovalRefusedError("PLANTED_REFUSAL", detail="x")
    )
    monkeypatch.setattr(profile_gate, "require_approved_profile", failing)

    exit_code = demo1b_run.main()

    assert len(gate_calls) == 2
    assert exit_code == acquisition.EXIT_PROFILE_REFUSED == 7
    assert paths.package_path.is_file()
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
    capsys.readouterr()
    monkeypatch.setattr(profile_gate, "require_approved_profile", real_gate)

    second_exit_code = demo1b_run.main()

    assert second_exit_code == demo1b_run.EXIT_RUN_DIRECTORY_PRESENT == 24
    _assert_refused_before_anything_but_the_package(paths, capsys.readouterr().out)


def _assert_refused_before_anything_but_the_package(paths: _RunPaths, stdout: str) -> None:
    lines = stdout.splitlines()
    assert lines[0] == "refusal: RUN_DIRECTORY_PRESENT", lines
    assert lines[-1].endswith(" (not written)"), lines
    assert not paths.record_path.exists()
    assert paths.opener.requests == []


# P31R2-WR-02: a failed git read on the profile route itself (the gate's blob read, not the HEAD
# read) is the input refusal too: exit 25, before any record or request, never a traceback.


def _raise_git_read_error_positionally(*_args: object, **_kwargs: object) -> bytes:
    raise git_reader.GitReadError("planted")


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
def test_a_failed_profile_blob_read_is_refused_as_a_run_input_before_any_record_or_request(
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    monkeypatch.setattr(profile_gate.reader, "read_blob_bytes", _raise_git_read_error_positionally)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    captured = capsys.readouterr()
    _assert_refused_before_anything(paths, captured.out, "RUN_INPUT_REFUSED")
    assert captured.out.splitlines()[-1].endswith(" (not written)")
    assert not paths.record_path.exists()
    assert paths.opener.requests == []


# P31R2-WR-03: the consumption point's own re-check of both close-marker paths and the record
# (mutants R09, R10). Step 1 has passed; the file appears afterwards -- at "Before any request"
# just after the pre-check returns, at "At first request" just before the run -- and the
# consumption point refuses with its own code, with no record written and no request made.

_APPEARING_FILES: Final[tuple[str, ...]] = ("root-marker", "archived-marker", "record")


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize("appearing", _APPEARING_FILES, ids=_APPEARING_FILES)
def test_a_close_marker_or_record_appearing_after_step_1_is_refused_at_the_consumption_point(
    appearing: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    planted_path = {
        "root-marker": paths.marker_path,
        "archived-marker": paths.archived_marker_path,
        "record": paths.record_path,
    }[appearing]
    code, expected_exit = {
        "root-marker": ("AUTHORIZATION_EXPIRED", 20),
        "archived-marker": ("AUTHORIZATION_EXPIRED", 20),
        "record": ("CONSUMPTION_RECORD_ALREADY_EXISTS", 21),
    }[appearing]
    planted_bytes = b'{"planted": true}\n'
    planted: list[bool] = []

    def _plant() -> None:
        planted_path.parent.mkdir(parents=True, exist_ok=True)
        planted_path.write_bytes(planted_bytes)
        planted.append(True)

    if point == demo1b_run.STARTED_BEFORE_ANY_REQUEST:
        real_pre_check = demo1b_run.pre_request_refusal

        def _pre_check_then_plant(run_inputs: dict) -> dict | None:
            result = real_pre_check(run_inputs)
            _plant()
            return result

        monkeypatch.setattr(demo1b_run, "pre_request_refusal", _pre_check_then_plant)
    else:
        real_assess = demo1b_run.assess

        def _plant_then_assess(run_inputs: dict) -> dict:
            _plant()
            return real_assess(run_inputs)

        monkeypatch.setattr(demo1b_run, "assess", _plant_then_assess)

    exit_code = demo1b_run.main()

    assert planted == [True]
    assert exit_code == expected_exit
    _assert_refused_before_anything(paths, capsys.readouterr().out, code)
    assert planted_path.read_bytes() == planted_bytes
    if appearing != "record":
        assert not paths.record_path.exists()
    assert not paths.package_path.exists()


# P31R2-WR-04 (mutant R06): the pre-check catches only its own stop. A `KeyboardInterrupt` during
# the pre-check (Ctrl-C while its checks run) propagates out of `main`; it is never read as "every
# check passed", so no record is written and no request is made.


def test_an_interrupt_during_the_pre_check_propagates_with_no_record(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    # Call 1 is the entry's input load; call 2 is the pre-check's run.
    interrupting, calls = _fail_on_call(git_reader.resolve_head_commit, 2, KeyboardInterrupt())
    monkeypatch.setattr(git_reader, "resolve_head_commit", interrupting)

    with pytest.raises(KeyboardInterrupt):
        demo1b_run.main()

    assert len(calls) == 2
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


# P31R4-IN-02 (mutant D02): step 6's final clause catches `Exception`, never `BaseException`. A
# `KeyboardInterrupt` or `SystemExit` during step 6's own HEAD read (call 1, at either started
# point) propagates out of `main` with nothing printed; it is never reported as exit 25. The test
# above interrupts only the pre-check's read (call 2), so it never reaches step 6.

_STEP_6_STOPS: Final[tuple[str, ...]] = ("keyboard-interrupt", "system-exit")


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize("stop", _STEP_6_STOPS, ids=_STEP_6_STOPS)
def test_an_interrupt_during_step_6_propagates_with_no_record(
    stop: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    stop_type: type[BaseException] = (
        KeyboardInterrupt if stop == "keyboard-interrupt" else SystemExit
    )
    assert not issubclass(stop_type, Exception)
    # Call 1 is step 6's HEAD read, at both started points.
    interrupting, calls = _fail_on_call(git_reader.resolve_head_commit, 1, stop_type())
    monkeypatch.setattr(git_reader, "resolve_head_commit", interrupting)

    with pytest.raises(stop_type):
        demo1b_run.main()

    assert len(calls) == 1
    assert capsys.readouterr().out == ""
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


# P31R2-IN-01: exit 25 prints its detail. The detail is built only from a fixed sentence, an
# exception type name, or a type name and the profile gate's refusal code (the AST test below),
# and `main` prints it only when it does not contain the token (the planted-token test below).

_INPUT_REFUSAL_ROUTES: Final[tuple[str, ...]] = (
    "contract-bytes",
    "head-read",
    "profile-blob-read",
    "profile-refused",
)


def _raise_profile_refusal(*_args: object, **_kwargs: object) -> dict:
    raise profile_gate.ProfileApprovalRefusedError(
        profile_gate.PROFILE_ID_NOT_AS_RULED, detail="planted"
    )


@pytest.mark.parametrize("route", _INPUT_REFUSAL_ROUTES, ids=_INPUT_REFUSAL_ROUTES)
def test_the_input_refusal_prints_its_detail_and_never_the_token(
    route: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    if route == "contract-bytes":
        monkeypatch.setattr(demo1b_run, "LIVE_TARGET_CONTRACT_PATH", _changed_contract(tmp_path))
        expected_detail = "the live target contract is not the approved bytes"
    elif route == "head-read":
        monkeypatch.setattr(git_reader, "resolve_head_commit", _raise_git_read_error)
        expected_detail = "GitReadError"
    elif route == "profile-blob-read":
        monkeypatch.setattr(
            profile_gate.reader, "read_blob_bytes", _raise_git_read_error_positionally
        )
        expected_detail = "GitReadError"
    else:
        assert route == "profile-refused"
        monkeypatch.setattr(profile_gate, "require_approved_profile", _raise_profile_refusal)
        expected_detail = "ProfileApprovalRefusedError: PROFILE_ID_NOT_AS_RULED"

    exit_code = demo1b_run.main()

    assert exit_code == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        f"detail: {expected_detail}",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []
    assert paths.opener.requests == []


def test_an_input_refusal_detail_carrying_the_token_is_not_printed(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """The backstop: a detail that did carry the token (no route builds one) is dropped."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    planted_detail = "planted " + double.SYNTHETIC_FINE_GRAINED_TOKEN

    def _refusing_build(**_kwargs: object) -> dict:
        raise demo1b_run.RunInputRefusedError(planted_detail)

    monkeypatch.setattr(demo1b_run, "build_run_inputs", _refusing_build)

    exit_code = demo1b_run.main()

    assert exit_code == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []


def _is_type_name(node: ast.AST) -> bool:
    """`type(<name>).__name__`."""
    return (
        isinstance(node, ast.Attribute)
        and node.attr == "__name__"
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id == "type"
        and len(node.value.args) == 1
        and isinstance(node.value.args[0], ast.Name)
    )


def test_every_input_refusal_detail_is_a_sentence_a_type_name_or_a_code() -> None:
    tree = _module_tree()
    handlers: dict[int, ast.ExceptHandler] = {}
    for handler in ast.walk(tree):
        if isinstance(handler, ast.ExceptHandler):
            for node in ast.walk(handler):
                handlers[id(node)] = handler
    calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "RunInputRefusedError"
    ]
    assert len(calls) == 7, [call.lineno for call in calls]
    for call in calls:
        assert call.keywords == [] and len(call.args) == 1, call.lineno
        (argument,) = call.args
        if isinstance(argument, ast.Constant):
            assert isinstance(argument.value, str), call.lineno
        elif isinstance(argument, ast.JoinedStr):
            # Only the profile gate's refusal: its type name and its own refusal code.
            assert ast.unparse(argument) == "f'{type(exc).__name__}: {exc.code}'", call.lineno
            handler = handlers[id(call)]
            assert isinstance(handler.type, ast.Attribute), call.lineno
            assert handler.type.attr == "ProfileApprovalRefusedError", call.lineno
            assert handler.name == "exc", call.lineno
        else:
            assert _is_type_name(argument), call.lineno


# P31R2-IN-02 (mutant R17): `_record_line`'s symlink branch. A record that reads as a dangling
# symlink is refused at step 1 and reported as present, not as absent.


def _reads_as_a_dangling_symlink(monkeypatch: pytest.MonkeyPatch, path: Path) -> None:
    """A copy of `tests/test_demo1b_consumption_record.py::_read_as_a_dangling_symlink` (not
    imported, so the pinned test-helper import row does not widen): `path` then reads as a
    dangling symlink, `exists()` False and `is_symlink()` True. No real symlink is made."""
    real_is_symlink = Path.is_symlink

    def _is_symlink(self: Path) -> bool:
        return self == path or real_is_symlink(self)

    monkeypatch.setattr(Path, "is_symlink", _is_symlink)
    assert not path.exists()
    assert path.is_symlink()


def test_a_dangling_symlink_record_is_reported_as_present_not_written_by_this_run(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_AT_FIRST_REQUEST)
    _reads_as_a_dangling_symlink(monkeypatch, paths.record_path)

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_AUTHORIZATION_CONSUMED == 21
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "refusal: CONSUMPTION_RECORD_ALREADY_EXISTS", lines
    assert lines[-1] == (
        f"consumption_record: {_displayed(paths.record_path)} (present, not written by this run)"
    ), lines
    assert paths.opener.requests == []
    assert not paths.record_path.exists()


# P31R3-WR-01: a git read that times out on the step-6 profile route (the HEAD read or the profile
# gate's blob read) raises `subprocess.TimeoutExpired`, which is neither a `RuntimeError`, an
# `OSError` nor a `ValueError`. It is the input refusal all the same: exit 25 with its type name,
# before any record or request, never a traceback. The class is reached through the git reader's
# own `subprocess` binding, so this file imports no network-capable module.

_TIMEOUT_ROUTES: Final[tuple[str, ...]] = ("head-read", "profile-blob-read")


def _raise_git_timeout(*_args: object, **_kwargs: object) -> object:
    raise git_reader.subprocess.TimeoutExpired(["git"], git_reader.GIT_SUBPROCESS_TIMEOUT_SECONDS)


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize("route", _TIMEOUT_ROUTES, ids=_TIMEOUT_ROUTES)
def test_a_git_read_timing_out_on_the_profile_route_is_refused_as_a_run_input(
    route: str,
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    if route == "head-read":
        monkeypatch.setattr(git_reader, "resolve_head_commit", _raise_git_timeout)
    else:
        assert route == "profile-blob-read"
        monkeypatch.setattr(profile_gate.reader, "read_blob_bytes", _raise_git_timeout)
    assert git_reader.subprocess.TimeoutExpired.__name__ == "TimeoutExpired"
    assert not issubclass(
        git_reader.subprocess.TimeoutExpired, (RuntimeError, OSError, ValueError)
    )

    exit_code = demo1b_run.main()

    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        "detail: TimeoutExpired",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


# P31R4-IN-03 (mutant D04): the final clause names the type of whatever reached it, not one fixed
# type. A defect inside the gate (an `AssertionError` or a `TypeError` from
# `approved_profile_refusal`, neither a `RuntimeError`, `OSError` nor `ValueError`) is exit 25
# with `detail:` naming that type, before any record or request.

_GATE_DEFECTS: Final[tuple[type[Exception], ...]] = (AssertionError, TypeError)


@pytest.mark.parametrize("point", _BOTH_STARTED_POINTS, ids=_STARTED_POINT_IDS)
@pytest.mark.parametrize(
    "defect", _GATE_DEFECTS, ids=[defect.__name__ for defect in _GATE_DEFECTS]
)
def test_a_defect_inside_the_profile_gate_is_refused_naming_its_type(
    defect: type[Exception],
    point: str,
    redirected_run_paths: _RunPaths,
    monkeypatch: pytest.MonkeyPatch,
    capsys,
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", point)
    assert not issubclass(defect, (RuntimeError, OSError, ValueError))
    gate_calls: list[int] = []

    def _defective_gate(*_args: object, **_kwargs: object) -> object:
        gate_calls.append(1)
        raise defect("planted")

    monkeypatch.setattr(profile_gate, "approved_profile_refusal", _defective_gate)

    exit_code = demo1b_run.main()

    assert gate_calls == [1]
    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        f"detail: {defect.__name__}",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


# P31R3-IN-01: at "Before any request", a failure to make the pre-check's scratch run root (an
# `OSError` from `tempfile`) is the input refusal: exit 25 with its type name, before any record or
# request, never a traceback. Step 6 has passed by then; the run itself is never reached.


def _refuse_mkdtemp(*_args: object, **_kwargs: object) -> str:
    raise PermissionError(13, "planted")


def test_a_scratch_root_that_cannot_be_made_is_refused_as_a_run_input(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    built: list[bool] = []
    real_build = demo1b_run.build_run_inputs

    def _observing_build(**kwargs: object) -> dict:
        inputs = real_build(**kwargs)
        built.append(True)
        return inputs

    def _never_assess(run_inputs: dict) -> dict:
        raise AssertionError("the run was reached")

    monkeypatch.setattr(demo1b_run, "build_run_inputs", _observing_build)
    monkeypatch.setattr(demo1b_run, "assess", _never_assess)
    monkeypatch.setattr(tempfile, "mkdtemp", _refuse_mkdtemp)

    exit_code = demo1b_run.main()

    assert built == [True]
    assert exit_code == demo1b_run.EXIT_RUN_INPUT_REFUSED == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        "detail: PermissionError",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []
    assert not paths.record_path.exists()
    assert not paths.record_path.is_symlink()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()


def test_a_scratch_root_refusal_detail_carrying_the_token_is_not_printed(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """Step 7's backstop, as at step 6: an `OSError` subclass named by the synthetic token (no real
    route makes one) is refused with no `detail:` line."""
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    token_named_error = type(double.SYNTHETIC_FINE_GRAINED_TOKEN, (OSError,), {})

    def _refuse_mkdtemp_by_token_name(*_args: object, **_kwargs: object) -> str:
        raise token_named_error

    monkeypatch.setattr(tempfile, "mkdtemp", _refuse_mkdtemp_by_token_name)

    exit_code = demo1b_run.main()

    assert exit_code == 25
    captured = capsys.readouterr()
    assert captured.out.splitlines() == [
        "refusal: RUN_INPUT_REFUSED",
        "exit_code: 25",
        f"consumption_record: {_displayed(paths.record_path)} (not written)",
    ]
    assert _token_findings(captured.out) == []
    assert _token_findings(captured.err) == []
    assert not paths.record_path.exists()
    assert paths.opener.requests == []


# P31R3-IN-04 (mutants N03, N04): the pre-check's two untested branches. N03: a run-directory path
# that reads as a dangling symlink after step 3 is refused by the pre-check (exit 8) before the
# record, as an empty directory is. N04: a scratch root that cannot be removed (a file held open in
# it) leaves the pre-check's result standing; the cleanup failure is ignored. P31R4-WR-01: the
# removal failure is now planted through `rmtree`, not a held-open file, so it fails on every
# platform, not only on Windows.


def test_a_run_directory_symlink_appearing_after_step_3_is_refused_by_the_pre_check(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    paths = redirected_run_paths
    monkeypatch.setattr(demo1b_run, "STARTED_POINT", demo1b_run.STARTED_BEFORE_ANY_REQUEST)
    real_build = demo1b_run.build_run_inputs

    def _build_then_read_as_a_symlink(**kwargs: object) -> dict:
        inputs = real_build(**kwargs)
        _reads_as_a_dangling_symlink(monkeypatch, paths.run_directory)
        return inputs

    monkeypatch.setattr(demo1b_run, "build_run_inputs", _build_then_read_as_a_symlink)

    exit_code = demo1b_run.main()

    assert exit_code == acquisition.EXIT_SEAL_REFUSED == 8
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
    assert not paths.run_directory.exists()
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "exit_code: 8", lines
    assert lines[1] == "package: none", lines
    assert lines[-1].endswith(" (not written)"), lines


def test_a_scratch_root_that_cannot_be_removed_leaves_the_pre_check_result_standing(
    redirected_run_paths: _RunPaths, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The scratch root is made under `tmp_path` here (`tempfile.tempdir` redirected), so nothing
    is left in the system temporary directory. Its removal is made to fail on every platform
    (P31R4-WR-01): the `rmtree` that `TemporaryDirectory`'s cleanup calls reports a plain
    `OSError` (errno 16, EBUSY) for the scratch root through the cleanup's own `onexc`, which
    re-raises it unless cleanup errors are ignored. The pre-check still returns its result, and
    the directory is then removed here, by hand."""
    paths = redirected_run_paths
    scratch_parent = tmp_path / "scratch-parent"
    scratch_parent.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(scratch_parent))
    real_assess = demo1b_run.assess
    roots: list[Path] = []
    failed: list[str] = []

    def _assess_then_note_root(run_inputs: dict) -> dict:
        try:
            return real_assess(run_inputs)
        finally:
            roots.append(Path(run_inputs["run_root"]))

    # `tempfile._shutil` is the module `shutil`, reached through `tempfile` so this file's pinned
    # import row does not widen.
    real_rmtree = tempfile._shutil.rmtree

    def _rmtree_reporting_busy(path, *args, onexc=None, **kwargs):
        if onexc is not None and Path(path) in roots:
            failed.append(str(path))
            try:
                # Not a `PermissionError` or `FileNotFoundError`, so the cleanup's `onexc`
                # re-raises it unless `ignore_errors` is set.
                raise OSError(16, "planted")
            except OSError as exc:
                onexc(tempfile._os.rmdir, path, exc)
            return None
        return real_rmtree(path, *args, onexc=onexc, **kwargs)

    monkeypatch.setattr(demo1b_run, "assess", _assess_then_note_root)
    monkeypatch.setattr(tempfile._shutil, "rmtree", _rmtree_reporting_busy)
    run_inputs = demo1b_run.build_run_inputs(
        fetch=_never_fetch, clock=demo1b_run.utc_clock, run_root=paths.run_directory
    )
    try:
        result = demo1b_run.pre_request_refusal(run_inputs)
        left_behind = [root.exists() for root in roots]
    finally:
        monkeypatch.setattr(tempfile._shutil, "rmtree", real_rmtree)
        for root in roots:
            for child in sorted(root.rglob("*"), reverse=True):
                child.rmdir() if child.is_dir() else child.unlink()
            if root.exists():
                root.rmdir()

    assert result is None
    assert len(roots) == 1
    assert roots[0].parent == scratch_parent
    # Non-vacuity: the removal did fail, so the ignored cleanup error was exercised.
    assert left_behind == [True]
    # P31R4-WR-01: and it failed through the planted, platform-independent route.
    assert failed == [str(roots[0])]
    assert not paths.run_directory.exists()
    assert not paths.record_path.exists()
    assert paths.opener.requests == []
