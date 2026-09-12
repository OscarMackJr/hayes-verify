"""Reconcile the current `hayes-verify evaluate` execution path (Phase 17, D17-01, D17-02, D17-03,
D17-04, D17-10, D17-16).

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
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation \\
        --divergence-report

`--write-manifest` builds and writes `generated/demo/demo_0_evaluator_code_manifest.json` exactly
once; a second attempt refuses rather than moving the baseline (D17-01's reversibility note: the
manifest's commit point is the only baseline a later re-check can use). `--manifest-check` is the
named D17-03 command: it reads the committed manifest, refuses if that manifest itself is not
tracked and clean, and otherwise compares its recorded paths against the live tree, reporting
`MATCH` only when every recorded path's bytes are unchanged and none was added or removed.
`--divergence-report` is D17-04's named command: it prints `measure_wave2d_publication_
divergence(...)` as one sorted JSON line, which must equal the committed artifact's own
`wave2d_publication_divergence` block when run against the same tree. The default (no-flag) mode
additionally builds `candidate_delta` (D17-10) -- a separately labelled, one-flag candidate pass
that never feeds the published `generic_cli_demo_ready` or `published_gap` -- and
`wave2d_publication_divergence` itself, appending both to the written artifact. Both are listed in
`UNTRACKED_DERIVED_KEYS` and excluded from the reproducibility comparison (D17-03): unrelated Wave
2D working-tree edits must never turn a DEMO-0 test red.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import (
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
)
from hayes_verify.demo0_source_classifier import (
    ACTIVATED,
    CANDIDATE,
    PUBLISHED,
    UNRESOLVED,
    classify_from_git_state,
    eligibility_authority_admission,
)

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
EXIT_RECONCILIATION_REFUSED: Final[int] = 6

# ---------------------------------------------------------------------------------------------
# Section 8 reconciliation constants (Phase 17 plan 17-02, D17-06, D17-08, D17-09, D17-11, D17-12).
# ---------------------------------------------------------------------------------------------

SCHEMA_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "schemas" / "demo0_execution_path_reconciliation.schema.json"
)
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_execution_path_reconciliation.json"
)
# Built from two parts so no single physical line exceeds the project's 100-column limit.
SPEC_PATH: Final[Path] = _REPOSITORY_ROOT / (
    "DEMO-0 Current Authority and Supported-Control Reconciliation " "Specification.md"
)
SPEC_SECTION_8_HEADING: Final[str] = "## 8. Generic CLI Reconciliation"

# The six section 8 bullets, quoted verbatim (without their leading "- " marker), in the order
# the spec declares them. `load_section_8_questions` refuses at build time if the live spec text
# no longer matches this tuple exactly (plain `!=`, no normalisation) -- T-17-16.
SPEC_SECTION_8_QUESTIONS: Final[tuple[tuple[str, str], ...]] = (
    ("Q1", "control-specific evaluator-registry bindings;"),
    ("Q2", "bootstrap evaluator behavior;"),
    ("Q3", "real evidence acquisition;"),
    ("Q4", "fixture/synthetic evidence;"),
    ("Q5", "incomplete repository collection;"),
    ("Q6", "current EMS applicability."),
)

# D17-06's closed answer vocabulary.
ANSWER_VALUES: Final[tuple[str, ...]] = ("YES", "NO", "PARTIAL")

# D17-12's demo-ready polarity: `generic_cli_demo_ready` is true only when every answer equals
# its entry here.
DEMO_READY_ANSWERS: Final[dict[str, str]] = {
    "Q1": "YES",
    "Q2": "NO",
    "Q3": "YES",
    "Q4": "NO",
    "Q5": "NO",
    "Q6": "YES",
}

CITATION_KINDS: Final[tuple[str, ...]] = ("test", "source_line")
TEST_CITATION_PATTERN: Final[str] = r"^tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+$"
SOURCE_LINE_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./-]+:[0-9]+(-[0-9]+)?$"

# Spec section 7's ten demo-eligibility conditions (numbered "1".."10"), and where they are
# quoted from.
SECTION_7_CONDITION_KEYS: Final[tuple[str, ...]] = tuple(str(n) for n in range(1, 11))
SECTION_7_SOURCE: Final[dict[str, str]] = {
    "path": SPEC_PATH.name,
    "lines": "158-171",
}

# D17-11's minimum published gap: GAP-PUB first (when evaluator code is not admitted as
# published), then one GAP-Qn per non-demo-ready answer in Q order. Each item names only what is
# absent -- no code, no plan, no effort sizing.
GAP_ITEM_TEMPLATES: Final[dict[str, dict[str, object]]] = {
    "GAP-PUB": {
        "absent_capability": (
            "published evaluator code: the evaluator registry module and every evaluator "
            "family module are uncommitted on this branch"
        ),
        "flips_questions": ("Q1",),
        "requires_with": ("GAP-Q1",),
        "section_7_conditions": ("5",),
    },
    "GAP-Q1": {
        "absent_capability": (
            "a binding from the evaluate path to control-specific evaluator-registry dispatch"
        ),
        "flips_questions": ("Q1",),
        "requires_with": (),
        "section_7_conditions": ("4", "5"),
    },
    "GAP-Q2": {
        "absent_capability": (
            "control-specific evaluation in place of the bootstrap evaluator's fixed "
            "BLOCKED result"
        ),
        "flips_questions": ("Q2",),
        "requires_with": (),
        "section_7_conditions": ("5", "10"),
    },
    "GAP-Q3": {
        "absent_capability": "revision-pinned, target-identity-bound evidence acquisition",
        "flips_questions": ("Q3",),
        "requires_with": (),
        "section_7_conditions": ("4", "8"),
    },
    "GAP-Q4": {
        "absent_capability": (
            "evidence acquired from the target rather than from fixture or synthetic sources"
        ),
        "flips_questions": ("Q4",),
        "requires_with": (),
        "section_7_conditions": ("4", "8"),
    },
    "GAP-Q5": {
        "absent_capability": (
            "repository collection covering the evidence each supported control requires"
        ),
        "flips_questions": ("Q5",),
        "requires_with": (),
        "section_7_conditions": ("3", "4"),
    },
    "GAP-Q6": {
        "absent_capability": (
            "applicability bound to current EMS authority, with the request digests checked"
        ),
        "flips_questions": ("Q6",),
        "requires_with": (),
        "section_7_conditions": ("1", "2"),
    },
}

# Which facts' citations each answer predicate unions (declared, not introspected -- a predicate
# always reads these facts up front before branching, so this is a complete list, not merely the
# facts a short-circuiting branch happened to touch).
ANSWER_CITED_FACTS: Final[dict[str, tuple[str, ...]]] = {
    "Q1": ("closure_forbidden_reach", "evaluator_code_admitted"),
    "Q2": ("evaluator_fixed_result", "closure_forbidden_reach"),
    "Q3": (
        "collector_reads_file_bytes",
        "collector_revision_bound",
        "collector_location_from_target_identity",
    ),
    "Q4": ("fixture_references", "collector_location_from_target_identity"),
    "Q5": ("collector_enumerates_directories",),
    "Q6": ("closure_reads_ems_authority", "digest_fields_read_by_closure", "request_digest_fields"),
}

# The Task 2 named test each answer cites, per D17-06's "at least one citation" requirement.
ANSWER_TEST_CITATIONS: Final[dict[str, str]] = {
    "Q1": "test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots",
    "Q2": "test_a_registry_supported_control_still_reaches_the_bootstrap_evaluator",
    "Q3": "test_each_answer_agrees_with_its_evidence",
    "Q4": "test_each_answer_agrees_with_its_evidence",
    "Q5": "test_each_answer_agrees_with_its_evidence",
    "Q6": "test_each_answer_agrees_with_its_evidence",
}

# ---------------------------------------------------------------------------------------------
# M. Candidate delta (D17-10) and Wave 2D publication divergence (D17-04) constants (Phase 17
# plan 17-03). Neither block below is ever read by the published derivation above -- both are
# computed strictly after it and appended to the artifact as separately labelled,
# untracked-derived blocks (D17-03).
# ---------------------------------------------------------------------------------------------

# D17-10's one-flag mode split, mirroring `demo0_control_support_matrix`'s
# `PUBLISHED_AUTHORITY_MODE` / `CANDIDATE_SHADOW_MODE`. `_admits_evaluator_code` is the only place
# either mode changes admission.
PUBLISHED_GAP_MODE: Final[str] = "PUBLISHED_GAP"
CANDIDATE_DELTA_MODE: Final[str] = "CANDIDATE_DELTA"
RECONCILIATION_MODES: Final[frozenset[str]] = frozenset({PUBLISHED_GAP_MODE, CANDIDATE_DELTA_MODE})

# D17-04's three Wave 2D commits that published the evaluator registry and family modules,
# measured full SHAs (never the short forms), in publication order.
WAVE2D_PUBLICATION_COMMITS: Final[tuple[tuple[str, str], ...]] = (
    ("v1.8", "4c1f29a26eaa2f0da70d483cac4512364ae87efc"),
    ("v1.9", "bb70cc1bdb8a5e840684f4583fc51c8844c79599"),
    ("v1.10", "ced4a65f79a36bc6d1c7986d856cee8d70793823"),
)

# The four per-file, per-commit divergence states (D17-04). An absent commit blob is always
# ABSENT_AT_COMMIT, never PUBLICATION_DIFFERENT -- the measurement must never collapse an absent
# file into a difference.
PUBLICATION_IDENTICAL: Final[str] = "PUBLICATION_IDENTICAL"
PUBLICATION_DIFFERENT: Final[str] = "PUBLICATION_DIFFERENT"
ABSENT_AT_COMMIT: Final[str] = "ABSENT_AT_COMMIT"
ABSENT_ON_DISK: Final[str] = "ABSENT_ON_DISK"

# D17-03: the two untracked-derived top-level artifact keys the reproducibility comparison
# excludes, alongside `hayes_verify_commit` -- unrelated Wave 2D working-tree edits must never
# turn a DEMO-0 test red.
UNTRACKED_DERIVED_KEYS: Final[tuple[str, ...]] = (
    "candidate_delta",
    "wave2d_publication_divergence",
)


class ExecutionPathReconciliationInvalidError(ValueError):
    """Raised when the `evaluate` entry point or its closure cannot be resolved as declared."""


class ExecutionPathReconciliationRefusedError(ValueError):
    """Raised when the section 8 spec text cannot be read or no longer matches verbatim."""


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
# F. Spec section 8 quotation (D17-06, T-17-16).
# ---------------------------------------------------------------------------------------------


def load_section_8_questions(spec_path: Path) -> dict:
    """Reads `spec_path`'s bytes, decodes UTF-8, and finds the section 8 heading plus its first
    six "- " bullets. Refuses -- never rounds a mismatch up to a match -- when the file is
    absent, the heading is missing, or a bullet text is not exactly equal (plain `!=`, no
    normalisation) to `SPEC_SECTION_8_QUESTIONS`."""
    if not spec_path.is_file():
        raise ExecutionPathReconciliationRefusedError(f"spec file not found at {spec_path}")

    data = spec_path.read_bytes()
    text = data.decode("utf-8")
    lines = text.splitlines()

    heading_index = None
    for index, line in enumerate(lines):
        if line.strip() == SPEC_SECTION_8_HEADING:
            heading_index = index
            break
    if heading_index is None:
        raise ExecutionPathReconciliationRefusedError(
            f"section 8 heading {SPEC_SECTION_8_HEADING!r} not found in {spec_path}"
        )

    bullets: list[tuple[int, str]] = []
    index = heading_index + 1
    while index < len(lines) and len(bullets) < len(SPEC_SECTION_8_QUESTIONS):
        stripped = lines[index].strip()
        if stripped.startswith("- "):
            bullets.append((index + 1, stripped[2:]))
        index += 1

    if len(bullets) != len(SPEC_SECTION_8_QUESTIONS):
        raise ExecutionPathReconciliationRefusedError(
            f"expected {len(SPEC_SECTION_8_QUESTIONS)} section 8 bullets after the heading, "
            f"found {len(bullets)} in {spec_path}"
        )

    for (question_id, expected_text), (_, actual_text) in zip(SPEC_SECTION_8_QUESTIONS, bullets):
        if actual_text != expected_text:
            raise ExecutionPathReconciliationRefusedError(
                f"section 8 bullet for {question_id} does not match verbatim: "
                f"{actual_text!r} != {expected_text!r}"
            )

    return {
        "path": spec_path.name,
        "sha256": hashlib.sha256(data).hexdigest(),
        "heading_line": heading_index + 1,
        "bullet_lines": [line_number for line_number, _ in bullets],
    }


# ---------------------------------------------------------------------------------------------
# G. AST-derived execution-path facts (D17-06, D17-07, D17-08). None of these is ever typed as
# a literal answer -- every value is read from the tracked closure's own bytes.
# ---------------------------------------------------------------------------------------------


def _line_ref(path: str, lines: list[int]) -> str:
    """A single `path:line` or `path:start-end` citation ref from one or more line numbers."""
    if not lines:
        raise ValueError(f"no lines to cite for {path}")
    low, high = min(lines), max(lines)
    return f"{path}:{low}" if low == high else f"{path}:{low}-{high}"


def _dedup_citations(citations: list[dict]) -> list[dict]:
    """First-seen-order de-duplication of `{kind, ref}` citation dicts."""
    seen: set[tuple[str, str]] = set()
    result: list[dict] = []
    for citation in citations:
        marker = (citation["kind"], citation["ref"])
        if marker not in seen:
            seen.add(marker)
            result.append(dict(citation))
    return result


def _collect_binop_string_segments(node: ast.AST, out: list[str]) -> None:
    """Recurses a `Path`-division `BinOp` chain (e.g. `repo / "a" / "b"`), collecting each
    string-constant operand in source order. Never collects the leading `Name` operand."""
    if isinstance(node, ast.BinOp):
        _collect_binop_string_segments(node.left, out)
        _collect_binop_string_segments(node.right, out)
    elif isinstance(node, ast.Constant) and isinstance(node.value, str):
        out.append(node.value)


def _closure_forbidden_reach_fact(*, repository_root: Path) -> dict:
    source_root = repository_root / "src"
    closure = derive_first_party_closure(EVALUATE_ENTRY_MODULE, source_root=source_root)
    reach = forbidden_closure_reach(closure)

    cli_path = repository_root / "src" / "hayes_verify" / "cli.py"
    tree = ast.parse(cli_path.read_text(encoding="utf-8"), filename=str(cli_path))
    first_party_import_lines = sorted(
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
        and node.module
        and node.module.startswith(_FIRST_PARTY_PACKAGE)
    )
    cli_ref = _line_ref("src/hayes_verify/cli.py", first_party_import_lines)
    citations = [
        {"kind": "source_line", "ref": cli_ref},
        {
            "kind": "test",
            "ref": (
                "tests/test_demo0_execution_path_reconciliation.py::"
                "test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots"
            ),
        },
    ]
    return {"value": list(reach), "citations": citations}


def _admits_evaluator_code(classification: str, *, source_path: str, mode: str) -> bool:
    """The one place a reconciliation mode changes admission (D17-10, mirroring
    `demo0_control_support_matrix._admits`). `PUBLISHED_GAP_MODE` routes through
    `eligibility_authority_admission` unchanged (`PUBLISHED` or `ACTIVATED` only);
    `CANDIDATE_DELTA_MODE` additionally admits `CANDIDATE`. `UNRESOLVED` is refused in both modes.
    A `mode` outside `RECONCILIATION_MODES` raises `ValueError` rather than silently falling
    through to either arm."""
    if mode not in RECONCILIATION_MODES:
        raise ValueError(f"unknown reconciliation mode: {mode!r}")
    if mode == PUBLISHED_GAP_MODE:
        return bool(
            eligibility_authority_admission(classification, source_path=source_path)["admitted"]
        )
    return classification in (PUBLISHED, ACTIVATED, CANDIDATE)


def _evaluator_code_admitted_fact(
    *, repository_root: Path, mode: str = PUBLISHED_GAP_MODE
) -> dict:
    registry_classification: str | None = None
    registry_admitted = False
    registry_path = repository_root / EVALUATOR_REGISTRY_MODULE_PATH
    if registry_path.is_file():
        state = path_git_state(EVALUATOR_REGISTRY_MODULE_PATH, repository_root=repository_root)
        classified = classify_from_git_state(EVALUATOR_REGISTRY_MODULE_PATH, state)
        registry_classification = classified["classification"]
        registry_admitted = _admits_evaluator_code(
            registry_classification, source_path=EVALUATOR_REGISTRY_MODULE_PATH, mode=mode
        )

    families_dir = repository_root / EVALUATOR_FAMILIES_DIR
    family_paths: list[str] = []
    if families_dir.is_dir():
        family_paths = sorted(
            f"{EVALUATOR_FAMILIES_DIR}/{entry.name}"
            for entry in families_dir.iterdir()
            if entry.is_file() and entry.suffix == ".py"
        )
    admitted_family_count = 0
    for rel_path in family_paths:
        state = path_git_state(rel_path, repository_root=repository_root)
        classified = classify_from_git_state(rel_path, state)
        if _admits_evaluator_code(classified["classification"], source_path=rel_path, mode=mode):
            admitted_family_count += 1

    admitted = (
        registry_path.is_file()
        and registry_admitted
        and bool(family_paths)
        and admitted_family_count == len(family_paths)
    )
    value = {
        "admitted": admitted,
        "registry_module_classification": registry_classification,
        "tracked_family_module_count": admitted_family_count,
    }
    citations = [
        {
            "kind": "test",
            "ref": (
                "tests/test_demo0_execution_path_reconciliation.py::"
                "test_the_published_gap_starts_with_uncommitted_evaluator_code"
            ),
        }
    ]
    return {"value": value, "citations": citations}


def _evaluator_fixed_result_fact(*, repository_root: Path) -> dict:
    path = repository_root / "src" / "hayes_verify" / "evaluators.py"
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    tree = ast.parse(text, filename=str(path))
    func = next(
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "evaluate_request"
    )

    state_node: ast.AST | None = None
    rationale_node: ast.AST | None = None
    for node in ast.walk(func):
        if isinstance(node, ast.Return) and isinstance(node.value, ast.Dict):
            for key_node, value_node in zip(node.value.keys, node.value.values):
                if isinstance(key_node, ast.Constant) and key_node.value == "evaluation_state":
                    state_node = value_node
                if isinstance(key_node, ast.Constant) and key_node.value == "rationale":
                    rationale_node = value_node

    evaluation_state = state_node.value if isinstance(state_node, ast.Constant) else None
    rationale_value = rationale_node.value if isinstance(rationale_node, ast.Constant) else None
    rationale_starts_with_bootstrap = bool(
        isinstance(rationale_value, str) and rationale_value.startswith("Bootstrap evaluator")
    )

    branches_on_request_field = False
    for node in ast.walk(func):
        if isinstance(node, (ast.If, ast.IfExp, ast.Compare, ast.Match)):
            for sub in ast.walk(node):
                if (
                    isinstance(sub, ast.Subscript)
                    and isinstance(sub.value, ast.Name)
                    and sub.value.id == "request"
                ):
                    branches_on_request_field = True

    comment_line = func.lineno
    span_end = func.end_lineno or func.lineno
    for offset in range(func.lineno - 1, span_end):
        if "Bootstrap evaluator" in lines[offset]:
            comment_line = offset + 1
            break

    citations = [{"kind": "source_line", "ref": f"src/hayes_verify/evaluators.py:{comment_line}"}]
    if isinstance(state_node, ast.Constant):
        state_ref = f"src/hayes_verify/evaluators.py:{state_node.lineno}"
        citations.append({"kind": "source_line", "ref": state_ref})
    if isinstance(rationale_node, ast.Constant):
        rationale_end = rationale_node.end_lineno or rationale_node.lineno
        rationale_lines = list(range(rationale_node.lineno, rationale_end + 1))
        rationale_ref = _line_ref("src/hayes_verify/evaluators.py", rationale_lines)
        citations.append({"kind": "source_line", "ref": rationale_ref})

    value = {
        "evaluation_state": evaluation_state,
        "rationale_starts_with_bootstrap": rationale_starts_with_bootstrap,
        "branches_on_request_field": branches_on_request_field,
    }
    return {"value": value, "citations": citations}


def _collector_raw_facts(*, repository_root: Path) -> dict:
    path = repository_root / "src" / "hayes_verify" / "collectors.py"
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(path))
    func = next(
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "collect_repository_evidence"
    )

    location_key: str | None = None
    location_line: int | None = None
    for node in ast.walk(func):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "Path"
            and node.args
            and isinstance(node.args[0], ast.Subscript)
        ):
            subscript = node.args[0]
            if (
                isinstance(subscript.value, ast.Name)
                and subscript.value.id == "request"
                and isinstance(subscript.slice, ast.Constant)
            ):
                location_key = subscript.slice.value
                location_line = node.lineno
                break

    candidate_paths: list[str] = []
    candidate_list_line: int | None = None
    for node in ast.walk(func):
        if isinstance(node, ast.For) and isinstance(node.iter, ast.List):
            candidate_list_line = node.iter.lineno
            for element in node.iter.elts:
                segments: list[str] = []
                _collect_binop_string_segments(element, segments)
                candidate_paths.append("/".join(segments))
            break

    read_bytes_line: int | None = None
    for node in ast.walk(func):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "read_bytes"
        ):
            read_bytes_line = node.lineno
            break

    enumeration_attrs = {"rglob", "glob", "iterdir", "walk", "scandir", "listdir"}
    enumerates_directories = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in enumeration_attrs
        for node in ast.walk(func)
    )

    request_keys_read: set[str] = set()
    for node in ast.walk(func):
        if (
            isinstance(node, ast.Subscript)
            and isinstance(node.value, ast.Name)
            and node.value.id == "request"
            and isinstance(node.slice, ast.Constant)
            and isinstance(node.slice.value, str)
        ):
            request_keys_read.add(node.slice.value)

    revision_marker = re.compile(r"(?i)commit|revision|ref|sha")
    revision_bound = any(revision_marker.search(key) for key in request_keys_read)
    location_from_target_identity = location_key == "target_id"

    return {
        "func_lineno": func.lineno,
        "location_key": location_key,
        "location_line": location_line,
        "candidate_paths": candidate_paths,
        "candidate_list_line": candidate_list_line,
        "read_bytes_line": read_bytes_line,
        "enumerates_directories": enumerates_directories,
        "revision_bound": revision_bound,
        "location_from_target_identity": location_from_target_identity,
    }


def _fixture_references_fact(*, repository_root: Path, location_line: int | None) -> dict:
    pattern = re.compile(r"(?i)fixture|synthetic")
    hits: set[str] = set()
    for rel_path in EVALUATE_CLOSURE_PATHS:
        source_path = repository_root / rel_path
        if not source_path.is_file():
            continue
        tree = ast.parse(source_path.read_text(encoding="utf-8"), filename=str(source_path))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and pattern.search(node.value)
            ):
                hits.add(node.value)
    citations = [{"kind": "source_line", "ref": f"src/hayes_verify/collectors.py:{location_line}"}]
    return {"value": sorted(hits), "citations": citations}


def _applicability_gate_raw(*, repository_root: Path) -> tuple[str | None, int | None]:
    path = repository_root / "src" / "hayes_verify" / "orchestration.py"
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare) and isinstance(node.left, ast.Subscript):
            subscript = node.left
            if (
                isinstance(subscript.value, ast.Name)
                and subscript.value.id == "request"
                and isinstance(subscript.slice, ast.Constant)
            ):
                for comparator in node.comparators:
                    if isinstance(comparator, ast.Constant) and comparator.value == "APPLICABLE":
                        return subscript.slice.value, node.lineno
    return None, None


def _applicability_gate_fact(request_key: str | None, gate_line: int | None) -> dict:
    value = {
        "request_key": request_key,
        "required_value": "APPLICABLE",
        "decision_source": "caller-supplied request field",
    }
    citations = [{"kind": "source_line", "ref": f"src/hayes_verify/orchestration.py:{gate_line}"}]
    return {"value": value, "citations": citations}


def _closure_reads_ems_authority_fact(*, repository_root: Path, gate_line: int | None) -> dict:
    markers = ("registry/", "../ems", "applicability_authority")
    hits = False
    for rel_path in EVALUATE_CLOSURE_PATHS:
        source_path = repository_root / rel_path
        if not source_path.is_file():
            continue
        tree = ast.parse(source_path.read_text(encoding="utf-8"), filename=str(source_path))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and any(marker in node.value for marker in markers)
            ):
                hits = True
    citations = [{"kind": "source_line", "ref": f"src/hayes_verify/orchestration.py:{gate_line}"}]
    return {"value": hits, "citations": citations}


def _request_digest_fields_fact(*, repository_root: Path) -> dict:
    schema_relative = "contracts/schemas/wave2d_evaluation_request.schema.json"
    schema_path = repository_root / schema_relative
    text = schema_path.read_text(encoding="utf-8")
    schema = json.loads(text)
    properties = schema.get("properties", {})
    digest_fields = sorted(name for name in properties if name.endswith("_sha256"))
    lines = text.splitlines()

    citations: list[dict] = []
    for field in digest_fields:
        marker = f'"{field}"'
        line_number = next((idx + 1 for idx, line in enumerate(lines) if marker in line), None)
        if line_number is not None:
            citations.append({"kind": "source_line", "ref": f"{schema_relative}:{line_number}"})
    return {"value": digest_fields, "citations": citations}


def _digest_fields_read_by_closure_fact(
    *, repository_root: Path, digest_fields: list[str], citations: list[dict]
) -> dict:
    read_fields: set[str] = set()
    for rel_path in EVALUATE_CLOSURE_PATHS:
        source_path = repository_root / rel_path
        if not source_path.is_file():
            continue
        tree = ast.parse(source_path.read_text(encoding="utf-8"), filename=str(source_path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and node.value in digest_fields:
                read_fields.add(node.value)
    return {"value": sorted(read_fields), "citations": list(citations)}


def extract_execution_path_facts(*, repository_root: Path, mode: str = PUBLISHED_GAP_MODE) -> dict:
    """Parses every tracked closure file's bytes with `ast` and returns, in this declared
    order, `{name: {"value", "citations"}}`. Every citation's line numbers come from AST
    `lineno`/`end_lineno`, or, for the bootstrap comment, from a text search inside the
    function's own span. None of these facts is ever typed as a literal answer.

    `mode` (D17-10) is read only by `evaluator_code_admitted`, via `_admits_evaluator_code` --
    nothing else in this function's return value changes with it."""
    closure_reach = _closure_forbidden_reach_fact(repository_root=repository_root)
    evaluator_code_admitted = _evaluator_code_admitted_fact(
        repository_root=repository_root, mode=mode
    )
    evaluator_fixed_result = _evaluator_fixed_result_fact(repository_root=repository_root)

    collector_raw = _collector_raw_facts(repository_root=repository_root)
    collectors_ref = "src/hayes_verify/collectors.py"
    collector_reads_file_bytes = {
        "value": collector_raw["read_bytes_line"] is not None,
        "citations": [
            {"kind": "source_line", "ref": f"{collectors_ref}:{collector_raw['read_bytes_line']}"}
        ],
    }
    collector_candidate_paths = {
        "value": collector_raw["candidate_paths"],
        "citations": [
            {
                "kind": "source_line",
                "ref": f"{collectors_ref}:{collector_raw['candidate_list_line']}",
            }
        ],
    }
    collector_enumerates_directories = {
        "value": collector_raw["enumerates_directories"],
        "citations": [
            {"kind": "source_line", "ref": f"{collectors_ref}:{collector_raw['func_lineno']}"}
        ],
    }
    collector_location_key = {
        "value": collector_raw["location_key"],
        "citations": [
            {"kind": "source_line", "ref": f"{collectors_ref}:{collector_raw['location_line']}"}
        ],
    }
    collector_revision_bound = {
        "value": collector_raw["revision_bound"],
        "citations": [
            {"kind": "source_line", "ref": f"{collectors_ref}:{collector_raw['location_line']}"}
        ],
    }
    collector_location_from_target_identity = {
        "value": collector_raw["location_from_target_identity"],
        "citations": [
            {"kind": "source_line", "ref": f"{collectors_ref}:{collector_raw['location_line']}"}
        ],
    }

    fixture_references = _fixture_references_fact(
        repository_root=repository_root, location_line=collector_raw["location_line"]
    )

    request_key, gate_line = _applicability_gate_raw(repository_root=repository_root)
    applicability_gate = _applicability_gate_fact(request_key, gate_line)
    closure_reads_ems_authority = _closure_reads_ems_authority_fact(
        repository_root=repository_root, gate_line=gate_line
    )

    request_digest_fields = _request_digest_fields_fact(repository_root=repository_root)
    digest_fields_read_by_closure = _digest_fields_read_by_closure_fact(
        repository_root=repository_root,
        digest_fields=request_digest_fields["value"],
        citations=request_digest_fields["citations"],
    )

    return {
        "closure_forbidden_reach": closure_reach,
        "evaluator_code_admitted": evaluator_code_admitted,
        "evaluator_fixed_result": evaluator_fixed_result,
        "collector_reads_file_bytes": collector_reads_file_bytes,
        "collector_candidate_paths": collector_candidate_paths,
        "collector_enumerates_directories": collector_enumerates_directories,
        "collector_location_key": collector_location_key,
        "collector_revision_bound": collector_revision_bound,
        "collector_location_from_target_identity": collector_location_from_target_identity,
        "fixture_references": fixture_references,
        "applicability_gate": applicability_gate,
        "closure_reads_ems_authority": closure_reads_ems_authority,
        "request_digest_fields": request_digest_fields,
        "digest_fields_read_by_closure": digest_fields_read_by_closure,
    }


