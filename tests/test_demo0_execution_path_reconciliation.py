"""Pin the `evaluate` closure derivation, its non-vacuity, tracked byte identity, the untracked
manifest's write/refuse/compare behaviour, no-network reach, the six section 8 answers, the
derived conclusion and the minimum published gap for
`hayes_verify.demo0_execution_path_reconciliation` (Phase 17 plans 17-01/17-02, D17-01, D17-02,
D17-03, D17-05, D17-06, D17-07, D17-08, D17-09, D17-10, D17-11, D17-12, D17-16).

Imports `test_aa4_launcher_purity` by basename (`tests/` is on `sys.path`, matching
`test_portfolio_purity.py:22`'s precedent) and reuses its `import_closure`/`_spec_path` -- never a
copy. No test here reads the live untracked registry or family bytes except the manifest-shape
test over the already-committed manifest itself (D17-03), and no test drives an assessment of any
real repository.

`assert_no_network_reach` below is written so a later plan can import it by basename (plan 17-04),
matching this repository's "helpers are imported, not copied" convention.

No test in this file compares an answer value or the conclusion with a typed literal (D17-08):
each is checked only against its own independently observed evidence and predicate rule.

See `.planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md`
for the RED capture backing `test_the_closure_walker_fires_on_a_synthetic_importer`.
"""

from __future__ import annotations

import ast
import copy
import inspect
import json
import re
import subprocess
import tempfile
from pathlib import Path

import pytest
import test_aa4_launcher_purity as purity
from jsonschema import Draft202012Validator
from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_execution_path_reconciliation as m
from hayes_verify.contracts import ContractBundle
from hayes_verify.demo0_git_reader import read_blob_bytes_at
from hayes_verify.demo0_source_classifier import PUBLISHED
from hayes_verify.orchestration import run_evaluation

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
GENERATED_RECONCILIATION_PATH = (
    REPO_ROOT / "generated" / "demo" / "demo_0_execution_path_reconciliation.json"
)
EXAMPLE_REQUEST_PATH = REPO_ROOT / "examples" / "evaluation_request.json"
REGISTRY_PATH = REPO_ROOT / "registry" / "wave2d_evaluator_registry_v1_5.json"

# The two fixtures reused for D17-16's non-vacuity legs (never copied -- see module docstring).
_TOPLEVEL_NETWORK_FIXTURE = purity.FIXTURES / "violator_toplevel_network.py"
_TRANSITIVE_FIRST_PARTY_FIXTURE = purity.FIXTURES / "violator_transitive_first_party.py"

NETWORK_MODULES = frozenset({"socket", "urllib", "http", "requests", "ssl"})


def _reconciliation_dict() -> dict:
    return json.loads(GENERATED_RECONCILIATION_PATH.read_text(encoding="utf-8"))


def _committed_answer(question_id: str) -> dict:
    for answer in _reconciliation_dict()["answers"]:
        if answer["question_id"] == question_id:
            return answer
    raise AssertionError(f"no answer for {question_id}")


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------------------------
# Module-level helpers (D17-02, D17-16).
# ---------------------------------------------------------------------------------------------


def _recorded_first_party(source: Path, module_name: str, monkeypatch) -> set[str]:
    """Wrap `purity._spec_path` so every call that returns non-`None` records its own `name`
    argument, run `purity.import_closure(source, module_name)`, and return the recorded names --
    the independent, import-based cross-check for `derive_first_party_closure`'s path-based
    derivation."""
    recorded: set[str] = set()
    original_spec_path = purity._spec_path

    def _wrapped(name: str):
        result = original_spec_path(name)
        if result is not None:
            recorded.add(name)
        return result

    monkeypatch.setattr(purity, "_spec_path", _wrapped)
    purity.import_closure(source, module_name)
    return recorded


def assert_closure_avoids_forbidden(modules: tuple[str, ...]) -> None:
    """Raises `AssertionError`, naming each offending module, when `m.forbidden_closure_reach`
    reports a non-empty hit set."""
    hits = m.forbidden_closure_reach(modules)
    if hits:
        raise AssertionError(f"closure reaches forbidden module(s): {sorted(hits)}")


def build_synthetic_importer_tree(root: Path, prefix: str) -> Path:
    """Write a minimal `hayes_verify` package under `root/src` whose `cli.py` defines `def main`
    importing `hayes_verify.orchestration`, and whose `orchestration.py` imports exactly one
    `FORBIDDEN_CLOSURE_PREFIXES` target (selected by `prefix`). Returns `root/src`."""
    src = root / "src" / "hayes_verify"
    src.mkdir(parents=True, exist_ok=True)
    (src / "__init__.py").write_text("", encoding="utf-8")
    (src / "cli.py").write_text(
        "from hayes_verify import orchestration\n\n\ndef main():\n    return orchestration\n",
        encoding="utf-8",
    )

    if prefix == "hayes_verify.evaluator_registry":
        (src / "orchestration.py").write_text(
            "from hayes_verify import evaluator_registry\n\n\n"
            "def run():\n    return evaluator_registry\n",
            encoding="utf-8",
        )
        (src / "evaluator_registry.py").write_text("REGISTRY = {}\n", encoding="utf-8")
    elif prefix == "hayes_verify.evaluator_families":
        families = src / "evaluator_families"
        families.mkdir(parents=True, exist_ok=True)
        (families / "__init__.py").write_text("", encoding="utf-8")
        (families / "github_branch_policy.py").write_text("FAMILY = True\n", encoding="utf-8")
        (src / "orchestration.py").write_text(
            "from .evaluator_families import github_branch_policy\n\n\n"
            "def run():\n    return github_branch_policy\n",
            encoding="utf-8",
        )
    elif prefix == "hayes_verify.pilots":
        pilots = src / "pilots"
        pilots.mkdir(parents=True, exist_ok=True)
        (pilots / "__init__.py").write_text("", encoding="utf-8")
        (pilots / "orchestration.py").write_text("CONTROL_MAP = {}\n", encoding="utf-8")
        (src / "orchestration.py").write_text(
            "import hayes_verify.pilots.orchestration\n\n\n"
            "def run():\n    return hayes_verify.pilots.orchestration\n",
            encoding="utf-8",
        )
    else:
        raise AssertionError(f"unknown forbidden prefix: {prefix}")

    return root / "src"


def observe_closure_red(prefix: str) -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the closure check
    fire on a freshly built synthetic tree, without catching the resulting `AssertionError`."""
    root = Path(tempfile.mkdtemp())
    source_root = build_synthetic_importer_tree(root, prefix)
    closure = m.derive_first_party_closure(m.EVALUATE_ENTRY_MODULE, source_root=source_root)
    assert_closure_avoids_forbidden(closure)


def _direct_import_tops(path: Path) -> set[str]:
    """The top-level package name of every import statement written directly in `path`'s own
    source -- never recursive, never following into another file."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    tops: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                tops.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            tops.add(node.module.split(".")[0])
    return tops


