"""Phase 4's structural gates: the checks that make this phase's capability claims provable rather
than asserted -- this plan's own stated objective, and the standing correction `CLAUDE.md` exists
to enforce.

The AST analyser used below (`assert_pure` / `import_closure`) is **imported** from
`tests/test_aa4_launcher_purity.py`, never reimplemented. A second copy could silently diverge from
the one Phase 1 proved non-vacuous against nine violator fixtures
(`test_purity_assertion_rejects_known_violation`'s eight parametrizations plus
`test_purity_assertion_accepts_clean_control`) while a test under this file's name still passed --
the T-1-19/T-1-22 failure mode. `test_purity_analyser_is_the_launcher_gates_analyser` below is the
named check that would fail loudly if a future "fix" pasted a local copy.

The Phase 4 file surface is derived from the tree, never trusted from a hand-written enumeration
compared only to itself -- T-2-43 materialised exactly that way in Phase 2
(`tests/test_aa4_live_runtime_purity.py:234-240`), and the mitigation there is the shape
`test_phase_four_file_surface_is_derived_from_the_tree` below adapts, extended with
fixture-directory membership so the two fixture directories are not silently dropped.

Three files this phase's own `<interfaces>` names as touched-but-not-owned, per D3-13's
stated-rather-than-implicit accounting, are deliberately outside `PHASE_FOUR_FILES_OWNED` and are
recorded explicitly in `PHASE_FOUR_FILES_TOUCHED_SHARED` below rather than scan-detected:
`schemas/aa4_governed_result.schema.json` and `tests/test_aa4_governed_result_schema.py` (plan
04-01's check-enum widening, 13 -> 18, and its mirror test), which already sit inside Phase 1's own
derived surface via the `aa4_governed_result` name marker, and
`tests/test_aa4_one_run_authorization_artifact.py` (plan 04-03's extension of the direction-two
reserved-prefix sweep), which already sits inside Phase 3's own derived surface via the
`aa4_one_run_authorization` name marker. None of the three carry any of `_PHASE_FOUR_NAME_MARKERS`,
so the tree derivation below never accidentally pulls them into `PHASE_FOUR_FILES_OWNED` either --
their absence from that tuple is this design decision, not an omission.

A seventeenth file arrives in plan 04-09 -- `tests/test_aa4_run_orchestration_checkpoint_record.py`
-- and that plan's own Task 1 is required to add its entry to `PHASE_FOUR_FILES_OWNED` in the same
commit that creates it, or `test_phase_four_file_surface_is_derived_from_the_tree` will discover a
file the enumeration does not list and fail. That coupling is the gate working, not a defect.

This file necessarily carries the imported `_contains_key_material` detector's pattern strings
indirectly (never redeclared) and its own promotion-vocabulary / capability-module detector
constants as literals; its own entry (`_THIS_FILE_ENTRY`) is therefore excluded from the relevant
byte-content scans only -- never from the existence or set-equality checks, which apply to it like
every other Phase 4 file -- mirroring `_THIS_FILE_ENTRY`'s documented exclusion at
`tests/test_aa4_launcher_purity.py:329-335` and its Phase 2/3 analogues.
"""

from __future__ import annotations

from pathlib import Path

from test_aa4_launcher_purity import (
    ALLOWED_IMPORTS,
    REPO_ROOT,
    _contains_key_material,
    assert_pure,
    import_closure,
)

# The sixteen Phase 4 files owned at this point (this plan's own <interfaces> enumeration).
PHASE_FOUR_FILES_OWNED: tuple[str, ...] = (
    "schemas/aa4_sealed_run_record.schema.json",
    "src/hayes_verify/aa4_run_orchestration.py",
    "src/hayes_verify/aa4_run_record_sink.py",
    "tests/test_aa4_run_orchestration.py",
    "tests/test_aa4_run_orchestration_fixtures.py",
    "tests/test_aa4_run_orchestration_purity.py",
    "tests/test_aa4_run_record_sink.py",
    "tests/test_aa4_sealed_run_record_schema.py",
    "tests/fixtures/aa4_run_orchestration/authorization_synthetic_consumed_FIXTURE_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_run_orchestration/evidence_envelope_blocked_tier_two_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_run_orchestration/evidence_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_run_orchestration/launcher_envelope_blocked_tier_one_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_run_orchestration/launcher_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_run_orchestration/runtime_envelope_blocked_tier_two_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_run_orchestration/runtime_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",
    "tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json",
)
assert len(PHASE_FOUR_FILES_OWNED) == 16

# Files this phase touched but does not own (D3-13's stated-rather-than-implicit accounting),
# named explicitly rather than scan-detected -- see the module docstring above for why the tree
# derivation below never mistakenly discovers them either.
PHASE_FOUR_FILES_TOUCHED_SHARED: tuple[str, ...] = (
    "schemas/aa4_governed_result.schema.json",
    "tests/test_aa4_governed_result_schema.py",
    "tests/test_aa4_one_run_authorization_artifact.py",
)
assert len(PHASE_FOUR_FILES_TOUCHED_SHARED) == 3