# ---------------------------------------------------------------------------------------------
# H. The six section 8 answers (D17-06, D17-08). Each private predicate returns
# `(answer, shortfall)`; `ANSWER_PREDICATES` maps Q1..Q6 to them.
# ---------------------------------------------------------------------------------------------


def _answer_q1(facts: dict) -> tuple[str, str]:
    reach = facts["closure_forbidden_reach"]["value"]
    admitted = facts["evaluator_code_admitted"]["value"]["admitted"]
    if not reach:
        return (
            "NO",
            (
                "the closure never imports the evaluator registry or any evaluator family "
                "module, so no control-specific evaluator-registry binding exists on this path"
            ),
        )
    if admitted:
        return "YES", "the closure reaches published, control-specific evaluator-registry code"
    return (
        "PARTIAL",
        (
            "the closure reaches evaluator registry or family code, but that code is not "
            "admitted as published authority, so no binding is authoritative"
        ),
    )


def _answer_q2(facts: dict) -> tuple[str, str]:
    fixed = facts["evaluator_fixed_result"]["value"]
    is_bootstrap = (
        fixed["evaluation_state"] == "BLOCKED"
        and fixed["rationale_starts_with_bootstrap"]
        and not fixed["branches_on_request_field"]
    )
    reach_empty = not facts["closure_forbidden_reach"]["value"]
    if is_bootstrap and reach_empty:
        return (
            "YES",
            (
                "the bootstrap evaluator's fixed BLOCKED result and rationale still govern "
                "every request, with no control-specific evaluation replacing it"
            ),
        )
    if is_bootstrap:
        return (
            "PARTIAL",
            (
                "the bootstrap evaluator still governs the result, though the closure also "
                "reaches control-specific evaluator code"
            ),
        )
    return "NO", "the evaluator no longer returns the bootstrap's fixed BLOCKED result"