def assert_no_network_reach(source: Path, module_name: str, monkeypatch) -> None:
    """D17-16's no-contact proof. Two legs: (1) the whole transitive first-party closure's
    top-level import set must be disjoint from `NETWORK_MODULES`; (2) for every first-party
    module the closure actually reaches, a direct (non-recursive) scan of that module's own file
    must show `subprocess` imported only by `hayes_verify.demo0_git_reader`. Imported by basename
    in plan 17-04 (module docstring)."""
    tops, _dynamic = purity.import_closure(source, module_name)
    network_hits = tops & NETWORK_MODULES
    if network_hits:
        raise AssertionError(f"{module_name}: network imports present: {sorted(network_hits)}")

    recorded = _recorded_first_party(source, module_name, monkeypatch)
    for name in recorded | {module_name}:
        target_path = source if name == module_name else purity._spec_path(name)
        if target_path is None:
            continue
        if "subprocess" in _direct_import_tops(target_path) and name != (
            "hayes_verify.demo0_git_reader"
        ):
            raise AssertionError(
                f"{name}: imports subprocess directly but is not hayes_verify.demo0_git_reader"
            )


def _build_evaluator_code_tree(root: Path) -> None:
    """A minimal synthetic tree shaped like the real untracked registry + family surface, rooted
    at an arbitrary `root` (never the real repository). `newline=""` on every write disables the
    platform newline translation `Path.write_text`'s default `newline=None` would otherwise apply
    (LF silently becoming CRLF on Windows), so the on-disk bytes are exactly what is written here
    -- load-bearing for the CRLF-conversion leg below, which must start from genuinely LF bytes."""
    registry = root / m.EVALUATOR_REGISTRY_MODULE_PATH
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text("REGISTRY = {}\n", encoding="utf-8", newline="")

    families = root / m.EVALUATOR_FAMILIES_DIR
    families.mkdir(parents=True, exist_ok=True)
    (families / "__init__.py").write_text("", encoding="utf-8", newline="")
    (families / "alpha.py").write_text("ALPHA = 1\n", encoding="utf-8", newline="")
    (families / "beta.py").write_text("BETA = 2\n", encoding="utf-8", newline="")


# ---------------------------------------------------------------------------------------------
# D17-02: the mechanically-derived closure, pinned two independent ways.
# ---------------------------------------------------------------------------------------------


def test_the_evaluate_closure_is_derived_from_cli_main_and_pinned(monkeypatch) -> None:
    source_root = REPO_ROOT / "src"
    derived = m.derive_first_party_closure(m.EVALUATE_ENTRY_MODULE, source_root=source_root)
    assert derived == m.EVALUATE_CLOSURE_MODULES

    cli_path = source_root / "hayes_verify" / "cli.py"
    recorded = _recorded_first_party(cli_path, "hayes_verify.cli", monkeypatch)
    expected = recorded | {"hayes_verify.cli"}
    with_parents: set[str] = set()
    for module in expected:
        parts = module.split(".")
        for end in range(1, len(parts) + 1):
            with_parents.add(".".join(parts[:end]))
    assert derived == tuple(sorted(with_parents))

    assert (
        m.closure_repository_paths(derived, source_root=source_root, repository_root=REPO_ROOT)
        == m.EVALUATE_CLOSURE_PATHS
    )

    cli_tree = ast.parse(cli_path.read_text(encoding="utf-8"))
    assert any(isinstance(node, ast.FunctionDef) and node.name == "main" for node in cli_tree.body)


@pytest.mark.parametrize("prefix", sorted(m.FORBIDDEN_CLOSURE_PREFIXES))
def test_the_closure_walker_fires_on_a_synthetic_importer(prefix, tmp_path) -> None:
    source_root = build_synthetic_importer_tree(tmp_path, prefix)
    closure = m.derive_first_party_closure(m.EVALUATE_ENTRY_MODULE, source_root=source_root)
    with pytest.raises(AssertionError, match=re.escape(prefix)):
        assert_closure_avoids_forbidden(closure)


def test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots() -> None:
    source_root = REPO_ROOT / "src"
    closure = m.derive_first_party_closure(m.EVALUATE_ENTRY_MODULE, source_root=source_root)
    assert m.forbidden_closure_reach(closure) == ()

    for prefix in m.FORBIDDEN_CLOSURE_PREFIXES:
        assert not any(module == prefix or module.startswith(f"{prefix}.") for module in closure)
        resolved = m._module_file(prefix, source_root=source_root)
        assert resolved is not None, f"{prefix} does not exist under {source_root} -- vacuous"


# ---------------------------------------------------------------------------------------------
# D17-01: tracked byte identity to `v2.1` (permanent).
# ---------------------------------------------------------------------------------------------


def test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1() -> None:
    for path in m.EVALUATE_CLOSURE_PATHS:
        baseline = read_blob_bytes_at(m.BASELINE_COMMIT, path, repository_root=REPO_ROOT)
        working = (REPO_ROOT / path).read_bytes()
        assert baseline == working, path

    rows = m.compare_tracked_closure_to_baseline(
        m.EVALUATE_CLOSURE_PATHS, repository_root=REPO_ROOT
    )
    assert {row["state"] for row in rows} == {m.BYTE_IDENTICAL}
    assert {row["git_classification"] for row in rows} == {PUBLISHED}
    assert "src/hayes_verify/cli.py" in m.EVALUATE_CLOSURE_PATHS


def test_the_baseline_pin_is_the_v2_1_tag_commit() -> None:
    commit = subprocess.run(
        ["git", "rev-parse", "v2.1^{commit}"],
        check=True,
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
    )
    assert commit.stdout.strip() == m.BASELINE_COMMIT

    tag_type = subprocess.run(
        ["git", "cat-file", "-t", "v2.1"],
        check=True,
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
    )
    assert tag_type.stdout.strip() == "tag"


def test_byte_identity_compares_raw_bytes() -> None:
    assert m.byte_identity_state(b"a\n", b"a\r\n") == m.BYTE_DIFFERENT
    assert m.byte_identity_state(b"same bytes", b"same bytes") == m.BYTE_IDENTICAL
    assert m.byte_identity_state(b"", b"") == m.BYTE_IDENTICAL
    assert m.byte_identity_state(None, b"x") == m.BASELINE_BLOB_ABSENT
    assert m.byte_identity_state(b"x", None) == m.WORKING_TREE_FILE_ABSENT


# ---------------------------------------------------------------------------------------------
# D17-01/D17-03: the untracked manifest's writer, comparison and check.
# ---------------------------------------------------------------------------------------------


