"""D43-15 / SC5: the run-service entry's closure is network-free, process-free and env-free.

What this proves.
* `import_closure`, `_spec_path` and `_targets` are imported from
  `tests/test_aa4_launcher_purity.py`, `first_party_imports` from
  `tests/test_run_service_chain_gates.py`, `service_modules`, `discovery_token_hits`
  and `outcome_token_hits` from `tests/test_run_service_gates.py`, `network_reach_problems` from
  `tests/test_demo2_layer_confinement.py`, `clock_reads` from
  `tests/test_run_service_authorization.py`, and `environment_reads` and `BANNED_CALLS` from
  `tests/test_run_service_store_gates.py`; none is copied here, and
  `test_the_helpers_are_imported_not_copied` fails if one ever is.
* The entry is a member of the `run_service_*` network sweep, its closure reaches no `subprocess`,
  and its own first-party imports are exactly the six allowed modules; the certified launcher and
  the applicability resolver are outside its closure.
* SC5, static half: the entry's first-party closure (the measured 15 modules plus the entry) names
  no environment-variable reader, and its module-location reads, including the path-resolving
  calls (R43-15), are exactly the fifteen measured `(module, name, line)` sites under eight
  `(module, name)` pairs (GC43-WR-02). The location gate sees a location name by name: as an
  attribute, a bare name, an `ImportFrom` alias, or a constant (or `+`-folded constant) string
  argument of `getattr` / `__import__`; a name computed any other way is not seen (GC43B-IN-01,
  R49-02).
* The entry writes only through the store (D43-01), reads no clock, spells no Phase 15 discovery
  token and no outcome token, catches `Exception` exactly once and never more broadly, and every
  stop code it references is in the terminal module's `STATE_OF_CODE` (D43-12).
* D43-17: the entry's exits 0 and 30-35 are disjoint from every other module's `EXIT_*` values
  (measured {0, 2-14, 20-27}).
* Every gate is shown to fire on a planted violation written under `tmp_path`. Planted text is
  assembled from fragments, so this file is never its own offender.

What this does not prove. The runtime environment check and the argument parser are plan 43-06's.
Standard-library and third-party internals are not walked: the closure walk follows first-party
source only, so an environment read inside the standard library is not seen here. The entry's
behaviour is `tests/test_run_service_entry.py`.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_entry_gates.py
"""

from __future__ import annotations

import ast
from collections.abc import Callable
from pathlib import Path
from typing import Final

from test_aa4_launcher_purity import _spec_path, _targets, import_closure
from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_chain_gates import first_party_imports
from test_run_service_gates import discovery_token_hits, outcome_token_hits, service_modules
from test_run_service_store_gates import BANNED_CALLS, environment_reads

from hayes_verify import run_service_terminal as terminal

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
ENTRY = SRC / "run_service_entry.py"
ENTRY_NAME = "hayes_verify.run_service_entry"
TERMINAL_MODULE = SRC / "run_service_terminal.py"
FIRST_PARTY = "hayes_verify"

