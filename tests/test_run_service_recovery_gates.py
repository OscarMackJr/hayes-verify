"""D44-18: the pure recovery module stays pure, network-free, clock-free and env-free.

What this proves.
* `closure_problems` and `first_party_imports` are imported from
  `tests/test_run_service_chain_gates.py`, `service_modules`, `discovery_token_hits` and
  `outcome_token_hits` from `tests/test_run_service_gates.py`, `network_reach_problems` from
  `tests/test_demo2_layer_confinement.py`, `clock_reads` from
  `tests/test_run_service_authorization.py`, and `environment_reads` and `BANNED_CALLS` from
  `tests/test_run_service_store_gates.py`; none is copied here, and
  `test_the_helpers_are_imported_not_copied` fails if one ever is.
* The recovery module's closure is exactly `RECOVERY_TOPS` (`__future__`, `typing` and the
  first-party package) with no dynamic or I/O call site, and its only first-party import is the
  lifecycle module.
* The module is a member of the `run_service_*` network sweep, reads no clock and no environment,
  calls no writing or opening function, and spells no Phase 15 discovery token, no control outcome
  token and no outcome-set name.
* Every gate is shown to fire on a planted violation written under `tmp_path`. Planted text is
  assembled from fragments, so this file is never its own offender.

What this does not prove. It does not judge the decisions the module makes; that is
`tests/test_run_service_recovery.py`. It reads source text only and imports nothing it sweeps.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_recovery_gates.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_chain_gates import closure_problems, first_party_imports
from test_run_service_gates import discovery_token_hits, outcome_token_hits, service_modules
from test_run_service_store_gates import BANNED_CALLS, environment_reads

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
RECOVERY_MODULE = SRC / "run_service_recovery.py"
RECOVERY_MODULE_NAME = "hayes_verify.run_service_recovery"

RECOVERY_TOPS: Final[frozenset[str]] = frozenset({"__future__", "typing", "hayes_verify"})
RECOVERY_FIRST_PARTY: Final[frozenset[str]] = frozenset({"hayes_verify.run_service_lifecycle"})
_OPEN: Final[str] = "op" + "en"
_WRITING_NAMES: Final[frozenset[str]] = frozenset(
    {_OPEN, "mk" + "dir", "write_" + "bytes", "write_" + "text"}
)


def _recovery_import_lines() -> str:
    """The recovery module's own top-level import lines, so a plant differs by one item only."""
    text = RECOVERY_MODULE.read_text(encoding="utf-8")
    lines = text.splitlines()
    kept = [
        lines[node.lineno - 1]
        for node in ast.parse(text).body
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    return "\n".join(kept) + "\n"


def _plant(tmp_path: Path, name: str, extra: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes((_recovery_import_lines() + extra).encode("utf-8"))
    return path, f"planted.{name}"


def _writing_calls(path: Path) -> list[str]:
    """Every call whose name or attribute is a banned writing call or a writing name above."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            function = node.func
            name = getattr(function, "id", None) or getattr(function, "attr", None)
            if name in BANNED_CALLS or name in _WRITING_NAMES:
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


def test_the_recovery_closure_is_exactly_the_declared_set() -> None:
    assert closure_problems(RECOVERY_MODULE, RECOVERY_MODULE_NAME, RECOVERY_TOPS) == []
    assert first_party_imports(RECOVERY_MODULE) == set(RECOVERY_FIRST_PARTY)


_IMPURE_PLANTS: Final[tuple[tuple[str, str, list[str]], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", ["extra imports: ['os']"]),
    ("adds_socket", "im" + "port " + "sock" + "et\n", ["extra imports: ['sock" + "et']"]),
    ("calls_open", "x = " + _OPEN + "('f')\n", ["dynamic/IO call sites: ['" + _OPEN + "']"]),
    (
        "adds_chain",
        "from hayes_verify " + "im" + "port run_service_" + "chain as chain\n",
        ["extra imports: ['datetime', 'hashlib', 'json', 're']"],
    ),
)


def test_the_exact_set_check_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    assert closure_problems(RECOVERY_MODULE, RECOVERY_MODULE_NAME, RECOVERY_TOPS) == []
    for name, extra, expected in _IMPURE_PLANTS:
        path, module_name = _plant(tmp_path, name, extra)
        assert closure_problems(path, module_name, RECOVERY_TOPS) == expected, name
    chain_path = tmp_path / "adds_chain.py"
    assert first_party_imports(chain_path) == {
        "hayes_verify.run_service_" + "chain",
        "hayes_verify.run_service_lifecycle",
    }


def test_the_recovery_module_is_in_the_network_sweep(tmp_path: Path) -> None:
    swept = service_modules()
    assert (RECOVERY_MODULE, RECOVERY_MODULE_NAME) in swept
    assert network_reach_problems([(RECOVERY_MODULE, RECOVERY_MODULE_NAME)]) == []
    planted = _plant(tmp_path, "adds_socket", "im" + "port " + "sock" + "et\n")
    problems = network_reach_problems([planted])
    assert any("sock" + "et" in problem for problem in problems), problems


def test_the_recovery_module_reads_no_clock_and_no_environment(tmp_path: Path) -> None:
    assert clock_reads(RECOVERY_MODULE) == []
    assert environment_reads(RECOVERY_MODULE) == []
    clock_plant = tmp_path / "clock_plant.py"
    clock_plant.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.n" + b"ow()\n")
    assert clock_reads(clock_plant) == ["clock_plant.py:3: call now"]
    environment_plant = tmp_path / "environment_plant.py"
    environment_plant.write_bytes(("im" + "port os\n\nX = os.envi" + "ron\n").encode("utf-8"))
    assert environment_reads(environment_plant) == ["environment_plant.py:3: envi" + "ron"]


def test_the_recovery_module_calls_no_writing_function(tmp_path: Path) -> None:
    assert _writing_calls(RECOVERY_MODULE) == []
    write_plant = tmp_path / "write_plant.py"
    write_plant.write_bytes(("p.write" + "_bytes(b'x')\n").encode("utf-8"))
    assert _writing_calls(write_plant) == ["write_plant.py:1: call write" + "_bytes"]
    mkdir_plant = tmp_path / "mkdir_plant.py"
    mkdir_plant.write_bytes(("p.mk" + "dir()\n").encode("utf-8"))
    assert _writing_calls(mkdir_plant) == ["mkdir_plant.py:1: call mk" + "dir"]
    open_plant = tmp_path / "open_plant.py"
    open_plant.write_bytes(("x = " + _OPEN + "('f')\n").encode("utf-8"))
    assert _writing_calls(open_plant) == ["open_plant.py:1: call " + _OPEN]


def test_the_recovery_module_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([RECOVERY_MODULE]) == []
    assert outcome_token_hits([RECOVERY_MODULE]) == []
    assert "CONTROL" + "_OUTCOMES" not in RECOVERY_MODULE.read_text(encoding="utf-8")
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[2] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[2]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_plant.write_bytes(('X = "FA' + 'IL"\n').encode("utf-8"))
    assert outcome_token_hits([outcome_plant]) == ["outcome_plant.py: constant " + "FA" + "IL"]