def test_the_manifest_writer_refuses_to_overwrite_a_baseline(tmp_path) -> None:
    existing = tmp_path / "manifest.json"
    existing.write_text('{"pre_existing": true}\n', encoding="utf-8")
    before = existing.read_bytes()

    with pytest.raises(m.EvaluatorCodeManifestRefusedError):
        m.write_evaluator_code_manifest({"schema_version": "1.0.0"}, output_path=existing)

    assert existing.read_bytes() == before


def test_the_manifest_comparison_reports_changed_added_and_removed_files(tmp_path) -> None:
    _build_evaluator_code_tree(tmp_path)
    paths = m._evaluator_code_paths(repository_root=tmp_path)
    files = [
        {**entry, "git_classification": "CANDIDATE"}
        for entry in m._manifest_entries(paths, repository_root=tmp_path)
    ]
    manifest = {
        "schema_version": m.SCHEMA_VERSION,
        "recorded_at_head_commit": "0" * 40,
        "baseline_statement": "synthetic",
        "pre_milestone_identity": "UNRESOLVED",
        "pre_milestone_identity_reason": "synthetic",
        "file_count": len(files),
        "files": files,
    }

    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_MATCH
    assert (result["changed"], result["added"], result["removed"]) == ([], [], [])

    alpha = tmp_path / m.EVALUATOR_FAMILIES_DIR / "alpha.py"
    alpha.write_text("ALPHA = 2\n", encoding="utf-8", newline="")
    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_DIFFERENT
    assert result["changed"] == [f"{m.EVALUATOR_FAMILIES_DIR}/alpha.py"]
    alpha.write_text("ALPHA = 1\n", encoding="utf-8", newline="")

    beta = tmp_path / m.EVALUATOR_FAMILIES_DIR / "beta.py"
    beta.write_bytes(b"BETA = 2\r\n")
    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_DIFFERENT
    assert result["changed"] == [f"{m.EVALUATOR_FAMILIES_DIR}/beta.py"]
    beta.write_bytes(b"BETA = 2\n")

    gamma = tmp_path / m.EVALUATOR_FAMILIES_DIR / "gamma.py"
    gamma.write_text("GAMMA = 3\n", encoding="utf-8", newline="")
    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_DIFFERENT
    assert result["added"] == [f"{m.EVALUATOR_FAMILIES_DIR}/gamma.py"]
    gamma.unlink()

    (tmp_path / m.EVALUATOR_FAMILIES_DIR / "beta.py").unlink()
    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_DIFFERENT
    assert result["removed"] == [f"{m.EVALUATOR_FAMILIES_DIR}/beta.py"]
    (tmp_path / m.EVALUATOR_FAMILIES_DIR / "beta.py").write_text(
        "BETA = 2\n", encoding="utf-8", newline=""
    )

    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_MATCH

    for entry in (tmp_path / m.EVALUATOR_FAMILIES_DIR).iterdir():
        if entry.is_file():
            entry.unlink()
    result = m.compare_manifest_to_tree(manifest, repository_root=tmp_path)
    assert result["status"] == m.MANIFEST_CHECK_DIFFERENT
    expected_removed = sorted(
        entry["path"] for entry in files if entry["path"] != m.EVALUATOR_REGISTRY_MODULE_PATH
    )
    assert result["removed"] == expected_removed
    assert result["removed"] == sorted(result["removed"])
    assert result["changed"] == sorted(result["changed"])
    assert result["added"] == sorted(result["added"])


def test_the_manifest_check_refuses_a_modified_or_untracked_baseline(tmp_path, monkeypatch) -> None:
    manifest = {
        "schema_version": m.SCHEMA_VERSION,
        "recorded_at_head_commit": "0" * 40,
        "baseline_statement": "synthetic",
        "pre_milestone_identity": "UNRESOLVED",
        "pre_milestone_identity_reason": "synthetic",
        "file_count": 0,
        "files": [],
    }
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    def _modified_state(path, *, repository_root):
        return {
            "path": path,
            "exists": True,
            "tracked": True,
            "modified": True,
            "ignored": False,
            "provider_error": None,
        }

    monkeypatch.setattr(m, "path_git_state", _modified_state)
    with pytest.raises(m.EvaluatorCodeManifestRefusedError):
        m.check_evaluator_code_manifest(manifest_path=manifest_path, repository_root=tmp_path)

    def _untracked_state(path, *, repository_root):
        return {
            "path": path,
            "exists": True,
            "tracked": False,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }

    monkeypatch.setattr(m, "path_git_state", _untracked_state)
    with pytest.raises(m.EvaluatorCodeManifestRefusedError):
        m.check_evaluator_code_manifest(manifest_path=manifest_path, repository_root=tmp_path)

    def _clean_state(path, *, repository_root):
        return {
            "path": path,
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }

    monkeypatch.setattr(m, "path_git_state", _clean_state)
    incomplete = dict(manifest)
    del incomplete["file_count"]
    incomplete_path = tmp_path / "incomplete.json"
    incomplete_path.write_text(json.dumps(incomplete), encoding="utf-8")
    with pytest.raises(m.EvaluatorCodeManifestRefusedError):
        m.check_evaluator_code_manifest(manifest_path=incomplete_path, repository_root=tmp_path)


def test_the_committed_manifest_states_pre_milestone_identity_unresolved() -> None:
    manifest = json.loads(m.EVALUATOR_CODE_MANIFEST_PATH.read_text(encoding="utf-8"))
    assert manifest["pre_milestone_identity"] == "UNRESOLVED"

    reason = manifest["pre_milestone_identity_reason"].lower()
    assert "untracked" in reason
    assert "modification time" in reason

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                lowered = key.lower()
                assert "mtime" not in lowered
                assert "modified" not in lowered
                assert "timestamp" not in lowered
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(manifest)

    assert manifest["file_count"] == len(manifest["files"])
    recorded_paths = [entry["path"] for entry in manifest["files"]]
    assert recorded_paths == sorted(recorded_paths)


# ---------------------------------------------------------------------------------------------
# D17-16: no-network reach.
# ---------------------------------------------------------------------------------------------


def test_no_network_import_in_the_execution_path_reconciliation_module(monkeypatch) -> None:
    module_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_execution_path_reconciliation.py"
    module_name = "hayes_verify.demo0_execution_path_reconciliation"

    assert_no_network_reach(module_path, module_name, monkeypatch)

    recorded = _recorded_first_party(module_path, module_name, monkeypatch)
    overlap = (recorded & set(m.EVALUATE_CLOSURE_MODULES)) - {"hayes_verify"}
    assert overlap == set(), overlap

    with pytest.raises(AssertionError):
        assert_no_network_reach(
            _TOPLEVEL_NETWORK_FIXTURE, "fixtures.violator_toplevel_network", monkeypatch
        )
    with pytest.raises(AssertionError):
        assert_no_network_reach(
            _TRANSITIVE_FIRST_PARTY_FIXTURE,
            "fixtures.violator_transitive_first_party",
            monkeypatch,
        )


