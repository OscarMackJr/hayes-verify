"""Phase 7's own governance surface -- the phase-scoped analog of Phase 5's suite-wide sweeps.

**Why this file exists.** `tests/test_aa4_suite_offline.py::_is_aa4_suite_member` (and the other
three Phase-5 sweeps it shares its derivation shape with) scope to filenames starting with `aa4_`
or `test_aa4_`. Phase 7's own files are deliberately named with a `stream_` stem instead (per
06-CONTEXT.md's "copy and scope to the phase, do not widen a prior phase's gate" convention, and
RESEARCH.md's Pitfall 2 on the four-glob sweep), which means none of those four sweeps reaches this
phase's surface at all -- no existing gate confines it. Copying the sweep's *mechanism* and scoping
it to this phase's own `stream_*` surface, rather than widening Phase 5's already-closed gate, is
this repository's standing convention; this file is that copy.

Plans 07-06, 07-09 and 07-10 each extend this file as their own phase's surface grows.

`_import_targets` is imported from `test_aa4_suite_offline` by bare module name -- import, never
copy, since a copied scanner forks the gate the moment either file's AST-walking logic changes
independently of the other. This file does not import `subprocess` itself.
"""

from __future__ import annotations

from pathlib import Path

from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES, _import_targets

REPO_ROOT = Path(__file__).resolve().parents[1]

_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__"})

# The sanctioned exceptions to the derived phase surface below -- an exception to a derived
# surface, never an enumeration of the surface itself (T-2-43's shape, same discipline
# `test_aa4_suite_offline.py`'s own `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` follows): an unlisted
# importer still fails this gate. If a later plan legitimately adds a third sanctioned entry, the
# instruction is to widen this mapping to match the derivation and never to narrow the derivation
# to match the mapping -- the same rule `test_aa4_suite_offline.py`'s own comment states for its
# suite-wide map.
_PHASE_SANCTIONED_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/stream_git_object_provider.py": frozenset({"subprocess"}),
    "tests/test_stream_git_object_provider.py": frozenset({"subprocess"}),
}


def _derive_phase_seven_surface() -> set[str]:
    """Walk `src/hayes_verify` and `tests` and return every `.py` file belonging to Phase 7's own
    surface, derived from the tree rather than trusted from a hand-written enumeration.

    `src/hayes_verify/`: stem starts with `stream_`.
    `tests/`: stem starts with `test_stream_` or `stream_`.
    """
    discovered: set[str] = set()

    src_root = REPO_ROOT / "src" / "hayes_verify"
    if src_root.is_dir():
        for path in sorted(src_root.rglob("*.py")):
            if not path.is_file() or any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.stem.startswith("stream_"):
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    tests_root = REPO_ROOT / "tests"
    if tests_root.is_dir():
        for path in sorted(tests_root.rglob("*.py")):
            if not path.is_file() or any(part in _IGNORED_DIRS for part in path.parts):
                continue
            if path.stem.startswith(("test_stream_", "stream_")):
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    return discovered


def test_the_phase_surface_derivation_is_not_vacuous():
    """A confinement assertion over an empty sweep passes exactly as loudly as one over a clean
    tree; this is the guard against that."""
    discovered = _derive_phase_seven_surface()
    assert discovered, "Phase 7 surface derivation found nothing -- vacuous derivation"
    assert "src/hayes_verify/stream_git_object_provider.py" in discovered
    assert "tests/test_stream_git_object_provider.py" in discovered


def test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module():
    """T-7-20's enforcing check. Equality against the pinned mapping, never containment -- a
    containment check would let a third file quietly acquire the capability."""
    assert "subprocess" in _import_targets("import subprocess\n")

    discovered = _derive_phase_seven_surface()
    offenders: dict[str, frozenset[str]] = {}
    for entry in sorted(discovered):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        targets = _import_targets(source_text)
        found = frozenset(targets) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = found

    assert offenders == _PHASE_SANCTIONED_IMPORTS, (
        f"phase-seven network-capable-import offenders drifted from the pinned map. "
        f"Newly found or widened: "
        f"{ {k: v for k, v in offenders.items() if _PHASE_SANCTIONED_IMPORTS.get(k) != v} }; "
        f"missing (pinned but not found): "
        f"{ {k: v for k, v in _PHASE_SANCTIONED_IMPORTS.items() if offenders.get(k) != v} }"
    )
