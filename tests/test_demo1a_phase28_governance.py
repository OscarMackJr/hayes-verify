"""DIAG-02, DIAG-03, D28-06, D28-07, D28-08, D28-09, D28-10: Phase 28 governance tests.

Three properties, one file. D28-06's no-write AST sweep proves that no Phase 28 test or source
file, and the profile-records register-coverage test, ever reaches a write-capable call or a
write-capable import -- the enforcing check the threat model's `../ems` row names. D28-07 and
D28-08's prediction pins prove the pre-registered DEMO-1B W1 prediction
(`docs/demo1b/DEMO_1B_W1_PREDICTION.json`) hashes to the pre-registered digest, was committed
alone, has never been edited since, and agrees with both the resolver at the confirmed EMS pin
and the Phase 26 golden fixture. D28-09's commit-order walker proves no commit touching a
transport/live module path precedes the prediction commit, with a pinned pattern set and a
negative control proving the walker actually fires. D28-10 is the standing constraint all three
of the prediction tests rest on: the prediction is never edited after the commit named above.

**This file never writes the repository or the EMS sibling.** Its only writes happen inside
`_throwaway_git`'s own `tmp_path` sandbox (defined in `tests/test_demo1a_readonly_proof.py`, not
this module): every throwaway history this file builds lives under a temporary directory, never
under this repository's own root and never under `../ems`. The `test_no_write_*` tests below are
the mechanism that proves the no-write claim for this file and for `test_demo1a_w1_diagnosis.py`,
rather than merely asserting it in prose (CLAUDE.md Section Threat models: a mitigation must name
what enforces it).

Reproduction (never a bare `python`, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase28_governance.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import pytest
import test_demo1a_readonly_proof as readonly_proof
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_checkpoint_ancestry as checkpoint_ancestry
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo1a_run_entrypoint as entrypoint

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

# ---------------------------------------------------------------------------------------------
# D28-06: the no-write AST sweep
# ---------------------------------------------------------------------------------------------

# Every Phase 28 file this sweep scans in full. `test_no_write_every_phase_twenty_eight_test_
# file_is_scanned` proves this set is complete against the files actually on disk.
PHASE_TWENTY_EIGHT_SCANNED_FILES: Final[frozenset[str]] = frozenset(
    {
        "tests/test_demo1a_w1_diagnosis.py",
        "tests/test_demo1a_phase28_governance.py",
        "tests/test_demo1a_w1_gate_record.py",
    }
)

# A declared function, in an otherwise out-of-scope file, this sweep scans on its own.
PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    "tests/test_demo1a_profile_records.py": frozenset(
        {"test_every_profiled_control_has_an_applic_rules_request_row"}
    ),
}

# The glob shapes every future Phase 28 test file must match, so it is caught by
# `test_no_write_every_phase_twenty_eight_test_file_is_scanned` even if never added here by name.
PHASE_TWENTY_EIGHT_TEST_GLOBS: Final[tuple[str, ...]] = (
    "test_demo1a_w1_*.py",
    "test_demo1a_phase28_*.py",
)

FORBIDDEN_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"os", "subprocess", "shutil", "importlib", "tempfile"}
)

FORBIDDEN_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {
        "open",
        "write_text",
        "write_bytes",
        "mkdir",
        "touch",
        "unlink",
        "rmdir",
        "rename",
        "symlink_to",
        "hardlink_to",
        "chmod",
        "system",
        "popen",
        "__import__",
        "import_module",
        "eval",
        "exec",
    }
)

SUBPROCESS_RUN_NAMES: Final[frozenset[str]] = frozenset(
    {"run", "Popen", "call", "check_call", "check_output"}
)


def write_capable_sites(tree: ast.AST) -> list[str]:
    """Every write-capable import or call site in `tree`, as `"<line>: <shape>"`.

    An import is reported when its first dotted component is in `FORBIDDEN_IMPORT_ROOTS`. A call
    is reported when its name (`func.id` for a bare name, `func.attr` for an attribute) is in
    `FORBIDDEN_CALL_NAMES`; when it is an attribute call named `replace` with exactly one
    positional argument and no keywords (`Path.replace`; `str.replace` always takes two
    positional arguments); or when its attribute is in `SUBPROCESS_RUN_NAMES` and its receiver is
    a `Name` or `Attribute` ending in `subprocess`. `re.compile` and builtin `compile` are never
    flagged: neither name is in `FORBIDDEN_CALL_NAMES`.
    """
    sites: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORT_ROOTS:
                    sites.append(f"{node.lineno}: import {root}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in FORBIDDEN_IMPORT_ROOTS:
                sites.append(f"{node.lineno}: from {root} import ...")
        elif isinstance(node, ast.Call):
            func = node.func
            name = getattr(func, "id", None) or getattr(func, "attr", None)
            if name in FORBIDDEN_CALL_NAMES:
                sites.append(f"{node.lineno}: {name}")
            elif (
                isinstance(func, ast.Attribute)
                and func.attr == "replace"
                and len(node.args) == 1
                and not node.keywords
            ):
                sites.append(f"{node.lineno}: replace")
            elif isinstance(func, ast.Attribute) and func.attr in SUBPROCESS_RUN_NAMES:
                receiver = func.value
                receiver_name = None
                if isinstance(receiver, ast.Name):
                    receiver_name = receiver.id
                elif isinstance(receiver, ast.Attribute):
                    receiver_name = receiver.attr
                if receiver_name == "subprocess":
                    sites.append(f"{node.lineno}: subprocess.{func.attr}")
    return sites


def scan_source(text: str) -> list[str]:
    """`write_capable_sites` over the whole of `text`, parsed fresh."""
    return write_capable_sites(ast.parse(text))


def scan_declared_surface() -> dict[str, list[str]]:
    """`write_capable_sites` over every declared Phase 28 file and function, keyed by the file (or
    `"<file>::<function>"`) with any findings. Raises `RuntimeError` unless a declared function
    resolves to exactly one top-level `def`."""
    findings: dict[str, list[str]] = {}
    for rel_path in sorted(PHASE_TWENTY_EIGHT_SCANNED_FILES):
        path = REPO_ROOT / rel_path
        sites = scan_source(path.read_text(encoding="utf-8"))
        if sites:
            findings[rel_path] = sites
    for rel_path, functions in PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS.items():
        path = REPO_ROOT / rel_path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for function_name in sorted(functions):
            matches = [
                node
                for node in tree.body
                if isinstance(node, ast.FunctionDef) and node.name == function_name
            ]
            if len(matches) != 1:
                raise RuntimeError(
                    f"expected exactly one top-level def {function_name!r} in {rel_path}, "
                    f"found {len(matches)}"
                )
            sites = write_capable_sites(matches[0])
            if sites:
                findings[f"{rel_path}::{function_name}"] = sites
    return findings


_FORBIDDEN_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("open", 'open(EMS_ROOT / "x", "w")'),
    ("write_text", '(EMS_ROOT / "x").write_text("y")'),
    ("write_bytes", '(EMS_ROOT / "x").write_bytes(b"y")'),
    ("mkdir", '(EMS_ROOT / "d").mkdir()'),
    ("unlink", '(EMS_ROOT / "x").unlink()'),
    ("rename", 'p.rename(EMS_ROOT / "y")'),
    ("replace", 'p.replace(EMS_ROOT / "y")'),
    ("import_subprocess", "import subprocess"),
    ("from_subprocess_import_run", "from subprocess import run"),
    ("import_os", "import os"),
    ("import_shutil", "import shutil"),
    ("dunder_import", '__import__("subprocess")'),
    ("subprocess_run_attr", 'x.subprocess.run(["git", "commit"])'),
)

_CLEAN_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("str_replace", 'text.replace("a", "b")'),
    ("read_bytes", '(EMS_ROOT / "x").read_bytes()'),
    ("deepcopy", "copy.deepcopy(document)"),
    (
        "applicability_refusal",
        "r.applicability_refusal(entry, document=mutated, target_classification=None)",
    ),
)


def test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call() -> None:
    assert scan_declared_surface() == {}
    for rel_path in PHASE_TWENTY_EIGHT_SCANNED_FILES:
        assert (REPO_ROOT / rel_path).is_file(), rel_path
    for rel_path, functions in PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS.items():
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert functions <= names, (rel_path, sorted(functions - names))


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_SOURCES)
def test_no_write_scan_fires_on_each_forbidden_shape(name: str, source: str) -> None:
    assert scan_source(source), name


@pytest.mark.parametrize(("name", "source"), _CLEAN_SOURCES)
def test_no_write_scan_passes_the_in_memory_leg_mechanism(name: str, source: str) -> None:
    assert scan_source(source) == [], name


def test_no_write_every_phase_twenty_eight_test_file_is_scanned() -> None:
    tests_dir = REPO_ROOT / "tests"
    found: set[str] = set()
    for pattern in PHASE_TWENTY_EIGHT_TEST_GLOBS:
        for path in tests_dir.glob(pattern):
            found.add(path.relative_to(REPO_ROOT).as_posix())
    unscanned = sorted(found - PHASE_TWENTY_EIGHT_SCANNED_FILES)
    assert found <= PHASE_TWENTY_EIGHT_SCANNED_FILES, unscanned
    assert len(found) >= 2


def test_no_write_the_throwaway_helper_refuses_the_ems_root(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked for the EMS root")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="outside the test's tmp_path"):
        _throwaway_git(EMS_ROOT, "rev-parse", "HEAD", tmp_path=tmp_path)


# ---------------------------------------------------------------------------------------------
# D28-07, D28-08, D28-09, D28-10: the prediction pins
# ---------------------------------------------------------------------------------------------

PREDICTION_JSON_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_PREDICTION.json"
PREDICTION_PROSE_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_PREDICTION.md"

# Measured by the planner in 28-02-PLAN.md before dispatch; never recomputed or updated by an
# executor. A changed prediction is a new, separately committed record (D28-10).
PRE_REGISTERED_PREDICTION_SHA256: Final[str] = (
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
)

# Read from history (28-02-SUMMARY.md), confirmed identical to
# `git log --format=%H -- docs/demo1b/DEMO_1B_W1_PREDICTION.json` (one line) by this plan's own
# read_first step. `test_prediction_commit_adds_exactly_the_two_prediction_files` verifies this
# commit's content independently of how its SHA was obtained.
PREDICTION_COMMIT: Final[str] = "bb3c009e3a385d1e6a369ffb99964934f5a84704"

GOLDEN_PACKAGE_PATH: Final[str] = (
    "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json"
)


def _prediction() -> dict:
    """A fresh `json.loads` of the committed prediction -- never a shared mutable object."""
    return json.loads((REPO_ROOT / PREDICTION_JSON_PATH).read_bytes())


def test_prediction_digest_is_the_pre_registered_value() -> None:
    working_bytes = (REPO_ROOT / PREDICTION_JSON_PATH).read_bytes()
    assert b"\r" not in working_bytes
    assert hashlib.sha256(working_bytes).hexdigest() == PRE_REGISTERED_PREDICTION_SHA256

    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    committed_bytes = reader.read_blob_bytes(
        blobs[PREDICTION_JSON_PATH][1], repository_root=REPO_ROOT
    )
    assert hashlib.sha256(committed_bytes).hexdigest() == PRE_REGISTERED_PREDICTION_SHA256


def test_prediction_commit_adds_exactly_the_two_prediction_files() -> None:
    record = reader.read_commit(PREDICTION_COMMIT, repository_root=REPO_ROOT)
    assert len(record["parents"]) == 1
    diff = reader.diff_tree_blobs(
        record["parents"][0], PREDICTION_COMMIT, repository_root=REPO_ROOT
    )
    assert set(diff) == {PREDICTION_JSON_PATH, PREDICTION_PROSE_PATH}
    for path, entry in diff.items():
        assert entry["status"] == "ADDED", path


def test_prediction_files_are_unchanged_since_the_prediction_commit() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    head_blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    prediction_blobs = reader.walk_blobs(PREDICTION_COMMIT, repository_root=REPO_ROOT)
    for path in (PREDICTION_JSON_PATH, PREDICTION_PROSE_PATH):
        assert head_blobs[path][1] == prediction_blobs[path][1], path


def test_prediction_agrees_with_the_resolver_at_the_pin() -> None:
    prediction = _prediction()
    profile = gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )
    profile_ids = tuple(control["control_id"] for control in profile["controls"])
    predicted_ids = tuple(control["control_id"] for control in prediction["controls"])
    assert predicted_ids == profile_ids

    assert prediction["ems_pin"] == r.CONFIRMED_EMS_PIN
    assert prediction["approved_profile"]["document_sha256"] == contracts.document_sha256(profile)

    profile_by_id = {control["control_id"]: control for control in profile["controls"]}
    for control in prediction["controls"]:
        control_id = control["control_id"]
        record = r.resolve_control_applicability(
            control_id,
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=EMS_ROOT,
            target_classification=None,
        )
        assert record["code"] == control["predicted_refusal_code"], control_id
        assert record["applicability"] == control["predicted_applicability"], control_id
        outcome = gate.outcome_when_authority_absent(profile_by_id[control_id], record["code"])
        assert outcome == control["predicted_outcome"], control_id


def test_prediction_agrees_with_the_phase26_golden_package() -> None:
    prediction = _prediction()
    golden = json.loads((REPO_ROOT / GOLDEN_PACKAGE_PATH).read_bytes())
    golden_by_id = {control["control_id"]: control for control in golden["control_results"]}

    for control in prediction["controls"]:
        control_id = control["control_id"]
        golden_control = golden_by_id[control_id]
        assert golden_control["outcome"] == control["predicted_outcome"], control_id
        assert (
            golden_control["rationale"]["condition_codes"] == control["predicted_condition_codes"]
        ), control_id

    assert golden["per_state_counts"] == prediction["run"]["per_state_counts"]
    assert golden["run_status"] == prediction["run"]["run_status"]
    assert prediction["run"]["exit_code"] == entrypoint.EXIT_OK


# ---------------------------------------------------------------------------------------------
# D28-09: the commit-order walker
# ---------------------------------------------------------------------------------------------

# The eleven patterns of 28-02-PLAN.md Section pre_registered_prediction, verbatim and in that
# order. Phases 29-30 must name their transport/live modules, recorded responses and widened
# schemas to match a pattern here, or widen this tuple in a reviewed change; narrowing it is
# never silent (the example table in `test_commit_order_the_transport_path_patterns_are_pinned`
# fails).
TRANSPORT_LIVE_PATH_PATTERNS: Final[tuple[str, ...]] = (
    r"^src/hayes_verify/demo1b_[^/]+[.]py$",
    r"^src/hayes_verify/demo1a_live_[^/]+[.]py$",
    r"^src/hayes_verify/[^/]*transport[^/]*[.]py$",
    r"^tests/test_demo1b_[^/]+[.]py$",
    r"^tests/test_demo1a_live_[^/]+[.]py$",
    r"^tests/test_[^/]*transport[^/]*[.]py$",
    r"^tests/fixtures/demo1b/",
    r"^tests/fixtures/(?:[^/]+/)*recorded_responses/",
    r"^schemas/demo1a_assessment_package[.]schema[.]json$",
    r"^schemas/demo1a_target_contract[.]schema[.]json$",
    r"^schemas/demo1b_[^/]+[.]json$",
)
_TRANSPORT_LIVE_PATH_RES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(pattern) for pattern in TRANSPORT_LIVE_PATH_PATTERNS
)


def is_transport_live_path(path: str) -> bool:
    """True when `path` (POSIX, repository-relative) matches any `TRANSPORT_LIVE_PATH_PATTERNS`
    entry."""
    return any(pattern.match(path) for pattern in _TRANSPORT_LIVE_PATH_RES)


# Measured by the planner at the phase base commit (28-02-PLAN.md, 28-03-PLAN.md context): exactly
# two tracked paths match the pattern set, both widenable schemas.
PHASE_TWENTY_EIGHT_BASE_COMMIT: Final[str] = "3e39b43f9e739ae15da38bfd21418a96074e7fae"


def transport_path_commits_not_after(
    *,
    repository_root: Path,
    base_commit: str,
    prediction_commit: str,
    head_commit: str,
) -> tuple[dict, ...]:
    """Every commit reached from `head_commit` back to `base_commit` that is not a descendant of
    `prediction_commit` and whose first-parent diff touches a `is_transport_live_path` path, as
    `({"commit", "paths"}, ...)`, ordered by commit SHA.

    Mirrors `demo1a_profile_ancestry.declared_path_artifact_commits`'s control flow exactly: the
    same two `AncestryPreconditionError` preconditions, a parent stack seeded with `head_commit`,
    a `visited` set, an `at_or_before_base` stop using `is_ancestor`, post-prediction commits
    walked through without being diffed, `diff_tree_blobs` for a commit with a first parent and
    `walk_blobs` for a root commit. The only difference is the path predicate:
    `is_transport_live_path` in place of Phase 24-27 membership. Reads git only through
    `demo1a_git_reader`; no timestamp is read.

    Raises `demo1a_checkpoint_ancestry.AncestryPreconditionError` unless `base_commit` is an
    ancestor of `prediction_commit` and `prediction_commit` is an ancestor of `head_commit`.
    """
    if not reader.is_ancestor(base_commit, prediction_commit, repository_root=repository_root):
        raise checkpoint_ancestry.AncestryPreconditionError(
            f"base commit {base_commit!r} is not an ancestor of the prediction commit "
            f"{prediction_commit!r}"
        )
    if not reader.is_ancestor(prediction_commit, head_commit, repository_root=repository_root):
        raise checkpoint_ancestry.AncestryPreconditionError(
            f"prediction commit {prediction_commit!r} is not an ancestor of the head commit "
            f"{head_commit!r}"
        )

    findings: dict[str, dict] = {}
    visited: set[str] = set()
    stack: list[str] = [head_commit]
    while stack:
        commit = stack.pop()
        if commit in visited:
            continue
        visited.add(commit)

        at_or_before_base = commit == base_commit or reader.is_ancestor(
            commit, base_commit, repository_root=repository_root
        )
        if at_or_before_base:
            continue

        record = reader.read_commit(commit, repository_root=repository_root)
        parents = record["parents"]

        if reader.is_ancestor(prediction_commit, commit, repository_root=repository_root):
            # Post-prediction (or the prediction commit itself): walked through, never diffed, so
            # a pre-prediction commit reachable only via a post-prediction merge is still found.
            stack.extend(parents)
            continue

        if parents:
            changed_paths = frozenset(
                reader.diff_tree_blobs(parents[0], commit, repository_root=repository_root)
            )
        else:
            changed_paths = frozenset(reader.walk_blobs(commit, repository_root=repository_root))

        matching = tuple(sorted(path for path in changed_paths if is_transport_live_path(path)))
        if matching:
            findings[commit] = {"commit": commit, "paths": matching}

        stack.extend(parents)

    return tuple(findings[commit] for commit in sorted(findings))


_SYNTHETIC_PREDICTION_PATHS: Final[tuple[str, ...]] = (
    PREDICTION_JSON_PATH,
    PREDICTION_PROSE_PATH,
)


def _base_files() -> dict[str, str]:
    """A fresh mapping for a throwaway history's base commit."""
    return {".gitkeep": "placeholder\n"}