# ---------------------------------------------------------------------------------------------
# Discovery-token hazard guard (Phase 16 precedent, mirrored -- 17-RESEARCH.md Pitfall 2).
# ---------------------------------------------------------------------------------------------


def test_the_reconciliation_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    live_by_item = {component["spec_item"]: component for component in live["components"]}
    recorded_by_item = {
        component["spec_item"]: component
        for component in _authority_record_dict()["component_inventory"]
    }

    assert set(live_by_item) == set(recorded_by_item)
    for spec_item, recorded in recorded_by_item.items():
        live_component = live_by_item[spec_item]
        assert live_component["status"] == recorded["status"], (
            spec_item,
            live_component["status"],
            recorded["status"],
        )
        assert list(live_component["discovered_paths"]) == list(recorded["discovered_paths"]), (
            spec_item,
            live_component["discovered_paths"],
            recorded["discovered_paths"],
        )


# ---------------------------------------------------------------------------------------------
# D17-05 test 2 (plan 17-02): a registry-supported control still reaches the bootstrap
# evaluator. Assesses no real repository -- `tmp_path` only.
# ---------------------------------------------------------------------------------------------


def test_a_registry_supported_control_still_reaches_the_bootstrap_evaluator(
    tmp_path, monkeypatch
) -> None:
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    control = registry["controls"]["EMS-CTRL-009"]
    assert control["supported"] is True
    assert control["implementation_state"] == "IMPLEMENTED"

    bundle = ContractBundle.discover()
    payload = json.loads(EXAMPLE_REQUEST_PATH.read_text(encoding="utf-8"))
    payload["control_id"] = "EMS-CTRL-009"
    payload["repository_name"] = str(tmp_path)

    result = run_evaluation(bundle, payload)
    assert result["evaluation_state"] == "BLOCKED"
    assert result["result_state"] == "FAIL"
    assert result["rationale"].startswith("Bootstrap evaluator")
    assert result["evidence_ids"] == []
    assert result["promotion_state"] == "NOT_PROMOTED"

    (tmp_path / "README.md").write_text("hello\n", encoding="utf-8")
    monkeypatch.setattr("hayes_verify.provenance.git_commit_sha", lambda repository: "0" * 40)
    result2 = run_evaluation(bundle, payload)
    assert result2["result_state"] == "WARNING"
    assert len(result2["evidence_ids"]) == 1
    assert result2["evaluation_state"] == "BLOCKED"
    assert result2["rationale"].startswith("Bootstrap evaluator")
    assert result2["promotion_state"] == "NOT_PROMOTED"


# ---------------------------------------------------------------------------------------------
# D17-08: each answer agrees with independent evidence, computed in-test -- never by calling
# the module's own predicate functions.
# ---------------------------------------------------------------------------------------------


def test_each_answer_agrees_with_its_evidence(monkeypatch) -> None:
    source_root = REPO_ROOT / "src"

    # Q1: the shipped walker's own recorded first-party names, plus path_git_state on the
    # registry module -- independent of m.extract_execution_path_facts.
    from hayes_verify.demo0_git_reader import path_git_state
    from hayes_verify.demo0_source_classifier import classify_from_git_state

    cli_path = source_root / "hayes_verify" / "cli.py"
    recorded = _recorded_first_party(cli_path, "hayes_verify.cli", monkeypatch)
    reach = {
        name
        for name in recorded
        if any(
            name == prefix or name.startswith(f"{prefix}.")
            for prefix in m.FORBIDDEN_CLOSURE_PREFIXES
        )
    }
    registry_state = path_git_state(m.EVALUATOR_REGISTRY_MODULE_PATH, repository_root=REPO_ROOT)
    registry_classification = classify_from_git_state(
        m.EVALUATOR_REGISTRY_MODULE_PATH, registry_state
    )
    admitted = registry_classification["classification"] in ("PUBLISHED", "ACTIVATED")
    expected_q1 = "NO" if not reach else ("YES" if admitted else "PARTIAL")
    assert _committed_answer("Q1")["answer"] == expected_q1

    # Q2: a fresh arm-1 fixture run (empty tmp directory).
    bundle = ContractBundle.discover()
    payload = json.loads(EXAMPLE_REQUEST_PATH.read_text(encoding="utf-8"))
    payload["control_id"] = "EMS-CTRL-009"
    with tempfile.TemporaryDirectory() as tmp:
        payload["repository_name"] = tmp
        fresh_result = run_evaluation(bundle, payload)
    is_bootstrap = fresh_result["evaluation_state"] == "BLOCKED" and fresh_result[
        "rationale"
    ].startswith("Bootstrap evaluator")
    expected_q2 = "YES" if (is_bootstrap and not reach) else ("PARTIAL" if is_bootstrap else "NO")
    assert _committed_answer("Q2")["answer"] == expected_q2

    # Q3 and Q5: collectors.py source text, scanned independently of the module's own AST walk.
    collectors_text = (source_root / "hayes_verify" / "collectors.py").read_text(encoding="utf-8")
    bytes_read = ".read_bytes(" in collectors_text
    enumerates = bool(re.search(r"\.(rglob|iterdir|walk|scandir|listdir|glob)\(", collectors_text))
    keys_read = set(re.findall(r'request\["([^"]+)"\]', collectors_text))
    revision_bound = any(re.search(r"(?i)commit|revision|ref|sha", key) for key in keys_read)
    location_matches = re.findall(r'Path\(request\["([^"]+)"\]\)', collectors_text)
    location_key = location_matches[0] if location_matches else None
    from_target_identity = location_key == "target_id"

    if not bytes_read:
        expected_q3 = "NO"
    elif revision_bound and from_target_identity:
        expected_q3 = "YES"
    else:
        expected_q3 = "PARTIAL"
    assert _committed_answer("Q3")["answer"] == expected_q3
    expected_q5 = "NO" if enumerates else "YES"
    assert _committed_answer("Q5")["answer"] == expected_q5

    # Q4: a regex scan of the closure file texts for string-constant fixture/synthetic markers.
    fixture_hit = False
    for rel_path in m.EVALUATE_CLOSURE_PATHS:
        source_text = (REPO_ROOT / rel_path).read_text(encoding="utf-8")
        for string_match in re.finditer(r'"((?:[^"\\]|\\.)*)"', source_text):
            if re.search(r"(?i)fixture|synthetic", string_match.group(1)):
                fixture_hit = True
    if not fixture_hit:
        expected_q4 = "NO"
    elif not from_target_identity:
        expected_q4 = "PARTIAL"
    else:
        expected_q4 = "YES"
    assert _committed_answer("Q4")["answer"] == expected_q4

    # Q6: the request schema's _sha256 properties, checked against the closure texts.
    schema_path = REPO_ROOT / "contracts" / "schemas" / "wave2d_evaluation_request.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    digest_fields = sorted(name for name in schema["properties"] if name.endswith("_sha256"))
    closure_text = "\n".join(
        (REPO_ROOT / rel_path).read_text(encoding="utf-8") for rel_path in m.EVALUATE_CLOSURE_PATHS
    )
    digest_read = sorted(field for field in digest_fields if f'"{field}"' in closure_text)
    ems_marker_hit = any(
        marker in closure_text for marker in ("registry/", "../ems", "applicability_authority")
    )
    all_digest_read = bool(digest_fields) and digest_read == digest_fields
    holds = sum(1 for flag in (ems_marker_hit, all_digest_read) if flag)
    if holds == 2:
        expected_q6 = "YES"
    elif holds == 1:
        expected_q6 = "PARTIAL"
    else:
        expected_q6 = "NO"
    assert _committed_answer("Q6")["answer"] == expected_q6


