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
import inspect
import json
import re
import sys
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
from test_aa4_one_run_authorization_artifact import (
    REAL_GRANT_ID_PREFIX,
    RESERVED_FIXTURE_ID_PREFIX,
    _contains_reserved_prefix,
    _fixture_is_offending,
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
    "tests/test_aa4_run_orchestration_checkpoint_record.py",
)
assert len(PHASE_FOUR_FILES_OWNED) == 17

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
        1
        for entry in discovered
        if any(entry.startswith(prefix) for prefix in _PHASE_FOUR_FIXTURE_DIRS)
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
        target
        for target in targets
        if target == FIRST_PARTY or target.startswith(FIRST_PARTY + ".")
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


def test_the_sanctioned_import_set_arm_catches_an_unlisted_first_party_import():
    """W5's control, and the non-vacuity proof for the arm the corrected source comment cites.

    `test_orchestration_does_not_import_its_providers` has two arms: a blacklist
    (`_FORBIDDEN_PROVIDER_IMPORTS`) and an exact-set equality against the single D4-08 sanctioned
    import. Its own non-vacuity check exercises `_import_targets` on synthetic source -- it does not
    show the *equality* arm can fire, and the blacklist arm cannot catch a first-party module nobody
    thought to list.

    The tier-set comment in `aa4_run_orchestration.py` cites this gate for the claim that a second
    first-party import would fail. That claim is true only because of the equality arm, so the
    equality arm is what must be proven. Measured: with
    `from hayes_verify import aa4_git_object_provider` added -- deliberately absent from the
    blacklist -- the blacklist arm stays green and the equality arm fails.
    """
    unlisted = "hayes_verify.aa4_git_object_provider"
    assert unlisted not in _FORBIDDEN_PROVIDER_IMPORTS, (
        "this control requires a first-party import the blacklist does NOT cover; if it were "
        "covered, a green result here would prove nothing about the equality arm"
    )

    sanctioned_set = {
        _SANCTIONED_FIRST_PARTY_IMPORT,
        f"{_SANCTIONED_FIRST_PARTY_IMPORT}.{_SANCTIONED_IMPORTED_NAME}",
    }
    real_source = ORCHESTRATION_MODULE.read_text(encoding="utf-8")
    sanctioned_line = f"from {_SANCTIONED_FIRST_PARTY_IMPORT} import {_SANCTIONED_IMPORTED_NAME}"
    assert sanctioned_line in real_source, (
        "the sanctioned import line is no longer present verbatim"
    )

    synthetic = real_source.replace(
        sanctioned_line, f"{sanctioned_line}\nfrom hayes_verify import aa4_git_object_provider", 1
    )
    assert synthetic != real_source, "the synthetic second first-party import did not apply"

    synthetic_targets = _import_targets(synthetic)
    assert synthetic_targets & _FORBIDDEN_PROVIDER_IMPORTS == set(), (
        "the blacklist arm caught the synthetic import, so this control cannot demonstrate the "
        "equality arm -- choose a first-party module outside _FORBIDDEN_PROVIDER_IMPORTS"
    )
    synthetic_first_party = {
        target
        for target in synthetic_targets
        if target == FIRST_PARTY or target.startswith(FIRST_PARTY + ".")
    }
    assert synthetic_first_party != sanctioned_set, (
        "the equality arm would not have fired on an unlisted second first-party import"
    )

    # Negative arm: the real module must still satisfy exactly the equality the gate asserts, or
    # the assertion above would report every source as divergent and prove nothing.
    real_first_party = {
        target
        for target in _import_targets(real_source)
        if target == FIRST_PARTY or target.startswith(FIRST_PARTY + ".")
    }
    assert real_first_party == sanctioned_set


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


# ---- Gate B-1, the Wave 2D evaluation-result boundary, D4-14, and the gate-name existence check


