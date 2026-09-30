"""D31-03 / D31-04: the one no-argument DEMO-1B run command, `src/hayes_verify/demo1b_run.py`.

The command pins every run input in code: the frozen, gate-approved live target contract (WR-01,
Phase 29 ruling commit 9674daa5e1), the registry built on the real repository id recorded in
`.planning/v4.1-RISKMVP-REPOSITORY-ID.md` (D31-04), the Phase 23 profile route, the acquisition
paths that mirror the demo1a fixture evidence shape (start ruling Q6), the run directory and the
EMS root. These tests prove each pin against its source of record, and prove that the command
reaches `run_live_assessment` only through `build_run_inputs` and `assess`.

An autouse fixture snapshots the real consumption record and v4.1-close marker paths and asserts
on teardown that neither changed. No test here performs any network action.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_run.py
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Final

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
    # 31-02 Task 1: `main` does not exist yet; Task 2 replaces this branch with the full
    # assertion (a pre-registered edit of this test's own branch).
    assert "main" not in functions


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
