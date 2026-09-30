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
import traceback
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest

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


@pytest.fixture(autouse=True)
def _real_paths_unchanged() -> Iterator[None]:
    record_before = _state_of(_REAL_RECORD_PATH)
    marker_before = _state_of(_REAL_MARKER_PATH)
    yield
    assert _state_of(_REAL_RECORD_PATH) == record_before
    assert _state_of(_REAL_MARKER_PATH) == marker_before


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
