"""D35-15 / SC4 / S10: the fixtures-only demo2/demo3 layer stays network-free and the certified
orchestrators stay byte-stable.

* `network_reach_problems` walks the transitive first-party import closure of every
  `src/hayes_verify/demo2_*` and `demo3_*` module with the launcher's own `import_closure` and
  reports any forbidden top-level package or dynamic-import call site. It is the single entry used
  by the real sweep and by every planted control.
* The planted transitive control reaches `subprocess` only through the REAL first-party module
  `hayes_verify.demo1a_git_reader`: `import_closure` follows only first-party modules that
  `importlib.util.find_spec` can resolve, so a made-up `hayes_verify.planted_*` helper would pass
  vacuously.
* The test layer may call git; the swept layer may not.
"""

from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import import_closure
from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = REPO_ROOT / "src" / "hayes_verify"

D35_15_FORBIDDEN: Final[frozenset[str]] = frozenset(
    {"urllib", "http", "socket", "subprocess", "ssl"}
)
FORBIDDEN_TOPS: Final[frozenset[str]] = D35_15_FORBIDDEN | _NETWORK_CAPABLE_MODULES
FORBIDDEN_DYNAMIC: Final[frozenset[str]] = frozenset(
    {"__import__", "import_module", "eval", "exec"}
)

PRE_REGISTERED_TOPS: Final[dict[str, set[str]]] = {
    "demo2_evidence_acquisition": {"__future__", "typing"},
    "demo2_supplied_artifact_seam": {"__future__", "hashlib", "typing"},
    "demo3_support_derivation": {"__future__", "typing"},
}

ORCHESTRATOR_PINS: Final[dict[str, str]] = {
    "src/hayes_verify/demo1a_evidence_acquisition.py": (
        "ecfbd3516a067ac288821b75ae3b12d98ddec11642cf38581b7f5351cdb67492"
    ),
    "src/hayes_verify/demo1b_evidence_acquisition.py": (
        "03bc36017d3c64c686d43b9e23ad27c8e1c3bc2ed0c8fe1aef49aeec1fb3e771"
    ),
}

# Phase 15 discovery tokens, built from fragments so this file never holds a whole token.
DISCOVERY_TOKENS: Final[tuple[str, ...]] = (
    "applicability" + "_state",
    "run_" + "evaluation",
    "Evaluator" + "Registry",
    "collect_repository_" + "evidence",
    "live_" + "evaluat",
)
BARE_WORD = re.compile(r"(?i)\b" + "sup" + "ported" + r"\b")


def network_reach_problems(sources: list[tuple[Path, str]]) -> list[str]:
    """Problems for every (path, module name): forbidden tops and forbidden dynamic call sites."""
    problems: list[str] = []
    for path, module_name in sources:
        tops, dynamic = import_closure(path, module_name)
        hit = sorted(tops & FORBIDDEN_TOPS)
        if hit:
            problems.append(f"{module_name}: forbidden imports {hit}")
        for site_module, call in dynamic:
            if call in FORBIDDEN_DYNAMIC:
                problems.append(f"{module_name}: dynamic call {call} in {site_module}")
    return problems


def layer_modules() -> list[tuple[Path, str]]:
    paths = sorted(SRC.glob("demo2_*.py")) + sorted(SRC.glob("demo3_*.py"))
    return [(path, f"hayes_verify.{path.stem}") for path in paths]


def _plant(tmp_path: Path, text: str, name: str = "planted_module") -> list[tuple[Path, str]]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return [(path, f"planted.{name}")]


def test_every_demo2_and_demo3_module_closure_is_network_free() -> None:
    swept = layer_modules()
    stems = {path.stem for path, _ in swept}
    assert set(PRE_REGISTERED_TOPS) <= stems, sorted(stems)
    assert network_reach_problems(swept) == []
    for path, module_name in swept:
        stem = path.stem
        if stem in PRE_REGISTERED_TOPS:
            tops, _dynamic = import_closure(path, module_name)
            assert tops == PRE_REGISTERED_TOPS[stem], (stem, sorted(tops))