# The naming conventions Phase 4's own files follow -- used, together with fixture-directory
# membership, to re-derive the surface from the tree rather than trusting the enumeration above
# (T-2-43). Both clauses are required: the six envelope fixtures and the golden record match no
# name marker, so a marker-only derivation would silently drop seven of the sixteen.
_PHASE_FOUR_NAME_MARKERS: tuple[str, ...] = (
    "aa4_run_orchestration",
    "aa4_run_record_sink",
    "aa4_sealed_run_record",
)
_PHASE_FOUR_FIXTURE_DIRS: tuple[str, ...] = (
    "tests/fixtures/aa4_run_orchestration/",
    "tests/fixtures/aa4_runs/",
)
_PHASE_FOUR_SEARCH_DIRS: tuple[str, ...] = ("schemas", "src/hayes_verify", "tests", "contracts")
_PHASE_FOUR_SOURCE_SUFFIXES: frozenset[str] = frozenset({".py", ".json"})
# `.pytest-temp` must stay in this set -- `--basetemp=.pytest-temp` puts `tmp_path` inside the
# repository, and this exact construct has already bitten a tree derivation once
# (`tests/test_aa4_live_runtime_purity.py:265`).
_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})

# This file's own repo-relative path -- excluded from certain byte-content scans only (see each
# using test's own docstring), never from the existence or set-equality checks, which apply to it
# like every other Phase 4 file.
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


# ---- The analyser-identity check: this IS the proved analyser, never a copy -------------------


def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures. The third assertion additionally pins a widened
    `ALLOWED_IMPORTS` as a failure here, mirroring Phase 2 and Phase 3's identical pin.

    Copied from `tests/test_aa4_live_runtime_purity.py:51-59`, Phase 4 naming.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


# ---- T-2-43: the file surface is derived from the tree, never enumerated against itself -------


def test_phase_four_file_surface_is_derived_from_the_tree():
    """T-2-43's real mitigation, applied to Phase 4: a hand-written list compared to itself is
    structurally incapable of detecting an omission -- it materialised in Phase 2, where
    `tests/test_aa4_governed_result_schema.py` was absent from every enumeration in
    `tests/test_aa4_live_runtime_purity.py` until an independent-derivation gate caught it. This
    test derives the Phase 4 surface independently -- by name marker **and** fixture-directory
    membership -- and compares against `PHASE_FOUR_FILES_OWNED` by set equality, precisely so it
    *can* fail.

    The fixture-directory-membership clause is not optional: the six envelope fixtures and the
    golden sealed-record fixture match no name marker in `_PHASE_FOUR_NAME_MARKERS`, so a
    marker-only derivation would silently drop all seven of them and then agree with an
    enumeration that also dropped them.
    """
    discovered: set[str] = set()
    for directory in _PHASE_FOUR_SEARCH_DIRS:
        search_root = REPO_ROOT / directory
        if not search_root.is_dir():
            continue
        for path in sorted(search_root.rglob("*")):
            if not path.is_file() or path.suffix not in _PHASE_FOUR_SOURCE_SUFFIXES:
                continue
            if any(part in _IGNORED_DIRS for part in path.parts):
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            marker_match = any(marker in path.name for marker in _PHASE_FOUR_NAME_MARKERS)
            fixture_dir_member = any(
                entry.startswith(prefix) for prefix in _PHASE_FOUR_FIXTURE_DIRS
            )
            if marker_match or fixture_dir_member:
                discovered.add(entry)

    assert discovered, "phase 4 file surface derivation found nothing -- vacuous derivation"
    assert discovered == set(PHASE_FOUR_FILES_OWNED), (
        "phase 4 file surface disagrees with the tree -- "
        f"missing from enumeration: {sorted(discovered - set(PHASE_FOUR_FILES_OWNED))}; "
        f"enumerated but absent from tree: {sorted(set(PHASE_FOUR_FILES_OWNED) - discovered)}"
    )

    # Non-vacuity: the fixture-directory clause must actually be doing work, not merely being
    # carried by the name markers -- at least seven of the sixteen owned files match no marker.
    fixture_dir_count = sum(
        1 for entry in discovered if any(entry.startswith(prefix) for prefix in _PHASE_FOUR_FIXTURE_DIRS)
    )
    assert fixture_dir_count >= 7, (
        f"expected at least 7 discovered entries under the two fixture directories, found "
        f"{fixture_dir_count} -- fixture-directory-membership derivation is too weak"
    )

    for entry in PHASE_FOUR_FILES_OWNED:
        assert (REPO_ROOT / entry).is_file(), f"phase-four owned file missing: {entry}"


# ---- T-3-57 / TEST-03 analogue: every owned file exists and carries no key material ------------


def test_phase_four_files_exist_and_carry_no_key_material():
    """Mirrors `test_no_key_material_in_repository` / its Phase 2 and Phase 3 analogues. Sweeps
    every Phase 4 owned file with the **imported** `_contains_key_material` detector, reusing it
    rather than redeclaring the six patterns -- so this file's key-material detection can never
    silently diverge from the proved detector.

    This file's own entry (`_THIS_FILE_ENTRY`) is excluded from the byte-content scan only: it
    necessarily carries this test's own synthetic PEM-header control below as a literal string. It
    still participates fully in the existence check above and the set-equality check in
    `test_phase_four_file_surface_is_derived_from_the_tree`.
    """
    for entry in PHASE_FOUR_FILES_OWNED:
        assert (REPO_ROOT / entry).is_file(), f"phase-four owned file missing: {entry}"

    for entry in PHASE_FOUR_FILES_OWNED:
        if entry == _THIS_FILE_ENTRY:
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: the imported detector must find a synthetic PEM-header control.
    synthetic_control = (
        "-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----"
    )
    assert _contains_key_material(synthetic_control)