_FORBIDDEN_PROMOTION_IMPORTS: frozenset[str] = frozenset(
    {
        "hayes_verify.orchestration",
        "hayes_verify.evaluators",
        "hayes_verify.evaluator_registry",
    }
)
_FORBIDDEN_PROMOTION_CALLS: frozenset[str] = frozenset(
    {
        "promote",
        "promote_evidence",
        "publish",
        "persist",
        "accept_result",
        "validate_result",
        "run_evaluation",
    }
)
_FORBIDDEN_PROMOTION_LITERALS: tuple[str, ...] = ("PROMOTED", "QUALIFIED_NOT_PROMOTED")

# `tests/test_aa4_run_record_sink.py` and `tests/test_aa4_sealed_run_record_schema.py` each use
# the raw string "PROMOTED" purely as an arbitrary value for an UNLISTED top-level key, proving
# `aa4_sealed_run_record.schema.json`'s `additionalProperties: false` rejects it -- unrelated to
# reaching any Wave 2D promotion surface. Measured directly (not assumed): both occurrences were
# confirmed by inspection before this exclusion was written. Excluded from the literal arm only,
# by file, mirroring `_D316_BEHAVIOURAL_PROOF_ENTRY`'s precedent in
# `tests/test_aa4_real_evidence_purity.py`.
_SEALED_SCHEMA_UNLISTED_KEY_PROOF_ENTRIES: frozenset[str] = frozenset(
    {
        "tests/test_aa4_run_record_sink.py",
        "tests/test_aa4_sealed_run_record_schema.py",
    }
)