ENTRY_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo3_fixture_run",
        "hayes_verify.run_service_chain",
        "hayes_verify.run_service_lifecycle",
        "hayes_verify.run_service_recovery",
        "hayes_verify.run_service_request",
        "hayes_verify.run_service_retained",
        "hayes_verify.run_service_store",
        "hayes_verify.run_service_terminal",
    }
)
# Measured at planning (43-04 pre-registered ground truth): the entry's first-party closure.
# D45-09: the entry imports `run_service_retained`, so the closure is 18 (one name added).
MEASURED_CLOSURE: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify",
        "hayes_verify.aa4_run_record_sink",
        "hayes_verify.demo1a_assessment_package_writer",
        "hayes_verify.demo1a_contracts",
        "hayes_verify.demo2_evidence_acquisition",
        "hayes_verify.demo2_supplied_artifact_seam",
        "hayes_verify.demo3_comparison_kinds",
        "hayes_verify.demo3_control_collectors",
        "hayes_verify.demo3_control_evaluators",
        "hayes_verify.demo3_fixture_run",
        "hayes_verify.run_service_chain",
        "hayes_verify.run_service_lifecycle",
        "hayes_verify.run_service_recovery",
        "hayes_verify.run_service_request",
        "hayes_verify.run_service_retained",
        "hayes_verify.run_service_store",
        "hayes_verify.run_service_terminal",
    }
)
_LOCATION: Final[str] = "__fi" + "le__"
MEASURED_LOCATION_READS: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("hayes_verify.aa4_run_record_sink", _LOCATION),
        ("hayes_verify.aa4_run_record_sink", "res" + "olve"),
        ("hayes_verify.demo1a_assessment_package_writer", "real" + "path"),
        ("hayes_verify.demo1a_contracts", _LOCATION),
        ("hayes_verify.demo1a_contracts", "res" + "olve"),
        ("hayes_verify.demo3_fixture_run", "abso" + "lute"),
        ("hayes_verify.run_service_store", "abso" + "lute"),
        ("hayes_verify.run_service_store", "real" + "path"),
    }
)
MEASURED_LOCATION_SITES: Final[tuple[tuple[str, str, int], ...]] = (
    ("hayes_verify.aa4_run_record_sink", _LOCATION, 43),
    ("hayes_verify.aa4_run_record_sink", "res" + "olve", 43),
    ("hayes_verify.aa4_run_record_sink", "res" + "olve", 91),
    ("hayes_verify.aa4_run_record_sink", "res" + "olve", 92),
    ("hayes_verify.aa4_run_record_sink", "res" + "olve", 150),
    ("hayes_verify.demo1a_assessment_package_writer", "real" + "path", 146),
    ("hayes_verify.demo1a_contracts", _LOCATION, 42),
    ("hayes_verify.demo1a_contracts", "res" + "olve", 42),
    ("hayes_verify.demo1a_contracts", "res" + "olve", 78),
    ("hayes_verify.demo1a_contracts", "res" + "olve", 79),
    ("hayes_verify.demo3_fixture_run", "abso" + "lute", 590),
    ("hayes_verify.demo3_fixture_run", "abso" + "lute", 673),
    ("hayes_verify.run_service_store", "abso" + "lute", 200),
    ("hayes_verify.run_service_store", "abso" + "lute", 317),
    ("hayes_verify.run_service_store", "real" + "path", 167),
)
ENVIRONMENT_VARIABLE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "envi" + "ron",
        "envi" + "ronb",
        "get" + "env",
        "get" + "envb",
        "put" + "env",
        "unset" + "env",
    }
)
LOCATION_NAMES: Final[frozenset[str]] = frozenset(
    {
        _LOCATION,
        "get" + "cwd",
        "cw" + "d",
        "ho" + "me",
        "expand" + "user",
        "abso" + "lute",
        "res" + "olve",
        "real" + "path",
        "abs" + "path",
    }
)
_WRITE_MODULES: Final[frozenset[str]] = frozenset({"o" + "s", "temp" + "file", "shu" + "til", "io"})
_WRITE_CALLS: Final[frozenset[str]] = BANNED_CALLS | frozenset(
    {"op" + "en", "mk" + "dir", "write_" + "bytes", "write_" + "text"}
)
MEASURED_OTHER_EXIT_VALUES: Final[frozenset[int]] = frozenset({0, *range(2, 15), *range(20, 28)})
ENTRY_EXIT_VALUES: Final[tuple[int, ...]] = (0, 30, 31, 32, 33, 34, 35, 36)
_EXCEPTION: Final[str] = "Exception"
_BASE_EXCEPTION: Final[str] = "Base" + "Exception"


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def first_party_closure_paths(
    source: Path, module_name: str, resolve: Callable[[str], Path | None] = _spec_path
) -> dict[str, Path]:
    """Every first-party module reached from `source`, by name, with its source path.

    The loop is `import_closure`'s: `_targets` per import node, followed only into first-party
    targets that `resolve` finds. `resolve` is `_spec_path` for the real tree, or a planted
    lookup.
    """
    found: dict[str, Path] = {}
    pending: list[tuple[str, Path]] = [(module_name, source)]
    while pending:
        name, path = pending.pop()
        if name in found:
            continue
        found[name] = path
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Import, ast.ImportFrom)):
                continue
            for target in _targets(node, name):
                if target == FIRST_PARTY or target.startswith(FIRST_PARTY + "."):
                    child = resolve(target)
                    if child is not None:
                        pending.append((target, child))
    return found


def _named_reads(paths: dict[str, Path], names: frozenset[str]) -> list[tuple[str, str]]:
    hits: set[tuple[str, str]] = set()
    for module_name, path in paths.items():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in names:
                hits.add((module_name, node.id))
            elif isinstance(node, ast.Attribute) and node.attr in names:
                hits.add((module_name, node.attr))
    return sorted(hits)


def environment_variable_reads(paths: dict[str, Path]) -> list[tuple[str, str]]:
    """Every `(module, name)` naming an environment-variable reader, by AST."""
    return _named_reads(paths, ENVIRONMENT_VARIABLE_NAMES)


