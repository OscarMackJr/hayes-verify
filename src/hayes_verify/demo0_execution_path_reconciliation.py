"""Reconcile the current `hayes-verify evaluate` execution path (Phase 17, D17-01, D17-02, D17-03,
D17-16).

This module derives the `evaluate` import closure mechanically from `hayes_verify.cli.main` (an
`ast` walk, never a hand list checked with `in`), pins the derived set against a declared tuple,
compares every tracked closure member's raw bytes against its `v2.1` blob, and builds a SHA-256
manifest of the untracked evaluator registry module and family modules so their state at Phase 17
start becomes a re-checkable baseline going forward. "Byte-identical to `v2.1`" is a fact this
module proves for the six tracked closure files; for the untracked registry and family modules no
committed pre-milestone state exists on this branch to compare against at all, so this module
records `pre_milestone_identity = UNRESOLVED` for them rather than rounding an unknown up to a
match. See D17-01 in `.planning/phases/17-execution-path-external-target-reconciliation/
17-CONTEXT.md` for the full reasoning.

Reproduction commands (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --write-manifest
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check

`--write-manifest` builds and writes `generated/demo/demo_0_evaluator_code_manifest.json` exactly
once; a second attempt refuses rather than moving the baseline (D17-01's reversibility note: the
manifest's commit point is the only baseline a later re-check can use). `--manifest-check` is the
named D17-03 command: it reads the committed manifest, refuses if that manifest itself is not
tracked and clean, and otherwise compares its recorded paths against the live tree, reporting
`MATCH` only when every recorded path's bytes are unchanged and none was added or removed.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Final

from hayes_verify.demo0_git_reader import (
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
)
from hayes_verify.demo0_source_classifier import UNRESOLVED, classify_from_git_state

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
EVALUATOR_CODE_MANIFEST_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_evaluator_code_manifest.json"
)

# The pre-milestone tag (2026-09-09) and its dereferenced commit -- `v2.1` is an annotated tag
# object, not a commit, so every byte read below passes the commit SHA, never the tag name.
BASELINE_TAG: Final[str] = "v2.1"
BASELINE_COMMIT: Final[str] = "85ddb92825ec5f6484c425fdd9d34ec68057b6d9"

EVALUATE_ENTRY_MODULE: Final[str] = "hayes_verify.cli"
EVALUATE_ENTRY_FUNCTION: Final[str] = "main"

# The one and only first-party package this module's closure walk ever recurses into.
_FIRST_PARTY_PACKAGE: Final[str] = "hayes_verify"

# The declared `evaluate` closure (D17-02), sorted, including the package itself (its
# `__init__.py` runs on import). `derive_first_party_closure` is pinned `==` against this tuple
# rather than the other way around.
EVALUATE_CLOSURE_MODULES: Final[tuple[str, ...]] = (
    "hayes_verify",
    "hayes_verify.cli",
    "hayes_verify.collectors",
    "hayes_verify.contracts",
    "hayes_verify.evaluators",
    "hayes_verify.orchestration",
    "hayes_verify.provenance",
)
# The repository-relative source path for each entry above, in the same declared order.
EVALUATE_CLOSURE_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/__init__.py",
    "src/hayes_verify/cli.py",
    "src/hayes_verify/collectors.py",
    "src/hayes_verify/contracts.py",
    "src/hayes_verify/evaluators.py",
    "src/hayes_verify/orchestration.py",
    "src/hayes_verify/provenance.py",
)

# The three adjacent-path prefixes the closure walk must never reach (D17-05, D17-07): the
# untracked registry, the untracked family modules, and the pilot bindings the CLI never imports.
FORBIDDEN_CLOSURE_PREFIXES: Final[tuple[str, ...]] = (
    "hayes_verify.evaluator_families",
    "hayes_verify.evaluator_registry",
    "hayes_verify.pilots",
)

EVALUATOR_REGISTRY_MODULE_PATH: Final[str] = "src/hayes_verify/evaluator_registry.py"
EVALUATOR_FAMILIES_DIR: Final[str] = "src/hayes_verify/evaluator_families"

# The four byte-identity states a tracked-closure comparison can land in.
BYTE_IDENTICAL: Final[str] = "BYTE_IDENTICAL"
BYTE_DIFFERENT: Final[str] = "BYTE_DIFFERENT"
BASELINE_BLOB_ABSENT: Final[str] = "BASELINE_BLOB_ABSENT"
WORKING_TREE_FILE_ABSENT: Final[str] = "WORKING_TREE_FILE_ABSENT"
BYTE_IDENTITY_STATES: Final[frozenset[str]] = frozenset(
    {BYTE_IDENTICAL, BYTE_DIFFERENT, BASELINE_BLOB_ABSENT, WORKING_TREE_FILE_ABSENT}
)

MANIFEST_CHECK_MATCH: Final[str] = "MATCH"
MANIFEST_CHECK_DIFFERENT: Final[str] = "DIFFERENT"

# The manifest's own top-level and per-file key sets, read by `compare_manifest_to_tree` rather
# than repeated inline, so a manifest missing a key is refused instead of read as if it were
# present with a `None` value.
MANIFEST_KEYS: Final[tuple[str, ...]] = (
    "schema_version",
    "recorded_at_head_commit",
    "baseline_statement",
    "pre_milestone_identity",
    "pre_milestone_identity_reason",
    "file_count",
    "files",
)
MANIFEST_FILE_KEYS: Final[tuple[str, ...]] = ("path", "sha256", "size_bytes", "git_classification")

EXIT_RECONCILIATION_INVALID: Final[int] = 3
EXIT_MANIFEST_REFUSED: Final[int] = 4
EXIT_MANIFEST_DIFFERENT: Final[int] = 5


class ExecutionPathReconciliationInvalidError(ValueError):
    """Raised when the `evaluate` entry point or its closure cannot be resolved as declared."""


class EvaluatorCodeManifestRefusedError(ValueError):
    """Raised when a manifest write, read, or comparison would move or trust an unsafe baseline."""


# ---------------------------------------------------------------------------------------------
# B. The untracked evaluator-code manifest (D17-01, D17-03).
# ---------------------------------------------------------------------------------------------


def _evaluator_code_paths(*, repository_root: Path) -> tuple[str, ...]:
    """The registry module path plus every `*.py` directly under `EVALUATOR_FAMILIES_DIR`, from a
    live directory listing (never a hand-written list), so a family module added after Phase 17
    start is caught by the next comparison rather than silently missed. `__pycache__` is a
    directory, not a `.py` file, so it is excluded by the suffix check alone."""
    paths: list[str] = []
    registry_path = repository_root / EVALUATOR_REGISTRY_MODULE_PATH
    if registry_path.is_file():
        paths.append(EVALUATOR_REGISTRY_MODULE_PATH)

    families_dir = repository_root / EVALUATOR_FAMILIES_DIR
    if families_dir.is_dir():
        for entry in families_dir.iterdir():
            if entry.is_file() and entry.suffix == ".py":
                paths.append(f"{EVALUATOR_FAMILIES_DIR}/{entry.name}")

    return tuple(sorted(paths))


def _manifest_entries(paths: tuple[str, ...], *, repository_root: Path) -> list[dict]:
    """`{"path", "sha256", "size_bytes"}` per existing path, read as raw bytes -- no decode, so a
    line-ending difference is a byte difference, never silently normalised away."""
    entries: list[dict] = []
    for path in paths:
        data = (repository_root / path).read_bytes()
        entries.append(
            {
                "path": path,
                "sha256": hashlib.sha256(data).hexdigest(),
                "size_bytes": len(data),
            }
        )
    return entries


def build_evaluator_code_manifest(*, repository_root: Path) -> dict:
    """Build the manifest dict, in `MANIFEST_KEYS` order. Refuses (rather than writing a manifest
    that would silently pass every future comparison) when the live listing finds no evaluator
    family module at all -- an empty listing is a different result from a real snapshot, never a
    vacuous match (edge EXEC-02 empty)."""
    paths = _evaluator_code_paths(repository_root=repository_root)
    family_paths = tuple(p for p in paths if p != EVALUATOR_REGISTRY_MODULE_PATH)
    if not family_paths:
        raise EvaluatorCodeManifestRefusedError(
            f"no evaluator family module found under {EVALUATOR_FAMILIES_DIR}"
        )

    head = resolve_head_commit(repository_root=repository_root)
    entries = _manifest_entries(paths, repository_root=repository_root)

    files: list[dict] = []
    for entry in entries:
        git_state = path_git_state(entry["path"], repository_root=repository_root)
        classification = classify_from_git_state(entry["path"], git_state)
        files.append(
            {
                "path": entry["path"],
                "sha256": entry["sha256"],
                "size_bytes": entry["size_bytes"],
                "git_classification": classification["classification"],
            }
        )
    files.sort(key=lambda file_entry: file_entry["path"])

    return {
        "schema_version": SCHEMA_VERSION,
        "recorded_at_head_commit": head["commit"],
        "baseline_statement": (
            "SHA-256 of the on-disk bytes of the untracked evaluator registry module and every "
            "evaluator family module, snapshotted at Phase 17 start (D17-01)"
        ),
        "pre_milestone_identity": UNRESOLVED,
        "pre_milestone_identity_reason": (
            "these paths are untracked on this branch, so no committed pre-milestone state "
            "exists to compare against; file modification times are not git evidence and are "
            "not recorded (D17-01)"
        ),
        "file_count": len(files),
        "files": files,
    }


def write_evaluator_code_manifest(manifest: dict, *, output_path: Path) -> None:
    """Refuses, naming the path, when `output_path` already exists -- the manifest's commit point
    must never move once set (D17-01). Otherwise an atomic `.tmp` write plus `os.replace`, with
    unlink-on-failure, matching this module family's existing writer shape."""
    output_path = Path(output_path)
    if output_path.exists():
        raise EvaluatorCodeManifestRefusedError(
            f"refusing to overwrite the existing manifest at {output_path}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(manifest, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


def compare_manifest_to_tree(manifest: dict, *, repository_root: Path) -> dict:
    """Pure over bytes already on disk -- never calls git. Refuses unless the manifest's own key
    list equals `MANIFEST_KEYS` and every file entry's keys equal `MANIFEST_FILE_KEYS`, so a
    manifest missing a key is refused rather than read as if the missing value were `None`."""
    if list(manifest.keys()) != list(MANIFEST_KEYS):
        raise EvaluatorCodeManifestRefusedError(
            "manifest top-level keys do not equal the declared MANIFEST_KEYS"
        )
    for file_entry in manifest["files"]:
        if list(file_entry.keys()) != list(MANIFEST_FILE_KEYS):
            raise EvaluatorCodeManifestRefusedError(
                f"manifest file entry {file_entry.get('path')!r} keys do not equal the "
                "declared MANIFEST_FILE_KEYS"
            )

    recorded_by_path = {entry["path"]: entry for entry in manifest["files"]}
    recorded_paths = set(recorded_by_path)
    live_paths = set(_evaluator_code_paths(repository_root=repository_root))

    changed: list[str] = []
    for path in sorted(recorded_paths & live_paths):
        current_bytes = (repository_root / path).read_bytes()
        current_sha256 = hashlib.sha256(current_bytes).hexdigest()
        if current_sha256 != recorded_by_path[path]["sha256"]:
            changed.append(path)

    removed = sorted(recorded_paths - live_paths)
    added = sorted(live_paths - recorded_paths)

    status = (
        MANIFEST_CHECK_MATCH
        if not changed and not removed and not added
        else MANIFEST_CHECK_DIFFERENT
    )

    return {
        "status": status,
        "changed": changed,
        "added": added,
        "removed": removed,
        "file_count_recorded": len(recorded_paths),
        "file_count_now": len(live_paths),
    }


def check_evaluator_code_manifest(*, manifest_path: Path, repository_root: Path) -> dict:
    """The named D17-03 check. Refuses when the committed manifest itself is untracked or
    modified in the working tree -- a baseline that could itself have been edited proves nothing.
    `claim_scope` states plainly that a `MATCH` here means "unchanged since the Phase 17 snapshot",
    never "unchanged since pre-milestone"."""
    manifest_path = Path(manifest_path)
    relative_path = manifest_path.resolve().relative_to(repository_root.resolve()).as_posix()

    git_state = path_git_state(relative_path, repository_root=repository_root)
    if not git_state.get("tracked") or git_state.get("modified"):
        raise EvaluatorCodeManifestRefusedError(
            f"manifest at {relative_path} is not a tracked, unmodified baseline "
            f"(tracked={git_state.get('tracked')!r}, modified={git_state.get('modified')!r})"
        )

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    result = compare_manifest_to_tree(manifest, repository_root=repository_root)
    head = resolve_head_commit(repository_root=repository_root)

    recorded_commit = manifest.get("recorded_at_head_commit")
    result["manifest_recorded_at_head_commit"] = recorded_commit
    result["checked_at_head_commit"] = head["commit"]
    result["claim_scope"] = (
        f"unchanged since the Phase 17 snapshot at {recorded_commit}; identity to "
        "pre-milestone state remains UNRESOLVED (D17-01)"
    )
    return result


# ---------------------------------------------------------------------------------------------
# C. The mechanically-derived `evaluate` closure (D17-02).
# ---------------------------------------------------------------------------------------------


def _module_file(dotted: str, *, source_root: Path) -> Path | None:
    """Path resolution only, never an import: `source_root/<parts>.py`, else
    `source_root/<parts>/__init__.py`, else `None`."""
    parts = dotted.split(".")
    module_path = source_root.joinpath(*parts).with_suffix(".py")
    if module_path.is_file():
        return module_path
    package_init = source_root.joinpath(*parts, "__init__.py")
    if package_init.is_file():
        return package_init
    return None


def _import_targets(node: ast.Import | ast.ImportFrom, module_name: str) -> list[str]:
    """Mirrors `tests/test_aa4_launcher_purity.py::_targets`'s relative-import and `from X import
    Y` semantics (copied, not imported -- this production module must never import test code)."""
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    parts = module_name.split(".")
    if node.level:
        base = ".".join(parts[: max(len(parts) - node.level, 0)])
        head = f"{base}.{node.module}" if node.module else base
    else:
        head = node.module or ""
    if not head:
        return []
    return [head] + [f"{head}.{alias.name}" for alias in node.names if alias.name != "*"]


def _defines_top_level_function(path: Path, function_name: str) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return any(
        isinstance(node, ast.FunctionDef) and node.name == function_name for node in tree.body
    )


def derive_first_party_closure(entry_module: str, *, source_root: Path) -> tuple[str, ...]:
    """Walk the AST from `entry_module`, following only first-party `hayes_verify` targets that
    resolve to a real file, then add every parent package of each resolved module (its
    `__init__.py` runs on import too). Returns the sorted result. Raises
    `ExecutionPathReconciliationInvalidError` when the entry module cannot be resolved, or, for
    `EVALUATE_ENTRY_MODULE`, when it defines no top-level `def main`."""
    entry_path = _module_file(entry_module, source_root=source_root)
    if entry_path is None:
        raise ExecutionPathReconciliationInvalidError(
            f"cannot resolve entry module {entry_module!r} under {source_root}"
        )
    if entry_module == EVALUATE_ENTRY_MODULE and not _defines_top_level_function(
        entry_path, EVALUATE_ENTRY_FUNCTION
    ):
        raise ExecutionPathReconciliationInvalidError(
            f"{entry_module} defines no top-level def {EVALUATE_ENTRY_FUNCTION}"
        )

    resolved: set[str] = set()
    pending: list[tuple[str, Path]] = [(entry_module, entry_path)]
    while pending:
        name, path = pending.pop()
        if name in resolved:
            continue
        resolved.add(name)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Import, ast.ImportFrom)):
                continue
            for target in _import_targets(node, name):
                is_first_party = target == _FIRST_PARTY_PACKAGE or target.startswith(
                    f"{_FIRST_PARTY_PACKAGE}."
                )
                if not is_first_party or target in resolved:
                    continue
                child_path = _module_file(target, source_root=source_root)
                if child_path is not None:
                    pending.append((target, child_path))

    with_parents: set[str] = set()
    for module in resolved:
        module_parts = module.split(".")
        for end in range(1, len(module_parts) + 1):
            with_parents.add(".".join(module_parts[:end]))

    return tuple(sorted(with_parents))


