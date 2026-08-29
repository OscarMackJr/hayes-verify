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

import ast
from pathlib import Path

import pytest
from test_aa4_launcher_purity import (
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    REPO_ROOT,
    _contains_key_material,
    assert_pure,
    import_closure,
)

from hayes_verify import aa4_real_evidence, aa4_run_orchestration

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


# ---- Gate F-1 / F-2, the provider non-import gate, and the sole-writer sweep ------------------

ORCHESTRATION_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_run_orchestration.py"
SINK_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_run_record_sink.py"

# D4-08's one sanctioned first-party import. `assert_pure` follows it transitively (the same
# mechanism `tests/fixtures/aa4_purity/violator_transitive_first_party.py` proves) and finds
# `aa4_real_evidence.py`'s own closure clean ({__future__, typing}) -- but `assert_pure`'s blanket
# `tops <= ALLOWED_IMPORTS` rule has no exception for a first-party import at all, sanctioned or
# not, so it cannot be called directly against a module that legitimately has one. See
# `test_orchestration_import_closure_is_allowlisted` below for the empirical proof and the
# constructive gate this file builds instead.
_DISALLOWED_CAPABILITY_MODULES: tuple[str, ...] = (
    "pathlib",
    "io",
    "os",
    "json",
    "hashlib",
    "datetime",
    "jsonschema",
    "referencing",
)


def test_orchestration_import_closure_is_allowlisted():
    """Gate F-1, adapted for the one sanctioned first-party import D4-08 requires.

    `assert_pure` cannot be called directly here: its blanket `tops <= ALLOWED_IMPORTS` rule
    treats ANY first-party import as disallowed, sanctioned or not, so calling it against this
    module raises for the sanctioned import alone, never a genuine violation. Demonstrated below,
    not merely asserted in prose -- the same discipline `CLAUDE.md` requires of every mitigation
    in this phase.

    In its place: the closure's tops, once the sanctioned `hayes_verify` exception is set aside,
    must be exactly `ALLOWED_IMPORTS`; no dynamic/forbidden call site (`FORBIDDEN_CALLS`) may
    exist; and each capability-bearing module below must be individually absent, so a write route
    through any of them is ruled out by name rather than only by omission. Both halves of the
    capability claim are stated together: `tests/fixtures/aa4_purity/violator_file_write.py`
    (already proved by `test_purity_assertion_rejects_known_violation`) demonstrates the analyser
    detects `open`, and this closure assertion rules out the modules a write could otherwise be
    reached through.
    """
    # Empirical proof of the claim above: calling `assert_pure` directly raises for the sanctioned
    # import, not a real violation.
    with pytest.raises(AssertionError, match=r"disallowed imports.*hayes_verify"):
        assert_pure(ORCHESTRATION_MODULE, "hayes_verify.aa4_run_orchestration")

    tops, dynamic = import_closure(ORCHESTRATION_MODULE, "hayes_verify.aa4_run_orchestration")
    assert not dynamic, f"orchestration module carries dynamic/IO call site(s): {dynamic}"

    non_first_party_tops = {
        top for top in tops if top != FIRST_PARTY and not top.startswith(FIRST_PARTY + ".")
    }
    assert non_first_party_tops <= ALLOWED_IMPORTS, (
        f"orchestration import closure carries disallowed imports: "
        f"{sorted(non_first_party_tops - ALLOWED_IMPORTS)}"
    )

    for capability_module in _DISALLOWED_CAPABILITY_MODULES:
        assert capability_module not in tops, (
            f"orchestration import closure carries capability-bearing module {capability_module!r}"
        )

    # Non-vacuity, mandatory: the underlying analyser's own non-vacuity is already proved in
    # tests/test_aa4_launcher_purity.py (nine violator fixtures rejected, one clean control
    # accepted) -- see test_purity_analyser_is_the_launcher_gates_analyser above. This reproduces
    # the same network-import detection through THIS gate's own narrower assertion, so setting the
    # first-party exception aside is not a silent hole in the detection itself.
    fake_tops = {"__future__", "typing", FIRST_PARTY, "socket"}
    fake_non_first_party = {
        top for top in fake_tops if top != FIRST_PARTY and not top.startswith(FIRST_PARTY + ".")
    }
    assert not (fake_non_first_party <= ALLOWED_IMPORTS)


def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule, mirroring the Phase 2/3 purity files' identical
    helper, operating on raw source text for one file at a time.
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


_FORBIDDEN_PROVIDER_IMPORTS: frozenset[str] = frozenset(
    {
        "hayes_verify.aa4_run_record_sink",
        "hayes_verify.aa4_github_app_launcher",
        "hayes_verify.aa4_live_runtime",
        "hayes_verify.aa4_fixture_evidence_provider",
        "hayes_verify.aa4_evidence_contract",
        "hayes_verify.contracts",
        "hayes_verify.orchestration",
    }
)
_SANCTIONED_FIRST_PARTY_IMPORT = "hayes_verify.aa4_real_evidence"
_SANCTIONED_IMPORTED_NAME = "normalize_utc_instant"


