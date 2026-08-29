"""The structural gates every threat model in plans 03-01 through 03-06 already names as its
enforcing mechanism, before this plan existed to write them.

The AST analyser used below (`assert_pure` / `import_closure`) is **imported** from
`tests/test_aa4_launcher_purity.py`, never reimplemented. A second copy of that analyser could
silently diverge from the one Phase 1 proved non-vacuous against nine violator fixtures
(`test_purity_assertion_rejects_known_violation`'s eight parametrizations plus
`test_purity_assertion_accepts_clean_control`) while a test under this file's name still passed --
ceasing to be the check its name, and every Phase 3 threat model, claims it to be. That is
precisely the T-1-19 / T-1-22 failure mode `CLAUDE.md` exists to police. The analyser's own
non-vacuity is therefore *already proved* in `tests/test_aa4_launcher_purity.py` and is
deliberately not re-proved here; this file's job is applying that proved analyser to the three new
Phase 3 modules, not re-testing the analyser itself. `test_purity_analyser_is_the_launcher_gates_
analyser` below is the named check that a future executor who "fixed" a flaky import by pasting a
local copy would fail loudly, rather than silently substituting an unproved analyser for the
proved one.

`schemas/aa4_governed_result.schema.json` and `tests/test_aa4_governed_result_schema.py` are
deliberately outside this file's derived Phase 3 surface, per D3-13. They are Phase 1 files that
plan 03-01 touched -- the `checks[].check` enum widening (8 -> 13) and its mirror test -- a single,
explicitly-named touch, not a scan-detected one, and both files already sit inside Phase 2's own
derived surface via the `aa4_governed_result` name marker
(`tests/test_aa4_live_runtime_purity.py::test_phase_two_file_surface_is_derived_from_the_tree`).
D3-13's reversal made Phase 3's `src/` surface additive-only, so the touched-but-not-owned scan
construct (`PHASE_TWO_FILES_TOUCHED_SHARED`'s analogue) is not needed for Phase 3 and is
deliberately not built here. Their absence from `PHASE_THREE_FILES_OWNED` below is this design
decision, not an omission.

This file necessarily carries the imported `_KEY_MATERIAL_PATTERNS` detector's own pattern strings
indirectly (via the imported constant, never redeclared) and its own promotion-vocabulary detector
constants as literals (added in Task 3 below); its own entry (`_THIS_FILE_ENTRY`) is therefore
excluded from the relevant byte-content scans only -- never from the existence or set-equality
checks, which apply to it like every other Phase 3 file -- mirroring `_THIS_FILE_ENTRY`'s
documented exclusion at `tests/test_aa4_launcher_purity.py:329-335` and its Phase 2 analogue at
`tests/test_aa4_live_runtime_purity.py:319-321`.
"""

from __future__ import annotations

import ast
from pathlib import Path

from test_aa4_launcher_purity import (
    _KEY_MATERIAL_PATTERNS,
    ALLOWED_IMPORTS,
    REPO_ROOT,
    _contains_key_material,
    _require_in_repo,
    assert_pure,
    import_closure,
)

REAL_EVIDENCE_MODULE = _require_in_repo(
    REPO_ROOT / "src" / "hayes_verify" / "aa4_real_evidence.py", "aa4_real_evidence"
)
FIXTURE_PROVIDER_MODULE = _require_in_repo(
    REPO_ROOT / "src" / "hayes_verify" / "aa4_fixture_evidence_provider.py",
    "aa4_fixture_evidence_provider",
)
EVIDENCE_CONTRACT_MODULE = _require_in_repo(
    REPO_ROOT / "src" / "hayes_verify" / "aa4_evidence_contract.py", "aa4_evidence_contract"
)
EVIDENCE_FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_evidence"

# The eighteen repo-relative POSIX paths Phase 3 owns as of this plan (this plan's own
# <interfaces> enumeration). Plan 03-08 is required to add its nineteenth file,
# tests/test_aa4_real_evidence_checkpoint_record.py, to this tuple in the same commit that
# creates it -- see this plan's <interfaces> for why that coupling is the gate working, not a
# defect (T-2-43).
PHASE_THREE_FILES_OWNED: tuple[str, ...] = (
    "schemas/aa4_one_run_authorization.schema.json",
    "schemas/aa4_one_run_authorization.json",
    "src/hayes_verify/aa4_evidence_contract.py",
    "src/hayes_verify/aa4_fixture_evidence_provider.py",
    "src/hayes_verify/aa4_real_evidence.py",
    "tests/test_aa4_evidence_contract.py",
    "tests/test_aa4_fixture_evidence_provider.py",
    "tests/test_aa4_one_run_authorization_artifact.py",
    "tests/test_aa4_real_evidence.py",
    "tests/test_aa4_real_evidence_purity.py",
    "tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/authorization_synthetic_expired_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/authorization_synthetic_revoked_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/authorization_malformed_missing_status_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json",
    "tests/fixtures/aa4_evidence/evidence_workflow_ci.json",
    "tests/fixtures/aa4_evidence/evidence_branch_protection.json",
)
assert len(PHASE_THREE_FILES_OWNED) == 18