def closure_repository_paths(
    modules: tuple[str, ...], *, source_root: Path, repository_root: Path
) -> tuple[str, ...]:
    """Each module's resolved source file, expressed as a repository-relative posix path,
    sorted."""
    paths: list[str] = []
    for module in modules:
        module_path = _module_file(module, source_root=source_root)
        if module_path is None:
            continue
        relative = module_path.resolve().relative_to(repository_root.resolve())
        paths.append(relative.as_posix())
    return tuple(sorted(paths))


def forbidden_closure_reach(modules: tuple[str, ...]) -> tuple[str, ...]:
    """The sorted subset of `modules` equal to, or nested under, any `FORBIDDEN_CLOSURE_PREFIXES`
    entry."""
    hits = {
        module
        for module in modules
        for prefix in FORBIDDEN_CLOSURE_PREFIXES
        if module == prefix or module.startswith(f"{prefix}.")
    }
    return tuple(sorted(hits))


# ---------------------------------------------------------------------------------------------
# D. Tracked byte identity against the `v2.1` baseline (D17-01).
# ---------------------------------------------------------------------------------------------


def byte_identity_state(baseline: bytes | None, working: bytes | None) -> str:
    if baseline is None:
        return BASELINE_BLOB_ABSENT
    if working is None:
        return WORKING_TREE_FILE_ABSENT
    return BYTE_IDENTICAL if baseline == working else BYTE_DIFFERENT