def test_the_six_questions_are_quoted_verbatim_from_spec_section_8() -> None:
    lines = m.SPEC_PATH.read_text(encoding="utf-8").splitlines()
    heading_index = next(
        index for index, line in enumerate(lines) if line.strip() == m.SPEC_SECTION_8_HEADING
    )
    bullets: list[str] = []
    index = heading_index + 1
    while len(bullets) < 6:
        stripped = lines[index].strip()
        if stripped.startswith("- "):
            bullets.append(stripped[2:])
        index += 1

    assert tuple(bullets) == tuple(text for _, text in m.SPEC_SECTION_8_QUESTIONS)

    record = _reconciliation_dict()
    for (question_id, expected_text), answer in zip(m.SPEC_SECTION_8_QUESTIONS, record["answers"]):
        assert answer["question_id"] == question_id
        assert answer["spec_text"] == expected_text


# ---------------------------------------------------------------------------------------------
# D17-06: every answer carries at least one resolving citation; an uncited answer is refused.
# ---------------------------------------------------------------------------------------------


def _resolve_citation(citation: dict) -> bool:
    if citation["kind"] == "test":
        path_part, _, func_name = citation["ref"].partition("::")
        path = REPO_ROOT / path_part
        if not path.is_file():
            return False
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        return any(
            isinstance(node, ast.FunctionDef) and node.name == func_name for node in tree.body
        )
    if citation["kind"] == "source_line":
        path_part, _, line_part = citation["ref"].rpartition(":")
        path = REPO_ROOT / path_part
        if not path.is_file():
            return False
        if "-" in line_part:
            start_str, end_str = line_part.split("-")
            start, end = int(start_str), int(end_str)
        else:
            start = end = int(line_part)
        total_lines = len(path.read_text(encoding="utf-8").splitlines())
        return 1 <= start <= end <= total_lines
    return False


def test_every_answer_carries_a_resolving_citation() -> None:
    record = _reconciliation_dict()
    for answer in record["answers"]:
        assert answer["citations"], answer["question_id"]
        for citation in answer["citations"]:
            assert _resolve_citation(citation), citation

    assert not _resolve_citation(
        {
            "kind": "test",
            "ref": "tests/test_demo0_execution_path_reconciliation.py::test_does_not_exist",
        }
    )
    assert not _resolve_citation({"kind": "source_line", "ref": "src/hayes_verify/cli.py:999"})


def test_an_answer_without_a_citation_is_refused() -> None:
    """Takes zero arguments -- the mutation-kill harness
    (`tests/test_demo0_execution_path_reconciliation_mutation_kills.py`) calls this in-process by
    basename under M17-01, the same way the Phase 16 precedent's zero-argument killers are called.
    Uses `tempfile.mkdtemp()` directly (never the `tmp_path` fixture, which this function cannot
    accept and still be callable with no arguments)."""
    record = copy.deepcopy(_reconciliation_dict())
    record["answers"][0]["citations"] = []

    problems = m._semantic_contradictions(record)
    assert any(msg.startswith("answer Q1 carries no citation") for msg in problems), (
        f"citation-missing contradiction not raised; problems={problems}"
    )

    output_path = Path(tempfile.mkdtemp()) / "reconciliation.json"
    with pytest.raises(m.ExecutionPathReconciliationInvalidError):
        m.write_execution_path_reconciliation(record, output_path=output_path)
    assert not output_path.exists()

    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = list(validator.iter_errors(record))
    assert any(list(error.path)[:2] == ["answers", 0] for error in errors)


# ---------------------------------------------------------------------------------------------
# D17-12: generic_cli_demo_ready is derived from the six answers, never written.
# ---------------------------------------------------------------------------------------------


def test_generic_cli_demo_ready_is_derived_from_the_six_answers() -> None:
    record = _reconciliation_dict()
    assert record["generic_cli_demo_ready"] == m.derive_generic_cli_demo_ready(record["answers"])

    demo_ready_answers = [
        {
            "question_id": question_id,
            "spec_text": text,
            "answer": m.DEMO_READY_ANSWERS[question_id],
            "demo_ready_value": m.DEMO_READY_ANSWERS[question_id],
            "demo_ready": True,
            "citations": [{"kind": "source_line", "ref": "src/hayes_verify/cli.py:1"}],
            "shortfall": None,
        }
        for question_id, text in m.SPEC_SECTION_8_QUESTIONS
    ]
    assert m.derive_generic_cli_demo_ready(demo_ready_answers) is True

    for index in range(len(demo_ready_answers)):
        without_one = demo_ready_answers[:index] + demo_ready_answers[index + 1 :]
        assert m.derive_generic_cli_demo_ready(without_one) is False

    inverted = copy.deepcopy(record)
    inverted["generic_cli_demo_ready"] = not inverted["generic_cli_demo_ready"]
    problems = m._semantic_contradictions(inverted)
    assert any("generic_cli_demo_ready" in msg for msg in problems)


# ---------------------------------------------------------------------------------------------
# D17-10/D17-11: the minimum published gap.
# ---------------------------------------------------------------------------------------------


def test_the_published_gap_starts_with_uncommitted_evaluator_code() -> None:
    record = _reconciliation_dict()
    admitted = record["facts"]["evaluator_code_admitted"]["value"]["admitted"]
    assert admitted is False

    gap = record["published_gap"]
    assert gap[0]["gap_id"] == "GAP-PUB"

    recomputed = m.derive_gap_items(record["answers"], evaluator_code_admitted=admitted)
    assert gap == recomputed

    remaining_ids = [item["gap_id"] for item in gap[1:]]
    non_demo_ready_ids = [
        f"GAP-{answer['question_id']}" for answer in record["answers"] if not answer["demo_ready"]
    ]
    assert remaining_ids == non_demo_ready_ids