def _answer_q3(facts: dict) -> tuple[str, str]:
    reads_bytes = facts["collector_reads_file_bytes"]["value"]
    revision_bound = facts["collector_revision_bound"]["value"]
    from_target_identity = facts["collector_location_from_target_identity"]["value"]
    if not reads_bytes:
        return "NO", "the collector never reads repository bytes at all"
    if revision_bound and from_target_identity:
        return "YES", "the collector reads real bytes, revision-pinned and target-identity-bound"
    return (
        "PARTIAL",
        (
            "reads real local bytes, but from 2 fixed candidate paths, with no revision pin "
            "and no target identity binding"
        ),
    )


def _answer_q4(facts: dict) -> tuple[str, str]:
    fixture_refs = facts["fixture_references"]["value"]
    if not fixture_refs:
        return (
            "NO",
            (
                "the collector reads the caller-supplied repository path as-is, with no "
                "fixture or synthetic evidence marker anywhere in the closure"
            ),
        )
    location_is_caller_supplied = not facts["collector_location_from_target_identity"]["value"]
    if location_is_caller_supplied:
        return (
            "PARTIAL",
            (
                "fixture or synthetic evidence markers are present in the closure source, "
                "and the collection location remains caller-supplied rather than "
                "target-identity-bound"
            ),
        )
    return (
        "YES",
        (
            "fixture or synthetic evidence markers are present, and the collection "
            "location is target-identity-bound"
        ),
    )


