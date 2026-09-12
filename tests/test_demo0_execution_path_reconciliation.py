"""Pin the `evaluate` closure derivation, its non-vacuity, tracked byte identity, the untracked
manifest's write/refuse/compare behaviour, and no-network reach for
`hayes_verify.demo0_execution_path_reconciliation` (Phase 17 plan 17-01, D17-01, D17-02, D17-03,
D17-05 test 1, D17-07, D17-16).

Imports `test_aa4_launcher_purity` by basename (`tests/` is on `sys.path`, matching
`test_portfolio_purity.py:22`'s precedent) and reuses its `import_closure`/`_spec_path` -- never a
copy. No test here reads the live untracked registry or family bytes except the manifest-shape
test over the already-committed manifest itself (D17-03).

`assert_no_network_reach` below is written so a later plan can import it by basename (plan 17-04),
matching this repository's "helpers are imported, not copied" convention.

See `.planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md`
for the RED capture backing `test_the_closure_walker_fires_on_a_synthetic_importer`.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import tempfile
from pathlib import Path

import pytest
import test_aa4_launcher_purity as purity

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_execution_path_reconciliation as m
from hayes_verify.demo0_git_reader import read_blob_bytes_at
from hayes_verify.demo0_source_classifier import PUBLISHED

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"

# The two fixtures reused for D17-16's non-vacuity legs (never copied -- see module docstring).
_TOPLEVEL_NETWORK_FIXTURE = purity.FIXTURES / "violator_toplevel_network.py"
_TRANSITIVE_FIRST_PARTY_FIXTURE = purity.FIXTURES / "violator_transitive_first_party.py"

NETWORK_MODULES = frozenset({"socket", "urllib", "http", "requests", "ssl"})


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