_DESIGN_LEANING_TOKENS = ("implement", "estimate", "hours", "days", "sprint", "def ", "```")


def test_the_published_gap_describes_absence_not_design() -> None:
    record = _reconciliation_dict()
    all_question_ids = {question_id for question_id, _ in m.SPEC_SECTION_8_QUESTIONS}
    for item in record["published_gap"]:
        lowered = item["absent_capability"].lower()
        for token in _DESIGN_LEANING_TOKENS:
            assert token not in lowered, (item["gap_id"], token)
        for condition in item["section_7_conditions"]:
            assert condition in m.SECTION_7_CONDITION_KEYS
        for question in item["flips_questions"]:
            assert question in all_question_ids


# ---------------------------------------------------------------------------------------------
# D17-10: the candidate delta never feeds the published conclusion or gap.
# ---------------------------------------------------------------------------------------------


def _make_facts_maximally_favourable(facts: dict) -> None:
    """Mutates a candidate-mode facts dict in place so every one of the six answer predicates
    reaches its `DEMO_READY_ANSWERS` value -- the "maximally favourable candidate" this isolation
    test needs, mirroring `test_demo0_control_support_matrix.py`'s
    `_make_candidate_maximally_favourable`. Never applied to the real published-mode facts."""
    facts["closure_forbidden_reach"]["value"] = ["hayes_verify.evaluator_registry"]
    facts["evaluator_code_admitted"]["value"]["admitted"] = True
    facts["evaluator_fixed_result"]["value"]["evaluation_state"] = "PASS"
    facts["collector_reads_file_bytes"]["value"] = True
    facts["collector_revision_bound"]["value"] = True
    facts["collector_location_from_target_identity"]["value"] = True
    facts["fixture_references"]["value"] = []
    facts["collector_enumerates_directories"]["value"] = True
    facts["closure_reads_ems_authority"]["value"] = True
    facts["digest_fields_read_by_closure"]["value"] = list(facts["request_digest_fields"]["value"])


def test_candidate_isolation_holds_for_the_conclusion_and_gap() -> None:
    """D17-10's headline control (T-17-20). Takes zero arguments -- the mutation-kill harness
    (`tests/test_demo0_execution_path_reconciliation_mutation_kills.py`) calls this in-process
    under M17-02 and M17-03. Swaps `m.extract_execution_path_facts` directly (a plain
    `try`/`finally`, never the `monkeypatch` fixture, since this function accepts no fixture
    arguments), matching `test_demo0_control_support_matrix.py::test_candidate_isolation_holds`'s
    own zero-argument shape.

    Build A over the real facts; build B with `extract_execution_path_facts` wrapped so that only
    its `CANDIDATE_DELTA_MODE` call (the one `build_candidate_delta` makes) returns a maximally
    favourable facts dict -- the published-mode call `build_execution_path_reconciliation` itself
    makes is untouched. Every published field (everything outside `UNTRACKED_DERIVED_KEYS` plus
    `hayes_verify_commit`) must stay identical between A and B, even though B's candidate delta is
    now fully demo-ready with an empty remaining gap."""
    record_a = m.build_execution_path_reconciliation(repository_root=REPO_ROOT)

    original_extract = m.extract_execution_path_facts

    def favourable_extract(*, repository_root, mode=m.PUBLISHED_GAP_MODE):
        facts = original_extract(repository_root=repository_root, mode=mode)
        if mode != m.CANDIDATE_DELTA_MODE:
            return facts
        facts = copy.deepcopy(facts)
        _make_facts_maximally_favourable(facts)
        return facts

    m.extract_execution_path_facts = favourable_extract
    try:
        record_b = m.build_execution_path_reconciliation(repository_root=REPO_ROOT)
    finally:
        m.extract_execution_path_facts = original_extract

    excluded = {"hayes_verify_commit", *m.UNTRACKED_DERIVED_KEYS}
    for key in record_a:
        if key in excluded:
            continue
        assert record_a[key] == record_b[key], key

    # Direct, build-independent check that the one flag itself still refuses CANDIDATE under
    # published mode -- a mutant that makes `_admits_evaluator_code` ignore `mode` entirely (so
    # both record_a and record_b are corrupted identically, and the comparison loop above cannot
    # see a difference) is still caught here.
    assert (
        m._admits_evaluator_code(
            "CANDIDATE",
            source_path="src/hayes_verify/evaluator_registry.py",
            mode=m.PUBLISHED_GAP_MODE,
        )
        is False
    ), "CANDIDATE must never be admitted under PUBLISHED_GAP_MODE"

    assert record_b["candidate_delta"]["feeds_published_conclusion"] is False
    assert record_b["candidate_delta"]["remaining_gap"] == []
    assert record_b["candidate_delta"]["remaining_gap"] != record_b["published_gap"]

    # The writer refuses a record whose published gap was overwritten with the candidate one.
    tampered = copy.deepcopy(record_b)
    tampered["published_gap"] = tampered["candidate_delta"]["remaining_gap"]
    output_path = Path(tempfile.mkdtemp()) / "tampered.json"
    with pytest.raises(m.ExecutionPathReconciliationInvalidError):
        m.write_execution_path_reconciliation(tampered, output_path=output_path)


def test_the_admission_flag_is_the_only_mode_switch() -> None:
    """CANDIDATE is refused in published mode and admitted in candidate mode, UNRESOLVED is
    refused in both, an unknown mode raises, and `mode` is read (and passed through to
    `eligibility_authority_admission`'s call) in `_admits_evaluator_code` without ever being
    reassigned -- the one flag, never a second one built alongside it."""
    assert (
        m._admits_evaluator_code("CANDIDATE", source_path="x.py", mode=m.PUBLISHED_GAP_MODE)
        is False
    )
    assert (
        m._admits_evaluator_code("CANDIDATE", source_path="x.py", mode=m.CANDIDATE_DELTA_MODE)
        is True
    )
    assert (
        m._admits_evaluator_code("UNRESOLVED", source_path="x.py", mode=m.PUBLISHED_GAP_MODE)
        is False
    )
    assert (
        m._admits_evaluator_code("UNRESOLVED", source_path="x.py", mode=m.CANDIDATE_DELTA_MODE)
        is False
    )
    with pytest.raises(ValueError):
        m._admits_evaluator_code("PUBLISHED", source_path="x.py", mode="NOT_A_RECONCILIATION_MODE")

    source = inspect.getsource(m._admits_evaluator_code)
    tree = ast.parse(source)
    assigned_names = {
        target.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    assert "mode" not in assigned_names, "mode must only be read, never reassigned"
    mode_read_count = sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and node.id == "mode" and isinstance(node.ctx, ast.Load)
    )
    assert mode_read_count >= 2, "mode should be read at least once per RECONCILIATION_MODES arm"