def _answer_q5(facts: dict) -> tuple[str, str]:
    enumerates = facts["collector_enumerates_directories"]["value"]
    if enumerates:
        return (
            "NO",
            (
                "the collector enumerates directory contents rather than reading a fixed, "
                "short candidate list"
            ),
        )
    return (
        "YES",
        (
            "repository collection is limited to exactly two fixed candidate paths "
            "(README.md and .github/workflows), with no broader enumeration of "
            "repository contents"
        ),
    )


def _answer_q6(facts: dict) -> tuple[str, str]:
    reads_authority = facts["closure_reads_ems_authority"]["value"]
    digest_read = tuple(facts["digest_fields_read_by_closure"]["value"])
    digest_required = tuple(facts["request_digest_fields"]["value"])
    all_digest_read = bool(digest_required) and digest_read == digest_required
    holds = sum(1 for flag in (reads_authority, all_digest_read) if flag)
    if holds == 2:
        return "YES", "the closure reads current EMS authority and every request digest field"
    if holds == 1:
        return (
            "PARTIAL",
            (
                "the closure satisfies only one of reading EMS authority or the request "
                "digest fields"
            ),
        )
    return (
        "NO",
        (
            "applicability is decided from a caller-supplied request field with no "
            "verification against EMS authority, and neither *_sha256 digest field is "
            "read by the closure"
        ),
    )


