"""D43-15 / SC5: the pure terminal module stays pure, network-free, clock-free and env-free.

What this proves.
* `closure_problems`, `first_party_imports` and `CHAIN_TOPS` are imported from
  `tests/test_run_service_chain_gates.py`, `service_modules`, `discovery_token_hits` and
  `outcome_token_hits` from `tests/test_run_service_gates.py`, `network_reach_problems` from
  `tests/test_demo2_layer_confinement.py`, `clock_reads` from
  `tests/test_run_service_authorization.py`, and `environment_reads` and `BANNED_CALLS` from
  `tests/test_run_service_store_gates.py`; none is copied here, and
  `test_the_helpers_are_imported_not_copied` fails if one ever is.
* The terminal module's closure is exactly `TERMINAL_TOPS` (equal to `CHAIN_TOPS`) with no dynamic
  or I/O call site, and its own first-party imports are exactly the chain, lifecycle and request
  modules.
* The module is a member of the `run_service_*` network sweep, reads no clock, no environment and
  no module location, calls no writing or removing function, and spells no Phase 15 discovery
  token, no control outcome token and no outcome-set name.
* Every gate is shown to fire on a planted violation written under `tmp_path`. Planted text is
  assembled from fragments, so this file is never its own offender.

What this does not prove. It does not judge the record the module builds; that is
`tests/test_run_service_terminal.py`. It reads source text only and imports nothing it sweeps.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_terminal_gates.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_chain_gates import CHAIN_TOPS, closure_problems, first_party_imports
from test_run_service_gates import discovery_token_hits, outcome_token_hits, service_modules
from test_run_service_store_gates import BANNED_CALLS, environment_reads

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
TERMINAL_MODULE = SRC / "run_service_terminal.py"
TERMINAL_MODULE_NAME = "hayes_verify.run_service_terminal"

TERMINAL_TOPS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "re", "datetime", "hayes_verify"}
)
TERMINAL_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.run_service_chain",
        "hayes_verify.run_service_lifecycle",
        "hayes_verify.run_service_request",
    }
)
_OPEN: Final[str] = "op" + "en"


def _terminal_import_lines() -> str:
    """The terminal module's own top-level import lines, so a plant differs by one item only."""
    text = TERMINAL_MODULE.read_text(encoding="utf-8")
    lines = text.splitlines()
    kept = [
        lines[node.lineno - 1]
        for node in ast.parse(text).body
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    return "\n".join(kept) + "\n"


def _plant(tmp_path: Path, name: str, extra: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes((_terminal_import_lines() + extra).encode("utf-8"))
    return path, f"planted.{name}"


def _writing_calls(path: Path) -> list[str]:
    """Every call whose name or attribute is a banned writing call or the builtin opener."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            function = node.func
            name = getattr(function, "id", None) or getattr(function, "attr", None)
            if name in BANNED_CALLS or name == _OPEN:
                hits.append(f"{path.name}:{node.lineno}: call {name}")
    return hits


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    helpers = (
        closure_problems,
        first_party_imports,
        network_reach_problems,
        clock_reads,
        discovery_token_hits,
        outcome_token_hits,
        service_modules,
        environment_reads,
    )
    for helper in helpers:
        assert def_keyword + helper.__name__ not in source, helper.__name__
    assert closure_problems.__module__ == "test_run_service_chain_gates"
    assert first_party_imports.__module__ == "test_run_service_chain_gates"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
    assert clock_reads.__module__ == "test_run_service_authorization"
    assert discovery_token_hits.__module__ == "test_run_service_gates"
    assert outcome_token_hits.__module__ == "test_run_service_gates"
    assert service_modules.__module__ == "test_run_service_gates"
    assert environment_reads.__module__ == "test_run_service_store_gates"


def test_the_terminal_closure_is_exactly_the_declared_set() -> None:
    assert TERMINAL_TOPS == CHAIN_TOPS
    assert closure_problems(TERMINAL_MODULE, TERMINAL_MODULE_NAME, TERMINAL_TOPS) == []


def test_the_terminal_first_party_imports_are_exactly_the_allowlist() -> None:
    assert first_party_imports(TERMINAL_MODULE) == set(TERMINAL_FIRST_PARTY)


_IMPURE_PLANTS: Final[tuple[tuple[str, str, list[str]], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", ["extra imports: ['os']"]),
    ("adds_socket", "im" + "port " + "sock" + "et\n", ["extra imports: ['sock" + "et']"]),
    ("calls_open", "x = " + _OPEN + "('f')\n", ["dynamic/IO call sites: ['" + _OPEN + "']"]),
)


def test_the_exact_set_check_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    assert closure_problems(TERMINAL_MODULE, TERMINAL_MODULE_NAME, TERMINAL_TOPS) == []
    for name, extra, expected in _IMPURE_PLANTS:
        path, module_name = _plant(tmp_path, name, extra)
        assert closure_problems(path, module_name, TERMINAL_TOPS) == expected, name
    demo3_line = "from hayes_verify " + "im" + "port demo3_" + "fixture_run\n"
    path, module_name = _plant(tmp_path, "adds_demo3", demo3_line)
    found = first_party_imports(path)
    assert found - TERMINAL_FIRST_PARTY == {"hayes_verify.demo3_" + "fixture_run"}
    assert TERMINAL_FIRST_PARTY - found == set()
    assert closure_problems(path, module_name, TERMINAL_TOPS) == [
        "extra imports: ['collections', 'errno', 'json" + "schema', 'o" + "s', 'pathlib', "
        "'referencing', 'temp" + "file']",
        "dynamic/IO call sites: ['" + _OPEN + "']",
    ]


def test_the_terminal_module_is_in_the_network_sweep(tmp_path: Path) -> None:
    swept = service_modules()
    assert (TERMINAL_MODULE, TERMINAL_MODULE_NAME) in swept
    assert network_reach_problems([(TERMINAL_MODULE, TERMINAL_MODULE_NAME)]) == []
    planted = _plant(tmp_path, "adds_socket", "im" + "port " + "sock" + "et\n")
    problems = network_reach_problems([planted])
    assert any("sock" + "et" in problem for problem in problems), problems


def test_the_terminal_module_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(TERMINAL_MODULE) == []
    planted = tmp_path / "clock_plant.py"
    planted.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.n" + b"ow()\n")
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]


def test_the_terminal_module_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([TERMINAL_MODULE]) == []
    assert outcome_token_hits([TERMINAL_MODULE]) == []
    assert "CONTROL" + "_OUTCOMES" not in TERMINAL_MODULE.read_text(encoding="utf-8")
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[2] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[2]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_plant.write_bytes(('X = "FA' + 'IL"\n').encode("utf-8"))
    assert outcome_token_hits([outcome_plant]) == ["outcome_plant.py: constant " + "FA" + "IL"]


def test_the_terminal_module_reads_no_environment_and_writes_nothing(tmp_path: Path) -> None:
    assert environment_reads(TERMINAL_MODULE) == []
    assert _writing_calls(TERMINAL_MODULE) == []
    environment_plant = tmp_path / "environment_plant.py"
    environment_plant.write_bytes(("im" + "port os\n\nX = os.envi" + "ron\n").encode("utf-8"))
    assert environment_reads(environment_plant) == ["environment_plant.py:3: envi" + "ron"]
    write_plant = tmp_path / "write_plant.py"
    write_plant.write_bytes(("p.write" + "_text('x')\n").encode("utf-8"))
    assert _writing_calls(write_plant) == ["write_plant.py:1: call write" + "_text"]
    open_plant = tmp_path / "open_plant.py"
    open_plant.write_bytes(("x = " + _OPEN + "('f')\n").encode("utf-8"))
    assert _writing_calls(open_plant) == ["open_plant.py:1: call " + _OPEN]