# The naming conventions Phase 3's own files follow, plus fixture-directory membership -- used to
# re-derive the surface from the tree rather than trusting the enumeration above (T-2-43).
_PHASE_THREE_NAME_MARKERS: tuple[str, ...] = (
    "aa4_real_evidence",
    "aa4_fixture_evidence",
    "aa4_evidence_contract",
    "aa4_one_run_authorization",
)
_PHASE_THREE_SEARCH_DIRS: tuple[str, ...] = ("schemas", "src/hayes_verify", "tests")
_PHASE_THREE_SOURCE_SUFFIXES: frozenset[str] = frozenset({".py", ".json"})
# `.pytest-temp` must stay in this set -- `--basetemp=.pytest-temp` puts `tmp_path` inside the
# repository, and this exact construct has already bitten once (`tests/test_aa4_live_runtime_
# purity.py:265`).
_PHASE_THREE_IGNORED_DIRS: frozenset[str] = frozenset(
    {"__pycache__", ".pytest-temp", ".venv", ".git"}
)

# This file's own repo-relative path -- excluded from certain byte-content scans only (see the
# module docstring above and each using test's own docstring), never from the existence or
# set-equality checks, which apply to it like every other Phase 3 file.
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule, mirroring `tests/test_aa4_live_runtime_purity.py
    ::_import_targets`'s exact shape, operating on raw source text for one file at a time rather
    than a single AST node during closure recursion across several. Tasks 2 and 3 both build on
    this helper.
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets


# ---- The analyser-identity check: this IS the proved analyser, never a copy -------------------


def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures. D3-24 requires this alongside Gate F-1. The third
    assertion additionally pins D3-19 -- a widened `ALLOWED_IMPORTS` fails here.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


# ---- T-2-43: the file surface is derived from the tree, never enumerated against itself -------


def test_phase_three_file_surface_is_derived_from_the_tree():
    """T-2-43's real mitigation, applied to Phase 3: a hand-written list compared to itself is
    structurally incapable of detecting an omission -- it materialised in Phase 2, where
    `tests/test_aa4_governed_result_schema.py` was absent from every enumeration in
    `tests/test_aa4_live_runtime_purity.py` until this exact independent-derivation gate caught it
    (`tests/test_aa4_live_runtime_purity.py:234-240`). This test derives the Phase 3 surface
    independently -- by name marker **and** fixture-directory membership -- and compares against
    `PHASE_THREE_FILES_OWNED` by set equality, precisely so it *can* fail.

    The fixture-directory-membership clause is not optional: the six authorization fixtures and
    both evidence fixtures under `tests/fixtures/aa4_evidence/` match no name marker in
    `_PHASE_THREE_NAME_MARKERS`, so a marker-only derivation would silently drop all eight of them
    and then agree with an enumeration that also dropped them.
    """
    fixture_dir_prefix = EVIDENCE_FIXTURE_DIR.resolve().relative_to(REPO_ROOT).as_posix() + "/"

    discovered: set[str] = set()
    for directory in _PHASE_THREE_SEARCH_DIRS:
        for path in sorted((REPO_ROOT / directory).rglob("*")):
            if not path.is_file() or path.suffix not in _PHASE_THREE_SOURCE_SUFFIXES:
                continue
            if any(part in _PHASE_THREE_IGNORED_DIRS for part in path.parts):
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            marker_match = any(marker in path.name for marker in _PHASE_THREE_NAME_MARKERS)
            fixture_dir_member = entry.startswith(fixture_dir_prefix)
            if marker_match or fixture_dir_member:
                discovered.add(entry)

    assert discovered == set(PHASE_THREE_FILES_OWNED), (
        "phase 3 file surface disagrees with the tree -- "
        f"missing from enumeration: {sorted(discovered - set(PHASE_THREE_FILES_OWNED))}; "
        f"enumerated but absent from tree: "
        f"{sorted(set(PHASE_THREE_FILES_OWNED) - discovered)}"
    )

    # Non-vacuity, three ways: the derivation must actually find something in each searched
    # directory and under the fixture directory specifically, or it could agree with the
    # enumeration by discovering nothing at all.
    for directory in _PHASE_THREE_SEARCH_DIRS:
        assert any(entry.startswith(directory + "/") for entry in discovered), (
            f"no phase 3 file discovered under {directory} -- derivation is vacuous"
        )
    fixture_dir_count = sum(1 for entry in discovered if entry.startswith(fixture_dir_prefix))
    assert fixture_dir_count >= 8, (
        f"expected at least 8 discovered entries under {fixture_dir_prefix}, found "
        f"{fixture_dir_count} -- fixture-directory-membership derivation is too weak"
    )


# ---- T-3-57 / TEST-03: every owned file exists and carries no key material --------------------


def test_phase_three_files_exist_and_carry_no_key_material():
    """Mirrors `test_no_key_material_in_repository` / `test_phase_two_files_exist_and_carry_no_
    key_material`. Sweeps every Phase 3 owned file with the **imported** `_contains_key_material`
    detector, reusing it rather than redeclaring the six patterns -- so this file's key-material
    detection can never silently diverge from the proved detector.

    This file's own entry (`_THIS_FILE_ENTRY`) is excluded from the byte-content scan only, per
    the `_THIS_FILE_ENTRY` precedent from plan 01-05: it necessarily carries the imported
    `_KEY_MATERIAL_PATTERNS` tuple's own pattern strings (indirectly, via the import) and this
    test's own synthetic control below. It still participates fully in the existence and
    set-equality checks above.
    """
    for entry in PHASE_THREE_FILES_OWNED:
        assert (REPO_ROOT / entry).is_file(), f"phase-three owned file missing: {entry}"

    for entry in PHASE_THREE_FILES_OWNED:
        if entry == _THIS_FILE_ENTRY:
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: the imported detector must find its own patterns.
    synthetic_control = "\n".join(_KEY_MATERIAL_PATTERNS)
    assert _contains_key_material(synthetic_control) is True
