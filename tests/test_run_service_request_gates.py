"""SC5 / D41-13 / SVC-05: the run-service request module stays pure and network-free.

* `import_closure` is imported from `tests/test_aa4_launcher_purity.py` and `network_reach_problems`
  from `tests/test_demo2_layer_confinement.py`; neither is copied here.
* `assert_pure` is not used for this module: its allowlist is fixed at `{__future__, typing}`
  (RESEARCH Pitfall 1). The local `closure_problems` instead pins the module's closure to exactly
  `REQUEST_TOPS` with no dynamic or I/O call site, and it is shown to fire on planted modules.
* The request module imports nothing first-party, and it is a member of the `run_service_*`
  network sweep.
* Planted import text is assembled from fragments, so this file is never its own offender.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

from test_aa4_launcher_purity import import_closure
from test_demo2_layer_confinement import network_reach_problems

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
REQUEST_MODULE = SRC / "run_service_request.py"
REQUEST_MODULE_NAME = "hayes_verify.run_service_request"

REQUEST_TOPS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "re", "datetime"}
)


def closure_problems(path: Path, module_name: str) -> list[str]:
    """Every way the closure of `path` differs from exactly `REQUEST_TOPS` with no dynamic site."""
    tops, dynamic = import_closure(path, module_name)
    problems: list[str] = []
    if tops - REQUEST_TOPS:
        problems.append(f"extra imports: {sorted(tops - REQUEST_TOPS)}")
    if REQUEST_TOPS - tops:
        problems.append(f"missing imports: {sorted(REQUEST_TOPS - tops)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {sorted(fn for _name, fn in dynamic)}")
    return problems


def _request_import_lines() -> str:
    """The request module's own top-level import lines, so a plant differs by one item only."""
    tree = ast.parse(REQUEST_MODULE.read_text(encoding="utf-8"))
    lines = REQUEST_MODULE.read_text(encoding="utf-8").splitlines()
    kept = [
        lines[node.lineno - 1]
        for node in tree.body
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    return "\n".join(kept) + "\n"


def _plant(tmp_path: Path, name: str, extra: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes((_request_import_lines() + extra).encode("utf-8"))
    return path, f"planted.{name}"


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("import_closure", "assert_pure", "network_reach_problems"):
        assert def_keyword + helper_name not in source, helper_name
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"


def test_request_module_closure_is_exactly_the_declared_set() -> None:
    tops, dynamic = import_closure(REQUEST_MODULE, REQUEST_MODULE_NAME)
    assert tops == REQUEST_TOPS, sorted(tops)
    assert dynamic == [], dynamic
    assert closure_problems(REQUEST_MODULE, REQUEST_MODULE_NAME) == []


def test_the_request_module_imports_no_first_party_module() -> None:
    tree = ast.parse(REQUEST_MODULE.read_text(encoding="utf-8"))
    offenders: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            if node.level > 0 or (node.module or "").split(".")[0] == "hayes_verify":
                offenders.append(f"from {'.' * node.level}{node.module}")
        elif isinstance(node, ast.Import):
            offenders.extend(
                alias.name for alias in node.names if alias.name.split(".")[0] == "hayes_verify"
            )
    assert offenders == []


_IMPURE_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", "extra imports: ['os']"),
    ("adds_jsonschema", "im" + "port " + "json" + "schema\n", "extra imports: ['jsonschema']"),
    ("calls_open", "x = op" + "en('f')\n", "dynamic/IO call sites: ['open']"),
    ("calls_re_compile", "y = re.com" + "pile('a')\n", "dynamic/IO call sites: ['compile']"),
)


def test_the_exact_set_check_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    assert closure_problems(REQUEST_MODULE, REQUEST_MODULE_NAME) == []
    for name, extra, expected in _IMPURE_PLANTS:
        path, module_name = _plant(tmp_path, name, extra)
        assert closure_problems(path, module_name) == [expected], name


def test_the_request_module_is_in_the_swept_set(tmp_path: Path) -> None:
    swept = [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("run_service_*.py"))]
    stems = {path.stem for path, _name in swept}
    assert stems >= {"run_service_lifecycle", "run_service_request"}, sorted(stems)
    assert network_reach_problems(swept) == []
    planted = _plant(tmp_path, "adds_socket", "im" + "port " + "sock" + "et\n")
    problems = network_reach_problems([planted])
    assert any("sock" + "et" in problem for problem in problems), problems