# ---------------------------------------------------------------------------------------------
# D17-04: the Wave 2D publication divergence comparison.
# ---------------------------------------------------------------------------------------------


def test_the_divergence_comparison_distinguishes_absent_from_different() -> None:
    labels = [label for label, _ in m.WAVE2D_PUBLICATION_COMMITS]
    on_disk = {
        "b/identical.py": b"same bytes\n",
        "a/different.py": b"line one\r\nline two\r\n",
        "c/absent_at_commit.py": b"present on disk, absent from every commit\n",
        "d/absent_on_disk.py": None,
    }
    published = {
        "b/identical.py": {label: b"same bytes\n" for label in labels},
        "a/different.py": {label: b"line one\nline two\n" for label in labels},
        "c/absent_at_commit.py": {label: None for label in labels},
        "d/absent_on_disk.py": {label: b"published only\n" for label in labels},
    }

    rows = m.compare_against_publications(on_disk, published)
    assert [row["path"] for row in rows] == sorted(on_disk)
    by_path = {row["path"]: row for row in rows}

    for row in rows:
        assert [entry["label"] for entry in row["by_commit"]] == labels

    identical_row = by_path["b/identical.py"]
    assert identical_row["on_disk"] == "PRESENT"
    assert all(entry["state"] == m.PUBLICATION_IDENTICAL for entry in identical_row["by_commit"])

    different_row = by_path["a/different.py"]
    assert all(entry["state"] == m.PUBLICATION_DIFFERENT for entry in different_row["by_commit"])

    absent_at_commit_row = by_path["c/absent_at_commit.py"]
    assert absent_at_commit_row["on_disk"] == "PRESENT"
    assert all(
        entry["state"] == m.ABSENT_AT_COMMIT for entry in absent_at_commit_row["by_commit"]
    ), "a None blob must give ABSENT_AT_COMMIT, never PUBLICATION_DIFFERENT"

    absent_on_disk_row = by_path["d/absent_on_disk.py"]
    assert absent_on_disk_row["on_disk"] == m.ABSENT_ON_DISK
    assert all(entry["state"] == m.ABSENT_ON_DISK for entry in absent_on_disk_row["by_commit"])

    matches_no_publication = sorted(
        row["path"]
        for row in rows
        if not any(entry["state"] == m.PUBLICATION_IDENTICAL for entry in row["by_commit"])
    )
    assert matches_no_publication == [
        "a/different.py",
        "c/absent_at_commit.py",
        "d/absent_on_disk.py",
    ]
    assert "b/identical.py" not in matches_no_publication


def test_the_reconciliation_module_can_measure_the_real_divergence() -> None:
    """The real, measured D17-04 finding: the six family modules named `github_*` and
    `repository_filesystem` are absent from every Wave 2D commit; `dependency_supply_chain.py`
    and `test_quality.py` diverge only over their published range. Never asserts a live answer
    value or the live conclusion (D17-03)."""
    divergence = m.measure_wave2d_publication_divergence(repository_root=REPO_ROOT)
    assert divergence["commits"] == [
        {"label": label, "commit": commit} for label, commit in m.WAVE2D_PUBLICATION_COMMITS
    ]
    assert divergence["matches_no_publication"] == sorted(divergence["matches_no_publication"])
    for path in divergence["matches_no_publication"]:
        assert "github_" in path or path.endswith(("test_quality.py", "repository_filesystem.py"))


# ---------------------------------------------------------------------------------------------
# The writer: schema-invalid refusal and interrupted-write safety.
# ---------------------------------------------------------------------------------------------


def test_the_writer_refuses_a_schema_invalid_reconciliation(tmp_path) -> None:
    record = copy.deepcopy(_reconciliation_dict())
    record["answers"][0]["answer"] = "MAYBE"

    output_path = tmp_path / "reconciliation.json"
    with pytest.raises(m.ExecutionPathReconciliationInvalidError):
        m.write_execution_path_reconciliation(record, output_path=output_path)
    assert not output_path.exists()


def test_an_interrupted_write_leaves_the_previous_reconciliation_intact(
    tmp_path, monkeypatch
) -> None:
    record = _reconciliation_dict()
    output_path = tmp_path / "reconciliation.json"
    m.write_execution_path_reconciliation(record, output_path=output_path)
    before = output_path.read_bytes()

    def _boom(*args, **kwargs):
        raise OSError("simulated interruption")

    monkeypatch.setattr(m.os, "replace", _boom)
    with pytest.raises(OSError):
        m.write_execution_path_reconciliation(record, output_path=output_path)

    assert output_path.read_bytes() == before
    assert not output_path.with_name(output_path.name + ".tmp").exists()


# ---------------------------------------------------------------------------------------------
# Reproducibility: the named entry point and two independent builds agree. D17-03: the
# comparison excludes exactly `{"hayes_verify_commit"} | set(m.UNTRACKED_DERIVED_KEYS)` -- never
# a broader or narrower set -- so unrelated Wave 2D working-tree edits between two builds can
# never turn this test red.
# ---------------------------------------------------------------------------------------------

_REPRODUCIBILITY_EXCLUDED_KEYS = frozenset({"hayes_verify_commit"} | set(m.UNTRACKED_DERIVED_KEYS))


def test_the_reproducibility_comparison_excludes_only_untracked_derived_keys() -> None:
    assert _REPRODUCIBILITY_EXCLUDED_KEYS == {
        "hayes_verify_commit",
        "candidate_delta",
        "wave2d_publication_divergence",
    }

    committed = _reconciliation_dict()
    compared_keys = set(committed) - _REPRODUCIBILITY_EXCLUDED_KEYS
    assert compared_keys == {
        "schema_version",
        "spec_source",
        "execution_path",
        "tracked_byte_identity",
        "untracked_evaluator_code",
        "facts",
        "answers",
        "answer_predicate",
        "generic_cli_demo_ready",
        "section_7_source",
        "published_gap",
    }
    # Every other top-level key really is compared -- none of the excluded keys is silently
    # dropped from the artifact itself.
    assert _REPRODUCIBILITY_EXCLUDED_KEYS <= set(committed)


def test_the_reconciliation_is_reproducible_from_its_named_entry_point(tmp_path) -> None:
    output_path = tmp_path / "reconciliation.json"
    exit_code = m.main(["--output", str(output_path)])
    assert exit_code == 0

    rebuilt = json.loads(output_path.read_text(encoding="utf-8"))
    committed = _reconciliation_dict()
    for key in committed:
        if key in _REPRODUCIBILITY_EXCLUDED_KEYS:
            continue
        assert rebuilt[key] == committed[key], key


