"""D76-07 / D5GOV-01: each demo5 module is pure, by its own source and by its pinned closure.

R76-P1, selected "Narrow + pin closure (Recommended)". A demo5 module's own source is checked for
its imports (an allowlist of top-level packages and an exact allowlist of first-party modules),
dynamic and I/O calls, clock, environment and write attributes, the Phase 15 discovery tokens and
symbols, and the pinned module-name prefixes. The full first-party import closure is checked for
network reach only, because `hayes_verify.run_service_retained` (which 76-04 imports for
`WORKFLOW_SLOTS`, D76-17) brings `datetime`, `tempfile`, `os` and an `open` site into the closure,
though no demo5 code calls them. Beside that narrowed check, each module's measured closure (its
top-level packages, its first-party modules and its dynamic-call sites) is pinned exactly in
`CLOSURE_PINS`, so any module newly entering the closure, a clock or write module included, turns
`test_each_demo5_module_closure_matches_its_pin` red.

The analysers are imported from `test_aa4_launcher_purity` and `test_demo2_layer_confinement`,
never copied. Planted violators are source strings written under `tmp_path`, or closure sets changed
in memory; no tracked file is touched.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_purity.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
from test_aa4_launcher_purity import FORBIDDEN_CALLS, _spec_path, _targets, import_closure
from test_demo2_layer_confinement import (
    DISCOVERY_TOKENS,
    FORBIDDEN_TOPS,
    network_reach_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SRC: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
FIRST_PARTY: Final[str] = "hayes_verify"

EXPECTED_MODULES: Final[tuple[str, ...]] = (
    "demo5_semantics",
    "demo5_labels",
    "demo5_read_model",
    "demo5_citations",
    "demo5_report",
)

ALLOWED_TOPS: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "typing",
        "json",
        "re",
        "pathlib",
        "hashlib",
        "functools",
        "collections",
        "jsonschema",
        "hayes_verify",
    }
)
ALLOWED_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify",
        "hayes_verify.demo5_semantics",
        "hayes_verify.demo5_labels",
        "hayes_verify.demo5_read_model",
        "hayes_verify.run_service_retained",
        "hayes_verify.demo3_fixture_run",
        "hayes_verify.run_service_request",
        "hayes_verify.demo5_citations",
        "hayes_verify.demo5_report",
    }
)
WRITE_ATTRS: Final[frozenset[str]] = frozenset(
    {
        "write_text",
        "write_bytes",
        "mkdir",
        "unlink",
        "rename",
        "touch",
        "rmdir",
        "symlink_to",
        "hardlink_to",
        "chmod",
    }
)
CLOCK_ENV_ATTRS: Final[frozenset[str]] = frozenset(
    {"now", "utcnow", "today", "perf_counter", "monotonic", "time_ns", "environ", "getenv"}
)
# Built from fragments, so this file never holds a whole discovery token.
DISCOVERY_SYMBOLS: Final[frozenset[str]] = frozenset(
    {"run_" + "evaluation", "Evaluator" + "Registry", "collect_repository_" + "evidence"}
)
PINNED_PREFIXES: Final[tuple[str, ...]] = (
    "run_service_",
    "aa4_",
    "demo1a_",
    "demo1b_",
    "demo2_",
    "demo3_",
)

# R76-P1: each demo5 module's measured closure, pinned exactly (76-PLAN section Import-closure
# pins). Never edited to fit a measurement; a difference is a STOP.
CLOSURE_PINS: Final[dict[str, dict[str, frozenset[str]]]] = {
    "demo5_semantics": {
        "tops": frozenset({"__future__", "json", "pathlib", "re", "typing"}),
        "first_party": frozenset({"hayes_verify.demo5_semantics"}),
        "dynamic": frozenset(),
    },
    "demo5_labels": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "tempfile",
                "typing",
            }
        ),
        "first_party": frozenset(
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
                "hayes_verify.demo5_labels",
                "hayes_verify.run_service_chain",
                "hayes_verify.run_service_lifecycle",
                "hayes_verify.run_service_request",
                "hayes_verify.run_service_retained",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
    "demo5_read_model": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "tempfile",
                "typing",
            }
        ),
        "first_party": frozenset(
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
                "hayes_verify.demo5_labels",
                "hayes_verify.demo5_read_model",
                "hayes_verify.demo5_semantics",
                "hayes_verify.run_service_chain",
                "hayes_verify.run_service_lifecycle",
                "hayes_verify.run_service_request",
                "hayes_verify.run_service_retained",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
    "demo5_citations": {
        "tops": frozenset({"__future__", "collections", "json", "re", "typing"}),
        "first_party": frozenset({"hayes_verify.demo5_citations"}),
        "dynamic": frozenset(),
    },
    "demo5_report": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "tempfile",
                "typing",
            }
        ),
        "first_party": frozenset(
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
                "hayes_verify.demo5_citations",
                "hayes_verify.demo5_labels",
                "hayes_verify.demo5_read_model",
                "hayes_verify.demo5_report",
                "hayes_verify.demo5_semantics",
                "hayes_verify.run_service_chain",
                "hayes_verify.run_service_lifecycle",
                "hayes_verify.run_service_request",
                "hayes_verify.run_service_retained",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
}
CLOSURE_KINDS: Final[tuple[str, ...]] = ("tops", "first_party", "dynamic")


def _is_first_party(target: str) -> bool:
    return target == FIRST_PARTY or target.startswith(FIRST_PARTY + ".")


def _first_party_problem(target: str) -> str | None:
    """None when `target` is an allowed first-party module, or a name imported from one."""
    if target in ALLOWED_FIRST_PARTY:
        return None
    parent = target.rsplit(".", 1)[0]
    if parent != FIRST_PARTY and parent in ALLOWED_FIRST_PARTY and _spec_path(target) is None:
        return None
    return f"first-party import not allowed: {target}"


def module_problems(path: Path, module_name: str) -> list[str]:
    """Every purity problem in the module's own source, then network reach over its closure."""
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(path))
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for target in _targets(node, module_name):
                top = target.split(".")[0]
                if top and top not in ALLOWED_TOPS:
                    problems.append(f"import not allowed: {target}")
                if _is_first_party(target):
                    problem = _first_party_problem(target)
                    if problem is not None:
                        problems.append(problem)
        elif isinstance(node, ast.Call):
            fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if fn in FORBIDDEN_CALLS:
                problems.append(f"dynamic or I/O call: {fn}")
        if isinstance(node, ast.Attribute):
            if node.attr in WRITE_ATTRS:
                problems.append(f"write attribute: {node.attr}")
            if node.attr in CLOCK_ENV_ATTRS:
                problems.append(f"clock or environment attribute: {node.attr}")
    problems.extend(f"discovery token: {token}" for token in DISCOVERY_TOKENS if token in text)
    for node in tree.body:
        is_definition = isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        if is_definition and node.name in DISCOVERY_SYMBOLS:
            problems.append(f"discovery symbol defined: {node.name}")
    stem = path.stem
    problems.extend(
        f"pinned prefix: {stem} starts with {prefix}"
        for prefix in PINNED_PREFIXES
        if stem.startswith(prefix)
    )
    problems.extend(
        f"network: {problem}" for problem in network_reach_problems([(path, module_name)])
    )
    closure_hit = sorted(import_closure(path, module_name)[0] & FORBIDDEN_TOPS)
    if closure_hit:
        problems.append(f"network: forbidden top in closure {closure_hit}")
    return problems


