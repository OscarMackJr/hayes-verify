"""SC5 / D41-13 / SVC-05: the run-service modules stay pure and network-free.

* `assert_pure` and `import_closure` are imported from `tests/test_aa4_launcher_purity.py`, and
  `network_reach_problems` with its forbidden sets from `tests/test_demo2_layer_confinement.py`;
  none is copied here, and `test_the_helpers_are_imported_not_copied` fails if one ever is.
* The lifecycle module's closure is exactly `{__future__, typing}` with no dynamic or I/O call
  site; every `src/hayes_verify/run_service_*.py` module is swept for network reach, direct or
  transitive.
* No run-service module spells a Phase 15 discovery token or holds a control outcome token.
* Every gate is shown to fire on a planted violation written under `tmp_path`; planted import
  text and planted tokens are assembled from fragments so this file is never its own offender.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
from test_aa4_launcher_purity import assert_pure, import_closure
from test_demo2_layer_confinement import (
    D35_15_FORBIDDEN,
    DISCOVERY_TOKENS,
    FORBIDDEN_TOPS,
    network_reach_problems,
)

from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
LIFECYCLE_MODULE = SRC / "run_service_lifecycle.py"
READER = SRC / "stream_portfolio_reader.py"

OUTCOME_NAMES: Final[frozenset[str]] = frozenset(
    {"CONTROL" + "_OUTCOMES", "RESOLVED" + "_OUTCOMES", "UNRESOLVED" + "_OUTCOMES"}
)


def service_modules() -> list[tuple[Path, str]]:
    return [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("run_service_*.py"))]


def _plant(tmp_path: Path, text: str, name: str = "planted_module") -> list[tuple[Path, str]]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return [(path, f"planted.{name}")]


def discovery_token_hits(paths: list[Path]) -> list[str]:
    """Every (file, token) where a Phase 15 discovery token appears anywhere in the text."""
    hits: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        hits.extend(f"{path.name}: {token}" for token in DISCOVERY_TOKENS if token in text)
    return hits


def outcome_token_hits(paths: list[Path]) -> list[str]:
    """Every string constant equal to an outcome token and every outcome-set name, by AST."""
    hits: list[str] = []
    for path in paths:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and node.value in CONTROL_OUTCOMES:
                hits.append(f"{path.name}: constant {node.value}")
            elif isinstance(node, ast.Name) and node.id in OUTCOME_NAMES:
                hits.append(f"{path.name}: name {node.id}")
            elif isinstance(node, ast.Attribute) and node.attr in OUTCOME_NAMES:
                hits.append(f"{path.name}: attribute {node.attr}")
    return hits


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("assert_pure", "import_closure", "network_reach_problems"):
        assert def_keyword + helper_name not in source, helper_name
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"


def test_lifecycle_module_closure_is_exactly_future_and_typing() -> None:
    assert_pure(LIFECYCLE_MODULE, "hayes_verify.run_service_lifecycle")
    tops, dynamic = import_closure(LIFECYCLE_MODULE, "hayes_verify.run_service_lifecycle")
    assert tops == {"__future__", "typing"}, sorted(tops)
    assert dynamic == [], dynamic


def test_the_purity_gate_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    [(impure, impure_name)] = _plant(tmp_path, "im" + "port " + "o" + "s\n", "impure_import")
    with pytest.raises(AssertionError, match="disallowed imports"):
        assert_pure(impure, impure_name)
    with pytest.raises(AssertionError, match="disallowed imports"):
        assert_pure(READER, "hayes_verify.stream_portfolio_reader")
    [(io_site, io_name)] = _plant(tmp_path, "x = op" + "en('f')\n", "io_call")
    with pytest.raises(AssertionError, match="dynamic/IO call sites"):
        assert_pure(io_site, io_name)


def test_every_run_service_module_closure_is_network_free() -> None:
    swept = service_modules()
    stems = {path.stem for path, _ in swept}
    assert stems >= {"run_service_lifecycle"}, sorted(stems)
    assert network_reach_problems(swept) == []
    for path, module_name in swept:
        tops, _dynamic = import_closure(path, module_name)
        assert not tops & FORBIDDEN_TOPS, (module_name, sorted(tops & FORBIDDEN_TOPS))


_TRANSITIVE = "from hayes_verify " + "im" + "port demo1a_git_reader\n"
_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    tuple(
        ("direct_" + name, "im" + "port " + name + "\n", name)
        for name in sorted(D35_15_FORBIDDEN)
    )
    + (
        ("aliased", "from " + "ht" + "tp " + "im" + "port client as c\n", "http"),
        ("local", "def f():\n    im" + "port " + "sock" + "et\n", "socket"),
        ("transitive", _TRANSITIVE, "subprocess"),
        ("dynamic", "x = __im" + "port__(" + '"sock' + 'et")\n', "__im" + "port__"),
    )
)


@pytest.mark.parametrize(("name", "text", "expected"), _PLANTS, ids=[p[0] for p in _PLANTS])
def test_the_network_sweep_fires_on_planted_violations(
    tmp_path: Path, name: str, text: str, expected: str
) -> None:
    if name == "transitive":
        own_tops = {line.split()[1].split(".")[0] for line in text.splitlines()}
        assert own_tops == {"hayes_verify"}
        assert not own_tops & FORBIDDEN_TOPS
    planted = _plant(tmp_path, text, name)
    problems = network_reach_problems(planted)
    assert any(expected in problem for problem in problems), (name, problems)


def test_service_modules_spell_no_discovery_token_and_no_outcome_token(tmp_path: Path) -> None:
    paths = [path for path, _ in service_modules()]
    assert LIFECYCLE_MODULE in paths
    assert discovery_token_hits(paths) == []
    assert outcome_token_hits(paths) == []
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[0] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[0]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_text = 'X = "PA' + 'SS"\nY = CONTROL' + "_OUTCOMES\nZ = m.RESOLVED" + "_OUTCOMES\n"
    outcome_plant.write_bytes(outcome_text.encode("utf-8"))
    hits = outcome_token_hits([outcome_plant])
    assert hits == [
        "outcome_plant.py: constant " + "PA" + "SS",
        "outcome_plant.py: name " + "CONTROL" + "_OUTCOMES",
        "outcome_plant.py: attribute " + "RESOLVED" + "_OUTCOMES",
    ], hits