def compare_tracked_closure_to_baseline(
    paths: tuple[str, ...],
    *,
    repository_root: Path,
    baseline_commit: str = BASELINE_COMMIT,
) -> list[dict]:
    """One row per path, in the given order, comparing the raw bytes committed at
    `<baseline_commit>:<path>` against the raw bytes on disk today. Hashes are `None` where the
    corresponding bytes are absent."""
    rows: list[dict] = []
    for path in paths:
        baseline_bytes = read_blob_bytes_at(baseline_commit, path, repository_root=repository_root)
        working_path = repository_root / path
        working_bytes = working_path.read_bytes() if working_path.is_file() else None

        git_state = path_git_state(path, repository_root=repository_root)
        classification = classify_from_git_state(path, git_state)

        rows.append(
            {
                "path": path,
                "git_classification": classification["classification"],
                "baseline_commit": baseline_commit,
                "baseline_sha256": (
                    hashlib.sha256(baseline_bytes).hexdigest()
                    if baseline_bytes is not None
                    else None
                ),
                "working_tree_sha256": (
                    hashlib.sha256(working_bytes).hexdigest()
                    if working_bytes is not None
                    else None
                ),
                "state": byte_identity_state(baseline_bytes, working_bytes),
            }
        )
    return rows


# ---------------------------------------------------------------------------------------------
# E. CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """`--write-manifest` and `--manifest-check` are mutually exclusive and one is required.
    Reproduction command (never a bare `python`, T-1-28):
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation`."""
    parser = argparse.ArgumentParser(
        description=(
            "Write or check the Phase 17 evaluator-code manifest "
            "(generated/demo/demo_0_evaluator_code_manifest.json)."
        )
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--write-manifest",
        action="store_true",
        help="Build and write the manifest once. Refuses if it already exists.",
    )
    group.add_argument(
        "--manifest-check",
        action="store_true",
        help="Compare the committed manifest against the live tree; prints one JSON line.",
    )
    args = parser.parse_args(argv)

    if args.write_manifest:
        try:
            manifest = build_evaluator_code_manifest(repository_root=_REPOSITORY_ROOT)
            write_evaluator_code_manifest(manifest, output_path=EVALUATOR_CODE_MANIFEST_PATH)
        except EvaluatorCodeManifestRefusedError as exc:
            print(f"EvaluatorCodeManifestRefusedError: {exc}", file=sys.stderr)
            return EXIT_MANIFEST_REFUSED
        print(f"recorded_at_head_commit={manifest['recorded_at_head_commit']}")
        return 0

    try:
        result = check_evaluator_code_manifest(
            manifest_path=EVALUATOR_CODE_MANIFEST_PATH, repository_root=_REPOSITORY_ROOT
        )
    except EvaluatorCodeManifestRefusedError as exc:
        print(f"EvaluatorCodeManifestRefusedError: {exc}", file=sys.stderr)
        return EXIT_MANIFEST_REFUSED

    print(json.dumps(result, sort_keys=True))
    if result["status"] == MANIFEST_CHECK_DIFFERENT:
        return EXIT_MANIFEST_DIFFERENT
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