def test_two_reconciliation_builds_are_identical() -> None:
    first = m.build_execution_path_reconciliation(repository_root=REPO_ROOT)
    second = m.build_execution_path_reconciliation(repository_root=REPO_ROOT)
    for key in first:
        if key in _REPRODUCIBILITY_EXCLUDED_KEYS:
            continue
        assert first[key] == second[key], key


# ---------------------------------------------------------------------------------------------
# Phase 17 close (plan 17-06, T-17-37/T-17-38/T-17-09): the decision record's required
# positions, its citation resolution, and the T-1-28 interpreter-binding gate over this phase's
# own plan text.
# ---------------------------------------------------------------------------------------------

_PHASE_SEVENTEEN_DIR = (
    REPO_ROOT / ".planning" / "phases" / "17-execution-path-external-target-reconciliation"
)
_DECISIONS_RECORD_PATH = _PHASE_SEVENTEEN_DIR / "17-RECONCILIATION-DECISIONS.md"


def test_the_phase_seventeen_record_states_the_required_positions() -> None:
    """T-17-38: the record states the untracked-manifest scope honestly ("UNRESOLVED",
    "unchanged since the Phase 17 snapshot"), the Phase 19 re-check as not yet performed, D17-04's
    absent-versus-different correction ("ABSENT_AT_COMMIT"), the TGT-01 spec-less-probe total
    ("8 authored + 2 flagged = 10"), the BLOCKED target class, and every decision id
    D17-01..D17-17."""
    text = _DECISIONS_RECORD_PATH.read_text(encoding="utf-8")
    required_substrings = [
        "UNRESOLVED",
        "unchanged since the Phase 17 snapshot",
        "Phase 19 close re-check",
        "not yet performed",
        "ABSENT_AT_COMMIT",
        "8 authored + 2 flagged = 10",
        "BLOCKED",
    ]
    required_substrings.extend(f"D17-{n:02d}" for n in range(1, 18))
    missing = [substring for substring in required_substrings if substring not in text]
    assert missing == [], missing


_TEST_CITATION_RE = re.compile(r"tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+")


def _cited_test_names_by_file(text: str) -> dict[str, set[str]]:
    by_file: dict[str, set[str]] = {}
    for match in _TEST_CITATION_RE.finditer(text):
        file_part, name = match.group().split("::", 1)
        by_file.setdefault(file_part, set()).add(name)
    return by_file


def _unresolved_test_citations(text: str) -> list[str]:
    """Every `tests/<file>.py::<name>` citation in `text` whose file does not exist, does not
    parse, or does not define `name` as a top-level `def` (checked by AST)."""
    findings: list[str] = []
    for file_part, names in sorted(_cited_test_names_by_file(text).items()):
        path = REPO_ROOT / file_part
        if not path.is_file():
            findings.extend(f"{file_part}::{name}" for name in sorted(names))
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError):
            findings.extend(f"{file_part}::{name}" for name in sorted(names))
            continue
        defined_names = {
            node.name
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        findings.extend(f"{file_part}::{name}" for name in sorted(names - defined_names))
    return findings


def test_every_test_the_phase_seventeen_record_cites_exists() -> None:
    """T-17-37: every `tests/<file>.py::<name>` citation in the Phase 17 decision record
    resolves to a real, top-level test function -- non-vacuous against a synthetic citation
    naming a test that does not exist."""
    text = _DECISIONS_RECORD_PATH.read_text(encoding="utf-8")
    citations = _TEST_CITATION_RE.findall(text)
    assert citations != []
    assert _unresolved_test_citations(text) == []

    synthetic_text = (
        "See tests/test_demo0_execution_path_reconciliation.py::test_does_not_exist for proof."
    )
    assert _unresolved_test_citations(synthetic_text) != []


_PHASE_SEVENTEEN_PLAN_GLOB = (
    ".planning/phases/17-execution-path-external-target-reconciliation/17-*-PLAN.md"
)
_PHASE_SEVENTEEN_PREFIX = ".planning/phases/17-execution-path-external-target-reconciliation/"
_PHASE_SEVENTEEN_EXTRA_DOCUMENTS = (
    _PHASE_SEVENTEEN_PREFIX + "17-RECONCILIATION-DECISIONS.md",
    _PHASE_SEVENTEEN_PREFIX + "17-RED-OBSERVATIONS.md",
    _PHASE_SEVENTEEN_PREFIX + "17-MUTATION-LEDGER.md",
)
_PHASE_SEVENTEEN_TEST_FILES = (
    "tests/test_demo0_execution_path_reconciliation.py",
    "tests/test_demo0_execution_path_reconciliation_mutation_kills.py",
    "tests/test_demo0_execution_path_reconciliation_schema.py",
    "tests/test_demo0_external_target_criteria.py",
    "tests/test_demo0_external_target_criteria_schema.py",
)


def _phase_seventeen_scanned_paths() -> list[Path]:
    paths = sorted(REPO_ROOT.glob(_PHASE_SEVENTEEN_PLAN_GLOB))
    paths.extend(REPO_ROOT / relative for relative in _PHASE_SEVENTEEN_EXTRA_DOCUMENTS)
    paths.extend(REPO_ROOT / relative for relative in _PHASE_SEVENTEEN_TEST_FILES)
    return paths


def _phase_seventeen_bare_interpreter_offenders(text: str) -> list[tuple[int, str]]:
    """Reuses `test_demo0_phase_governance`'s own two detector functions by basename -- never a
    second regex (T-1-28)."""
    offenders: list[tuple[int, str]] = []
    previous_line = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            offenders.append((lineno, line))
        previous_line = line
    return offenders


def test_no_phase_seventeen_plan_invokes_a_bare_python() -> None:
    """T-17-09 (T-1-28): no Phase 17 `*-PLAN.md`, the decision record, the RED-observations
    document, the mutation ledger, or any Phase 17 test file instructs a reader to run an unbound
    interpreter or the bare test-runner console script -- the sibling-worktree shadowing hazard
    CLAUDE.md's own Environment invariants section names. Non-vacuous against a synthetic unbound
    invocation, built from fragments so this file's own source never carries the offending shape
    contiguously (the same self-scanning discipline `test_demo0_phase_governance.py` follows)."""
    paths = _phase_seventeen_scanned_paths()
    assert paths != []

    offenders: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for lineno, line in _phase_seventeen_bare_interpreter_offenders(text):
            offenders.append(f"{path.name}:{lineno}: {line}")
    assert offenders == [], offenders

    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"
    synthetic_line = f"{interpreter_word} {module_flag} {runner_word} -q"
    assert _phase_seventeen_bare_interpreter_offenders(synthetic_line) != []