ANSWER_PREDICATES: Final[dict[str, object]] = {
    "Q1": _answer_q1,
    "Q2": _answer_q2,
    "Q3": _answer_q3,
    "Q4": _answer_q4,
    "Q5": _answer_q5,
    "Q6": _answer_q6,
}


def derive_answers(facts: dict) -> list[dict]:
    """Returns, in Q order, one dict per section 8 question: `question_id`, `spec_text`,
    `answer`, `demo_ready_value`, `demo_ready`, `citations`, `shortfall`. Citations are the
    union of the facts each predicate reads (`ANSWER_CITED_FACTS`), deduplicated in
    first-seen order, plus the question's own named test (`ANSWER_TEST_CITATIONS`)."""
    spec_texts = dict(SPEC_SECTION_8_QUESTIONS)
    answers: list[dict] = []
    for question_id, _ in SPEC_SECTION_8_QUESTIONS:
        predicate = ANSWER_PREDICATES[question_id]
        answer_value, branch_shortfall = predicate(facts)
        demo_ready_value = DEMO_READY_ANSWERS[question_id]
        demo_ready = answer_value == demo_ready_value

        citations: list[dict] = []
        for fact_key in ANSWER_CITED_FACTS[question_id]:
            citations.extend(facts[fact_key]["citations"])
        citations.append(
            {
                "kind": "test",
                "ref": (
                    "tests/test_demo0_execution_path_reconciliation.py::"
                    f"{ANSWER_TEST_CITATIONS[question_id]}"
                ),
            }
        )

        answers.append(
            {
                "question_id": question_id,
                "spec_text": spec_texts[question_id],
                "answer": answer_value,
                "demo_ready_value": demo_ready_value,
                "demo_ready": demo_ready,
                "citations": _dedup_citations(citations),
                "shortfall": None if demo_ready else branch_shortfall,
            }
        )
    return answers


