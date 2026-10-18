"""D42-08 / SC5: the run-service chain module stays pure, network-free and clock-free.

* `import_closure` is imported from `tests/test_aa4_launcher_purity.py`, `network_reach_problems`
  from `tests/test_demo2_layer_confinement.py`, `discovery_token_hits` and `outcome_token_hits` from
  `tests/test_run_service_gates.py`, and `clock_reads` from
  `tests/test_run_service_authorization.py`; none is copied here, and
  `test_the_helpers_are_imported_not_copied` fails if one ever is.
* The chain module's closure is exactly `CHAIN_TOPS` with no dynamic or I/O call site, and its own
  first-party imports are exactly `CHAIN_FIRST_PARTY`. The `hayes_verify` top alone would admit any
  first-party module whose imports add no new top, so the first-party set is pinned separately.
* The chain module is a member of the `run_service_*` network sweep, reads no clock, and spells no
  Phase 15 discovery token and no control outcome token.
* Every gate is shown to fire on a planted violation written under `tmp_path`. Planted import text
  and planted tokens are assembled from fragments, so this file is never its own offender.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_chain_gates.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

from test_aa4_launcher_purity import import_closure
from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_gates import discovery_token_hits, outcome_token_hits

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
CHAIN_MODULE = SRC / "run_service_chain.py"
CHAIN_MODULE_NAME = "hayes_verify.run_service_chain"

CHAIN_TOPS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "re", "datetime", "hayes_verify"}
)
CHAIN_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {"hayes_verify.run_service_lifecycle", "hayes_verify.run_service_request"}
)


def closure_problems(path: Path, module_name: str, expected: frozenset[str]) -> list[str]:
    """Every way the closure of `path` differs from exactly `expected` with no dynamic site."""
    tops, dynamic = import_closure(path, module_name)
    problems: list[str] = []
    if tops - expected:
        problems.append(f"extra imports: {sorted(tops - expected)}")
    if expected - tops:
        problems.append(f"missing imports: {sorted(expected - tops)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {sorted(fn for _name, fn in dynamic)}")
    return problems


def first_party_imports(path: Path) -> set[str]:
    """The first-party modules `path` imports itself, by AST; a relative import is an offender.

    `from hayes_verify import X` is recorded as `hayes_verify.X`, and a relative import as its
    dotted spelling with a leading `relative:` marker, so it can never equal an allowed name.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level > 0:
                found.add("relative:" + "." * node.level + module)
            elif module == "hayes_verify":
                found.update(f"hayes_verify.{alias.name}" for alias in node.names)
            elif module.split(".")[0] == "hayes_verify":
                found.add(module)
        elif isinstance(node, ast.Import):
            found.update(
                alias.name for alias in node.names if alias.name.split(".")[0] == "hayes_verify"
            )
    return found


def first_party_problems(path: Path) -> list[str]:
    """Every way the first-party imports of `path` differ from exactly `CHAIN_FIRST_PARTY`."""
    found = first_party_imports(path)
    problems: list[str] = []
    if found - CHAIN_FIRST_PARTY:
        problems.append(f"extra first-party imports: {sorted(found - CHAIN_FIRST_PARTY)}")
    if CHAIN_FIRST_PARTY - found:
        problems.append(f"missing first-party imports: {sorted(CHAIN_FIRST_PARTY - found)}")
    return problems


def _chain_import_lines() -> str:
    """The chain module's own top-level import lines, so a plant differs by one item only."""
    text = CHAIN_MODULE.read_text(encoding="utf-8")
    lines = text.splitlines()
    kept = [
        lines[node.lineno - 1]
        for node in ast.parse(text).body
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    return "\n".join(kept) + "\n"


def _plant(tmp_path: Path, name: str, extra: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes((_chain_import_lines() + extra).encode("utf-8"))
    return path, f"planted.{name}"


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in (
        "import_closure",
        "network_reach_problems",
        "clock_reads",
        "discovery_token_hits",
        "outcome_token_hits",
    ):
        assert def_keyword + helper_name not in source, helper_name
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
    assert clock_reads.__module__ == "test_run_service_authorization"
    assert discovery_token_hits.__module__ == "test_run_service_gates"
    assert outcome_token_hits.__module__ == "test_run_service_gates"


def test_the_chain_closure_is_exactly_the_declared_set() -> None:
    tops, dynamic = import_closure(CHAIN_MODULE, CHAIN_MODULE_NAME)
    assert tops == CHAIN_TOPS, sorted(tops)
    assert dynamic == [], dynamic
    assert closure_problems(CHAIN_MODULE, CHAIN_MODULE_NAME, CHAIN_TOPS) == []


def test_the_chain_first_party_imports_are_exactly_the_allowlist() -> None:
    assert first_party_imports(CHAIN_MODULE) == set(CHAIN_FIRST_PARTY)
    assert first_party_problems(CHAIN_MODULE) == []


_IMPURE_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", "extra imports: ['os']"),
    ("adds_jsonschema", "im" + "port " + "json" + "schema\n", "extra imports: ['jsonschema']"),
    ("calls_open", "x = op" + "en('f')\n", "dynamic/IO call sites: ['open']"),
    ("calls_re_compile", "y = re.com" + "pile('a')\n", "dynamic/IO call sites: ['compile']"),
)


def test_the_exact_set_check_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    assert closure_problems(CHAIN_MODULE, CHAIN_MODULE_NAME, CHAIN_TOPS) == []
    assert first_party_problems(CHAIN_MODULE) == []
    for name, extra, expected in _IMPURE_PLANTS:
        path, module_name = _plant(tmp_path, name, extra)
        assert closure_problems(path, module_name, CHAIN_TOPS) == [expected], name
    first_party_plant = "from hayes_verify " + "im" + "port demo1a_" + "contracts\n"
    path, _module_name = _plant(tmp_path, "adds_first_party", first_party_plant)
    assert first_party_problems(path) == [
        "extra first-party imports: ['hayes_verify.demo1a_" + "contracts']"
    ]
    relative, _relative_name = _plant(tmp_path, "adds_relative", "from . " + "im" + "port x\n")
    assert first_party_problems(relative) == ["extra first-party imports: ['relative:.']"]


def test_the_chain_module_is_in_the_network_sweep(tmp_path: Path) -> None:
    swept = [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("run_service_*.py"))]
    stems = {path.stem for path, _name in swept}
    assert stems >= {"run_service_lifecycle", "run_service_request", "run_service_chain"}, sorted(
        stems
    )
    assert network_reach_problems(swept) == []
    planted = _plant(tmp_path, "adds_socket", "im" + "port " + "sock" + "et\n")
    problems = network_reach_problems([planted])
    assert any("sock" + "et" in problem for problem in problems), problems


def test_the_chain_module_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(CHAIN_MODULE) == []
    planted = tmp_path / "clock_plant.py"
    planted.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.n" + b"ow()\n")
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]
    imported = tmp_path / "time_plant.py"
    imported.write_bytes(b"im" + b"port time\n")
    assert clock_reads(imported) == ["time_plant.py:1: import time"]


def test_the_chain_module_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([CHAIN_MODULE]) == []
    assert outcome_token_hits([CHAIN_MODULE]) == []
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[1] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[1]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_plant.write_bytes(('X = "UNSUP' + 'PORTED"\nY = CONTROL' + "_OUTCOMES\n").encode())
    assert outcome_token_hits([outcome_plant]) == [
        "outcome_plant.py: constant " + "UNSUP" + "PORTED",
        "outcome_plant.py: name " + "CONTROL" + "_OUTCOMES",
    ]
