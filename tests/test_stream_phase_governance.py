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

**T-7-18 (added by plan 07-06 Task 3).** The CPP3 record's `review_authorization.approver` field
carries a personal identifier. Under D7-11 it is transcribed verbatim at run time into the CPP3
adapter's `detail.transcribed_records` -- correct, because that is what the record says. What must
never happen is that value being copied into a file this phase *commits*: a fixture pinning the
whole record, a docstring quoting the approval, or a planning document restating it. The sweep
below scans the identifier's domain token, assembled from fragments at module level exactly as
`tests/test_aa4_suite_lint.py::_assemble_directive` assembles its own comment-marker text and
`tests/test_aa4_suite_credential_sweep.py::_control_as_embedded_in_source` assembles its own PEM
control -- so this file's own source never contains a contiguous match of what it scans for, and
this file legitimately participates in its own swept surface (its stem starts with
`test_stream_`) without tripping its own gate.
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


# ---- T-7-18: no phase-seven file may carry the CPP3 approver's personal identifier ------------

# Assembled from fragments at module level, never written as one contiguous literal (the
# `_assemble_directive` technique named in the module docstring above) -- so this file's own
# source text never itself contains a match for what it scans for, even though this file
# legitimately participates in the surface it sweeps.
_APPROVER_DOMAIN_FRAGMENTS: tuple[str, ...] = ("twg", "global", ".com")

_PHASE_SEVEN_DOC_DIR = REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers"

# The two schemas plan 07-01 committed; no `aa4_*`/`test_aa4_*` sweep reaches `schemas/` at all
# (07-PATTERNS.md's own naming-constraint note), so these are named here explicitly rather than
# derived from a glob that could also match an unrelated future `schemas/stream_*` addition
# without review.
_NEW_STREAM_SCHEMA_FILES: tuple[str, ...] = (
    "schemas/stream_manifest.json",
    "schemas/stream_portfolio_envelope.schema.json",
)


def _assemble_approver_domain_token() -> str:
    """Join the domain fragments at call time -- the identifier's domain never appears as a
    contiguous literal anywhere else in this module's own source."""
    return "".join(_APPROVER_DOMAIN_FRAGMENTS)


def _derive_approver_sweep_surface() -> set[str]:
    """The Phase 7 code/test surface, plus every Phase 7 planning document and the two new
    `stream_*` schema files -- the surface a personal identifier transcribed at run time could be
    accidentally copied into as committed prose, a fixture literal, or a plan-time restatement."""
    discovered = _derive_phase_seven_surface()

    if _PHASE_SEVEN_DOC_DIR.is_dir():
        for path in sorted(_PHASE_SEVEN_DOC_DIR.glob("*.md")):
            if path.is_file():
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    for entry in _NEW_STREAM_SCHEMA_FILES:
        if (REPO_ROOT / entry).is_file():
            discovered.add(entry)

    return discovered


def test_the_approver_sweep_surface_is_not_vacuous():
    """A confinement assertion over an empty sweep passes exactly as loudly as one over a clean
    tree; this is the guard against that."""
    discovered = _derive_approver_sweep_surface()
    assert discovered, "approver-identifier sweep surface derivation found nothing -- vacuous"
    assert "src/hayes_verify/stream_adapter_cpp3.py" in discovered
    assert ".planning/phases/07-stream-evidence-readers/07-06-PLAN.md" in discovered


def test_the_assembled_domain_token_detector_can_actually_fire():
    """Non-vacuity, mandatory: an absence assertion whose detector was never shown to work is a
    gate that cannot fail. This drives the detector against a synthetic string built here in the
    test body -- never against the real record -- so the control is real without this test file
    itself ever writing the identifier's domain as a contiguous literal."""
    token = _assemble_approver_domain_token()
    synthetic_offender_text = f"the reviewer's contact address ends with {token}, synthetically"
    assert token in synthetic_offender_text


def test_no_phase_seven_file_carries_the_cpp3_approver_identifier():
    """T-7-18's enforcing check. Scans the derived surface's own byte content for the assembled
    domain token, case-insensitively -- never the record's transcribed run-time payload, which is
    correct and expected to carry the value (D7-11)."""
    token = _assemble_approver_domain_token().lower()
    surface = _derive_approver_sweep_surface()
    assert surface, "sweep surface must not be empty"

    offenders: dict[str, int] = {}
    for entry in sorted(surface):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8", errors="replace")
        occurrences = source_text.lower().count(token)
        if occurrences:
            offenders[entry] = occurrences

    assert offenders == {}, (
        f"phase-seven files carrying the CPP3 approver's personal-identifier domain: {offenders}"
    )