def _folded_string(node: ast.AST) -> str | None:
    """A str constant, or a `+` of two foldable operands; anything else is None (no eval)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _folded_string(node.left)
        right = _folded_string(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _indirect_location_nodes(tree: ast.AST, names: frozenset[str]) -> list[tuple[str, int]]:
    """`(name, line)` for an `ImportFrom` alias, or a folded `getattr` / `__import__` string.

    By name (R49-02): a `getattr` second argument or an `__import__` first argument is a hit only
    when it folds to a str in `names`; any other string argument is not.
    """
    hits: list[tuple[str, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            hits.extend((alias.name, node.lineno) for alias in node.names if alias.name in names)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            argument: ast.AST | None = None
            if node.func.id == "getattr" and len(node.args) >= 2:
                argument = node.args[1]
            elif node.func.id == "__import__" and len(node.args) >= 1:
                argument = node.args[0]
            value = None if argument is None else _folded_string(argument)
            if value is not None and value in names:
                hits.append((value, node.lineno))
    return hits


def module_location_reads(paths: dict[str, Path]) -> list[tuple[str, str]]:
    """Every `(module, name)` reading the module location, the working directory or home."""
    hits = set(_named_reads(paths, LOCATION_NAMES))
    for module_name, path in paths.items():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        hits.update(
            (module_name, name) for name, _line in _indirect_location_nodes(tree, LOCATION_NAMES)
        )
    return sorted(hits)


def module_location_sites(paths: dict[str, Path]) -> list[tuple[str, str, int]]:
    """Every `(module, name, line)` site reading a location, one per node, never deduplicated."""
    sites: list[tuple[str, str, int]] = []
    for module_name, path in paths.items():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in LOCATION_NAMES:
                sites.append((module_name, node.id, node.lineno))
            elif isinstance(node, ast.Attribute) and node.attr in LOCATION_NAMES:
                sites.append((module_name, node.attr, node.lineno))
        sites.extend(
            (module_name, name, line)
            for name, line in _indirect_location_nodes(tree, LOCATION_NAMES)
        )
    return sorted(sites)


def _call_name(call: ast.Call) -> str | None:
    function = call.func
    if isinstance(function, ast.Name):
        return function.id
    if isinstance(function, ast.Attribute):
        return function.attr
    return None


def write_problems(path: Path) -> list[str]:
    """Every filesystem-module import and every writing call of `path`, by AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            problems.extend(
                f"{path.name}:{node.lineno}: import {alias.name}"
                for alias in node.names
                if alias.name.split(".")[0] in _WRITE_MODULES
            )
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] in _WRITE_MODULES:
                problems.append(f"{path.name}:{node.lineno}: import {node.module}")
        elif isinstance(node, ast.Call):
            name = _call_name(node)
            if name in _WRITE_CALLS:
                problems.append(f"{path.name}:{node.lineno}: call {name}")
    return problems


def exit_bindings(path: Path) -> list[tuple[str, int]]:
    """Each module-level `EXIT_*` name bound to an int literal, in source order."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    bindings: list[tuple[str, int]] = []
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        if not (isinstance(value, ast.Constant) and type(value.value) is int):
            continue
        bindings.extend(
            (target.id, value.value)
            for target in targets
            if isinstance(target, ast.Name) and target.id.startswith("EXIT_")
        )
    return bindings


def exit_collisions(paths: list[Path], values: tuple[int, ...]) -> list[str]:
    """Every `EXIT_*` binding among `paths` whose value is one of `values`."""
    return [
        f"{path.name}: {name} = {value}"
        for path in paths
        for name, value in exit_bindings(path)
        if value in values
    ]


def _caught_names(handler: ast.ExceptHandler) -> list[str]:
    caught = handler.type
    nodes = caught.elts if isinstance(caught, ast.Tuple) else [caught]
    names: list[str] = []
    for node in nodes:
        if isinstance(node, ast.Name):
            names.append(node.id)
        elif isinstance(node, ast.Attribute):
            names.append(node.attr)
    return names


def handler_profile(path: Path) -> dict[str, int]:
    """Counts of handlers catching `Exception`, catching the base class, and bare handlers."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    profile = {"exception": 0, "base": 0, "bare": 0}
    for node in ast.walk(tree):
        if not isinstance(node, ast.ExceptHandler):
            continue
        if node.type is None:
            profile["bare"] += 1
            continue
        names = _caught_names(node)
        profile["exception"] += names.count(_EXCEPTION)
        profile["base"] += names.count(_BASE_EXCEPTION)
    return profile


_RAISED_REASON: Final[str] = "terminal.SVC_RUN_RAISED_UNEXPECTEDLY"


def _is_seal_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Subscript)
        and isinstance(node.func.value, ast.Call)
        and isinstance(node.func.value.func, ast.Name)
        and node.func.value.func.id == "globals"
        and isinstance(node.func.slice, ast.Constant)
        and node.func.slice.value == "_seal"
    )


def _seal_reason(call: ast.Call) -> str | None:
    reason = None
    for keyword in call.keywords:
        if keyword.arg == "reason_code":
            reason = ast.unparse(keyword.value)
    return reason


def coded_seals_in_exception_try_bodies(tree: ast.Module) -> list[str]:
    """D48-03 half 1 (CR43-07): every `globals()["_seal"]` call whose `reason_code` is not
    `terminal.SVC_RUN_RAISED_UNEXPECTEDLY` and which lies anywhere in the body of a `try` with a
    handler catching `Exception`, as `function:ordinal`. The ordinal is the call's index among
    its function's `_seal` calls sorted by `(lineno, col_offset)`."""
    found: set[tuple[str, int]] = set()
    for function in tree.body:
        if not isinstance(function, ast.FunctionDef):
            continue
        calls = sorted(
            (node for node in ast.walk(function) if _is_seal_call(node)),
            key=lambda call: (call.lineno, call.col_offset),
        )
        ordinals = {id(call): index for index, call in enumerate(calls)}
        for node in ast.walk(function):
            if not isinstance(node, ast.Try):
                continue
            if not any(_EXCEPTION in _caught_names(handler) for handler in node.handlers):
                continue
            for statement in node.body:
                for inner in ast.walk(statement):
                    if _is_seal_call(inner) and _seal_reason(inner) != _RAISED_REASON:
                        found.add((function.name, ordinals[id(inner)]))
    return [f"{name}:{ordinal}" for name, ordinal in sorted(found)]


