"""PROFILE-03 (D23-21 (a)), D23-06, D23-26: the read-only boundaries of every Phase 23 module.

Three named sweeps, each over the real modules and each observed firing on a planted module:

- **No write, no spawn, reader-only git (D23-21 (a), T-23-14).** No Phase 23 module imports
  `subprocess`, `os`, `shutil`, `importlib`, DEMO-0's git reader or a stream provider, or calls
  `open`, `__import__` or a path-writing method. Each module reaches `subprocess` only through its
  measured sanctioned readers (`assert_reach_only_sanctioned_subprocess_readers`, reused from
  `tests/test_demo0_summary.py`), and the four-verb reader's allowlist is still the four read
  verbs. This is ROADMAP criterion 3's named check that Hayes writes nothing to `../ems`.
- **No DEMO-0 matrix, generated, origin/main or working-tree read in the derivation (D23-06,
  D23-26, T-23-12, T-23-15).** The derivation module names no DEMO-0 matrix artifact path, no
  generated-directory or origin/main path, no DEMO-0 loader, calls no path-reading method, and
  references nothing in DEMO-0's matrix module but the six pure `_evaluate_*` functions it uses,
  three pure helpers and upper-case constants.
- **Absent authority routes through the fallback (D23-22, T-23-43; plan 23-05).** Every
  `demo1a_*.py` module that assigns a per-control outcome (a non-docstring string constant
  equal to a member of `demo1a_contracts.CONTROL_OUTCOMES`, read at test time, or a name,
  attribute or import alias `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES` or `UNRESOLVED_OUTCOMES`)
  imports `outcome_when_authority_absent` from the Phase 23 gate module and calls it, unless it
  is on the measured `_ROUTING_ALLOWLIST`.
- **Only an approved profile is consumed (D23-18 (a), T-23-50; plan 23-06).** Every `demo1a_*.py`
  module that consumes a supported-control profile -- a name, attribute or import alias
  `profile_consumption_refusal`, `require_consumable_profile`, `supported_control_profile_errors`,
  `supported_control_profile_problems`, `SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME` or
  `APPROVED_PROFILE_PATH`, or a non-docstring string constant naming the approved-profile document
  or the profile schema -- imports `require_approved_profile`, `load_approved_profile` or
  `approved_profile_refusal` from the Phase 23 gate and references neither Phase 21 consume
  function, unless it is on the measured `_CONSUMER_ALLOWLIST`.

The IN-06 lesson: a planted leg must observe the scanner itself, so each planted module is written
under `tmp_path` and handed to `_offending_modules`, the same entry the real sweep uses. A checker
rebound to report nothing, or a source reader rebound to ignore its directory, turns the planted
legs red while the real sweeps stay green.

Module docstrings, class docstrings and function docstrings are prose and are never scanned as
string literals.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_boundaries.py
"""

from __future__ import annotations

import ast
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo1a_profile_conditions as conditions

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_MODULE_DIR: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
_PHASE_TWENTY_ONE_GATE: Final[str] = "demo1a_profile_consumption_gate.py"

# Every Phase 23 module. Plans 23-04 and 23-06 each add their own module here.
_PHASE_TWENTY_THREE_MODULES: Final[tuple[str, ...]] = (
    "demo1a_profile_ancestry.py",
    "demo1a_profile_approval_gate.py",
    "demo1a_profile_conditions.py",
)

# The module that derives the condition map (D23-06).
_DERIVATION_MODULE: Final[str] = "demo1a_profile_conditions.py"

# Measured (planner's AST import closure, 2026-09-19): the conditions module reaches subprocess
# through `demo1a_git_reader`, which it calls, and through `demo0_git_reader`, which DEMO-0's
# matrix module imports. This module imports DEMO-0's matrix module only for its pure evaluators,
# and `_demo0_or_working_tree_reads` proves those evaluators, pure helpers and constants are the
# only DEMO-0 names it touches, so the second reader is imported and never called.
_SANCTIONED_SUBPROCESS_READERS_BY_MODULE: Final[dict[str, frozenset[str]]] = {
    # The ancestry module (23-06) imports only the Phase 21 ancestry module, whose one reader is
    # `demo1a_git_reader`; its closure reaches no other subprocess importer.
    "demo1a_profile_ancestry.py": frozenset({"hayes_verify.demo1a_git_reader"}),
    # The approval gate calls `demo1a_git_reader` through the Phase 21 gate. It reaches
    # `demo0_git_reader` only through its import of the conditions module (23-04 Task 2), which
    # imports DEMO-0's matrix module for its pure evaluators; that second reader is imported and
    # never called.
    "demo1a_profile_approval_gate.py": frozenset(
        {"hayes_verify.demo1a_git_reader", "hayes_verify.demo0_git_reader"}
    ),
    "demo1a_profile_conditions.py": frozenset(
        {"hayes_verify.demo1a_git_reader", "hayes_verify.demo0_git_reader"}
    ),
}

_FORBIDDEN_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"subprocess", "os", "shutil", "importlib"}
)
_FORBIDDEN_IMPORT_COMPONENTS: Final[frozenset[str]] = frozenset(
    {"demo0_git_reader", "stream_git_object_provider"}
)
_FORBIDDEN_CALLED_NAMES: Final[frozenset[str]] = frozenset({"open", "__import__"})
_FORBIDDEN_WRITE_METHODS: Final[frozenset[str]] = frozenset(
    {
        "open",
        "write_text",
        "write_bytes",
        "unlink",
        "mkdir",
        "rmdir",
        "touch",
        "rename",
        "symlink_to",
        "hardlink_to",
        "chmod",
        "chown",
    }
)

_DEMO0_MATRIX_MODULE: Final[str] = "hayes_verify.demo0_control_support_matrix"
_FORBIDDEN_LITERAL_FRAGMENTS: Final[tuple[str, ...]] = (
    "demo_0_control_support_matrix",
    "generated" + "/",
    "origin" + "/main",
)
_FORBIDDEN_DEMO0_NAMES: Final[frozenset[str]] = frozenset(
    {
        "load_matrix_sources",
        "_load_ems_source",
        "_load_registry_source",
        "_load_evaluator_code",
        "_load_rules_files",
        "_load_test_evidence",
        "evaluate_conditions",
        "_evaluate_applicability_condition",
        "path_git_state",
        "classify_from_git_state",
        "DEFAULT_OUTPUT_PATH",
        "AUTHORITY_RECORD_PATH",
        "SCHEMA_PATH",
        "_REPOSITORY_ROOT",
        "resolve_head_commit",
    }
)
_FORBIDDEN_READ_METHODS: Final[frozenset[str]] = frozenset(
    {"read_text", "read_bytes", "glob", "rglob", "iterdir", "exists", "is_file", "is_dir", "stat"}
)
_ALLOWED_DEMO0_NAMES: Final[frozenset[str]] = frozenset(
    {
        "_evaluate_identity_condition",
        "_evaluate_evidence_condition",
        "_evaluate_route_condition",
        "_evaluate_evaluator_condition",
        "_evaluate_target_technology_condition",
        "_evaluate_test_evidence_condition",
        "registry_header_findings",
        "_entry_for",
        "_registry_row",
    }
)


# ---------------------------------------------------------------------------------------------
# The scanners (pure over source text)
# ---------------------------------------------------------------------------------------------


def _module_sources(
    directory: Path = _MODULE_DIR, names: tuple[str, ...] = _PHASE_TWENTY_THREE_MODULES
) -> dict[str, str]:
    """The source text of each named module under `directory`."""
    return {name: (directory / name).read_text(encoding="utf-8") for name in names}


def _docstring_nodes(tree: ast.AST) -> set[int]:
    """The ids of every module, class and function docstring constant: prose, never scanned."""
    found: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                found.add(id(body[0].value))
    return found


def _forbidden_import(name: str) -> bool:
    parts = name.split(".")
    return parts[0] in _FORBIDDEN_IMPORT_ROOTS or bool(
        set(parts) & _FORBIDDEN_IMPORT_COMPONENTS
    )