@pytest.mark.parametrize("name", sorted(D35_15_FORBIDDEN))
def test_the_network_sweep_fires_on_a_planted_direct_import(tmp_path: Path, name: str) -> None:
    problems = network_reach_problems(_plant(tmp_path, "im" + "port " + name + "\n"))
    assert problems, name
    assert name in problems[0]


def test_the_network_sweep_fires_on_aliased_and_function_local_imports(tmp_path: Path) -> None:
    aliased = "from " + "ht" + "tp " + "im" + "port client as c\n"
    local = "def f():\n    im" + "port " + "sock" + "et\n"
    assert any("http" in p for p in network_reach_problems(_plant(tmp_path, aliased, "aliased")))
    assert any("socket" in p for p in network_reach_problems(_plant(tmp_path, local, "local")))


def test_the_network_sweep_fires_on_a_transitive_first_party_reach(tmp_path: Path) -> None:
    text = "from hayes_verify " + "im" + "port demo1a_git_reader\n"
    planted = _plant(tmp_path, text, "transitive")
    assert planted[0][1] == "planted.transitive"
    own_tops = {
        line.split()[1].split(".")[0]
        for line in text.splitlines()
        if line.startswith(("from ", "import "))
    }
    assert not own_tops & FORBIDDEN_TOPS, own_tops
    problems = network_reach_problems(planted)
    assert problems
    assert "subprocess" in problems[0]


def test_the_network_sweep_fires_on_a_dynamic_import_site(tmp_path: Path) -> None:
    text = "x = __im" + "port__(" + '"sock' + 'et")\n'
    problems = network_reach_problems(_plant(tmp_path, text, "dynamic"))
    assert any("__import__" in p for p in problems), problems


def test_the_sweep_uses_the_launcher_analyser() -> None:
    assert import_closure is test_aa4_launcher_purity.import_closure


def _normalised_sha256(relative: str) -> str:
    data = (REPO_ROOT / relative).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def test_the_demo1a_and_demo1b_orchestrators_are_byte_stable() -> None:
    for relative, pin in ORCHESTRATOR_PINS.items():
        assert _normalised_sha256(relative) == pin, relative


def test_git_diff_reports_both_orchestrators_unchanged() -> None:
    result = subprocess.run(
        ["git", "diff", "--quiet", "--", *ORCHESTRATOR_PINS],
        cwd=REPO_ROOT,
        check=False,
    )
    assert result.returncode == 0


def discovery_token_hits(paths: list[Path]) -> list[str]:
    hits: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        hits.extend(f"{path.name}: token {t}" for t in DISCOVERY_TOKENS if t in text)
        if BARE_WORD.search(text):
            hits.append(f"{path.name}: bare word")
    return hits


def _phase_35_files() -> list[Path]:
    tests_dir = REPO_ROOT / "tests"
    files = sorted(SRC.glob("demo2_*.py"))
    files += sorted(tests_dir.glob("demo2_*.py")) + sorted(tests_dir.glob("test_demo2_*.py"))
    files += sorted(p for p in (tests_dir / "fixtures" / "demo2").rglob("*") if p.is_file())
    files.append(REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json")
    return files


def test_no_phase_35_file_spells_a_discovery_token_or_the_bare_supported_word(
    tmp_path: Path,
) -> None:
    files = _phase_35_files()
    assert len(files) > 10
    assert discovery_token_hits(files) == []
    planted = tmp_path / "planted_token.txt"
    planted.write_bytes(("x " + DISCOVERY_TOKENS[0] + "\n").encode("utf-8"))
    assert discovery_token_hits([planted])
    word = tmp_path / "planted_word.txt"
    word.write_bytes(("a " + "sup" + "ported" + " b\n").encode("utf-8"))
    assert discovery_token_hits([word])