def first_party_closure(path: Path, module_name: str) -> frozenset[str]:
    """Every first-party module the `import_closure` traversal visits, itself included."""
    seen: set[str] = set()
    pending: list[tuple[str, Path]] = [(module_name, path)]
    while pending:
        name, source = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for target in _targets(node, name):
                    if _is_first_party(target):
                        child = _spec_path(target)
                        if child is not None:
                            pending.append((target, child))
    return frozenset(seen)


def measured_closure(stem: str) -> dict[str, frozenset[str]]:
    path = SRC / f"{stem}.py"
    module_name = f"{FIRST_PARTY}.{stem}"
    tops, dynamic = import_closure(path, module_name)
    return {
        "tops": frozenset(tops),
        "first_party": first_party_closure(path, module_name),
        "dynamic": frozenset(f"{site}:{call}" for site, call in dynamic),
    }


def closure_pin_problems(
    stem: str, measured: dict[str, frozenset[str]], pins: dict[str, dict[str, frozenset[str]]]
) -> list[str]:
    if stem not in pins:
        return [f"{stem}: no closure pin"]
    pin = pins[stem]
    problems: list[str] = []
    if set(measured) != set(CLOSURE_KINDS):
        problems.append(f"{stem}: measured kinds {sorted(measured)}")
    for kind in CLOSURE_KINDS:
        got = measured.get(kind, frozenset())
        problems.extend(f"{stem}: {kind} added {item}" for item in sorted(got - pin[kind]))
        problems.extend(f"{stem}: {kind} missing {item}" for item in sorted(pin[kind] - got))
    return problems