def _write_or_spawn_offences(source: str) -> list[str]:
    """One `"<line>: <what>"` per import of a process, filesystem or foreign git module, per call
    of `open` or `__import__`, and per call of a path-writing method."""
    offences: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if _forbidden_import(alias.name):
                    offences.append(f"{node.lineno}: import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if _forbidden_import(module):
                offences.append(f"{node.lineno}: import from {module}")
            else:
                for alias in node.names:
                    if _forbidden_import(f"{module}.{alias.name}"):
                        offences.append(f"{node.lineno}: import {module}.{alias.name}")
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in _FORBIDDEN_CALLED_NAMES:
                offences.append(f"{node.lineno}: call {func.id}")
            elif isinstance(func, ast.Attribute) and func.attr in _FORBIDDEN_WRITE_METHODS:
                offences.append(f"{node.lineno}: call .{func.attr}")
    return offences


def _demo0_matrix_aliases(tree: ast.AST) -> set[str]:
    """The names the module binds to DEMO-0's matrix module by `import` or `from ... import`."""
    package, _, leaf = _DEMO0_MATRIX_MODULE.rpartition(".")
    aliases: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == _DEMO0_MATRIX_MODULE and alias.asname:
                    aliases.add(alias.asname)
        elif isinstance(node, ast.ImportFrom) and node.module == package:
            for alias in node.names:
                if alias.name == leaf:
                    aliases.add(alias.asname or alias.name)
    return aliases


def _demo0_name_allowed(name: str) -> bool:
    return name in _ALLOWED_DEMO0_NAMES or name.isupper()


def _demo0_or_working_tree_reads(source: str) -> list[str]:
    """One `"<line>: <what>"` per node that names a DEMO-0 matrix artifact, a generated or
    origin/main path, or a DEMO-0 loader; calls a path-reading method; imports `glob`; or reaches
    into DEMO-0's matrix module for anything but its allowed pure names and constants."""
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    aliases = _demo0_matrix_aliases(tree)
    attribute_values = {
        id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Attribute)
    }
    offences: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if id(node) not in docstrings and any(
                fragment in node.value for fragment in _FORBIDDEN_LITERAL_FRAGMENTS
            ):
                offences.append(f"{node.lineno}: literal {node.value!r}")
        elif isinstance(node, ast.Name):
            if node.id in _FORBIDDEN_DEMO0_NAMES:
                offences.append(f"{node.lineno}: name {node.id}")
            elif node.id in aliases and id(node) not in attribute_values:
                offences.append(f"{node.lineno}: bare reference to {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in _FORBIDDEN_DEMO0_NAMES:
                offences.append(f"{node.lineno}: attribute {node.attr}")
            elif (
                isinstance(node.value, ast.Name)
                and node.value.id in aliases
                and not _demo0_name_allowed(node.attr)
            ):
                offences.append(f"{node.lineno}: DEMO-0 matrix reference {node.attr}")
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Attribute) and func.attr in _FORBIDDEN_READ_METHODS:
                offences.append(f"{node.lineno}: call .{func.attr}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                names = {alias.name, alias.asname}
                if alias.name.split(".")[0] == "glob" or names & _FORBIDDEN_DEMO0_NAMES:
                    offences.append(f"{node.lineno}: import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module.split(".")[0] == "glob":
                offences.append(f"{node.lineno}: import from {module}")
                continue
            for alias in node.names:
                if {alias.name, alias.asname} & _FORBIDDEN_DEMO0_NAMES:
                    offences.append(f"{node.lineno}: import {alias.name}")
                elif module == _DEMO0_MATRIX_MODULE and not _demo0_name_allowed(alias.name):
                    offences.append(f"{node.lineno}: DEMO-0 matrix import {alias.name}")
    return offences


def _offending_modules(
    directory: Path, names: tuple[str, ...], checker: Callable[[str], list[str]]
) -> dict[str, list[str]]:
    """Every named module under `directory` for which `checker` reports anything. The source
    reader is looked up by name at call time, so a rebinding of it is observed."""
    found: dict[str, list[str]] = {}
    for name, source in _module_sources(directory, names).items():
        offences = checker(source)
        if offences:
            found[name] = offences
    return found


# Planted text is joined from fragments so this file's own source never carries it contiguously.
_PLANTED_WRITER: Final[str] = "\n".join(
    (
        "import " + "sub" + "process",
        "import " + "os",
        "import " + "shu" + "til",
        "from pathlib import Path",
        "",
        "",
        "def act(target: Path) -> None:",
        "    handle = " + "open" + "(target)",
        "    target." + "write_text" + "('x')",
        "    target." + "write_bytes" + "(b'x')",
        "    target." + "unlink" + "()",
        "    return handle",
        "",
    )
)
_PLANTED_READER: Final[str] = "\n".join(
    (
        "from pathlib import Path",
        "",
        "from hayes_verify import demo0_control_support_matrix as d0",
        "",
        "MATRIX = '" + "gener" + "ated/demo/demo_0_control_support_matrix.json'",
        "BRANCH = '" + "origin" + "/main'",
        "",
        "",
        "def read() -> str:",
        "    d0." + "load_matrix_sources" + "()",
        "    d0." + "evaluate_conditions" + "()",
        "    return Path(MATRIX)." + "read_text" + "()",
        "",
    )
)
_PLANTED_CLEAN: Final[str] = "\n".join(
    (
        '"""A clean planted module: the phrase origin' + '/main in a docstring is prose."""',
        "",
        "from hayes_verify import demo0_control_support_matrix as d0",
        "",
        "",
        "def evaluate(control_id: str, sources: dict) -> dict:",
        "    return d0._evaluate_identity_condition(control_id, sources)",
        "",
        "",
        "KEYS = d0.CONDITION_KEYS",
        "",
    )
)


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_three_module_can_write_or_spawn() -> None:
    """D23-21 (a), T-23-14: no declared Phase 23 module imports a process, filesystem or foreign
    git module or calls a writing function."""
    assert set(_module_sources()) == set(_PHASE_TWENTY_THREE_MODULES)
    assert (
        _offending_modules(_MODULE_DIR, _PHASE_TWENTY_THREE_MODULES, _write_or_spawn_offences)
        == {}
    )


def test_the_write_and_spawn_check_fires_on_a_planted_module(tmp_path: Path) -> None:
    """The write/spawn sweep, handed a planted module through the same entry, reports each of its
    seven offences exactly once, and reports nothing for a clean planted module."""
    (tmp_path / "planted_writer.py").write_text(_PLANTED_WRITER, encoding="utf-8")
    (tmp_path / "planted_clean.py").write_text(_PLANTED_CLEAN, encoding="utf-8")
    found = _offending_modules(
        tmp_path, ("planted_writer.py", "planted_clean.py"), _write_or_spawn_offences
    )
    assert set(found) == {"planted_writer.py"}
    offences = found["planted_writer.py"]
    assert len(offences) == 7, offences
    assert sorted(offences) == sorted(
        [
            "1: import " + "sub" + "process",
            "2: import os",
            "3: import " + "shu" + "til",
            "8: call open",
            "9: call .write_text",
            "10: call .write_bytes",
            "11: call .unlink",
        ]
    )


def test_every_phase_twenty_three_module_is_declared() -> None:
    """The declared tuple is exactly the `demo1a_profile_*.py` modules less the Phase 21 gate, so a
    new Phase 23 module cannot escape the sweeps by not being listed."""
    globbed = {path.name for path in _MODULE_DIR.glob("demo1a_profile_*.py")}
    assert _PHASE_TWENTY_ONE_GATE in globbed
    assert globbed - {_PHASE_TWENTY_ONE_GATE} == set(_PHASE_TWENTY_THREE_MODULES)
    assert _DERIVATION_MODULE in _PHASE_TWENTY_THREE_MODULES


def test_the_phase_twenty_three_modules_reach_subprocess_only_through_the_git_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """D23-21 (a), T-23-14: each declared module's whole first-party import closure imports no
    network module and reaches `subprocess` only through its measured sanctioned readers."""
    assert tuple(_SANCTIONED_SUBPROCESS_READERS_BY_MODULE) == _PHASE_TWENTY_THREE_MODULES
    for name in _PHASE_TWENTY_THREE_MODULES:
        assert_reach_only_sanctioned_subprocess_readers(
            _MODULE_DIR / name,
            "hayes_verify." + name.removesuffix(".py"),
            monkeypatch,
            sanctioned=_SANCTIONED_SUBPROCESS_READERS_BY_MODULE[name],
        )


def test_the_git_reader_allowlist_is_still_the_four_read_verbs() -> None:
    """Override 19, T-23-14: the only reader a Phase 23 module calls still allows exactly the four
    read verbs, by set equality."""
    assert reader.ALLOWED_GIT_VERBS == frozenset(
        {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
    )


def test_the_derivation_module_never_reads_the_demo0_matrix_or_a_working_tree_source() -> None:
    """D23-06, D23-26, T-23-12, T-23-15: the derivation module names no DEMO-0 matrix artifact,
    generated or origin/main path, calls no DEMO-0 loader or path-reading method, and touches
    nothing in DEMO-0's matrix module but pure evaluators, pure helpers and constants."""
    assert (
        _offending_modules(_MODULE_DIR, (_DERIVATION_MODULE,), _demo0_or_working_tree_reads)
        == {}
    )


def test_the_demo0_read_check_fires_on_a_planted_read(tmp_path: Path) -> None:
    """The DEMO-0 read sweep, handed a planted module through the same entry, reports each of its
    five offences exactly once, and reports nothing for a clean planted module."""
    (tmp_path / "planted_reader.py").write_text(_PLANTED_READER, encoding="utf-8")
    (tmp_path / "planted_clean.py").write_text(_PLANTED_CLEAN, encoding="utf-8")
    found = _offending_modules(
        tmp_path, ("planted_reader.py", "planted_clean.py"), _demo0_or_working_tree_reads
    )
    assert set(found) == {"planted_reader.py"}
    offences = found["planted_reader.py"]
    assert len(offences) == 5, offences
    assert sorted(offences) == sorted(
        [
            "5: literal '" + "gener" + "ated/demo/demo_0_control_support_matrix.json'",
            "6: literal '" + "origin" + "/main'",
            "10: attribute load_matrix_sources",
            "11: attribute evaluate_conditions",
            "12: call .read_text",
        ]
    )


# ---------------------------------------------------------------------------------------------
# The fallback-routing sweep (D23-22, T-23-43; plan 23-05)
# ---------------------------------------------------------------------------------------------

_GATE_MODULE: Final[str] = "hayes_verify.demo1a_profile_approval_gate"
_FALLBACK_NAME: Final[str] = "outcome_when_authority_absent"
_OUTCOME_COLLECTION_NAMES: Final[frozenset[str]] = frozenset(
    {"CONTROL_OUTCOMES", "RESOLVED_OUTCOMES", "UNRESOLVED_OUTCOMES"}
)

# The real modules the routing predicate flags, measured by the planner on 2026-09-19 and
# re-measured by 23-05's executor at HEAD 6d18e8c836 (the same three). Asserted equal to the
# flagged set, so it can neither grow silently nor keep a stale entry.
_ROUTING_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {
        # Defines the outcome enum and the package semantics; assigns no run outcome.
        "demo1a_contracts.py",
        # Carries NOT_APPLICABLE as EMS's applicability token, not a per-control outcome.
        "demo1a_applicability_resolution.py",
        # Carries UNSUPPORTED as the candidate's `when_authority_absent` default (D23-14), a
        # profile field, not a run outcome.
        "demo1a_profile_conditions.py",
        # Plan 25-02: carries UNSUPPORTED as `STOP_OUTCOME`, every profiled control's own declared
        # `when_authority_absent` (D25-01, D25-05). It cannot import the Phase 23 gate because
        # D25-04's import allowlist excludes it, and the gate holds capability this module must not
        # reach. Earned by
        # `test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback` in
        # `tests/test_demo1a_control_evaluators.py`, not by this comment.
        "demo1a_control_evaluators.py",
        # Plan 26-03: tallies `per_state_counts` over `contracts.CONTROL_OUTCOMES` and routes
        # `evaluate_every_control`'s own already-decided outcomes into `unresolved_conditions` /
        # `human_review_conditions` by literal outcome-token comparison (UNSUPPORTED,
        # AUTHORITY_GAP, HUMAN_REVIEW_REQUIRED) -- it never independently decides a fallback
        # outcome for absent authority; `run_assessment` passes `control_results` through from
        # `evaluate_every_control` with no transformation (26-03-PLAN.md's own instruction).
        "demo1a_run_entrypoint.py",
    }
)


def _all_module_names(directory: Path = _MODULE_DIR) -> tuple[str, ...]:
    """Every `demo1a_*.py` module under `directory`, sorted."""
    return tuple(sorted(path.name for path in directory.glob("demo1a_*.py")))


def _all_source_module_names(directory: Path = _MODULE_DIR) -> tuple[str, ...]:
    """Every `*.py` module under `directory` except `__init__.py`, sorted -- SEC-23-01's widened
    scope, taking `directory` so a planted leg can drive it over `tmp_path` exactly as
    `_all_module_names` already is."""
    return tuple(
        sorted(path.name for path in directory.glob("*.py") if path.name != "__init__.py")
    )


def _outside_glob_module_names(directory: Path = _MODULE_DIR) -> tuple[str, ...]:
    """`_all_source_module_names` minus `_all_module_names`: every module SEC-23-01's `demo1a_*.py`
    glob cannot see."""
    source = set(_all_source_module_names(directory))
    globbed = set(_all_module_names(directory))
    return tuple(sorted(source - globbed))


def _tracked_module_names() -> frozenset[str]:
    """The one population F7a and F8a both count (WR66-09): the `*.py` modules (excluding
    `__init__.py`) tracked at HEAD under `src/hayes_verify`, read through the read-only git
    reader. An untracked working-tree module in the protected worktree is never in it."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    tree = reader.read_commit(head, repository_root=REPO_ROOT)["tree"]
    for part in ("src", "hayes_verify"):
        tree = next(
            entry.object_id
            for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
            if entry.name == part and entry.mode == reader.TREE_MODE
        )
    return frozenset(
        entry.name
        for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
        if entry.mode != reader.TREE_MODE
        and entry.name.endswith(".py")
        and entry.name != "__init__.py"
    )


def _routing_population(
    outside_glob: Callable[[], tuple[str, ...]] = _outside_glob_module_names,
    tracked_names: Callable[[], frozenset[str]] = _tracked_module_names,
) -> tuple[str, ...]:
    """The modules the outside-glob routing sweep (F8a) reads: `_outside_glob_module_names()`
    filtered to `_tracked_module_names()` (WR66-09). Both are parameters whose defaults are the
    real functions, so an in-memory leg passes a stub instead of rebinding either."""
    tracked = tracked_names()
    return tuple(name for name in outside_glob() if name in tracked)


# SEC-23-01: the measured outside-glob modules that assign a per-control outcome without routing
# through the fallback. The first eight are `aa4_*` and `demo0_*` modules that predate
# `outcome_when_authority_absent` entirely. This is a declared scope boundary, not an absolution:
# widening the routing rule over them -- so each newly routes through the Phase 23 fallback -- is a
# separate decision no plan in this phase is authorised to take. A tenth outside-glob outcome
# assigner is what `test_the_outside_glob_routing_exemptions_are_the_measured_set` catches.
#
# Phase 30 (D30-11, developer ruling 2026-09-28, "Exempt it, proven (Recommended)"):
# `demo1b_evidence_acquisition.py`'s run composition (`run_live_assessment`, added at 30-07) tallies
# `per_state_counts` over `demo1a_contracts.CONTROL_OUTCOMES` -- the same reason
# `demo1a_run_entrypoint.py` was admitted to this set in plan 26-03 -- and is admitted here on the
# same reasoning: the exemption is earned by
# `tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own`, which
# spies on `evaluate_every_control` and proves every outcome the run's package carries passes
# through unchanged from the evaluator's own answer, never assigned by this module.
#
# Phase 36 (R36-P2, developer selection 2026-10-07, '3 modules: 47→50, 9→10 (Recommended)'):
# demo3_control_evaluators.py is the only Phase 36 module that spells an outcome token and is
# admitted here on an earned basis: tests/test_demo3_module_surface.py::
# test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping proves every outcome it emits
# is the chain's single stop outcome under a declared code or the verdict mapping's answer for the
# verdict the pure comparison returned. The comparison and collector modules take no exemption.
#
# Phase 66 (66-DIAGNOSIS.md F8a): ems_v2_decision_reader.py (61-01) carries NOT_APPLICABLE in
# EXPECTED_RESOLUTION, a 2.0.3 applicability result that shares its name with a control outcome;
# the module builds no control result from it. It is admitted by name, 10 -> 11.
# Phase 71 (WR66-10): that NOT_APPLICABLE is its only outcome literal, and it names no outcome
# collection, is pinned by `test_the_decision_reader_names_only_the_not_applicable_outcome`.
#
# Phase 82 (R80-34, the Phase 80 sitting ruling "Fix in Phase 82 (Recommended)"; D82-07):
# read/display constants of a pure render path -- `AUTHORITY_GAP` and `NOT_APPLICABLE` in
# demo5_read_model.py (e2cd9c0f1a, 76-06) and `PASS_OUTCOME` in demo5_semantics.py (ff0fd01539,
# 76-03); no control result is built. Both are admitted by name, 11 -> 13.
_OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
    {
        "aa4_github_app_launcher.py",
        "aa4_live_runtime.py",
        "aa4_real_evidence.py",
        "aa4_run_orchestration.py",
        "cli.py",
        "demo0_control_support_matrix.py",
        "demo0_report.py",
        "demo1b_evidence_acquisition.py",
        "demo3_control_evaluators.py",
        "demo5_read_model.py",
        "demo5_semantics.py",
        "ems_v2_decision_reader.py",
        "evaluators.py",
    }
)


def _assigns_an_outcome(source: str) -> bool:
    """Whether `source` carries a non-docstring string constant equal to a member of
    `CONTROL_OUTCOMES` (read at call time), or a name, attribute or import alias naming one of
    the three outcome collections."""
    outcomes = set(contracts.CONTROL_OUTCOMES)
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if id(node) not in docstrings and node.value in outcomes:
                return True
        elif isinstance(node, ast.Name):
            if node.id in _OUTCOME_COLLECTION_NAMES:
                return True
        elif isinstance(node, ast.Attribute):
            if node.attr in _OUTCOME_COLLECTION_NAMES:
                return True
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if {alias.name, alias.asname} & _OUTCOME_COLLECTION_NAMES:
                    return True
    return False


def _routes_through_the_fallback(source: str) -> bool:
    """Whether `source` imports `outcome_when_authority_absent` from the gate module (directly, or
    by binding the gate module to a name) and calls it."""
    tree = ast.parse(source)
    package, _, leaf = _GATE_MODULE.rpartition(".")
    direct: set[str] = set()
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == _GATE_MODULE:
            for alias in node.names:
                if alias.name == _FALLBACK_NAME:
                    direct.add(alias.asname or alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module == package:
            for alias in node.names:
                if alias.name == leaf:
                    modules.add(alias.asname or alias.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == _GATE_MODULE and alias.asname:
                    modules.add(alias.asname)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id in direct:
            return True
        if (
            isinstance(func, ast.Attribute)
            and func.attr == _FALLBACK_NAME
            and isinstance(func.value, ast.Name)
            and func.value.id in modules
        ):
            return True
    return False


def _outcome_assigning_modules(directory: Path, names: tuple[str, ...]) -> list[str]:
    """Every named module under `directory` the routing predicate flags, before the allowlist."""
    return sorted(
        name
        for name, source in _module_sources(directory, names).items()
        if _assigns_an_outcome(source)
    )


def _fallback_bypasses(directory: Path, names: tuple[str, ...]) -> list[str]:
    """Every named module under `directory`, not on the allowlist, that assigns an outcome and
    does not route through the fallback. The source reader and both predicates are looked up by
    name at call time, so a rebinding of any of them is observed."""
    return sorted(
        name
        for name, source in _module_sources(directory, names).items()
        if name not in _ROUTING_ALLOWLIST
        and _assigns_an_outcome(source)
        and not _routes_through_the_fallback(source)
    )


def _planted_routing_modules() -> dict[str, str]:
    """Three planted modules: one returning an outcome literal, one naming `CONTROL_OUTCOMES`,
    both bypassing the fallback; and one that imports and calls it. The outcome literal is read
    from `CONTROL_OUTCOMES`, never retyped."""
    literal = contracts.CONTROL_OUTCOMES[2]
    return {
        "planted_bypass_literal.py": "\n".join(
            (
                "def outcome(control: dict, reason: str) -> str:",
                f"    return {literal!r}",
                "",
            )
        ),
        "planted_bypass_name.py": "\n".join(
            (
                "from hayes_verify.demo1a_contracts import " + "CONTROL_OUTCOMES",
                "",
                "TALLY = dict.fromkeys(" + "CONTROL_OUTCOMES" + ", 0)",
                "",
            )
        ),
        "planted_routed.py": "\n".join(
            (
                "from hayes_verify.demo1a_profile_approval_gate import " + _FALLBACK_NAME,
                "",
                "",
                "def outcome(control: dict, reason: str) -> str | None:",
                f"    found = {_FALLBACK_NAME}(control, reason)",
                f"    return {literal!r} if found is None else found",
                "",
            )
        ),
    }


def test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback() -> None:
    """D23-22, T-23-43: no real `demo1a_*.py` module outside the measured allowlist assigns a
    per-control outcome without importing and calling `outcome_when_authority_absent`."""
    names = _all_module_names()
    assert set(_PHASE_TWENTY_THREE_MODULES) <= set(names)
    assert _fallback_bypasses(_MODULE_DIR, names) == []


def test_the_routing_sweep_fires_on_a_planted_bypass(tmp_path: Path) -> None:
    """The routing sweep, handed three planted modules through the same entry, reports the two
    that bypass the fallback and not the one that routes through it, which it does flag as
    assigning an outcome."""
    planted = _planted_routing_modules()
    for name, source in planted.items():
        (tmp_path / name).write_text(source, encoding="utf-8")
    names = tuple(sorted(planted))
    assert _outcome_assigning_modules(tmp_path, names) == list(names)
    assert _fallback_bypasses(tmp_path, names) == [
        "planted_bypass_literal.py",
        "planted_bypass_name.py",
    ]


def test_the_routing_allowlist_is_the_measured_set() -> None:
    """The flagged-before-allowlist set over the real modules is exactly the allowlist, and the
    Phase 23 gate module is not flagged."""
    flagged = _outcome_assigning_modules(_MODULE_DIR, _all_module_names())
    assert set(flagged) == _ROUTING_ALLOWLIST
    assert "demo1a_profile_approval_gate.py" not in flagged


# ---------------------------------------------------------------------------------------------
# The consumer sweep (D23-18 (a), T-23-50; plan 23-06)
# ---------------------------------------------------------------------------------------------

_PHASE_TWENTY_THREE_GATE_MODULE: Final[str] = "hayes_verify.demo1a_profile_approval_gate"
_PHASE_TWENTY_ONE_GATE_MODULE: Final[str] = "hayes_verify.demo1a_profile_consumption_gate"

# A module consumes a profile when it carries any of these names, attributes or import aliases.
_CONSUMER_NAMES: Final[frozenset[str]] = frozenset(
    {
        "profile_consumption_refusal",
        "require_consumable_profile",
        "supported_control_profile_errors",
        "supported_control_profile_problems",
        "SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME",
        "APPROVED_PROFILE_PATH",
    }
)
# The approved-profile document and the profile schema name, as string constants. Written from
# fragments so this file's own source never carries either contiguously.
_APPROVED_PROFILE_TOKEN: Final[str] = "DEMO_1A_APPROVED_" + "SUPPORTED_CONTROL_PROFILE"
# The contracts module's schema checker, the name the planted validator imports.
_SCHEMA_ERRORS_NAME: Final[str] = "supported_control_profile_errors"
_PROFILE_SCHEMA_NAME: Final[str] = "DEMO1A_" + "SUPPORTED_CONTROL_PROFILE"
# The pre-ruling candidate document's stem, assembled from fragments so this file's own source
# never carries it contiguously (T-24-21, mirroring `_APPROVED_PROFILE_TOKEN` above). VER-23-01:
# a module that reads the candidate rather than the approved profile is consuming it around the
# Phase 23 gate just as surely as one naming the approved document or its schema.
_CANDIDATE_PROFILE_TOKEN: Final[str] = "DEMO_1A_PROFILE_" + "CANDIDATE"
# The developer's verbatim M2 selection, "R1: 21 controls", ruled 2026-09-19 and committed alone
# at 3c8e899f0c (`demo1a_profile_approval_gate.PROFILE_RULING_RECORD_COMMIT`). Every other
# membership rule id is unruled scope; a module taking one as its own scope is consuming the
# candidate's controls around the approval gate (VER-23-01).
_RULED_RULE_ID: Final[str] = "R1"
_UNRULED_RULE_IDS: Final[frozenset[str]] = frozenset(conditions.MEMBERSHIP_RULES) - {
    _RULED_RULE_ID
}
# The three gate entries that consume a profile only once it is developer-approved.
_APPROVED_GATE_NAMES: Final[frozenset[str]] = frozenset(
    {"require_approved_profile", "load_approved_profile", "approved_profile_refusal"}
)
# The Phase 21 gate's two consume functions: reaching either is consuming around the Phase 23 gate.
_PHASE_TWENTY_ONE_CONSUME_NAMES: Final[frozenset[str]] = frozenset(
    {"profile_consumption_refusal", "require_consumable_profile"}
)

# The real modules the consumer predicate flags, measured by the planner on 2026-09-19 (three),
# re-measured by 23-06's executor at HEAD d4772cdac6 (four: Task 1's ancestry module is flagged by
# the path literal in its pinned Phase 23 path set), and widened by 24-02 Task 1 (five: the
# conditions module is flagged by the unruled-rule-id arm alone once VER-23-01's widening lands).
# Asserted equal to the flagged set, so it can neither grow silently nor keep a stale entry.
_CONSUMER_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {
        # Defines the profile schema check itself.
        "demo1a_contracts.py",
        # The Phase 21 consumption gate the Phase 23 gate composes.
        "demo1a_profile_consumption_gate.py",
        # The Phase 23 gate itself.
        "demo1a_profile_approval_gate.py",
        # Names the approved-profile path only as one element of its pinned Phase 23 path set:
        # it loads no profile, reads no file and validates nothing. Earned by
        # `test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it`, not by
        # this comment; that test fails the moment the module reads the path it names.
        "demo1a_profile_ancestry.py",
        # Flagged by the unruled-rule-id arm alone: it declares the six membership rules as its
        # own vocabulary, and is the candidate's producer, not an approved profile's consumer.
        # Earned by
        # `test_the_conditions_module_declares_the_rule_vocabulary_without_consuming_a_profile`,
        # not by this comment; that test fails the moment the module consumes through either gate
        # or carries a consumer name.
        "demo1a_profile_conditions.py",
    }
)

_FILE_READ_CALL_NAMES: Final[frozenset[str]] = frozenset({"open"})
_FILE_READ_CALL_METHODS: Final[frozenset[str]] = frozenset(
    {"open", "read", "read_text", "read_bytes", "load", "loads"}
)
_PROFILE_HANDLING_MODULES: Final[frozenset[str]] = frozenset(
    {
        _PHASE_TWENTY_THREE_GATE_MODULE,
        _PHASE_TWENTY_ONE_GATE_MODULE,
        "hayes_verify.demo1a_contracts",
    }
)


def _named_tokens(tree: ast.AST) -> set[str]:
    """Every name, attribute and import alias the module carries."""
    tokens: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            tokens.add(node.id)
        elif isinstance(node, ast.Attribute):
            tokens.add(node.attr)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                tokens.add(alias.name)
                if alias.asname:
                    tokens.add(alias.asname)
    return tokens


def _profile_consumption_arms(source: str) -> frozenset[str]:
    """The subset of `{"consumer_name", "approved_literal", "schema_name", "candidate_literal",
    "unruled_rule_id"}` that `source` triggers -- the same AST walk and the same `_docstring_nodes`
    exclusion `_consumes_a_profile` always used, refactored into a per-arm predicate so the
    VER-23-01 widening is auditable arm by arm rather than collapsed into one boolean. A
    non-docstring string constant fires `candidate_literal` when it **contains** the candidate
    document's stem, and `unruled_rule_id` when it is **equal to** an unruled membership rule id."""
    arms: set[str] = set()
    tree = ast.parse(source)
    if _named_tokens(tree) & _CONSUMER_NAMES:
        arms.add("consumer_name")
    docstrings = _docstring_nodes(tree)
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            continue
        if id(node) in docstrings:
            continue
        if _APPROVED_PROFILE_TOKEN in node.value:
            arms.add("approved_literal")
        if node.value == _PROFILE_SCHEMA_NAME:
            arms.add("schema_name")
        if _CANDIDATE_PROFILE_TOKEN in node.value:
            arms.add("candidate_literal")
        if node.value in _UNRULED_RULE_IDS:
            arms.add("unruled_rule_id")
    return frozenset(arms)


def _consumes_a_profile(source: str) -> bool:
    """Whether `source` triggers any consumption arm. Every existing caller keeps working
    unchanged; `_profile_consumption_arms` is the widened predicate underneath it."""
    return bool(_profile_consumption_arms(source))


def _consumes_through_the_gate(source: str) -> bool:
    """Whether `source` imports one of the three approved-profile entries from the Phase 23 gate
    and references neither Phase 21 consume function."""
    tree = ast.parse(source)
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == _PHASE_TWENTY_THREE_GATE_MODULE:
            for alias in node.names:
                if alias.name in _APPROVED_GATE_NAMES:
                    imported.add(alias.name)
    if not imported:
        return False
    return not (_named_tokens(tree) & _PHASE_TWENTY_ONE_CONSUME_NAMES)


def _gate_bypassing_consumers(directory: Path, names: tuple[str, ...]) -> list[str]:
    """Every named module under `directory`, not on the allowlist, that consumes a profile and
    does not consume it through the Phase 23 gate. The source reader and both predicates are
    looked up by name at call time, so a rebinding of any of them is observed."""
    return sorted(
        name
        for name, source in _module_sources(directory, names).items()
        if name not in _CONSUMER_ALLOWLIST
        and _consumes_a_profile(source)
        and not _consumes_through_the_gate(source)
    )


def _consuming_modules(directory: Path, names: tuple[str, ...]) -> list[str]:
    """Every named module under `directory` the consumer predicate flags, before the allowlist."""
    return sorted(
        name
        for name, source in _module_sources(directory, names).items()
        if _consumes_a_profile(source)
    )


def _approved_path_consumption_offences(source: str, *, token: str | None = None) -> list[str]:
    """One `"<line>: <what>"` per file-read call, per import from a profile-handling module, and
    per occurrence of `token` that is a call argument or is not an element of a pinned collection.
    `token` defaults to `None` and is resolved from the module global `_APPROVED_PROFILE_TOKEN` at
    call time when `None` -- never bound as a default argument, the W2 lesson this file's siblings
    already record, so a test that rebinds the global at call time is observed. A module with no
    offence names the path without consuming it."""
    if token is None:
        token = _APPROVED_PROFILE_TOKEN
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    collection_elements: set[int] = set()
    call_arguments: set[int] = set()
    offences: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Set, ast.Tuple, ast.List)):
            collection_elements.update(id(element) for element in node.elts)
        elif isinstance(node, ast.Call):
            for argument in [*node.args, *(keyword.value for keyword in node.keywords)]:
                call_arguments.add(id(argument))
            func = node.func
            if isinstance(func, ast.Name) and func.id in _FILE_READ_CALL_NAMES:
                offences.append(f"{node.lineno}: call {func.id}")
            elif isinstance(func, ast.Attribute) and func.attr in _FILE_READ_CALL_METHODS:
                offences.append(f"{node.lineno}: call .{func.attr}")
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "") in _PROFILE_HANDLING_MODULES:
                offences.append(f"{node.lineno}: import from {node.module}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in _PROFILE_HANDLING_MODULES:
                    offences.append(f"{node.lineno}: import {alias.name}")
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            continue
        if id(node) in docstrings or token not in node.value:
            continue
        if id(node) in call_arguments:
            offences.append(f"{node.lineno}: approved-profile literal as a call argument")
        elif id(node) not in collection_elements:
            offences.append(f"{node.lineno}: approved-profile literal outside a pinned collection")
    return sorted(offences)


def _planted_consumer_modules() -> dict[str, str]:
    """Six planted modules: one importing the Phase 21 consume entry, one reading the
    approved-profile document by name, one validating against the profile schema, one consuming
    through the Phase 23 gate, one importing the Phase 23 gate while still reaching a Phase 21
    consume function, and one reading the pre-ruling candidate document while taking an unruled
    rule id as its own scope (VER-23-01). Every fragment is joined at call time, so this file's own
    source carries none of the scanned text contiguously."""
    approved_document = f"docs/demo1a/{_APPROVED_PROFILE_TOKEN}.json"
    candidate_document = f"docs/demo1a/{_CANDIDATE_PROFILE_TOKEN}.json"
    unruled_rule_id = min(_UNRULED_RULE_IDS)
    return {
        "planted_phase21_consumer.py": "\n".join(
            (
                "from " + _PHASE_TWENTY_ONE_GATE_MODULE + " import require_consumable_profile",
                "",
                "",
                "def consume(profile: dict, **kwargs) -> dict:",
                "    return require_consumable_profile(profile, **kwargs)",
                "",
            )
        ),
        "planted_path_reader.py": "\n".join(
            (
                "from pathlib import Path",
                "",
                f"PROFILE = {approved_document!r}",
                "",
                "",
                "def load(root: Path) -> str:",
                "    return (root / PROFILE).read_text(encoding='utf-8')",
                "",
            )
        ),
        "planted_schema_validator.py": "\n".join(
            (
                "from hayes_verify.demo1a_contracts import " + _SCHEMA_ERRORS_NAME,
                "",
                "",
                "def check(profile: dict) -> list:",
                f"    return {_SCHEMA_ERRORS_NAME}(profile)",
                "",
            )
        ),
        "planted_gated_consumer.py": "\n".join(
            (
                "from "
                + _PHASE_TWENTY_THREE_GATE_MODULE
                + " import APPROVED_PROFILE_PATH, load_approved_profile",
                "",
                "",
                "def load(**kwargs) -> dict:",
                "    assert APPROVED_PROFILE_PATH",
                "    return load_approved_profile(**kwargs)",
                "",
            )
        ),
        "planted_both_gates.py": "\n".join(
            (
                "from " + _PHASE_TWENTY_THREE_GATE_MODULE + " import load_approved_profile",
                "from " + _PHASE_TWENTY_ONE_GATE_MODULE + " import profile_consumption_refusal",
                "",
                "",
                "def load(profile: dict, **kwargs) -> dict:",
                "    if profile_consumption_refusal(profile, **kwargs) is None:",
                "        return load_approved_profile(**kwargs)",
                "    return {}",
                "",
            )
        ),
        "planted_candidate_reader.py": "\n".join(
            (
                "from pathlib import Path",
                "",
                f"CANDIDATE = {candidate_document!r}",
                f"SCOPE = {unruled_rule_id!r}",
                "",
                "",
                "def load(root: Path) -> str:",
                "    return (root / CANDIDATE).read_text(encoding='utf-8')",
                "",
            )
        ),
    }


def test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate() -> None:
    """D23-18 (a), T-23-50: no real `demo1a_*.py` module outside the measured allowlist consumes a
    supported-control profile around the Phase 23 gate. ROADMAP criterion 2's standing half."""
    names = _all_module_names()
    assert set(_PHASE_TWENTY_THREE_MODULES) <= set(names)
    assert _gate_bypassing_consumers(_MODULE_DIR, names) == []


def test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate() -> None:
    """SEC-23-01, T-23-50: the widened sweep, over every `src/hayes_verify` module and not only
    the `demo1a_*.py` glob, is genuine enforcement rather than a declaration -- the measured count
    of outside-glob profile consumers is 0 today, and this test turns red the moment a Phase 24-27
    module of any name consumes a profile around the gate."""
    assert _gate_bypassing_consumers(_MODULE_DIR, _all_source_module_names()) == []


def test_the_widened_module_scope_fires_on_a_planted_non_demo1a_consumer(tmp_path: Path) -> None:
    """SEC-23-01, T-23-43/T-23-50's exact blind spot, made executable in both directions: a planted
    consumer module named without the `demo1a_` prefix is invisible to `_all_module_names` but
    visible to `_all_source_module_names`, and only the widened sweep reports it."""
    planted = _planted_consumer_modules()
    collector_source = planted["planted_path_reader.py"]
    clean_source = _PLANTED_CLEAN
    (tmp_path / "planted_phase25_collector.py").write_text(collector_source, encoding="utf-8")
    (tmp_path / "planted_clean_module.py").write_text(clean_source, encoding="utf-8")
    assert "planted_phase25_collector.py" not in _all_module_names(tmp_path)
    assert "planted_phase25_collector.py" in _all_source_module_names(tmp_path)
    narrow = _gate_bypassing_consumers(tmp_path, _all_module_names(tmp_path))
    wide = _gate_bypassing_consumers(tmp_path, _all_source_module_names(tmp_path))
    assert "planted_phase25_collector.py" not in narrow
    assert "planted_phase25_collector.py" in wide


def test_the_outside_glob_routing_exemptions_are_the_measured_set() -> None:
    """SEC-23-01, T-23-43: the routing sweep's outside-glob scope is declared at the measured
    nine (D30-11 widens eight to nine), pinned by set equality -- a tenth outside-glob outcome
    assigner is red.

    Phase 71 (WR66-09): the population is the tracked one F7a counts, `_routing_population()`,
    so an untracked working-tree module cannot move it
    (`test_the_routing_population_ignores_an_untracked_module`).

    CR71-WR-05 (Phase 72): an uncommitted module is not in this population until it is
    committed; `untracked_fallback_bypasses` is the second population that would surface it,
    proven on stubs in `test_an_untracked_outcome_assigning_module_is_surfaced`. Since Phase 82
    (CR72-WR-03, D82-06) it is also asserted over the real worktree, by
    `test_no_untracked_module_bypasses_the_fallback`."""
    outside = _routing_population()
    assert set(_fallback_bypasses(_MODULE_DIR, outside)) == _OUTSIDE_GLOB_ROUTING_EXEMPTIONS
    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 13


def _assert_population_ignores(
    name: str,
    outside_glob: Callable[[], tuple[str, ...]] = _outside_glob_module_names,
    tracked_names: Callable[[], frozenset[str]] = _tracked_module_names,
) -> None:
    """`name` is planted into the working-tree outside-glob list; the routing population must
    not hold it. The two populations are parameters, so a leg passes stubs."""
    assert name in outside_glob(), "the plant did not take"
    population = _routing_population(outside_glob, tracked_names)
    assert name not in population, f"the routing population counts {name}"


def test_the_routing_population_ignores_an_untracked_module(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """WR66-09, T-71-40: an untracked working-tree module never enters F8a's population. A module
    name planted into the working-tree list in memory leaves the population unchanged; with the
    tracked filter disarmed in memory the check is red; restored, it is green."""
    real = _outside_glob_module_names
    expected = _routing_population()

    def planted() -> tuple[str, ...]:
        return real() + ("zz_untracked.py",)

    def disarmed() -> frozenset[str]:
        return frozenset(real()) | {"zz_untracked.py"}

    _assert_population_ignores("zz_untracked.py", planted)
    assert _routing_population(planted) == expected
    with pytest.raises(AssertionError):
        _assert_population_ignores("zz_untracked.py", planted, disarmed)
    with capsys.disabled():
        print("RED routing_population AssertionError")
    _assert_population_ignores("zz_untracked.py", planted)
    assert _routing_population() == expected


def untracked_fallback_bypasses(
    outside_glob: Callable[[], tuple[str, ...]] = _outside_glob_module_names,
    tracked_names: Callable[[], frozenset[str]] = _tracked_module_names,
    bypasses_of: Callable[[tuple[str, ...]], list[str]] | None = None,
) -> list[str]:
    """CR71-WR-05 (Phase 72, D72-08): the second population F8a's tracked filter leaves out --
    the outside-glob modules not tracked at HEAD -- reduced to those `bypasses_of` reports as
    assigning an outcome without the fallback, sorted. `bypasses_of` defaults to
    `_fallback_bypasses` over `_MODULE_DIR`; all three are parameters, so a leg passes stubs.
    It is proven on stubs. Since Phase 82 (CR72-WR-03, D82-06) it is also asserted over the real
    worktree, whose untracked files belong to unrelated work (CLAUDE.md, protected worktree), by
    `test_no_untracked_module_bypasses_the_fallback`."""

    def on_disk(names: tuple[str, ...]) -> list[str]:
        return _fallback_bypasses(_MODULE_DIR, names)

    reporter = on_disk if bypasses_of is None else bypasses_of
    tracked = tracked_names()
    untracked = tuple(name for name in outside_glob() if name not in tracked)
    return sorted(reporter(untracked))


def _assert_untracked_bypass_surfaced(
    outside_glob: Callable[[], tuple[str, ...]],
    tracked_names: Callable[[], frozenset[str]],
    bypasses_of: Callable[[tuple[str, ...]], list[str]],
    name: str = "zz_untracked.py",
) -> None:
    """`name` is planted into the outside-glob list and reported as a bypass by the stub; the
    untracked population must surface it."""
    assert name in outside_glob(), "the plant did not take"
    surfaced = untracked_fallback_bypasses(outside_glob, tracked_names, bypasses_of)
    assert name in surfaced, f"the untracked population does not surface {name}: {surfaced}"


def test_an_untracked_outcome_assigning_module_is_surfaced(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """CR71-WR-05, T-72-36: an untracked outcome-assigning module that bypasses the fallback is
    surfaced by `untracked_fallback_bypasses`, on stubs (a planted `zz_untracked.py` name and a
    stub bypass reporter; no file is written and no real untracked file is read). An untracked
    module the stub reports as routed gives nothing. With the untracked filter disarmed in
    memory (every listed name counted as tracked) the check is red; restored, it is green."""
    real = _outside_glob_module_names
    real_tracked = _tracked_module_names()
    plant = "zz_untracked.py"

    def planted() -> tuple[str, ...]:
        return real() + (plant,)

    def tracked() -> frozenset[str]:
        return real_tracked

    def bypassing(names: tuple[str, ...]) -> list[str]:
        return [name for name in names if name == plant]

    def routed(names: tuple[str, ...]) -> list[str]:
        return []

    assert untracked_fallback_bypasses(planted, tracked, bypassing) == [plant]
    assert untracked_fallback_bypasses(planted, tracked, routed) == []
    _assert_untracked_bypass_surfaced(planted, tracked, bypassing)
    with pytest.raises(AssertionError) as caught:
        _assert_untracked_bypass_surfaced(planted, lambda: frozenset(planted()), bypassing)
    with capsys.disabled():
        print(f"RED untracked_population {type(caught.value).__name__}")
    _assert_untracked_bypass_surfaced(planted, tracked, bypassing)


def test_no_untracked_module_bypasses_the_fallback() -> None:
    """CR72-WR-03, D82-06 (Phase 82): over the real worktree, no untracked outside-glob module
    assigns an outcome without the fallback. Exposure: Wave 2D's untracked
    `evaluator_registry.py` is in this population, and unrelated Wave 2D work could turn this
    test red; a red here is read against that work first."""
    assert untracked_fallback_bypasses() == []


def _decision_reader_source() -> str:
    """The decision reader's source text, read from disk (the module is never imported here)."""
    return (_MODULE_DIR / ("ems_v2_" + "decision_reader" + ".py")).read_text(encoding="utf-8")


def decision_reader_outcome_literals(source: str) -> list[str]:
    """WR66-10: the sorted non-docstring string constants of `source` that are members of
    `contracts.CONTROL_OUTCOMES`."""
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    return sorted(
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
        and node.value in contracts.CONTROL_OUTCOMES
    )


def decision_reader_collection_names(source: str) -> list[str]:
    """WR66-10: the sorted names and attributes of `source` in `_OUTCOME_COLLECTION_NAMES`.

    CR71-WR-04 (Phase 72, D72-08): also every `import` / `from ... import` alias whose name or
    `as` name is one of them, as `_assigns_an_outcome` already checks, so an aliased import
    (`... import CONTROL_OUTCOMES as KNOWN`) is reported although no later use spells it."""
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Name) and node.id in _OUTCOME_COLLECTION_NAMES:
            found.add(node.id)
        elif isinstance(node, ast.Attribute) and node.attr in _OUTCOME_COLLECTION_NAMES:
            found.add(node.attr)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                found |= {alias.name, alias.asname} & _OUTCOME_COLLECTION_NAMES
    return sorted(found)


def _assert_reader_outcome_pin(
    source: str,
    literals_of: Callable[[str], list[str]] = decision_reader_outcome_literals,
    collections_of: Callable[[str], list[str]] = decision_reader_collection_names,
) -> None:
    """The decision reader carries exactly the one outcome literal NOT_APPLICABLE and names no
    outcome collection. Both scanners are parameters whose defaults are the real ones."""
    literals = literals_of(source)
    assert literals == ["NOT_APPLICABLE"], f"the decision reader's outcome literals: {literals}"
    collections = collections_of(source)
    assert collections == [], f"the decision reader names outcome collections: {collections}"


def test_the_decision_reader_names_only_the_not_applicable_outcome() -> None:
    """WR66-10, T-71-41: the exempt decision reader's only control-outcome literal is
    NOT_APPLICABLE (its 2.0.3 applicability result), and it names none of the outcome
    collections, so the F8a exemption cannot hide a new outcome literal."""
    _assert_reader_outcome_pin(_decision_reader_source())


def test_the_decision_reader_outcome_pin_is_load_bearing(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """WR66-10: a planted `PASS` literal and a planted `CONTROL_OUTCOMES` name each turn the pin
    red; with the literal scanner disarmed in memory the `PASS` plant passes, so the scanner is
    what refuses; restored, the plant is red again and the real source green.

    CR71-WR-04 (Phase 72, D72-08): an aliased import of an outcome collection
    (`... import CONTROL_OUTCOMES as KNOWN`, every later use spelled `KNOWN`) is reported by the
    collection scanner and turns the pin red; with the collection scanner disarmed in memory the
    aliased plant passes, so the import-alias branch is what refuses; restored, it is red again."""
    real = _decision_reader_source()
    literal_plant = real + '\nx = "PASS"\n'
    collection_plant = real + "\ny = CONTROL_OUTCOMES\n"
    alias_plant = real + "\nfrom hayes_verify.demo1a_contracts import CONTROL_OUTCOMES as KNOWN\n"
    _assert_reader_outcome_pin(real)
    assert decision_reader_outcome_literals(literal_plant) == ["NOT_APPLICABLE", "PASS"]
    assert decision_reader_collection_names(collection_plant) == ["CONTROL_OUTCOMES"]
    assert decision_reader_collection_names(
        "from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES as KNOWN\nx = KNOWN\n"
    ) == ["CONTROL_OUTCOMES"]
    assert decision_reader_collection_names(alias_plant) == ["CONTROL_OUTCOMES"]
    with pytest.raises(AssertionError):
        _assert_reader_outcome_pin(literal_plant)
    with pytest.raises(AssertionError):
        _assert_reader_outcome_pin(collection_plant)
    with pytest.raises(AssertionError) as alias_caught:
        _assert_reader_outcome_pin(alias_plant)
    with capsys.disabled():
        print("RED reader_outcome_pin AssertionError")
        print(f"RED reader_outcome_alias {type(alias_caught.value).__name__}")
    _assert_reader_outcome_pin(literal_plant, lambda _s: ["NOT_APPLICABLE"])
    _assert_reader_outcome_pin(alias_plant, collections_of=lambda _s: [])
    with pytest.raises(AssertionError):
        _assert_reader_outcome_pin(literal_plant)
    with pytest.raises(AssertionError):
        _assert_reader_outcome_pin(alias_plant)
    _assert_reader_outcome_pin(real)


# CR71-WR-03 (Phase 72): the callee names of a dynamic import, and the modules whose `as` alias
# (or whose imported name) is treated as one. String constants only; nothing here is called.
_DYNAMIC_IMPORT_CALLEES: Final[frozenset[str]] = frozenset(
    {"__import__", "import_module", "spec_from_file_location", "run_path", "exec_module"}
)
_DYNAMIC_IMPORT_MODULES: Final[frozenset[str]] = frozenset(
    {"importlib", "importlib.util", "runpy"}
)


def reader_import_problems(source: str) -> list[str]:
    """WR66-11 (R71-16): every import of the decision reader in `source`, one named problem each:
    an `Import` alias or an `ImportFrom` module (or module plus alias) whose dotted name ends in
    the reader's module name. The module name is built here, so this file gains no new
    contiguous token for the purity file's walk.

    CR71-WR-03 (Phase 72, D72-08, the review's first alternative): every dynamic-import call,
    whatever its argument -- a call whose callee is a name in `_DYNAMIC_IMPORT_CALLEES`, or a
    name bound to one of them or to the `importlib`, `importlib.util` or `runpy` module by an
    `import ... as` / `from ... import ... as` alias, or an attribute whose name is in
    `_DYNAMIC_IMPORT_CALLEES`. A computed name (`"ems_v2_" + ...`, an f-string) or an aliased
    callee is therefore no longer invisible. One problem per call node."""
    stem = "ems_v2_" + "decision_reader"

    def names_it(dotted: str) -> bool:
        return dotted.split(".")[-1] == stem

    tree = ast.parse(source)
    aliases: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            aliases.update(
                alias.asname
                for alias in node.names
                if alias.asname and alias.name in _DYNAMIC_IMPORT_MODULES
            )
        elif isinstance(node, ast.ImportFrom):
            aliases.update(
                alias.asname or alias.name
                for alias in node.names
                if (node.module or "") in _DYNAMIC_IMPORT_MODULES
                or alias.name in _DYNAMIC_IMPORT_CALLEES
            )
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            problems.extend(
                f"{node.lineno}: import {alias.name}"
                for alias in node.names
                if names_it(alias.name)
            )
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module and names_it(module):
                problems.append(f"{node.lineno}: from {module} import")
            else:
                problems.extend(
                    f"{node.lineno}: from {module or '.'} import {alias.name}"
                    for alias in node.names
                    if names_it(alias.name)
                )
        elif isinstance(node, ast.Call):
            func = node.func
            dynamic = (
                isinstance(func, ast.Name)
                and (func.id in _DYNAMIC_IMPORT_CALLEES or func.id in aliases)
            ) or (isinstance(func, ast.Attribute) and func.attr in _DYNAMIC_IMPORT_CALLEES)
            if dynamic:
                problems.append(f"{node.lineno}: dynamic import call {ast.unparse(func)}")
    return problems


def _assert_no_reader_import(
    source: str, problems_of: Callable[[str], list[str]] = reader_import_problems
) -> None:
    """`source` never imports the decision reader. The scanner is a parameter whose default is
    the real one."""
    problems = problems_of(source)
    assert problems == [], f"the source imports the decision reader: {problems}"


def test_this_file_does_not_import_the_decision_reader() -> None:
    """WR66-11, T-71-42 (R71-16, 'Fix in-seam self-check (Recommended)'): this file is admitted
    to the purity file's reader-namer set because it names the reader's file; it must never
    import the reader, statically or dynamically."""
    _assert_no_reader_import(Path(__file__).read_text(encoding="utf-8"))


def test_the_reader_import_check_is_load_bearing(capsys: pytest.CaptureFixture[str]) -> None:
    """WR66-11 (R71-16): nine planted imports -- `ImportFrom`, `Import`,
    `importlib.import_module` and `__import__`, and (CR71-WR-03, Phase 72, D72-08) a
    `+`-concatenated name, an f-string name, an aliased importlib module, an aliased
    `import_module` and `importlib.util.spec_from_file_location` -- each give exactly one
    problem and each turns the self-check red; with the scanner disarmed in memory a plant
    passes, so the scanner is what refuses; restored, the plant is red again and this file
    green."""
    stem = "ems_v2_" + "decision_reader"
    plants = (
        f"from hayes_verify import {stem}\n",
        f"import hayes_verify.{stem}\n",
        f'import importlib\nM = importlib.import_module("hayes_verify.{stem}")\n',
        f'M = __import__("hayes_verify.{stem}")\n',
        'import importlib\nM = importlib.import_module("hayes_verify.ems_v2_" + "decision_'
        + 'reader")\n',
        f'import importlib\nP = "{stem}"\nM = importlib.import_module(f"hayes_verify.{{P}}")\n',
        'import importlib as il\nM = il.import_module("hayes_verify." + NAME)\n',
        "from importlib import import_module as im\nM = im(NAME)\n",
        "import importlib.util\n"
        + 'S = importlib.util.spec_from_file_location("x", ROOT / (NAME + ".py"))\n',
    )
    own = Path(__file__).read_text(encoding="utf-8")
    _assert_no_reader_import(own)
    for plant in plants:
        assert len(reader_import_problems(plant)) == 1, plant
        with pytest.raises(AssertionError):
            _assert_no_reader_import(own + plant)
    with capsys.disabled():
        print("RED reader_import AssertionError")
    for plant in plants:
        _assert_no_reader_import(own + plant, lambda _s: [])
    for plant in plants:
        with pytest.raises(AssertionError):
            _assert_no_reader_import(own + plant)
    _assert_no_reader_import(own)


def test_the_module_scope_figures_are_the_measured_set() -> None:
    """The declared scope figures cannot drift silently: every name `_all_module_names()` returns
    is also in `_all_source_module_names()`; `_outside_glob_module_names()` holds exactly 35 names
    (the outside-glob count is pinned, not the total -- this phase grows the glob count by four
    `demo1a_`-prefixed modules, so 35 stays a tripwire for a later non-`demo1a_` module rather than
    a figure this phase's own work invalidates); and the glob and outside-glob sets partition the
    whole source-module set. Measured at plan-writing time: 46 modules excluding `__init__.py`, 11
    in the glob, 35 outside.

    Phase 29 (developer ruling 2026-09-28, "Bump to 36, pin the name (Recommended)"): the tripwire
    fired on `demo1b_contracts.py`, the first non-`demo1a_` module since Phase 23. The count is
    now 36, and that module is pinned as the only addition since Phase 23, so the next non-`demo1a_`
    module trips it again.

    Phase 30 (D30-06, developer ruling 2026-09-28): the seven pre-registered demo1b modules land
    one plan at a time, and this tripwire is bumped in the same commit as each module. The
    outside-glob count after each plan is 37, 38, 40, 42, 43 (30-01, 30-03, 30-04, 30-05, 30-06;
    30-02, 30-07 and 30-08 add no new outside-glob module). This edit lands the last: plan 30-06
    adds `demo1b_evidence_acquisition.py`, taking the count from 42 to 43 and completing the
    seven-module set (eight names, with `demo1b_contracts.py`).

    Phase 31 (D31-03, developer selection 2026-09-30, 'New demo1b entry module (Recommended)'):
    the entry module demo1b_run.py is pre-registered and lands in the same commit as this bump,
    taking the count from 43 to 44.

    Phase 34 (D34-13, developer selection 2026-10-04): the pure derivation module
    demo3_support_derivation.py is pre-registered and lands in the same commit as this bump,
    taking the count from 44 to 45.

    Phase 35 (R35-P1, developer selection 2026-10-05, 'Bump 45→47, two modules (Recommended)'):
    the orchestrator demo2_evidence_acquisition.py and the seam module
    demo2_supplied_artifact_seam.py are pre-registered and land in the same commit as this
    bump, taking the count from 45 to 47.

    Phase 36 (R36-P2, developer selection 2026-10-07, '3 modules: 47→50, 9→10 (Recommended)'):
    the comparison engine demo3_comparison_kinds.py, the collectors demo3_control_collectors.py and
    the evaluators demo3_control_evaluators.py are pre-registered and land in the same commit as
    this bump, taking the count from 47 to 50.

    Phase 37 (R37-P1, developer selection 2026-10-09, 'Pre-register 2, 50 -> 52 (Recommended)'):
    the fixture entry demo3_fixture_run.py and the launcher fixture_package_launcher.py are
    pre-registered, and each lands in the same commit as its bump. The count goes from 50 to 51
    with the entry and from 51 to 52 with the launcher.

    Phase 41 (D41-13 and P41-01, developer selections 2026-10-17, 'Two steps 52->53->54
    (Recommended)'): the lifecycle module run_service_lifecycle.py and the request module
    run_service_request.py are pre-registered, and each lands in the same commit as its bump. The
    count goes from 52 to 53 with the lifecycle module (plan 41-02) and from 53 to 54 with the
    request module (plan 41-03); the count outside new_since_phase_23 stays 35.

    Phase 42 (D42-08 and D42-09, developer selections 2026-10-18, 'Two steps 54->55->56
    (Recommended)'): the pure chain module run_service_chain.py and the impure store module
    run_service_store.py are pre-registered, and each lands in the same commit as its bump. The
    count goes from 54 to 55 with the chain module (plan 42-01) and from 55 to 56 with the store
    module (plan 42-02); the count outside new_since_phase_23 stays 35.

    Phase 43 (D43-15, developer selection 2026-10-20, 'terminal (pure) + entry (Recommended)'):
    the pure terminal module run_service_terminal.py and the impure entry module
    run_service_entry.py are pre-registered, and each lands in the same commit as its bump. The
    count goes from 56 to 57 with the terminal module (plan 43-02) and from 57 to 58 with the
    entry module (plan 43-04); the count outside new_since_phase_23 stays 35.

    Phase 44 (D44-18, developer selection 2026-10-24, 'One new pure module,
    run_service_recovery.py'): the pure recovery module run_service_recovery.py lands in the same
    commit as its bump. The count goes from 58 to 59 (plan 44-03); the count outside
    new_since_phase_23 stays 35.

    Phase 45 (D45-09, developer selection 2026-10-31, 'One new module,
    run_service_retained.py'): the retained-replay module run_service_retained.py lands in the
    same commit as its bump. The count goes from 59 to 60 (plan 45-02); the count outside
    new_since_phase_23 stays 35.

    Phase 66 (66-DIAGNOSIS.md F7a): the three sets count only the modules tracked at HEAD (read
    from HEAD's tree through the read-only git reader), so an untracked working-tree module no
    longer moves them. The Phase 45 pin of 60 had counted one untracked module; the tracked count
    is 61 after ems_v2_decision_reader.py (61-01) and ems_v2_run_records.py (62-03), and
    ems_v2_run_records.py joins new_since_phase_23, so the count outside it stays 35.

    Phase 68 (R68-05, developer selection 2026-12-01, 'Adopt seam + bump (Recommended)'): the
    fetch module riskmvp_fetch.py lands in the same commit as this bump. The count goes from 61
    to 62, and riskmvp_fetch.py joins new_since_phase_23, so the count outside it stays 35.

    Phase 71 (WR66-09): the tracked set is `_tracked_module_names()`, the one population F8a
    also reads; the figures and assertions are unchanged.

    Phase 82 (R80-33, the Phase 80 sitting ruling "Fix in Phase 82 (Recommended)"; D82-07): the
    five demo5 modules demo5_semantics.py (ff0fd01539, 76-03), demo5_labels.py (4847ce7a97,
    76-04), demo5_read_model.py (e2cd9c0f1a, 76-06), demo5_citations.py (5f8e0587a4, 77-01) and
    demo5_report.py (44b5b80e32, 77-02) join new_since_phase_23; the tracked count goes from 62
    to 67, and the count outside new_since_phase_23 stays 35.

    Phase 88 (OQ-9, ruling "Bump per phase, named (Recommended)"; plan 88-01):
    demo6_console_records.py joins new_since_phase_23; the tracked count goes from 67 to 68, and
    the count outside new_since_phase_23 stays 35.

    Phase 88 (OQ-9; plan 88-02): demo6_console.py joins new_since_phase_23; the tracked count goes
    from 68 to 69, and the count outside new_since_phase_23 stays 35.

    Phase 89 (OQ-9, ruling "Bump per phase, named (Recommended)"; plan 89-03):
    demo6_console_pages.py joins new_since_phase_23; the tracked count goes from 69 to 70, and the
    count outside new_since_phase_23 stays 35.

    Phase 89 (OQ-9, ruling "Bump per phase, named (Recommended)"; plan 89-04):
    demo6_console_server.py joins new_since_phase_23; the tracked count goes from 70 to 71, and
    the count outside new_since_phase_23 stays 35.

    Phase 90 (OQ-9, ruling "Bump per phase, named (Recommended)"; plan 90-07):
    demo6_console_views.py joins new_since_phase_23; the tracked count goes from 71 to 72, and
    the count outside new_since_phase_23 stays 35."""
    tracked = _tracked_module_names()
    all_source = set(_all_source_module_names()) & tracked
    globbed = set(_all_module_names()) & tracked
    outside = set(_outside_glob_module_names()) & tracked
    new_since_phase_23 = frozenset(
        {
            "demo1b_contracts.py",
            "demo1b_github_transport.py",
            "demo1b_live_target_resolution.py",
            "demo1b_live_repository_evidence_provider.py",
            "demo1b_live_platform_evidence_provider.py",
            "demo1b_retained_response_writer.py",
            "demo1b_retained_response_replay_provider.py",
            "demo1b_evidence_acquisition.py",
            "demo1b_run.py",
            "demo3_support_derivation.py",
            "demo2_evidence_acquisition.py",
            "demo2_supplied_artifact_seam.py",
            "demo3_comparison_kinds.py",
            "demo3_control_collectors.py",
            "demo3_control_evaluators.py",
            "demo3_fixture_run.py",
            "fixture_package_launcher.py",
            "run_service_lifecycle.py",
            "run_service_request.py",
            "run_service_chain.py",
            "run_service_store.py",
            "run_service_terminal.py",
            "run_service_entry.py",
            "run_service_recovery.py",
            "run_service_retained.py",
            "ems_v2_run_records.py",
            "riskmvp_fetch.py",
            "demo5_semantics.py",
            "demo5_labels.py",
            "demo5_read_model.py",
            "demo5_citations.py",
            "demo5_report.py",
            "demo6_console_records.py",
            "demo6_console.py",
            "demo6_console_pages.py",
            "demo6_console_server.py",
            "demo6_console_views.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 72
    assert "demo1b_contracts.py" in outside
    assert new_since_phase_23 <= outside
    assert len(outside - new_since_phase_23) == 35
    assert globbed.isdisjoint(outside)
    assert globbed | outside == all_source


def test_the_consumer_sweep_fires_on_a_planted_consumer(tmp_path: Path) -> None:
    """The consumer sweep, handed six planted modules through the same entry, reports the four
    that consume a profile around the gate, the one that reaches a Phase 21 consume function while
    importing the Phase 23 gate, and the one that reads the candidate while taking an unruled rule
    id as scope -- five bypassing modules out of six planted -- and not the one that consumes only
    through the gate."""
    planted = _planted_consumer_modules()
    for name, source in planted.items():
        (tmp_path / name).write_text(source, encoding="utf-8")
    names = tuple(sorted(planted))
    assert _consuming_modules(tmp_path, names) == list(names)
    assert _gate_bypassing_consumers(tmp_path, names) == [
        "planted_both_gates.py",
        "planted_candidate_reader.py",
        "planted_path_reader.py",
        "planted_phase21_consumer.py",
        "planted_schema_validator.py",
    ]


def test_the_consumer_allowlist_is_the_measured_set() -> None:
    """The flagged-before-allowlist set over the real modules is exactly the five-name allowlist,
    and each allowlisted module is a real module."""
    flagged = _consuming_modules(_MODULE_DIR, _all_module_names())
    assert set(flagged) == _CONSUMER_ALLOWLIST
    assert _CONSUMER_ALLOWLIST <= set(_all_module_names())


def test_the_consumer_predicate_arms_are_the_measured_set() -> None:
    """VER-23-01: the mapping from real `src/hayes_verify` module name to
    `_profile_consumption_arms` is exactly the five-entry measurement this task records -- the
    check that makes every later allowlist claim verifiable rather than asserted."""
    names = tuple(sorted(p.name for p in _MODULE_DIR.glob("*.py") if p.name != "__init__.py"))
    measured = {
        name: _profile_consumption_arms(source)
        for name, source in _module_sources(_MODULE_DIR, names).items()
    }
    flagged = {name: arms for name, arms in measured.items() if arms}
    assert flagged == {
        "demo1a_contracts.py": frozenset({"consumer_name"}),
        "demo1a_profile_ancestry.py": frozenset({"approved_literal", "candidate_literal"}),
        "demo1a_profile_approval_gate.py": frozenset(
            {"approved_literal", "consumer_name", "schema_name"}
        ),
        "demo1a_profile_conditions.py": frozenset({"unruled_rule_id"}),
        "demo1a_profile_consumption_gate.py": frozenset({"consumer_name"}),
    }


def test_the_candidate_arm_fires_on_a_planted_candidate_reader(tmp_path: Path) -> None:
    """VER-23-01's load-bearing leg: a planted module that reads the pre-ruling candidate document
    and takes an unruled rule id as its own scope triggers both the `candidate_literal` and
    `unruled_rule_id` arms, and is reported by the gate-bypassing sweep."""
    planted = _planted_consumer_modules()
    source = planted["planted_candidate_reader.py"]
    (tmp_path / "planted_candidate_reader.py").write_text(source, encoding="utf-8")
    assert {"candidate_literal", "unruled_rule_id"} <= _profile_consumption_arms(source)
    assert _gate_bypassing_consumers(tmp_path, ("planted_candidate_reader.py",)) == [
        "planted_candidate_reader.py"
    ]


def test_the_unruled_rule_ids_are_derived_from_the_membership_rules() -> None:
    """`_RULED_RULE_ID` cannot drift from the vocabulary it was ruled out of: it is a member of
    `conditions.MEMBERSHIP_RULES`, `_UNRULED_RULE_IDS` holds exactly the other five, and
    `_RULED_RULE_ID` is the prefix of exactly one label offered at M2."""
    assert _RULED_RULE_ID in conditions.MEMBERSHIP_RULES
    assert _UNRULED_RULE_IDS == frozenset(conditions.MEMBERSHIP_RULES) - {_RULED_RULE_ID}
    assert len(_UNRULED_RULE_IDS) == 5
    assert _RULED_RULE_ID not in _UNRULED_RULE_IDS
    matches = [label for label, rule in gate.RULE_BY_M2_OPTION.items() if rule == _RULED_RULE_ID]
    assert len(matches) == 1, matches


def test_the_conditions_module_declares_the_rule_vocabulary_without_consuming_a_profile() -> None:
    """The conditions module's allowlist entry is earned by this computation, not by the comment
    beside it: its arms are exactly `{"unruled_rule_id"}`, it consumes through neither gate, and
    it carries no consumer name, no approved-profile literal and no schema-name literal."""
    source = _module_sources(_MODULE_DIR, ("demo1a_profile_conditions.py",))[
        "demo1a_profile_conditions.py"
    ]
    arms = _profile_consumption_arms(source)
    assert arms == frozenset({"unruled_rule_id"})
    assert _consumes_through_the_gate(source) is False
    tokens = _named_tokens(ast.parse(source))
    assert tokens & _CONSUMER_NAMES == set()
    assert tokens & _PHASE_TWENTY_ONE_CONSUME_NAMES == set()
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    fired_ids = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
        and node.value in _UNRULED_RULE_IDS
    }
    assert fired_ids
    assert fired_ids <= set(conditions.MEMBERSHIP_RULES)


def test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it() -> None:
    """The ancestry module's allowlist entry, earned mechanically rather than asserted in prose:
    by AST it performs no file-read call, imports nothing from the two gates or the contracts
    module, and carries both the approved-profile literal and the candidate literal -- the latter
    an element of its pinned Phase 23 declared path set -- only as elements of pinned collections,
    never as a call argument."""
    source = _module_sources(_MODULE_DIR, ("demo1a_profile_ancestry.py",))[
        "demo1a_profile_ancestry.py"
    ]
    assert _consumes_a_profile(source)
    assert _approved_path_consumption_offences(source) == []
    assert _approved_path_consumption_offences(source, token=_CANDIDATE_PROFILE_TOKEN) == []


def test_the_ancestry_justification_check_fires_on_a_planted_read(tmp_path: Path) -> None:
    """Load-bearing: an in-memory copy of the real ancestry module with a read of the path it
    names planted onto the end is reported by the same computation, on both counts -- the read
    call and the literal handed to a call."""
    real = _module_sources(_MODULE_DIR, ("demo1a_profile_ancestry.py",))[
        "demo1a_profile_ancestry.py"
    ]
    document = f"docs/demo1a/{_APPROVED_PROFILE_TOKEN}.json"
    planted_read = "\n".join(
        (
            "",
            "",
            "def _planted_load() -> str:",
            f"    return Path({document!r}).read_text(encoding='utf-8')",
            "",
        )
    )
    (tmp_path / "planted_ancestry_read.py").write_text(real + planted_read, encoding="utf-8")
    planted = _module_sources(tmp_path, ("planted_ancestry_read.py",))[
        "planted_ancestry_read.py"
    ]
    offences = _approved_path_consumption_offences(planted)
    assert len(offences) == 2, offences
    assert [offence.split(": ", 1)[1] for offence in offences] == [
        "approved-profile literal as a call argument",
        "call .read_text",
    ]