# ---------------------------------------------------------------------------------------------
# I. The derived conclusion and the minimum published gap (D17-10, D17-11, D17-12).
# ---------------------------------------------------------------------------------------------


def derive_generic_cli_demo_ready(answers: list[dict]) -> bool:
    """True iff all six question ids are present and each answer equals
    `DEMO_READY_ANSWERS[id]`. Never written as a literal anywhere else in this module."""
    by_id = {answer["question_id"]: answer for answer in answers}
    ids = [question_id for question_id, _ in SPEC_SECTION_8_QUESTIONS]
    if set(by_id) != set(ids):
        return False
    return all(by_id[qid]["answer"] == DEMO_READY_ANSWERS[qid] for qid in ids)


def derive_gap_items(answers: list[dict], *, evaluator_code_admitted: bool) -> list[dict]:
    """GAP-PUB first when `evaluator_code_admitted` is false, then one GAP-Qn per answer whose
    `demo_ready` is false, in Q order. GAP-PUB's citations come from the Q1 answer's own
    citations, which always include `evaluator_code_admitted`'s (Q1's predicate reads that fact
    unconditionally, per `ANSWER_CITED_FACTS`)."""
    by_id = {answer["question_id"]: answer for answer in answers}
    items: list[dict] = []

    if not evaluator_code_admitted:
        template = GAP_ITEM_TEMPLATES["GAP-PUB"]
        items.append(
            {
                "gap_id": "GAP-PUB",
                "absent_capability": template["absent_capability"],
                "flips_questions": list(template["flips_questions"]),
                "requires_with": list(template["requires_with"]),
                "section_7_conditions": list(template["section_7_conditions"]),
                "citations": list(by_id["Q1"]["citations"]),
            }
        )

    for question_id, _ in SPEC_SECTION_8_QUESTIONS:
        answer = by_id[question_id]
        if answer["demo_ready"]:
            continue
        gap_id = f"GAP-{question_id}"
        template = GAP_ITEM_TEMPLATES[gap_id]
        items.append(
            {
                "gap_id": gap_id,
                "absent_capability": template["absent_capability"],
                "flips_questions": list(template["flips_questions"]),
                "requires_with": list(template["requires_with"]),
                "section_7_conditions": list(template["section_7_conditions"]),
                "citations": list(answer["citations"]),
            }
        )
    return items


# ---------------------------------------------------------------------------------------------
# I2. The candidate delta (D17-10) -- one code path, one flag. Runs the same `extract_execution_
# path_facts`, `derive_answers` and `derive_gap_items` a second time, under `CANDIDATE_DELTA_
# MODE` only, and is never read back into the published derivation.
# ---------------------------------------------------------------------------------------------


def build_candidate_delta(*, repository_root: Path, published_gap: list[dict]) -> dict:
    """Answers "if the untracked candidate evaluator code were published, the remaining gap
    would be...": runs the same `extract_execution_path_facts(mode=CANDIDATE_DELTA_MODE)`,
    `derive_answers` and `derive_gap_items` the published pass already used, under the candidate
    flag alone. `published_gap` (already computed by the caller from the published-mode facts) is
    used only to compute `removed_by_publication` -- it is never mutated or read back into the
    published derivation. `feeds_published_conclusion` is always `False`."""
    facts = extract_execution_path_facts(repository_root=repository_root, mode=CANDIDATE_DELTA_MODE)
    answers = derive_answers(facts)
    admitted = facts["evaluator_code_admitted"]["value"]["admitted"]
    remaining_gap = derive_gap_items(answers, evaluator_code_admitted=admitted)

    remaining_ids = {item["gap_id"] for item in remaining_gap}
    removed_by_publication = sorted(
        item["gap_id"] for item in published_gap if item["gap_id"] not in remaining_ids
    )

    return {
        "label": (
            "CANDIDATE_DELTA: if the untracked candidate evaluator code were published, the "
            "remaining gap would be the items below"
        ),
        "mode": CANDIDATE_DELTA_MODE,
        "answers": [
            {"question_id": answer["question_id"], "answer": answer["answer"]}
            for answer in answers
        ],
        "remaining_gap": remaining_gap,
        "removed_by_publication": removed_by_publication,
        "feeds_published_conclusion": False,
    }


# ---------------------------------------------------------------------------------------------
# I3. The Wave 2D publication divergence (D17-04). A named-command finding, not a permanent-test
# invariant (D17-03) -- `compare_against_publications` is pure over already-read bytes;
# `measure_wave2d_publication_divergence` is the only function here that reads git objects or the
# working tree.
# ---------------------------------------------------------------------------------------------