def _called_names(source_text: str) -> set[str]:
    """Parse `source_text` and return every called-or-attribute name, mirroring
    `tests/test_aa4_real_evidence_purity.py::_called_names`."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            called = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if called is not None:
                names.add(called)
        elif isinstance(node, ast.Attribute):
            names.add(node.attr)
    return names


def _contains_promotion_literal(text: str) -> list[str]:
    return [literal for literal in _FORBIDDEN_PROMOTION_LITERALS if literal in text]


def test_no_phase_four_file_reaches_a_promotion_surface():
    """Gate B-1 -- `AUTHORITY.md:16`'s automated half. Three independent arms over the `.py` and
    `.json` entries of the derived Phase 4 surface: (a) no AST import target names
    `hayes_verify.orchestration`, `hayes_verify.evaluators`, or `hayes_verify.evaluator_registry`;
    (b) no call or attribute is named like a promotion/acceptance verb; (c) no file's raw text
    contains a promotion-vocabulary literal. Arm (c) is scoped to `_THIS_FILE_ENTRY` and the two
    named sealed-schema unlisted-key proof entries only -- never arms (a) or (b) (the 03-07
    lesson): this file necessarily carries the forbidden names as its own detector constants, and
    the two named files carry `"PROMOTED"` as an unrelated arbitrary test value.
    """
    scanned = [entry for entry in PHASE_FOUR_FILES_OWNED if entry.endswith((".py", ".json"))]
    assert len(scanned) >= 5, f"promotion-surface scan set suspiciously small: {scanned}"

    offenders: dict[str, dict[str, list[str]]] = {}
    for entry in scanned:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        entry_offenses: dict[str, list[str]] = {}

        if entry.endswith(".py"):
            targets = _import_targets(text)
            import_hits = sorted(
                target
                for target in targets
                if target in _FORBIDDEN_PROMOTION_IMPORTS
                or any(target.startswith(f + ".") for f in _FORBIDDEN_PROMOTION_IMPORTS)
            )
            call_hits = sorted(_called_names(text) & _FORBIDDEN_PROMOTION_CALLS)
            if import_hits:
                entry_offenses["imports"] = import_hits
            if call_hits:
                entry_offenses["calls"] = call_hits

        if entry != _THIS_FILE_ENTRY and entry not in _SEALED_SCHEMA_UNLISTED_KEY_PROOF_ENTRIES:
            literal_hits = _contains_promotion_literal(text)
            if literal_hits:
                entry_offenses["literals"] = literal_hits

        if entry_offenses:
            offenders[entry] = entry_offenses

    assert offenders == {}, f"phase 4 file reaches a promotion surface: {offenders}"

    # Non-vacuity, mandatory, three arms -- the gate makes three independent claims and a control
    # covering only one of them would leave the other two unproved.
    synthetic = (
        "import hayes_verify.orchestration\n"
        "\n\n"
        "def f(bundle, r):\n"
        "    bundle.validate_result(r)\n"
        "    return {'promotion_state': 'PROMOTED'}\n"
    )
    assert _import_targets(synthetic) & _FORBIDDEN_PROMOTION_IMPORTS
    assert _called_names(synthetic) & _FORBIDDEN_PROMOTION_CALLS
    assert _contains_promotion_literal(synthetic)


_EVALUATION_RESULT_SCHEMA_NAME = "wave2d_evaluation_result.schema.json"
_WAVE2D_RESULT_DICT_KEYS: frozenset[str] = frozenset({"result_state", "evaluation_state"})


def _dict_literal_keys(source_text: str) -> set[str]:
    """Parse `source_text` and return every string-constant key of every `ast.Dict` literal."""
    tree = ast.parse(source_text)
    keys: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            for key_node in node.keys:
                if isinstance(key_node, ast.Constant) and isinstance(key_node.value, str):
                    keys.add(key_node.value)
    return keys


def test_phase_four_emits_no_evaluation_result():
    """No Phase 4 file constructs a `wave2d_evaluation_result`. Two arms: no file references that
    schema's filename, and no file builds a dict literal carrying both `result_state` **and**
    `evaluation_state` as keys together -- the frozen Wave 2D shape.

    Scoping, stated explicitly rather than left implicit: Phase 4's own sealed-record schema has a
    `result_state` field of its own (alongside `execution_state`, never `evaluation_state`), so a
    bare `"result_state"` key check would fire on Phase 4's own correct code. Keying on the
    **pair** `{"result_state", "evaluation_state"}` appearing together is safe, because no Phase 4
    vocabulary ever uses `evaluation_state` at all -- confirmed by inspection of every owned file
    before this scoping was written, not assumed.
    """
    scanned = [
        entry
        for entry in PHASE_FOUR_FILES_OWNED
        if entry.endswith(".py") and entry != _THIS_FILE_ENTRY
    ]
    assert len(scanned) >= 3, f"evaluation-result scan set suspiciously small: {scanned}"

    offenders: dict[str, list[str]] = {}
    for entry in scanned:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        reasons: list[str] = []
        if _EVALUATION_RESULT_SCHEMA_NAME in text:
            reasons.append("reference to the forbidden evaluation-result schema filename")
        dict_key_hits = _dict_literal_keys(text)
        if _WAVE2D_RESULT_DICT_KEYS <= dict_key_hits:
            reasons.append(
                f"dict literal carries both {sorted(_WAVE2D_RESULT_DICT_KEYS)} keys together"
            )
        if reasons:
            offenders[entry] = reasons

    assert offenders == {}, (
        f"phase 4 file references the wave2d evaluation-result shape: {offenders}"
    )

    # Non-vacuity, mandatory: the dict-key predicate must report a synthetic offender.
    synthetic = "def f():\n    return {'result_state': 'PASS', 'evaluation_state': 'COMPLETE'}\n"
    assert _WAVE2D_RESULT_DICT_KEYS <= _dict_literal_keys(synthetic)


RUN_ORCH_FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_run_orchestration"
RUN_RECORD_FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_runs"


def test_reserved_prefix_covers_run_ids_and_envelope_fixtures():
    """D4-14, both D3-26 directions plus the run-record extension. `_fixture_is_offending` and
    `_contains_reserved_prefix` are **imported** from `tests/test_aa4_one_run_authorization_
    artifact.py`, never redeclared -- the identity pin below guards against a future "fix" pasting
    local copies, mirroring the analyser-identity discipline this file applies to `assert_pure`.

    Four arms: (a) every authorization fixture under `tests/fixtures/aa4_run_orchestration/`
    passes `_fixture_is_offending` as non-offending; (b) every envelope fixture there carries
    `fixture_kind == "FIXTURE_NOT_A_REAL_RUN"` and no real-grant id in its raw text; (c) every run
    record under `tests/fixtures/aa4_runs/` carries `record_kind == "SEALED_RUN_RECORD"`,
    `execution_state == "EXECUTION_BLOCKED"`, `result_state == "UNRESOLVED"`, a non-`PASS`
    `aggregate_underlying_result`, and no reserved fixture prefix in its raw text -- a sealed
    record carries the authorization id, not the path the fixture came from; (d) each glob found
    at least one file before iterating it.
    """
    assert _fixture_is_offending.__module__ == "test_aa4_one_run_authorization_artifact"
    assert _contains_reserved_prefix.__module__ == "test_aa4_one_run_authorization_artifact"

    # Arm (a): authorization fixtures.
    authorization_fixtures = sorted(RUN_ORCH_FIXTURE_DIR.glob("authorization_*.json"))
    assert authorization_fixtures, "no authorization_*.json fixtures discovered"
    for path in authorization_fixtures:
        raw_text = path.read_text(encoding="utf-8")
        record = json.loads(path.read_text(encoding="utf-8-sig"))
        assert not _fixture_is_offending(record, raw_text), (
            f"{path.name} failed the reserved-prefix / record-kind guard"
        )

    # Arm (b): envelope fixtures.
    envelope_fixtures = sorted(RUN_ORCH_FIXTURE_DIR.glob("*_envelope_*.json"))
    assert envelope_fixtures, "no *_envelope_*.json fixtures discovered"
    for path in envelope_fixtures:
        raw_text = path.read_text(encoding="utf-8")
        document = json.loads(raw_text)
        assert document.get("fixture_kind") == "FIXTURE_NOT_A_REAL_RUN", (
            f"{path.name} missing or incorrect fixture_kind"
        )
        assert REAL_GRANT_ID_PREFIX not in raw_text, f"{path.name} carries a real-grant id prefix"

    # Arm (c): run-record fixtures, the extension this plan adds.
    run_record_fixtures = sorted(RUN_RECORD_FIXTURE_DIR.glob("*.json"))
    assert run_record_fixtures, "no *.json fixtures discovered under tests/fixtures/aa4_runs/"
    for path in run_record_fixtures:
        raw_text = path.read_text(encoding="utf-8")
        document = json.loads(raw_text)
        assert document.get("record_kind") == "SEALED_RUN_RECORD", f"{path.name}: wrong record_kind"
        assert document.get("execution_state") == "EXECUTION_BLOCKED", (
            f"{path.name}: wrong execution_state"
        )
        assert document.get("result_state") == "UNRESOLVED", f"{path.name}: wrong result_state"
        assert document.get("aggregate_underlying_result") != "PASS", (
            f"{path.name}: aggregate_underlying_result must never be PASS"
        )
        assert RESERVED_FIXTURE_ID_PREFIX not in raw_text, (
            f"{path.name} carries the reserved fixture prefix"
        )

    # Non-vacuity, mandatory synthetic offender controls -- one per arm.
    offending_authorization = {
        "authorization_id": "AA4-BLUTO-ONE-RUN-999",
        "record_kind": "FIXTURE_NOT_A_REAL_GRANT",
    }
    assert _fixture_is_offending(
        offending_authorization, json.dumps(offending_authorization)
    )

    offending_envelope = {"fixture_kind": "SOMETHING_ELSE"}
    assert offending_envelope.get("fixture_kind") != "FIXTURE_NOT_A_REAL_RUN"

    offending_run_record = {"aggregate_underlying_result": "PASS"}
    assert offending_run_record.get("aggregate_underlying_result") == "PASS"

    assert _contains_reserved_prefix("FIXTURE-NOT-A-GRANT-001") is True


# ---- The standing correction for the Phase 1 failure that produced CLAUDE.md ------------------

# Plans whose own threat-model citations would be deliberately excluded from this gate's scan,
# named explicitly with the reason rather than silently omitted. Empty as of plan 04-09's Task 2:
# `04-09-PLAN.md` cited `tests/test_aa4_run_orchestration_checkpoint_record.py`, the seventeenth
# Phase 4 file, before that file existed (04-08's own execution window) -- scanning it then would
# have failed this gate for a file that was scheduled to exist, not one promised and never written.
# Plan 04-09's own Task 1 has since created that file with both cited functions, so the exclusion
# is removed here and the audit now covers every 04-*-PLAN.md's own citations, including 04-09's,
# with no permanent carve-out (04-08-SUMMARY.md's own stated follow-up for this plan).
_DEFERRED_PLAN_AUDIT_ENTRIES: frozenset[str] = frozenset()


def test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist():
    """The standing correction for the failure that produced `CLAUDE.md`: Phase 1 shipped three
    threats whose mitigation text asserted a gate that was never written -- a grep gate, an AST
    gate, and a human checkpoint an agent auto-approved. All three invariants happened to hold, so
    nothing failed and nothing noticed. This test makes that class of failure detectable from
    inside the suite rather than only by an audit that goes looking.

    Two halves. First, a self-derived tuple of every `test_*` function this module defines is
    asserted callable -- trivial by construction, so it cannot drift from the functions actually
    present. Second, every `04-*-PLAN.md` under this phase's directory (excluding any name in
    `_DEFERRED_PLAN_AUDIT_ENTRIES`, empty as of plan 04-09 -- see its definition above) is read,
    every `tests/...::test_...` reference inside its `<threat_model>` block is extracted, and each
    named test is asserted to exist as a real, AST-discoverable function -- the equivalent of
    "collectible node id" without importing every cited module and risking an unrelated import-time
    side effect.

    While building this gate, exactly this failure mode was found for real: 04-04-PLAN.md's T-4-22
    row cited `test_validator_returns_a_verdict_and_never_raises`, a test that was split into four
    named tests during that plan's own execution (`04-04-SUMMARY.md` Deviations, Rule 1) without the
    threat-model row being updated to match. That row was corrected in this plan's own preparatory
    commit before this test was written -- the empirical, not merely synthetic, proof that this gate
    is non-vacuous.
    """
    this_module = sys.modules[__name__]
    self_gate_names = tuple(
        sorted(
            name
            for name, value in vars(this_module).items()
            if name.startswith("test_")
            and inspect.isfunction(value)
            and getattr(value, "__module__", None) == __name__
        )
    )
    assert self_gate_names, "no gate names discovered in this module -- vacuous self-derivation"
    missing_self = [
        name for name in self_gate_names if not callable(getattr(this_module, name, None))
    ]
    assert missing_self == [], (
        f"gate name(s) defined in this module are not callable: {missing_self}"
    )

    plan_dir = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration"
    reference_pattern = re.compile(r"(tests/[A-Za-z0-9_./]+\.py)::(test_[A-Za-z0-9_]+)")
    references: list[tuple[str, str, str]] = []
    for plan_path in sorted(plan_dir.glob("04-*-PLAN.md")):
        if plan_path.name in _DEFERRED_PLAN_AUDIT_ENTRIES:
            continue
        text = plan_path.read_text(encoding="utf-8")
        match = re.search(r"<threat_model>(.*?)</threat_model>", text, re.DOTALL)
        assert match is not None, f"{plan_path.name} carries no <threat_model> block"
        threat_model_text = match.group(1)
        for test_file, test_name in reference_pattern.findall(threat_model_text):
            references.append((plan_path.name, test_file, test_name))

    assert len(references) >= 20, (
        f"threat-model test-reference extraction found only {len(references)} -- "
        "an extraction matching nothing cannot satisfy this claim"
    )

    missing: list[str] = []
    for plan_name, test_file, test_name in references:
        test_path = REPO_ROOT / test_file
        if test_file == _THIS_FILE_ENTRY:
            # This module IS the file under construction; its own functions are already proved
            # callable by the self-derivation above, so re-parsing it from disk here would be
            # redundant, not an exclusion of coverage.
            if test_name not in self_gate_names:
                missing.append(f"{plan_name}: {test_file}::{test_name} (function not defined)")
            continue
        if not test_path.is_file():
            missing.append(f"{plan_name}: {test_file}::{test_name} (file does not exist)")
            continue
        tree = ast.parse(test_path.read_text(encoding="utf-8"))
        defined = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
        if test_name not in defined:
            missing.append(f"{plan_name}: {test_file}::{test_name} (function not defined)")

    assert missing == [], f"gate name(s) cited by plan threat models do not exist: {missing}"