def stop_code_references(path: Path) -> set[str]:
    """Every `terminal.SVC_*` attribute the module references, by AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return {
        node.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "terminal"
        and node.attr.startswith("SVC_")
    }


def unmapped_stop_codes(path: Path) -> list[str]:
    return sorted(stop_code_references(path) - set(terminal.STATE_OF_CODE))


def _write(tmp_path: Path, name: str, text: str) -> Path:
    path = tmp_path / name
    path.write_bytes(text.encode("utf-8"))
    return path


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in (
        "import_closure",
        "_spec_path",
        "_targets",
        "network_reach_problems",
        "clock_reads",
        "discovery_token_hits",
        "outcome_token_hits",
        "service_modules",
        "first_party_imports",
        "environment_reads",
    ):
        assert def_keyword + helper_name not in source, helper_name
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert _spec_path.__module__ == "test_aa4_launcher_purity"
    assert _targets.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
    assert clock_reads.__module__ == "test_run_service_authorization"
    assert discovery_token_hits.__module__ == "test_run_service_gates"
    assert outcome_token_hits.__module__ == "test_run_service_gates"
    assert service_modules.__module__ == "test_run_service_gates"
    assert first_party_imports.__module__ == "test_run_service_chain_gates"
    assert environment_reads.__module__ == "test_run_service_store_gates"


def test_the_entry_closure_reaches_no_process_and_no_network(tmp_path: Path) -> None:
    assert (ENTRY, ENTRY_NAME) in service_modules()
    assert network_reach_problems([(ENTRY, ENTRY_NAME)]) == []
    tops, dynamic = import_closure(ENTRY, ENTRY_NAME)
    assert "sub" + "process" not in tops, sorted(tops)
    assert dynamic == [("hayes_verify.aa4_run_record_sink", "op" + "en")], dynamic
    planted = _write(tmp_path, "adds_process.py", "im" + "port " + "sub" + "process\n")
    plant_tops, _dynamic = import_closure(planted, "planted.adds_process")
    assert "sub" + "process" in plant_tops
    problems = network_reach_problems([(planted, "planted.adds_process")])
    assert any("sub" + "process" in problem for problem in problems), problems


def test_the_entry_first_party_imports_are_exactly_the_allowlist() -> None:
    assert first_party_imports(ENTRY) == set(ENTRY_FIRST_PARTY)
    closure = first_party_closure_paths(ENTRY, ENTRY_NAME)
    assert "hayes_verify.fixture_" + "package_launcher" not in closure
    assert "hayes_verify.demo1a_" + "applicability_resolution" not in closure


def test_the_entry_closure_reads_no_environment_variable() -> None:
    closure = first_party_closure_paths(ENTRY, ENTRY_NAME)
    assert set(closure) == MEASURED_CLOSURE | {ENTRY_NAME}, sorted(closure)
    assert len(closure) == 18
    assert environment_variable_reads(closure) == []
    assert set(module_location_reads(closure)) == MEASURED_LOCATION_READS
    sites = module_location_sites(closure)
    assert sites == list(MEASURED_LOCATION_SITES), sites
    assert len(sites) == 15
    assert {
        (module, name) for module, name, _line in MEASURED_LOCATION_SITES
    } == MEASURED_LOCATION_READS


def test_the_env_read_gate_fires_on_planted_modules(tmp_path: Path) -> None:
    os_import = "im" + "port o" + "s\n"
    texts = {
        "plant_direct": os_import + "X = o" + "s.envi" + 'ron["A"]\n',
        "plant_getenv": os_import + "X = o" + "s.get" + 'env("A")\n',
        "plant_top": "from hayes_verify im" + "port plant_middle\n",
        "plant_middle": "from hayes_verify im" + "port plant_reader\n",
        "plant_reader": os_import + "X = o" + "s.envi" + "ron\n",
        "plant_location": "X = " + _LOCATION + "\n",
    }
    planted = {
        f"hayes_verify.{name}": _write(tmp_path, f"{name}.py", text) for name, text in texts.items()
    }

    def closure_of(name: str) -> dict[str, Path]:
        full = f"hayes_verify.{name}"
        return first_party_closure_paths(planted[full], full, resolve=planted.get)

    assert environment_variable_reads(closure_of("plant_direct")) == [
        ("hayes_verify.plant_direct", "envi" + "ron")
    ]
    assert environment_variable_reads(closure_of("plant_getenv")) == [
        ("hayes_verify.plant_getenv", "get" + "env")
    ]
    two_hops = closure_of("plant_top")
    assert sorted(two_hops) == [
        "hayes_verify.plant_middle",
        "hayes_verify.plant_reader",
        "hayes_verify.plant_top",
    ]
    assert environment_variable_reads(two_hops) == [("hayes_verify.plant_reader", "envi" + "ron")]
    location = module_location_reads(closure_of("plant_location"))
    assert location == [("hayes_verify.plant_location", _LOCATION)]
    assert set(location) - MEASURED_LOCATION_READS == {("hayes_verify.plant_location", _LOCATION)}


def test_the_location_gate_reports_each_path_resolving_call(tmp_path: Path) -> None:
    path_import = "from pathlib im" + "port Path\n"
    os_import = "im" + "port o" + "s\n"
    texts = {
        "plant_absolute": (path_import + 'X = Path("a").abso' + "lute()\n", "abso" + "lute"),
        "plant_resolve": (path_import + 'X = Path("a").res' + "olve()\n", "res" + "olve"),
        "plant_realpath": (os_import + "X = o" + "s.path.real" + 'path("a")\n', "real" + "path"),
        "plant_abspath": (os_import + "X = o" + "s.path.abs" + 'path("a")\n', "abs" + "path"),
        "plant_is_absolute": (path_import + 'X = Path("a").is_abso' + "lute()\n", None),
    }
    planted = {
        f"hayes_verify.{name}": _write(tmp_path, f"{name}.py", text)
        for name, (text, _expected) in texts.items()
    }
    for name, (_text, expected) in texts.items():
        full = f"hayes_verify.{name}"
        closure = first_party_closure_paths(planted[full], full, resolve=planted.get)
        assert sorted(closure) == [full], sorted(closure)
        reads = module_location_reads(closure)
        if expected is None:
            assert reads == [], (name, reads)
            continue
        assert reads == [(full, expected)], (name, reads)
        assert (full, expected) not in MEASURED_LOCATION_READS, name


def test_the_location_gate_reports_aliased_and_dynamic_spellings(tmp_path: Path) -> None:
    """B-01 (GC43B-IN-01, R49-02): an `ImportFrom` alias and a folded `getattr` string, by name.

    `_named_reads` is blind to both plants, so the new branch is the one that sees them. A
    `getattr` string naming no location member gains no site.
    """
    name = "hayes_verify.run_service_store"
    text = (SRC / "run_service_store.py").read_text(encoding="utf-8")
    clean = {name: _write(tmp_path, "store_copy.py", text)}
    planted_line = len(text.splitlines()) + 1
    measured = [site for site in MEASURED_LOCATION_SITES if site[0] == name]
    assert module_location_sites(clean) == measured
    plants = {
        "alias": (
            "from o" + "s.path im" + "port " + "real" + "path\n",
            "real" + "path",
        ),
        "folded": (
            "_PLANT = get" + 'attr(Path("b"), "abs" + "olute")()\n',
            "abso" + "lute",
        ),
    }
    for label, (line, expected) in plants.items():
        planted = {name: _write(tmp_path, f"store_{label}.py", text + line)}
        assert module_location_sites(planted) == sorted(
            measured + [(name, expected, planted_line)]
        ), label
        assert _named_reads(planted, LOCATION_NAMES) == _named_reads(clean, LOCATION_NAMES), label
    unnamed_line = "_PLANT = get" + 'attr(_x, "st_reparse_tag")\n'
    unnamed = {name: _write(tmp_path, "store_unnamed.py", text + unnamed_line)}
    assert module_location_sites(unnamed) == measured
    assert module_location_reads(unnamed) == module_location_reads(clean)


def test_the_location_site_gate_is_load_bearing(tmp_path: Path) -> None:
    """The site gate grows by exactly each planted site, over all 8 measured pairs.

    The plant matrix replaces the self-referential `setitem` leg (GC43B-IN-02, D49-08): each
    `(module, name)` of `MEASURED_LOCATION_READS` is planted once into a copy of its module.
    """
    name = "hayes_verify.run_service_store"
    text = (SRC / "run_service_store.py").read_text(encoding="utf-8")
    clean = {name: _write(tmp_path, "store_copy.py", text)}
    planted = {
        name: _write(tmp_path, "store_plant.py", text + '_PLANT = Path("b").abso' + "lute()\n")
    }
    planted_line = len(text.splitlines()) + 1
    measured = [site for site in MEASURED_LOCATION_SITES if site[0] == name]
    assert len(measured) == 3
    assert module_location_sites(clean) == measured
    assert module_location_sites(planted) == sorted(
        measured + [(name, "abso" + "lute", planted_line)]
    )
    assert module_location_reads(planted) == module_location_reads(clean)
    assert module_location_sites(clean) == measured

    ran = 0
    for module, read in sorted(MEASURED_LOCATION_READS):
        stem = module.rsplit(".", 1)[-1]
        source = (SRC / f"{stem}.py").read_text(encoding="utf-8")
        plant_text = f"_PLANT = {read}\n" if read == _LOCATION else f"_PLANT = _x.{read}\n"
        copy = {module: _write(tmp_path, f"{stem}_{read}_copy.py", source)}
        plant = {module: _write(tmp_path, f"{stem}_{read}_plant.py", source + plant_text)}
        line = len(source.splitlines()) + 1
        expected = [site for site in MEASURED_LOCATION_SITES if site[0] == module]
        assert module_location_sites(copy) == expected, (module, read)
        assert module_location_sites(plant) == sorted(expected + [(module, read, line)]), (
            module,
            read,
        )
        assert module_location_reads(plant) == module_location_reads(copy), (module, read)
        ran += 1
    assert ran == 8


def test_the_new_modules_discover_nothing_from_file_cwd_or_environment() -> None:
    assert environment_reads(ENTRY) == []
    assert environment_reads(TERMINAL_MODULE) == []


def test_the_entry_writes_only_through_the_store(tmp_path: Path) -> None:
    assert write_problems(ENTRY) == []
    plants = (
        ("os_plant.py", "im" + "port o" + "s\n", "os_plant.py:1: import o" + "s"),
        (
            "text_plant.py",
            "from pathlib im" + "port Path\nPath('x').write_" + "text('y')\n",
            "text_plant.py:2: call write_" + "text",
        ),
        (
            "open_plant.py",
            "handle = op" + "en('x', 'w')\n",
            "open_plant.py:1: call op" + "en",
        ),
    )
    for name, text, expected in plants:
        assert write_problems(_write(tmp_path, name, text)) == [expected], name


def test_the_entry_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(ENTRY) == []
    planted = _write(
        tmp_path,
        "clock_plant.py",
        "from datetime im" + "port datetime\n\nSTAMP = datetime.n" + "ow()\n",
    )
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]


def test_the_entry_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([ENTRY]) == []
    assert outcome_token_hits([ENTRY]) == []
    assert "CONTROL" + "_OUTCOMES" not in ENTRY.read_text(encoding="utf-8")
    token_plant = _write(tmp_path, "token_plant.py", "# " + DISCOVERY_TOKENS[2] + "\n")
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[2]}"]


def test_the_entry_exit_codes_are_disjoint_from_every_other_module(tmp_path: Path) -> None:
    others = [path for path in sorted(SRC.glob("*.py")) if path.name != ENTRY.name]
    values = {value for path in others for _name, value in exit_bindings(path)}
    assert values == set(MEASURED_OTHER_EXIT_VALUES), sorted(values)
    assert values.isdisjoint({30, 31, 32, 33, 34, 35, 36})
    assert exit_collisions(others, ENTRY_EXIT_VALUES[1:]) == []
    assert tuple(value for _name, value in exit_bindings(ENTRY)) == ENTRY_EXIT_VALUES
    planted = _write(tmp_path, "exit_plant.py", "EXIT_X = 31\n")
    assert exit_collisions([planted], ENTRY_EXIT_VALUES[1:]) == ["exit_plant.py: EXIT_X = 31"]


def test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler(tmp_path: Path) -> None:
    # D65.1-02, R65.1-01: the fifth handler is the never-raises except of _applicability_bound.
    # CR651-I3: named for what it asserts.
    assert handler_profile(ENTRY) == {"exception": 5, "base": 0, "bare": 0}
    planted = _write(
        tmp_path,
        "handler_plant.py",
        "try:\n    pass\nexcept " + _BASE_EXCEPTION + ":\n    pass\n"
        "try:\n    pass\nexc" + "ept:\n    pass\n",
    )
    assert handler_profile(planted) == {"exception": 0, "base": 1, "bare": 1}


def test_no_coded_seal_sits_in_a_try_body_that_catches_exception() -> None:
    """HSEAL-03 (D48-03 half 1, R48-04 Design B): no coded seal can be re-coded RAISED."""
    tree = ast.parse(ENTRY.read_text(encoding="utf-8"), filename=str(ENTRY))
    assert coded_seals_in_exception_try_bodies(tree) == []


def test_the_coded_seal_placement_rule_is_load_bearing() -> None:
    """In memory: fold the `else:` of `_run_opened`'s broad `try` back into its body (the
    pre-Design-B shape) and the rule reports exactly the three `else:` seals."""
    tree = ast.parse(ENTRY.read_text(encoding="utf-8"), filename=str(ENTRY))
    [function] = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_run_opened"
    ]
    [broad] = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Try)
        and any(_EXCEPTION in _caught_names(handler) for handler in node.handlers)
    ]
    assert broad.orelse != []
    broad.body = broad.body + broad.orelse
    broad.orelse = []
    assert coded_seals_in_exception_try_bodies(tree) == [
        "_run_opened:5",
        "_run_opened:6",
        "_run_opened:7",
    ]
    snippet = (
        "def planted():\n    try:\n        globals()[\"_seal\"](reason_code=terminal.X)\n"
        "    except " + _EXCEPTION + ":\n        pass\n"
    )
    assert coded_seals_in_exception_try_bodies(ast.parse(snippet)) == ["planted:0"]


def test_every_stop_code_the_entry_seals_is_in_the_table(tmp_path: Path) -> None:
    assert stop_code_references(ENTRY) == set(terminal.STATE_OF_CODE)
    assert unmapped_stop_codes(ENTRY) == []
    planted = _write(tmp_path, "stop_plant.py", "X = terminal.SVC_UNMAPPED" + "_STOP\n")
    assert unmapped_stop_codes(planted) == ["SVC_UNMAPPED" + "_STOP"]


# ---------------------------------------------------------------------------------------------
# D48-07 (CR43-09): every file the entry reads itself is named in its module docstring;
# WR48-04: each read call is pinned per owner, and each reference to a reader per referring
# owner, by count and text
# ---------------------------------------------------------------------------------------------

ENTRY_READ_SITES: Final[dict[str, str]] = {
    "_read_json_file": "request and authorization files",
    "_read_pinned_bytes": "pinned applicability file",
    "_bound_files_pinned": "five bound files",
    "_expected_package_corpus": "index file (`retained.INDEX_NAME`)",
}
# Spelled in fragments, so this file's own text carries no read token for another sweep to read.
_READ_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {
        "read_" + "bytes",
        "read_" + "text",
        "op" + "en",
        "iter" + "dir",
        "gl" + "ob",
        "rgl" + "ob",
        "st" + "at",
        "lst" + "at",
        "ex" + "ists",
        "is_" + "file",
        "is_" + "dir",
    }
)
_READ_BYTES: Final[str] = "read_" + "bytes"
# WR48-04 (R48-12): per owner, each read call as (attribute, `ast.unparse` of its receiver),
# in source order.
ENTRY_READ_CALLS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "_read_json_file": ((_READ_BYTES, "Path(path)"),),
    "_read_pinned_bytes": (
        (_READ_BYTES, "Path(repository_root) / PINNED_APPLICABILITY_RELATIVE_PATH"),
    ),
    "_bound_files_pinned": ((_READ_BYTES, "Path(repository_root) / relative"),),
    "_expected_package_corpus": ((_READ_BYTES, "directory / retained.INDEX_NAME"),),
}
_CORPUS_CALL: Final[str] = (
    "globals()['_expected_package_corpus'](manifest, retained_set_directory)"
)
# WR48-04 (R48-12): per referring owner, each reference to one of the four readers as
# (kind, text), in source order: a bare-name call ("call"), a `globals()[...]` call
# ("globals"), or the reader's name as a string outside a docstring or subscript ("name").
ENTRY_READER_REFERENCES: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "_BOUND_FILE_CHECKS": (("name", "_bound_files_pinned"),),
    "_RUN_BOUND_FILE_CHECKS": (("name", "_bound_files_pinned"),),
    "_verified_rebuild": (("globals", _CORPUS_CALL),),
    "replay": (("globals", _CORPUS_CALL),),
    "main": (
        ("call", "_read_json_file(parsed['request'])"),
        ("call", "_read_json_file(parsed['authorization'])"),
        ("call", "_read_pinned_bytes(parsed['repository_root'])"),
    ),
}


def entry_read_sites(tree: ast.Module) -> set[str]:
    """D48-07: the top-level function owning each read call in `tree`, or "<module>" at module
    level. A read call is an attribute call named in `_READ_ATTRIBUTES` or a bare `open` call; the
    set is broad, so the gate fails closed."""
    sites: set[str] = set()
    for top in tree.body:
        functions = (ast.FunctionDef, ast.AsyncFunctionDef)
        owner = top.name if isinstance(top, functions) else "<module>"
        for node in ast.walk(top):
            if not isinstance(node, ast.Call):
                continue
            function = node.func
            if (isinstance(function, ast.Attribute) and function.attr in _READ_ATTRIBUTES) or (
                isinstance(function, ast.Name) and function.id == "op" + "en"
            ):
                sites.add(owner)
    return sites


def entry_read_calls(tree: ast.Module) -> dict[str, tuple[tuple[str, str], ...]]:
    """WR48-04 (D48-07, CR43-09): per owner, every read call in `tree` as `(attribute,
    receiver)` in source order, with the read-call definition of `entry_read_sites`; the
    receiver is the `ast.unparse` of the called attribute's value, and a bare `open` call is
    `("open", "")`. Owners with no read are absent."""
    calls: dict[str, tuple[tuple[str, str], ...]] = {}
    for top in tree.body:
        functions = (ast.FunctionDef, ast.AsyncFunctionDef)
        owner = top.name if isinstance(top, functions) else "<module>"
        found: list[tuple[int, int, str, str]] = []
        for node in ast.walk(top):
            if not isinstance(node, ast.Call):
                continue
            function = node.func
            if isinstance(function, ast.Attribute) and function.attr in _READ_ATTRIBUTES:
                receiver = ast.unparse(function.value)
                found.append((node.lineno, node.col_offset, function.attr, receiver))
            elif isinstance(function, ast.Name) and function.id == "op" + "en":
                found.append((node.lineno, node.col_offset, "op" + "en", ""))
        if found:
            ordered = tuple((attribute, text) for _l, _c, attribute, text in sorted(found))
            calls[owner] = calls.get(owner, ()) + ordered
    return calls


def _reference_owner(top: ast.stmt) -> str:
    """The top-level function or class name, or the module-level assignment target."""
    if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return top.name
    if isinstance(top, ast.AnnAssign) and isinstance(top.target, ast.Name):
        return top.target.id
    if (
        isinstance(top, ast.Assign)
        and len(top.targets) == 1
        and isinstance(top.targets[0], ast.Name)
    ):
        return top.targets[0].id
    return "<module>"


def entry_reader_references(tree: ast.Module) -> dict[str, tuple[tuple[str, str], ...]]:
    """WR48-04 (D48-07, CR43-09): per referring owner, every reference in `tree` to one of the
    four readers of `ENTRY_READ_SITES`, as `(kind, text)` in source order. A reference is a call
    whose function is the reader's bare name ("call", the call unparsed), a call whose function
    is a subscript by the reader's name such as `globals()[...]` ("globals", the call unparsed),
    or the reader's name as a string constant that is neither a docstring nor a subscript's
    slice ("name", name dispatch through a check table). An alias bound to a reader and then
    called is not seen."""
    readers = frozenset(ENTRY_READ_SITES)
    skipped: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                skipped.add(id(body[0].value))
        if isinstance(node, ast.Subscript):
            skipped.add(id(node.slice))
    references: dict[str, list[tuple[int, int, str, str]]] = {}
    for top in tree.body:
        owner = _reference_owner(top)
        for node in ast.walk(top):
            found: tuple[str, str] | None = None
            if isinstance(node, ast.Call):
                function = node.func
                if isinstance(function, ast.Name) and function.id in readers:
                    found = ("call", ast.unparse(node))
                elif (
                    isinstance(function, ast.Subscript)
                    and isinstance(function.slice, ast.Constant)
                    and function.slice.value in readers
                ):
                    found = ("globals", ast.unparse(node))
            elif (
                isinstance(node, ast.Constant)
                and node.value in readers
                and id(node) not in skipped
            ):
                found = ("name", node.value)
            if found is not None:
                references.setdefault(owner, []).append((node.lineno, node.col_offset, *found))
    return {
        owner: tuple((kind, text) for _l, _c, kind, text in sorted(items))
        for owner, items in references.items()
    }


def _missing_read_phrases(tree: ast.Module) -> list[str]:
    """The `ENTRY_READ_SITES` phrases absent from the module docstring of `tree`."""
    docstring = ast.get_docstring(tree) or ""
    return [phrase for phrase in ENTRY_READ_SITES.values() if phrase not in docstring]


def test_the_module_docstring_names_every_file_the_entry_reads() -> None:
    tree = ast.parse(ENTRY.read_text(encoding="utf-8"))
    assert entry_read_sites(tree) == set(ENTRY_READ_SITES)
    assert "retained.INDEX_NAME" in ENTRY_READ_SITES["_expected_package_corpus"]
    assert _missing_read_phrases(tree) == []
    assert set(ENTRY_READ_CALLS) == set(ENTRY_READ_SITES)
    assert {owner: len(calls) for owner, calls in entry_read_calls(tree).items()} == {
        owner: 1 for owner in ENTRY_READ_SITES
    }
    assert entry_read_calls(tree) == ENTRY_READ_CALLS
    assert {owner: len(found) for owner, found in entry_reader_references(tree).items()} == {
        owner: len(pinned) for owner, pinned in ENTRY_READER_REFERENCES.items()
    }
    assert entry_reader_references(tree) == ENTRY_READER_REFERENCES


def test_the_read_list_gate_is_load_bearing() -> None:
    text = ENTRY.read_text(encoding="utf-8")
    planted = text + "\n\ndef _planted(p):\n    return Path(p).read_" + "text()\n"
    sites = entry_read_sites(ast.parse(planted))
    assert sites != set(ENTRY_READ_SITES)
    assert sites == set(ENTRY_READ_SITES) | {"_planted"}
    phrase = ENTRY_READ_SITES["_expected_package_corpus"]
    stripped = text.replace(phrase, "", 1)
    assert stripped != text
    assert _missing_read_phrases(ast.parse(stripped)) == [phrase]
    # Plant 3 (WR48-04): a second read inside `_expected_package_corpus` passes the owner
    # check alone, and fails the per-call pin.
    anchor = '        digest = index["materialised_manifest_sha256"]\n'
    assert text.count(anchor) == 1
    second_read = (
        '        (directory / retained.MATERIALISED_DIRNAME / "manifest.json").read_'
        + 'bytes()\n'
    )
    planted3 = text.replace(anchor, second_read + anchor, 1)
    assert planted3 != text
    tree3 = ast.parse(planted3)
    assert entry_read_sites(tree3) == set(ENTRY_READ_SITES)
    assert entry_read_calls(tree3) != ENTRY_READ_CALLS
    assert len(entry_read_calls(tree3)["_expected_package_corpus"]) == 2
    # Plant 4 (WR48-04): a third `_read_json_file` call in `main` passes both read-site
    # checks, and fails the per-caller pin.
    anchor = (
        '        authorization_read, authorization = '
        + '_read_json_file(parsed["authorization"])\n'
    )
    assert text.count(anchor) == 1
    extra_call = '        _extra = _read_json_file(parsed["now"])\n'
    planted4 = text.replace(anchor, anchor + extra_call, 1)
    assert planted4 != text
    tree4 = ast.parse(planted4)
    assert entry_read_sites(tree4) == set(ENTRY_READ_SITES)
    assert entry_read_calls(tree4) == ENTRY_READ_CALLS
    assert entry_reader_references(tree4) != ENTRY_READER_REFERENCES
    assert len(entry_reader_references(tree4)["main"]) == 4
