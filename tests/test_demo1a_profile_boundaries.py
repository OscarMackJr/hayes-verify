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
    }
)


def _all_module_names(directory: Path = _MODULE_DIR) -> tuple[str, ...]:
    """Every `demo1a_*.py` module under `directory`, sorted."""
    return tuple(sorted(path.name for path in directory.glob("demo1a_*.py")))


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
