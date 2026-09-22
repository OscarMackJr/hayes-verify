"""EVALUATE-01: `demo1a_control_collectors`'s own test file (D25-02, D25-03, D25-04).

The collector module under test composes plan 24-07's pure orchestrator,
`demo1a_evidence_acquisition.acquire_repository_evidence`, through its own single first-party
import. Per D25-04, the import-set test is this file's first task, and its firing leg is observed
RED against a planted stray import before the check is trusted -- quoted verbatim in
`.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_collectors.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import (
    FIRST_PARTY,
    _targets,
    import_closure,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_COLLECTOR_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_control_collectors"
_COLLECTOR_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_control_collectors.py"
)

# Orchestrator decision OQ1 (2026-09-22, taken under the developer's standing ruling of
# 2026-09-17 -- NOT a developer ruling): the single first-party module either Phase 25 module
# (this one, or plan 25-02's evaluators module) may import. Neither module imports
# `demo1a_contracts` -- its transitive closure reaches a filesystem-capable call site
# (`aa4_run_record_sink.open`), transitively reachable capability this layer's whole purpose does
# not carry. Plan 25-02's evaluators module reads its vocabulary as pinned local constants rather
# than importing `demo1a_contracts`, so this allowlist grants no permission that any module in this
# phase leaves unused.
PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_evidence_acquisition"}
)

COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_evidence_acquisition"}
)

COLLECTOR_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "hayes_verify"}
)

# Copied in shape from `tests/test_demo1a_platform_evidence_provider.py`'s
# `_NETWORK_CAPABLE_MODULES`.
_NETWORK_CAPABLE_MODULES: Final[frozenset[str]] = frozenset(
    {
        "socket",
        "ssl",
        "http",
        "urllib",
        "urllib3",
        "requests",
        "httpx",
        "ftplib",
        "smtplib",
        "asyncio",
        "subprocess",
    }
)

# The seven modules this collector must never import directly, under any alias (T-25-02).
_FORBIDDEN_PROVIDER_MODULES: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_repository_evidence_provider",
        "hayes_verify.demo1a_platform_evidence_provider",
        "hayes_verify.demo1a_target_resolution",
        "hayes_verify.demo1a_profile_approval_gate",
        "hayes_verify.demo1a_applicability_resolution",
        "hayes_verify.demo1a_git_reader",
        "hayes_verify.demo1a_control_evaluators",
    }
)


def _direct_first_party_imports(source: str, module_name: str) -> set[str]:
    """Every dotted `hayes_verify.<module>` `source` imports directly, resolving a relative
    import against `module_name`. Built on `test_aa4_launcher_purity._targets`, the same resolver
    `import_closure` itself uses, so `from hayes_verify import x` and `import hayes_verify.x` are
    both resolved identically here and in the closure walk.
    """
    tree = ast.parse(source)
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for target in _targets(node, module_name):
                if target != FIRST_PARTY and target.startswith(FIRST_PARTY + "."):
                    found.add(target)
    return found


def _provider_imports(source: str, module_name: str = _COLLECTOR_MODULE_NAME) -> set[str]:
    """Every member of `_FORBIDDEN_PROVIDER_MODULES` that `source` imports, under any alias."""
    tree = ast.parse(source)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            targets.update(_targets(node, module_name))
    return targets & _FORBIDDEN_PROVIDER_MODULES


def _assert_collector_import_set(path: Path, module_name: str) -> None:
    """The three things the collector's import set must be true together: its direct first-party
    imports are exactly the declared seam, that set is a subset of the phase-wide allowlist, and
    the transitive import closure carries no wider top-level package, no network-capable module and
    no dynamic call site.
    """
    source = path.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, module_name)
    assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    assert direct <= PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST, sorted(
        direct - PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST
    )
    tops, dynamic = import_closure(path, module_name)
    assert tops <= COLLECTOR_ALLOWED_IMPORTS, tops - COLLECTOR_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_collector_direct_first_party_imports_are_the_declared_seam() -> None:
    """T-25-01. The collector's only direct first-party import is the acquisition seam."""
    source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, _COLLECTOR_MODULE_NAME)
    assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)


def test_the_collector_import_closure_is_allowlisted() -> None:
    """T-25-01, split from the direct-set test above so a closure failure and a direct-set failure
    read differently: this one is the transitive proof, over `import_closure` -- the launcher
    gate's own analyser, proved non-vacuous in `tests/test_aa4_launcher_purity.py` -- rather than a
    restatement of the direct-import check."""
    tops, dynamic = import_closure(_COLLECTOR_SOURCE_PATH, _COLLECTOR_MODULE_NAME)
    assert tops <= COLLECTOR_ALLOWED_IMPORTS, tops - COLLECTOR_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_import_set_check_fires_on_a_planted_stray_import(tmp_path: Path) -> None:
    """Non-vacuity leg for the two tests above, and D25-04's RED-first requirement: a planted
    stray import of `demo1a_git_reader`, appended to a copy of the real module source, is reported
    by the identical `_assert_collector_import_set` computation.

    The appended line is built from string fragments at call time, so this file's own source never
    carries the planted import as a real one, and the planted copy lives only in `tmp_path`, never
    in `src/`.
    """
    planted_target = "hayes_verify." + "demo1a_git_reader"
    planted = tmp_path / "demo1a_control_collectors.py"
    planted.write_text(
        _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
        + "\n"
        + "im" + "port " + planted_target + " as _p\n",
        encoding="utf-8",
    )

    with pytest.raises(AssertionError, match="demo1a_git_reader"):
        _assert_collector_import_set(planted, "planted.demo1a_control_collectors")


def test_the_collector_does_not_import_its_providers() -> None:
    """T-25-02: the direct statement of the fact the import-closure gate proves by implication --
    an AST scan of seven forbidden modules under any alias."""
    source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
    assert _provider_imports(source) == set()


def test_the_purity_analyser_is_the_launcher_gates_analyser() -> None:
    """T-25-03: a future 'fix' that pastes a local copy of the analyser rather than importing it
    must fail loudly here, rather than silently substituting an unproved analyser for the one
    Phase 1 proved non-vacuous against nine violator fixtures (T-1-19 / T-1-22's failure class)."""
    assert import_closure is test_aa4_launcher_purity.import_closure