def compare_against_publications(
    on_disk: dict[str, bytes | None], published: dict[str, dict[str, bytes | None]]
) -> list[dict]:
    """Pure. Per path (sorted union of both dicts' keys), returns `{"path", "on_disk":
    "PRESENT"|ABSENT_ON_DISK, "by_commit": [{"label", "commit", "state"}...]}`, with commits in
    `WAVE2D_PUBLICATION_COMMITS` declared order. Per commit: a missing/`None` blob is always
    `ABSENT_AT_COMMIT` (checked first -- never collapsed into `PUBLICATION_DIFFERENT`); otherwise
    a missing/`None` on-disk value is `ABSENT_ON_DISK`; otherwise raw-byte equality decides
    `PUBLICATION_IDENTICAL` vs `PUBLICATION_DIFFERENT`."""
    rows: list[dict] = []
    for path in sorted(set(on_disk) | set(published)):
        on_disk_bytes = on_disk.get(path)
        by_commit: list[dict] = []
        for label, commit in WAVE2D_PUBLICATION_COMMITS:
            commit_bytes = published.get(path, {}).get(label)
            if commit_bytes is None:
                state = ABSENT_AT_COMMIT
            elif on_disk_bytes is None:
                state = ABSENT_ON_DISK
            elif on_disk_bytes == commit_bytes:
                state = PUBLICATION_IDENTICAL
            else:
                state = PUBLICATION_DIFFERENT
            by_commit.append({"label": label, "commit": commit, "state": state})
        rows.append(
            {
                "path": path,
                "on_disk": "PRESENT" if on_disk_bytes is not None else ABSENT_ON_DISK,
                "by_commit": by_commit,
            }
        )
    return rows


def measure_wave2d_publication_divergence(*, repository_root: Path) -> dict:
    """The named D17-04 command's result. Reads the live evaluator-code listing's on-disk bytes
    and `read_blob_bytes_at(commit, path, ...)` for every `(commit, path)` pair, then delegates the
    comparison itself to `compare_against_publications`."""
    paths = _evaluator_code_paths(repository_root=repository_root)

    on_disk: dict[str, bytes | None] = {}
    for path in paths:
        file_path = repository_root / path
        on_disk[path] = file_path.read_bytes() if file_path.is_file() else None

    published: dict[str, dict[str, bytes | None]] = {path: {} for path in paths}
    for label, commit in WAVE2D_PUBLICATION_COMMITS:
        for path in paths:
            published[path][label] = read_blob_bytes_at(
                commit, path, repository_root=repository_root
            )

    files = compare_against_publications(on_disk, published)
    matches_no_publication = sorted(
        row["path"]
        for row in files
        if not any(entry["state"] == PUBLICATION_IDENTICAL for entry in row["by_commit"])
    )

    commits = [{"label": label, "commit": commit} for label, commit in WAVE2D_PUBLICATION_COMMITS]
    return {
        "commits": commits,
        "files": files,
        "matches_no_publication": matches_no_publication,
        "bears_on": (
            "section 8 Q1 (D17-04): the control-specific code on disk is not a published "
            "artifact at any of these commits; recorded as evidence, not as a Wave 2D defect "
            "report"
        ),
        "measurement_basis": (
            "working-tree bytes of untracked files at build time; a named-command finding, "
            "not a permanent-test invariant (D17-03)"
        ),
    }


# ---------------------------------------------------------------------------------------------
# J. The complete artifact (D17-01, D17-07, D17-09).
# ---------------------------------------------------------------------------------------------


def build_execution_path_reconciliation(*, repository_root: Path) -> dict:
    """Builds the full record. Refuses -- via `load_section_8_questions` -- rather than
    proceeding, if the live spec text no longer matches `SPEC_SECTION_8_QUESTIONS` verbatim."""
    source_root = repository_root / "src"
    closure = derive_first_party_closure(EVALUATE_ENTRY_MODULE, source_root=source_root)
    closure_paths = closure_repository_paths(
        closure, source_root=source_root, repository_root=repository_root
    )

    spec_info = load_section_8_questions(SPEC_PATH)
    facts = extract_execution_path_facts(repository_root=repository_root)
    answers = derive_answers(facts)
    generic_cli_demo_ready = derive_generic_cli_demo_ready(answers)
    admitted = facts["evaluator_code_admitted"]["value"]["admitted"]
    published_gap = derive_gap_items(answers, evaluator_code_admitted=admitted)

    head = resolve_head_commit(repository_root=repository_root)
    tracked_rows = compare_tracked_closure_to_baseline(
        EVALUATE_CLOSURE_PATHS, repository_root=repository_root
    )
    manifest_resolved = EVALUATOR_CODE_MANIFEST_PATH.resolve()
    manifest_relative = manifest_resolved.relative_to(repository_root.resolve()).as_posix()

    return {
        "schema_version": SCHEMA_VERSION,
        "hayes_verify_commit": head["commit"],
        "spec_source": {
            "path": spec_info["path"],
            "sha256": spec_info["sha256"],
            "heading_line": spec_info["heading_line"],
            "bullet_lines": spec_info["bullet_lines"],
        },
        "execution_path": {
            "command": "hayes-verify evaluate",
            "entry": "hayes_verify.cli:main",
            "closure_modules": list(closure),
            "closure_paths": list(closure_paths),
            "adjacent_unreached_paths": [
                "src/hayes_verify/evaluator_families",
                "src/hayes_verify/evaluator_registry.py",
                "src/hayes_verify/pilots/orchestration.py",
            ],
            "not_execution_paths": ["hayes-verify validate-request"],
        },
        "tracked_byte_identity": {
            "baseline_tag": BASELINE_TAG,
            "baseline_commit": BASELINE_COMMIT,
            "files": tracked_rows,
        },
        "untracked_evaluator_code": {
            "manifest_path": manifest_relative,
            "pre_milestone_identity": "UNRESOLVED",
            "check_command": (
                "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation "
                "--manifest-check"
            ),
            "claim_scope": (
                "unchanged since the Phase 17 evaluator-code manifest snapshot; identity to "
                "pre-milestone state remains UNRESOLVED (D17-01)"
            ),
        },
        "facts": facts,
        "answers": answers,
        "answer_predicate": {
            "demo_ready_answers": dict(DEMO_READY_ANSWERS),
            "rule": (
                "generic_cli_demo_ready is true only when every answer equals its "
                "demo-ready value"
            ),
        },
        "generic_cli_demo_ready": generic_cli_demo_ready,
        "section_7_source": dict(SECTION_7_SOURCE),
        "published_gap": published_gap,
        "candidate_delta": build_candidate_delta(
            repository_root=repository_root, published_gap=published_gap
        ),
        "wave2d_publication_divergence": measure_wave2d_publication_divergence(
            repository_root=repository_root
        ),
    }


# ---------------------------------------------------------------------------------------------
# K. Semantic self-consistency and the atomic writer (three-guard shape, matching
# `demo0_control_support_matrix.write_control_support_matrix`).
# ---------------------------------------------------------------------------------------------


def _citation_pattern(kind: object) -> str | None:
    if kind == "test":
        return TEST_CITATION_PATTERN
    if kind == "source_line":
        return SOURCE_LINE_CITATION_PATTERN
    return None


def _synthesized_answers_from_candidate(candidate_answers: list[dict]) -> list[dict]:
    """Builds the minimal `derive_generic_cli_demo_ready`/`derive_gap_items`-shaped answer dicts
    `candidate_delta.answers` (`{"question_id", "answer"}` only) doesn't itself carry --
    `demo_ready` is recomputed against `DEMO_READY_ANSWERS`, and `citations` is left empty (it
    plays no part in either derivation's gap-id output, only in each item's own citations)."""
    synthesized: list[dict] = []
    for entry in candidate_answers:
        question_id = entry.get("question_id")
        answer_value = entry.get("answer")
        synthesized.append(
            {
                "question_id": question_id,
                "answer": answer_value,
                "demo_ready": answer_value == DEMO_READY_ANSWERS.get(question_id),
                "citations": [],
            }
        )
    return synthesized