def test_orchestration_does_not_import_its_providers():
    """The AST import-target gate, with its one sanctioned exception (D4-08).

    Uses AST import targets, not a raw substring scan: the module's own docstring legitimately
    names the sibling modules in prose (see `aa4_run_orchestration.py`'s own docstring), and a
    substring scan would fire on that intentional documentation (the 02-05 lesson).
    """
    source = ORCHESTRATION_MODULE.read_text(encoding="utf-8")
    targets = _import_targets(source)

    offenders = targets & _FORBIDDEN_PROVIDER_IMPORTS
    assert offenders == set(), f"orchestration module imports forbidden provider(s): {offenders}"

    hayes_verify_targets = {
        target for target in targets if target == FIRST_PARTY or target.startswith(FIRST_PARTY + ".")
    }
    assert hayes_verify_targets == {
        _SANCTIONED_FIRST_PARTY_IMPORT,
        f"{_SANCTIONED_FIRST_PARTY_IMPORT}.{_SANCTIONED_IMPORTED_NAME}",
    }, (
        f"orchestration module's hayes_verify import target(s) are not exactly the sanctioned "
        f"exception: {hayes_verify_targets}"
    )

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "import hayes_verify.aa4_run_record_sink\n"
    assert "hayes_verify.aa4_run_record_sink" in _import_targets(synthetic_source)


def test_normalize_utc_instant_is_imported_not_reimplemented():
    """D4-08's rule and the same discipline that governs `assert_pure` itself (D3-24, F-1): reuse
    by import, never by copy. Proved three ways: object identity, source-text absence of a
    redefinition, and AST absence of a same-named function.
    """
    assert aa4_run_orchestration.normalize_utc_instant is aa4_real_evidence.normalize_utc_instant

    source = ORCHESTRATION_MODULE.read_text(encoding="utf-8")
    assert "def normalize_utc_instant" not in source

    tree = ast.parse(source)
    function_names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert "normalize_utc_instant" not in function_names


_NETWORK_CAPABLE_MODULES: frozenset[str] = frozenset(
    {
        "subprocess",
        "socket",
        "http",
        "urllib",
        "requests",
        "httpx",
        "ftplib",
        "telnetlib",
        "smtplib",
        "asyncio",
    }
)


def test_phase_four_network_capable_imports_are_confined():
    """Gate F-2, the stronger claim -- Phase 4's impure modules (the sink and the validator it
    hosts) need only `json`, `hashlib`, `pathlib`, and `jsonschema`; orchestration is
    capability-free. As in Phase 3, the phase can assert the absence of all ten network-capable
    modules outright rather than confining any one of them to a single file.
    """
    scanned = [entry for entry in PHASE_FOUR_FILES_OWNED if entry.endswith(".py")]
    assert len(scanned) >= 3, f"network-import scan set suspiciously small: {scanned}"

    offenders: dict[str, set[str]] = {}
    for entry in scanned:
        targets = _import_targets((REPO_ROOT / entry).read_text(encoding="utf-8"))
        heads = {target.split(".")[0] for target in targets}
        found = (targets | heads) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = found
    assert offenders == {}, f"network-capable import found in phase 4 file(s): {offenders}"

    # Non-vacuity, mandatory: one synthetic control per forbidden family.
    assert "subprocess" in _import_targets("import subprocess\n")
    assert "socket" in _import_targets("import socket\n")
    assert "urllib.request" in _import_targets("from urllib import request\n")
    assert "asyncio" in _import_targets("import asyncio\n")


_WRITE_CAPABLE_ATTRS: frozenset[str] = frozenset({"write_text", "write_bytes", "mkdir", "touch"})


def _write_capable_call_sites(source_text: str) -> set[str]:
    """Parse `source_text` and return every called-or-attribute name that can write: `open`, plus
    any of the four path-mutation attribute calls in `_WRITE_CAPABLE_ATTRS`."""
    tree = ast.parse(source_text)
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if name == "open" or name in _WRITE_CAPABLE_ATTRS:
                found.add(name)
    return found


def test_sink_module_is_the_only_writer_in_phase_four():
    """The new gate this phase needs that no prior phase did: the phase's write capability lives
    in exactly one file. Test files are excluded from the scan set for this arm -- a test
    legitimately writes into `tmp_path` -- stated explicitly here and scoped to this arm only.
    """
    scanned = [
        entry
        for entry in PHASE_FOUR_FILES_OWNED
        if entry.endswith(".py") and not entry.startswith("tests/")
    ]
    assert len(scanned) >= 2, f"sole-writer scan set suspiciously small: {scanned}"

    offenders: set[str] = set()
    for entry in scanned:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        if _write_capable_call_sites(text):
            offenders.add(entry)

    assert offenders == {"src/hayes_verify/aa4_run_record_sink.py"}, (
        f"write capability found in unexpected file(s), or missing from the expected one: "
        f"{offenders}"
    )

    # Non-vacuity, mandatory: the existing violator fixture -- proved by
    # test_purity_assertion_rejects_known_violation to trip `assert_pure` on `open` -- must be
    # reported as an offender by this predicate too, proving the sweep discriminates on the
    # capability itself rather than on the filename.
    violator_source = (
        REPO_ROOT / "tests" / "fixtures" / "aa4_purity" / "violator_file_write.py"
    ).read_text(encoding="utf-8")
    assert _write_capable_call_sites(violator_source)