def _transport_history(
    tmp_path: Path, *, before: tuple[str, ...], after: tuple[str, ...]
) -> tuple[Path, dict[str, str]]:
    """B -> X -> P -> Y in a throwaway repository: X adds `before` (absent when empty), P adds a
    synthetic prediction record (never the real one), Y adds `after`. Returns the repository and
    the named commits."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files()
    commits: dict[str, str] = {}
    commits["base"] = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    previous = commits["base"]
    if before:
        files = dict(files) | {path: f"pre-prediction {path}\n" for path in before}
        commits["before"] = _commit_files_in_throwaway(
            repo, files, tmp_path=tmp_path, parents=(previous,), message="pre-prediction work"
        )
        previous = commits["before"]
    files = dict(files) | {
        path: "synthetic prediction, never the real record\n"
        for path in _SYNTHETIC_PREDICTION_PATHS
    }
    commits["prediction"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="synthetic prediction"
    )
    previous = commits["prediction"]
    files = dict(files) | {path: f"post-prediction {path}\n" for path in after}
    commits["head"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="post-prediction work"
    )
    return repo, commits


def _transport_walk(repo: Path, commits: dict[str, str]) -> tuple[dict, ...]:
    return transport_path_commits_not_after(
        repository_root=repo,
        base_commit=commits["base"],
        prediction_commit=commits["prediction"],
        head_commit=commits["head"],
    )


_MUST_MATCH: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo1b_live_transport.py",
    "src/hayes_verify/demo1a_live_repository_provider.py",
    "src/hayes_verify/github_transport.py",
    "tests/test_demo1b_transport.py",
    "tests/test_demo1a_live_platform_provider.py",
    "tests/test_github_transport.py",
    "tests/fixtures/demo1b/responses/a.json",
    "tests/fixtures/demo1a/recorded_responses/a.json",
    "schemas/demo1a_assessment_package.schema.json",
    "schemas/demo1a_target_contract.schema.json",
    "schemas/demo1b_live_source.schema.json",
)

_MUST_NOT_MATCH: Final[tuple[str, ...]] = (
    PREDICTION_JSON_PATH,
    PREDICTION_PROSE_PATH,
    "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md",
    "tests/test_demo1a_w1_diagnosis.py",
    "tests/test_demo1a_phase28_governance.py",
    "tests/test_demo1a_w1_gate_record.py",
    "src/hayes_verify/aa4_live_runtime.py",
    "tests/test_aa4_live_runtime.py",
    "schemas/demo1a_contract_defs.schema.json",
)


def test_commit_order_the_transport_path_patterns_are_pinned() -> None:
    assert len(TRANSPORT_LIVE_PATH_PATTERNS) == 11
    for path in _MUST_MATCH:
        assert is_transport_live_path(path), path
    for path in _MUST_NOT_MATCH:
        assert not is_transport_live_path(path), path


def test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match() -> None:
    blobs = reader.walk_blobs(PHASE_TWENTY_EIGHT_BASE_COMMIT, repository_root=REPO_ROOT)
    matching = sorted(path for path in blobs if is_transport_live_path(path))
    assert matching == [
        "schemas/demo1a_assessment_package.schema.json",
        "schemas/demo1a_target_contract.schema.json",
    ]


def test_commit_order_no_transport_path_commit_precedes_the_prediction() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    result = transport_path_commits_not_after(
        repository_root=REPO_ROOT,
        base_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
        prediction_commit=PREDICTION_COMMIT,
        head_commit=head,
    )
    assert result == ()


def test_commit_order_a_transport_path_commit_before_the_prediction_is_reported(
    tmp_path: Path,
) -> None:
    """B -> X -> P -> Y, X adding a transport/live path: exactly X is reported, naming that one
    path."""
    matching_path = "src/hayes_verify/demo1b_live_transport.py"
    repo, commits = _transport_history(tmp_path, before=(matching_path,), after=())
    assert _transport_walk(repo, commits) == (
        {"commit": commits["before"], "paths": (matching_path,)},
    )


def test_commit_order_transport_path_commits_after_the_prediction_are_not_reported(
    tmp_path: Path,
) -> None:
    """B -> P -> Y, Y adding the same transport/live path after the prediction: nothing is
    reported."""
    matching_path = "src/hayes_verify/demo1b_live_transport.py"
    repo, commits = _transport_history(tmp_path, before=(), after=(matching_path,))
    assert _transport_walk(repo, commits) == ()


def test_commit_order_a_head_not_descending_from_the_prediction_raises(tmp_path: Path) -> None:
    """A sibling commit built off the base, bypassing the prediction entirely, raises rather than
    walking a wrong range."""
    repo, commits = _transport_history(tmp_path, before=(), after=())
    sibling_files = dict(_base_files()) | {"sibling.txt": "sibling\n"}
    sibling = _commit_files_in_throwaway(
        repo, sibling_files, tmp_path=tmp_path, parents=(commits["base"],), message="sibling"
    )
    with pytest.raises(checkpoint_ancestry.AncestryPreconditionError):
        transport_path_commits_not_after(
            repository_root=repo,
            base_commit=commits["base"],
            prediction_commit=commits["prediction"],
            head_commit=sibling,
        )


# ---------------------------------------------------------------------------------------------
# D28-01, D28-02, D28-03, D28-04, D28-05: diagnosis-record honesty tests (T-28-25/26/27)
# ---------------------------------------------------------------------------------------------

DIAGNOSIS_RECORD_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md"

_CITATION_RE: Final[re.Pattern[str]] = re.compile(r"tests/[A-Za-z0-9_]+[.]py::[A-Za-z0-9_]+")

# The seventeen citations Task 1 of 28-04-PLAN.md requires, as full `tests/<file>.py::<name>`
# strings. Extra citations in the record are allowed and must still exist; these are the floor.
DIAGNOSIS_RECORD_REQUIRED_CITATIONS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_position_numbering_indexes_the_entry_refusal_walk"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported"
    ),
    "tests/test_demo1a_w1_diagnosis.py::test_reach_every_step_of_the_chain_for_each_control",
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_the_diagnosed_control_set_is_the_approved_profile"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_one_all_eight_facts_known_still_refuses_at_position_four"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin"
    ),
    "tests/test_demo1a_w1_diagnosis.py::test_legs_leave_the_admitted_document_unmutated",
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_path_b_a_republished_default_refuses_at_position_three"
    ),
    (
        "tests/test_demo1a_profile_records.py::"
        "test_every_profiled_control_has_an_applic_rules_request_row"
    ),
    "tests/test_demo1a_profile_records.py::test_the_ems_request_register_equals_its_regeneration",
    "tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package",
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call"
    ),
    "tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape",
    "tests/test_demo1a_phase28_governance.py::test_prediction_digest_is_the_pre_registered_value",
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_prediction_commit_adds_exactly_the_two_prediction_files"
    ),
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_commit_order_no_transport_path_commit_precedes_the_prediction"
    ),
)

# The thirteen strings Task 1 of 28-04-PLAN.md's own verify `need` list requires.
DIAGNOSIS_RECORD_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "## Chain-position numbering",
    "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED",
    "requires_explicit_controlled_rule",
    "This rule is a Hayes hypothetical, never EMS data.",
    "no new or changed request",
    "not requested of EMS",
    "NO_CONTROL_RESOLVED",
    "A green pipeline is not acceptance.",
    "This is an observation, not a test assertion",
    "EMSREQ-APPLIC-RULES",
    "TRANSPORT_LIVE_PATH_PATTERNS",
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704",
)


def citation_problems(text: str) -> list[str]:
    """For each `tests/<file>.py::<name>` citation in `text`, report a problem string unless the
    named file exists under `REPO_ROOT` and its `ast.parse` carries a top-level `FunctionDef` of
    that name."""
    problems: list[str] = []
    for citation in sorted(set(_CITATION_RE.findall(text))):
        rel_path, _, function_name = citation.partition("::")
        path = REPO_ROOT / rel_path
        if not path.is_file():
            problems.append(f"{citation}: file does not exist")
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        if function_name not in names:
            problems.append(f"{citation}: no top-level function {function_name!r} in {rel_path}")
    return problems


def exit_code_paragraph_problems(text: str) -> list[str]:
    """Each blank-line-separated paragraph (LF-normalised) mentioning `exit_code`/`exit code`
    (case-insensitive) without also carrying `NO_CONTROL_RESOLVED`, reported verbatim."""
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    paragraphs = re.split(r"\n\s*\n", normalised)
    problems: list[str] = []
    for paragraph in paragraphs:
        if re.search(r"(?i)exit[ _]code", paragraph) and "NO_CONTROL_RESOLVED" not in paragraph:
            problems.append(paragraph)
    return problems


def _diagnosis_record_text() -> str:
    return (REPO_ROOT / DIAGNOSIS_RECORD_PATH).read_text(encoding="utf-8")


def test_diagnosis_record_cites_only_tests_that_exist() -> None:
    text = _diagnosis_record_text()
    citations = set(_CITATION_RE.findall(text))
    assert len(citations) >= 17
    assert citation_problems(text) == []


def test_diagnosis_record_cites_every_required_test() -> None:
    text = _diagnosis_record_text()
    for citation in DIAGNOSIS_RECORD_REQUIRED_CITATIONS:
        assert citation in text, citation


def test_diagnosis_record_citation_check_fires_on_a_missing_test() -> None:
    synthetic = "See tests/test_demo1a_w1_diagnosis.py::test_does_not_exist for proof."
    problems = citation_problems(synthetic)
    assert len(problems) == 1
    assert "test_does_not_exist" in problems[0]


def test_diagnosis_record_carries_every_required_statement() -> None:
    text = _diagnosis_record_text()
    for statement in DIAGNOSIS_RECORD_REQUIRED_STATEMENTS:
        assert statement in text, statement
    profile = gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )
    for control in profile["controls"]:
        assert control["control_id"] in text, control["control_id"]


def test_exit_code_is_never_stated_without_run_status() -> None:
    assert exit_code_paragraph_problems(_diagnosis_record_text()) == []
    prediction_prose = (REPO_ROOT / PREDICTION_PROSE_PATH).read_text(encoding="utf-8")
    assert exit_code_paragraph_problems(prediction_prose) == []


def test_exit_code_rule_fires_on_a_bare_exit_code_paragraph() -> None:
    bad = "The run exits with exit code 0."
    assert exit_code_paragraph_problems(bad) == [bad]
    good = "exit_code 0 with run_status NO_CONTROL_RESOLVED."
    assert exit_code_paragraph_problems(good) == []