def _plant(tmp_path: Path, text: str, name: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return path, f"planted.{name}"


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("import_closure", "network_reach_problems", "_targets", "_spec_path"):
        assert def_keyword + helper_name + "(" not in source, helper_name
    for helper in (import_closure, _targets, _spec_path):
        assert helper.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
    assert DISCOVERY_SYMBOLS <= set(DISCOVERY_TOKENS)


def test_the_demo5_module_set_is_the_expected_one() -> None:
    stems = sorted(path.stem for path in SRC.glob("demo5_*.py"))
    assert stems == sorted(EXPECTED_MODULES)
    assert set(CLOSURE_PINS) == set(EXPECTED_MODULES)


@pytest.mark.parametrize("stem", EXPECTED_MODULES, ids=EXPECTED_MODULES)
def test_each_demo5_module_is_pure(stem: str) -> None:
    assert module_problems(SRC / f"{stem}.py", f"{FIRST_PARTY}.{stem}") == []


@pytest.mark.parametrize("stem", EXPECTED_MODULES, ids=EXPECTED_MODULES)
def test_each_demo5_module_closure_matches_its_pin(stem: str) -> None:
    assert closure_pin_problems(stem, measured_closure(stem), CLOSURE_PINS) == []


def test_the_purity_check_is_load_bearing(tmp_path: Path) -> None:
    imp = "im" + "port "
    clean = "from __future__ " + imp + "annotations\n\n" + imp + "json\n\nX = json.dumps({})\n"
    path, name = _plant(tmp_path, clean, "clean_module")
    assert module_problems(path, name) == []

    plants = {
        "clock module": (imp + "date" + "time\n", "clean_clock", "import not allowed: datetime"),
        "write call": (
            "from pathlib " + imp + "Path\n\nPath('x').write" + "_text('y')\n",
            "clean_write",
            "write attribute: write_text",
        ),
        "environment read": (
            imp + "o" + "s\n\nX = o" + "s.env" + "iron\n",
            "clean_env",
            "clock or environment attribute: environ",
        ),
        "network module": (imp + "sock" + "et\n", "clean_net", "network:"),
        "first-party transport": (
            "from hayes_verify " + imp + "demo1b" + "_github_transport\n",
            "clean_transport",
            "first-party import not allowed: hayes_verify.demo1b_github_transport",
        ),
        "discovery token": (
            "X = '" + DISCOVERY_TOKENS[0] + "'\n",
            "clean_token",
            "discovery token:",
        ),
        "discovery symbol": (
            "def " + "run_" + "evaluation" + "():\n    return None\n",
            "clean_symbol",
            "discovery symbol defined:",
        ),
        "pinned prefix": ("X = 1\n", "run_service" + "_x", "pinned prefix:"),
    }
    for label, (text, plant_name, needle) in plants.items():
        assert text != clean, label
        path, name = _plant(tmp_path, text, plant_name)
        problems = module_problems(path, name)
        assert any(needle in problem for problem in problems), (label, problems)


def test_the_closure_pin_is_load_bearing() -> None:
    stem = "demo5_semantics"
    original = measured_closure(stem)
    assert closure_pin_problems(stem, original, CLOSURE_PINS) == []

    def changed(kind: str, add: str | None = None, remove: str | None = None) -> dict:
        result = dict(original)
        items = set(result[kind])
        if add is not None:
            items.add(add)
        if remove is not None:
            items.discard(remove)
        result[kind] = frozenset(items)
        assert result != original, (kind, add, remove)
        return result

    plants = {
        "clock module": (changed("tops", add="time"), "tops added time"),
        "write module": (changed("tops", add="sh" + "util"), "tops added shutil"),
        "first-party store": (
            changed("first_party", add="hayes_verify.run_service" + "_store"),
            "first_party added hayes_verify.run_service_store",
        ),
        "open site": (
            changed("dynamic", add="hayes_verify.aa4_run_record_sink:" + "op" + "en"),
            "dynamic added hayes_verify.aa4_run_record_sink:open",
        ),
        "removed top": (changed("tops", remove="re"), "tops missing re"),
    }
    for label, (measured, needle) in plants.items():
        problems = closure_pin_problems(stem, measured, CLOSURE_PINS)
        assert any(needle in problem for problem in problems), (label, problems)

    unpinned = closure_pin_problems("demo5_unpinned", original, CLOSURE_PINS)
    assert unpinned == ["demo5_unpinned: no closure pin"]