def _semantic_contradictions(record: dict) -> list[str]:
    """Runs, in order: (1) question id order, (2) missing citations, (3) citation pattern
    mismatches, (4) `demo_ready` disagreeing with `DEMO_READY_ANSWERS`, (5) an empty shortfall
    on a non-demo-ready answer, (6) `generic_cli_demo_ready` disagreeing with its own
    derivation, (7) `published_gap` disagreeing with its own derivation, (8)
    `candidate_delta.feeds_published_conclusion` is not `False`, (9) `published_gap` or
    `generic_cli_demo_ready` equalling a value recomputed from `candidate_delta.answers` where
    that differs from the published derivation (T-17-20's candidate-isolation guard)."""
    problems: list[str] = []
    answers = record.get("answers", [])
    expected_ids = [question_id for question_id, _ in SPEC_SECTION_8_QUESTIONS]
    actual_ids = [answer.get("question_id") for answer in answers]
    if actual_ids != expected_ids:
        problems.append(f"answers question_id order {actual_ids} != {expected_ids}")

    for answer in answers:
        question_id = answer.get("question_id")
        citations = answer.get("citations") or []
        if not citations:
            problems.append(f"answer {question_id} carries no citation")
        for citation in citations:
            kind = citation.get("kind")
            ref = citation.get("ref")
            pattern = _citation_pattern(kind)
            if pattern is None:
                problems.append(f"answer {question_id} citation has unknown kind {kind!r}")
            elif not isinstance(ref, str) or not re.match(pattern, ref):
                problems.append(f"answer {question_id} citation ref {ref!r} fails its pattern")

        demo_ready_value = DEMO_READY_ANSWERS.get(question_id)
        expected_demo_ready = answer.get("answer") == demo_ready_value
        if answer.get("demo_ready") != expected_demo_ready:
            problems.append(f"answer {question_id} demo_ready disagrees with DEMO_READY_ANSWERS")
        if not expected_demo_ready and not answer.get("shortfall"):
            problems.append(f"answer {question_id} is non-demo-ready with an empty shortfall")

    recomputed_ready = derive_generic_cli_demo_ready(answers)
    if record.get("generic_cli_demo_ready") != recomputed_ready:
        problems.append("generic_cli_demo_ready differs from derive_generic_cli_demo_ready")

    facts = record.get("facts", {})
    admitted_fact = facts.get("evaluator_code_admitted", {})
    admitted = admitted_fact.get("value", {}).get("admitted")
    recomputed_gap = derive_gap_items(answers, evaluator_code_admitted=bool(admitted))
    if record.get("published_gap") != recomputed_gap:
        problems.append("published_gap differs from derive_gap_items(answers, ...)")

    candidate_delta = record.get("candidate_delta") or {}
    if candidate_delta.get("feeds_published_conclusion") is not False:
        problems.append("candidate_delta.feeds_published_conclusion is not False")

    candidate_answers = candidate_delta.get("answers") or []
    if candidate_answers:
        synthesized = _synthesized_answers_from_candidate(candidate_answers)
        recomputed_ready_from_candidate = derive_generic_cli_demo_ready(synthesized)
        if (
            recomputed_ready_from_candidate != recomputed_ready
            and record.get("generic_cli_demo_ready") == recomputed_ready_from_candidate
        ):
            problems.append(
                "generic_cli_demo_ready equals a value recomputed from candidate_delta.answers, "
                "not the published derivation"
            )

        # evaluator_code_admitted=True suppresses GAP-PUB, isolating the comparison to the six
        # GAP-Qn ids -- candidate_delta.answers carries no admitted flag of its own.
        recomputed_gap_from_candidate = derive_gap_items(synthesized, evaluator_code_admitted=True)
        recomputed_gap_ids_from_candidate = sorted(
            item["gap_id"] for item in recomputed_gap_from_candidate
        )
        recomputed_published_gap_qids = sorted(
            item["gap_id"] for item in recomputed_gap if item["gap_id"] != "GAP-PUB"
        )
        published_gap_qids_in_record = sorted(
            item.get("gap_id")
            for item in (record.get("published_gap") or [])
            if item.get("gap_id") != "GAP-PUB"
        )
        if (
            recomputed_gap_ids_from_candidate != recomputed_published_gap_qids
            and published_gap_qids_in_record == recomputed_gap_ids_from_candidate
        ):
            problems.append(
                "published_gap's question gap ids equal a value recomputed from "
                "candidate_delta.answers, not the published derivation"
            )

    return problems


def write_execution_path_reconciliation(record: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ExecutionPathReconciliationInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise ExecutionPathReconciliationInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(record, fh, indent=2, sort_keys=False, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# L. CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """With no flag, builds and writes the execution-path reconciliation artifact to `--output`
    (default `DEFAULT_OUTPUT_PATH`). `--write-manifest` and `--manifest-check` are unchanged
    from plan 17-01. `--divergence-report` (plan 17-03, D17-04) prints
    `measure_wave2d_publication_divergence(...)` as one sorted JSON line and returns 0; it is the
    D17-04 named command whose output must equal the artifact's own `wave2d_publication_
    divergence` block. All three flags remain mutually exclusive with each other and with the
    default mode. Reproduction (never a bare `python`, T-1-28) is always via
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation`,
    optionally followed by `--write-manifest`, `--manifest-check`, or `--divergence-report`.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Build the execution-path reconciliation artifact by default, or write/check "
            "the Phase 17 evaluator-code manifest."
        )
    )
    group = parser.add_mutually_exclusive_group(required=False)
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
    group.add_argument(
        "--divergence-report",
        action="store_true",
        help=(
            "Print measure_wave2d_publication_divergence(...) as one sorted JSON line "
            "(D17-04's named command)."
        ),
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Reconciliation output path (default: DEFAULT_OUTPUT_PATH).",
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

    if args.manifest_check:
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

    if args.divergence_report:
        result = measure_wave2d_publication_divergence(repository_root=_REPOSITORY_ROOT)
        print(json.dumps(result, sort_keys=True))
        return 0

    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH
    try:
        record = build_execution_path_reconciliation(repository_root=_REPOSITORY_ROOT)
    except ExecutionPathReconciliationRefusedError as exc:
        print(f"ExecutionPathReconciliationRefusedError: {exc}", file=sys.stderr)
        return EXIT_RECONCILIATION_REFUSED
    try:
        write_execution_path_reconciliation(record, output_path=output_path)
    except ExecutionPathReconciliationInvalidError as exc:
        print(f"ExecutionPathReconciliationInvalidError: {exc}", file=sys.stderr)
        return EXIT_RECONCILIATION_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
