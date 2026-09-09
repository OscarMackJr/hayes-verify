"""Phase 2's structural gates: the checks every threat model in plans 02-01 through 02-04 named
as the enforcing mechanism, before this plan existed to write them.

The AST analyser used below (`assert_pure` / `import_closure`) is **imported** from
`tests/test_aa4_launcher_purity.py`, not reimplemented. A second copy of that analyser could
silently diverge from the one Phase 1 proved non-vacuous against nine violator fixtures
(`test_purity_assertion_rejects_known_violation`'s eight parametrizations plus
`test_purity_assertion_accepts_clean_control`) while `test_runtime_import_closure_is_allowlisted`
below still passed under this file's name -- ceasing to be the check its name, and every Phase 2
threat model, claims it to be. That is precisely the T-1-19/T-1-22 failure mode `CLAUDE.md` exists
to police. The analyser's own non-vacuity is therefore *already proved* in
`tests/test_aa4_launcher_purity.py` and is deliberately not re-proved here; this file's job is
applying that proved analyser to the new module, not re-testing the analyser itself.
`test_purity_analyser_is_the_launcher_gates_analyser` below is the named check that a future
executor who "fixed" a flaky import by pasting a local copy would fail loudly, rather than
silently substituting an unproved analyser for the proved one.

Per D2-04, exactly one test in the phase -- `tests/test_aa4_live_runtime.py::
test_frozen_binding_matches_target_tuple` -- may name the target values. That boundary is
enforced permanently by this file's `test_target_literals_confined_to_the_artifact_and_the_single_
pinning_test`.

This file necessarily carries the needle strings themselves as detector constants
(`_TARGET_LITERALS`), and is therefore excluded from the byte-content literal scans below -- never
from the existence or set-equality checks, which apply to it like every other Phase 2 file --
mirroring `_THIS_FILE_ENTRY`'s documented exclusion at `tests/test_aa4_launcher_purity.py:329-335`.
"""

import ast
from pathlib import Path

from test_aa4_launcher_purity import (
    _KEY_MATERIAL_PATTERNS,
    _PHASE_TWO_TARGET_LITERALS,
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    REPO_ROOT,
    _contains_key_material,
    _require_in_repo,
    assert_pure,
    import_closure,
)

RUNTIME_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_live_runtime.py"
GIT_PROVIDER_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_git_object_provider.py"


# ---- The analyser-identity check: this IS the proved analyser, never a copy -------------------


def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})


# ---- Import-closure purity (D2-05, D2-07) ------------------------------------------------------


def test_runtime_import_closure_is_allowlisted():
    """One assertion, several requirements -- do not read this as a narrow import check.

    - The module's import closure contains no top-level package outside
      `{"__future__", "typing"}`, so it has no network, subprocess, filesystem, logging, or clock
      capability (D2-05).
    - It therefore cannot import `hayes_verify.aa4_git_object_provider`, because that import's
      top-level package is `hayes_verify`, which is not in `ALLOWED_IMPORTS` -- the injected
      `GitObjectProvider` seam is the only route to Git (D2-07).
      `test_runtime_does_not_import_the_git_provider` below states the same property directly, so
      a reader does not have to derive it from this one.
    - It contains no call to any of the nine `FORBIDDEN_CALLS` names, so capability cannot be
      reintroduced dynamically through `import_module`, `eval`, `exec`, `compile`, or `open`.

    Non-vacuous by construction: `assert_pure` is the same function
    `tests/test_aa4_launcher_purity.py` proves rejects eight distinct violation mechanisms and
    accepts a known-clean control -- see `test_purity_analyser_is_the_launcher_gates_analyser`
    above, and this plan's acceptance criteria, which require that proof to be green as a
    precondition of this gate meaning anything.
    """
    assert_pure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")


def _import_targets(source_text: str, *, package: str = FIRST_PARTY) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.

    For `import a.b` this returns `{"a.b"}`. For `from a.b import c` this returns
    `{"a.b", "a.b.c"}` -- `c` may be a submodule, mirroring `_targets`'s own from-import handling
    in `tests/test_aa4_launcher_purity.py`, but operating on raw source text for one file rather
    than a single AST node during closure recursion across several.

    GD-04's repair (identical semantics to `tests/test_aa4_evidence_contract.py::_import_targets`,
    the file whose docstring says this one mirrors it): resolves a non-zero `ast.ImportFrom.level`
    against `package` before filtering, so a relative import (`from . import x`,
    `from .x import y`) is visible to the offender filter rather than escaping it entirely.
    `test_the_import_target_extractor_resolves_relative_imports` is the direct unit test, and the
    named killer of mutant M-08 (`drop_node_level`, `tests/test_governance_gate_mutation_kills.py`).

    **GE-11's stated bound.** `node.level`'s magnitude is ignored -- every relative import
    resolves against `package` as if it were level 1. Resolution is therefore exact for a
    level-1 import in a module directly under `package`, and is a deliberate over-approximation
    otherwise, which keeps the offender filter fail-closed. Accepted rather than fixed:
    `hayes_verify` is flat and both scanned modules sit directly under it (identical rationale to
    `tests/test_aa4_evidence_contract.py`'s own copy of this bound).
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            base = package if node.level else ""
            module = f"{base}.{node.module}" if (base and node.module) else (node.module or base)
            if not module:
                continue
            targets.add(module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{module}.{alias.name}")
    return targets


def test_runtime_does_not_import_the_git_provider():
    """The direct statement of the same fact `test_runtime_import_closure_is_allowlisted` proves
    by implication, so a reviewer reading the test list sees it without inference: the runtime
    module never imports `aa4_git_object_provider`, so the injected `GitObjectProvider` Protocol
    is the only route to Git (D2-07).

    The assertion is AST-based -- no import target of `RUNTIME_MODULE` is or starts with
    `hayes_verify` -- rather than a raw substring scan of the module's source. `RUNTIME_MODULE`'s
    own docstring legitimately names `aa4_git_object_provider.py` in prose, documenting D2-07's
    deliberate module split; a substring-in-source assertion would fail against that frozen,
    intentional documentation, and this plan modifies no source file. The capability property --
    never imported, only ever injected -- is what matters here, and the AST target check proves
    exactly that, non-vacuously.
    """
    source = RUNTIME_MODULE.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"runtime module imports first-party targets: {offenders}"

    # Non-vacuity, mandatory (GD-04's widening): all three import forms -- absolute,
    # bare-relative, dotted-relative -- must each yield a non-empty offender set.
    for synthetic in (
        "import hayes_verify.aa4_git_object_provider\n",
        "from . import aa4_git_object_provider\n",
        "from .aa4_git_object_provider import GitObjectProvider\n",
    ):
        found = _import_targets(synthetic)
        offenders_found = {t for t in found if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
        assert offenders_found, f"non-vacuity: {synthetic!r} produced no first-party offender"


def test_the_import_target_extractor_resolves_relative_imports():
    """GD-04. Direct unit test over five forms, mirroring the sibling test of the same name in
    `tests/test_aa4_evidence_contract.py`. Named killer of mutant M-08 (`drop_node_level`,
    `tests/test_governance_gate_mutation_kills.py`) in this file.

    GE-11's repair (mirroring the sibling copy): the prior version asserted only a subset, which
    cannot see over-resolution. Two more legs: the first-party targets beyond `expected` must be
    empty for every case, and a non-relative stdlib-only source must resolve to no first-party
    target.
    """
    cases = {
        "import hayes_verify.contracts\n": {"hayes_verify.contracts"},
        "from hayes_verify import contracts\n": {"hayes_verify", "hayes_verify.contracts"},
        "from . import contracts\n": {"hayes_verify", "hayes_verify.contracts"},
        "from .contracts import CONTRACTS_DIR\n": {
            "hayes_verify.contracts",
            "hayes_verify.contracts.CONTRACTS_DIR",
        },
        "from .provenance import build_provenance\n": {
            "hayes_verify.provenance",
            "hayes_verify.provenance.build_provenance",
        },
    }
    for source, expected in cases.items():
        actual = _import_targets(source)
        assert expected <= actual, (
            f"{source!r}: expected {expected} to be a subset of {actual} -- a relative import "
            f"form escaped resolution"
        )
        over = {t for t in actual if t.startswith(FIRST_PARTY)} - expected
        assert not over, (
            f"{source!r}: over-resolved to first-party targets nothing in the source implies: "
            f"{over}"
        )

    stdlib_only = _import_targets("import json\nfrom os import path\n")
    stdlib_first_party = {t for t in stdlib_only if t.startswith(FIRST_PARTY)}
    assert not stdlib_first_party, (
        f"a non-relative stdlib-only source over-resolved to first-party targets: "
        f"{stdlib_first_party}"
    )


# Deliberately excluded from the subprocess scan: this file monkeypatches `subprocess.run` and
# must import `subprocess` to do so, which is expected and does not widen the runtime's own
# capability surface. It is the ONLY exclusion, and naming it here rather than by omission is the
# point -- see `_phase_two_python_scan_paths`.
_SUBPROCESS_SCAN_EXCLUSION: str = "tests/test_aa4_git_object_provider.py"


def test_git_provider_module_is_the_only_subprocess_importer_in_phase_two():
    """The complement of the two tests above, and the executable statement of D2-07's "the impure
    surface stays one auditable file".

    T-2-38: this scan previously enumerated four hand-written paths while Phase 2 owns eight, so
    `tests/test_aa4_ctrl039_target_binding_schema.py` was silently unscanned with no documented
    exclusion -- adding `import subprocess` there would not have tripped the gate that claims the
    impure surface is one file. The scan set is now *derived* from the phase file surface minus
    one named exclusion, so it cannot drift as the surface grows.
    """
    scan_paths = _phase_two_python_scan_paths()
    # The derivation must actually cover the surface, or this gate narrows silently again.
    assert len(scan_paths) >= 6, f"subprocess scan set suspiciously small: {scan_paths}"

    importers = set()
    for path in scan_paths:
        targets = _import_targets((REPO_ROOT / path).read_text(encoding="utf-8"))
        if "subprocess" in targets:
            importers.add(path)
    assert importers == {"src/hayes_verify/aa4_git_object_provider.py"}

    # Non-vacuity, mandatory: a synthetic source containing `import subprocess` must be reported.
    assert "subprocess" in _import_targets("import subprocess\n")


# ---- The target-literal gates and the Phase 2 file sweep (D2-04, D2-15, T-2-21, T-2-40) --------

# Phase 1's four needles plus the reviewer identity D2-15 places in the same committed artifact
# under the same single-pinning-test discipline (D2-04).
_TARGET_LITERALS: tuple[str, ...] = _PHASE_TWO_TARGET_LITERALS + ("jo2082",)


def _contains_target_material(text: str) -> list[str]:
    """Return every needle in `_TARGET_LITERALS` found in `text`, matched case-insensitively,
    preserving tuple order -- mirroring `_contains_phase_two_target_material`'s exact shape in
    `tests/test_aa4_launcher_purity.py`. Scans raw source INCLUDING comments and docstrings: a
    comment occurrence is exactly the narrative-sourced duplicate RUNTIME-03 forbids, so
    comment-stripping here would defeat the gate.
    """
    lowered = text.lower()
    return [needle for needle in _TARGET_LITERALS if needle in lowered]


def _needle_lines(text: str) -> list[int]:
    """Return the 1-based line numbers of every line in `text` containing at least one needle
    from `_TARGET_LITERALS`, matched case-insensitively. Used by the confinement gate below to
    restrict every occurrence in the pinning test's own file to that test's AST line span.
    """
    lowered_lines = [line.lower() for line in text.splitlines()]
    return [
        index + 1
        for index, line in enumerate(lowered_lines)
        if any(needle in line for needle in _TARGET_LITERALS)
    ]


def test_no_target_literal_in_runtime_module():
    """The name 02-VALIDATION.md fixed. The runtime module must never carry the target tuple as a
    literal -- RUNTIME-03 requires it reconstructed from committed Git objects through the
    injected seam, never copied from a narrative source (unlike
    `aa4_github_app_launcher.py`'s own frozen `APP_ID`/`INSTALLATION_ID`).
    """
    source = RUNTIME_MODULE.read_text(encoding="utf-8")
    found = _contains_target_material(source)
    assert found == [], f"target material found in runtime module source: {found}"

    # Non-vacuity, mandatory: synthetic control, in the launcher gate's exact form -- each needle
    # uppercased, proving every needle is individually detectable and matching is case-insensitive.
    synthetic_control = "\n".join(
        f"FAKE_ASSIGNMENT_{i} = \"{needle.upper()}\"" for i, needle in enumerate(_TARGET_LITERALS)
    )
    assert _contains_target_material(synthetic_control) == list(_TARGET_LITERALS)


# The eight repo-relative POSIX paths Phase 2 owns (this plan's own <interfaces> enumeration).
# Mirrors PHASE_FILES_OWNED's `== 13` assertion in tests/test_aa4_launcher_purity.py, which exists
# because a miscounted enumeration there propagated into the phase gate and the implementation
# review (T-1-29). The count assertion here exists for the identical reason (T-2-40).
PHASE_TWO_FILES_OWNED: tuple[str, ...] = (
    "schemas/aa4_ctrl039_target_binding.schema.json",
    "schemas/aa4_ctrl039_target_binding.json",
    "src/hayes_verify/aa4_git_object_provider.py",
    "src/hayes_verify/aa4_live_runtime.py",
    "tests/test_aa4_ctrl039_target_binding_schema.py",
    "tests/test_aa4_git_object_provider.py",
    "tests/test_aa4_live_runtime.py",
    "tests/test_aa4_live_runtime_purity.py",
)
assert len(PHASE_TWO_FILES_OWNED) == 8

# Files Phase 2 did not create but did modify. They are part of the phase's file surface even
# though they are not "owned", and omitting one is exactly the defect T-2-43 describes.
#
# T-2-43 MATERIALISED: `tests/test_aa4_governed_result_schema.py` was absent from every
# enumeration in this file, so the phase surface was recorded as nine files when it is ten.
# Commit 85c5796f8d modified it by +33 lines, adding `test_phase_two_check_names_validate` for
# the widened check enum. The declared T-2-43 mitigation -- set-equality against
# PHASE_TWO_FILES_OWNED plus `assert len(...) == 8` -- compares the enumeration to itself and is
# structurally incapable of detecting an omission. That is why
# `test_phase_two_file_surface_is_derived_from_the_tree` below derives the surface independently.
PHASE_TWO_FILES_TOUCHED_SHARED: tuple[str, ...] = (
    "schemas/aa4_governed_result.schema.json",
    "tests/test_aa4_governed_result_schema.py",
)
assert len(PHASE_TWO_FILES_TOUCHED_SHARED) == 2

PHASE_TWO_FILE_SURFACE: tuple[str, ...] = PHASE_TWO_FILES_OWNED + PHASE_TWO_FILES_TOUCHED_SHARED
assert len(PHASE_TWO_FILE_SURFACE) == 10

# The naming conventions Phase 2's own files follow. Used to re-derive the surface from the tree
# rather than trusting the enumeration above.
_PHASE_TWO_NAME_MARKERS: tuple[str, ...] = (
    "aa4_ctrl039",
    "aa4_live_runtime",
    "aa4_git_object_provider",
    "aa4_governed_result",
)
_PHASE_TWO_SEARCH_DIRS: tuple[str, ...] = ("schemas", "src/hayes_verify", "tests")
# The scan is recursive (SEC-14: `iterdir` could not see `tests/fixtures/`), which means it also
# reaches build artefacts whose names carry the markers -- `__pycache__/test_aa4_live_runtime
# .cpython-312.pyc` matches `aa4_live_runtime`. Restricting to source suffixes and skipping
# generated directories keeps the derivation about source files without narrowing which
# directories it looks in.
_PHASE_TWO_SOURCE_SUFFIXES: frozenset[str] = frozenset({".py", ".json"})
_PHASE_TWO_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv"})


def _phase_two_python_scan_paths() -> tuple[str, ...]:
    """Every `.py` file in the phase surface except the one documented exclusion."""
    return tuple(
        entry
        for entry in PHASE_TWO_FILE_SURFACE
        if entry.endswith(".py") and entry != _SUBPROCESS_SCAN_EXCLUSION
    )


def test_phase_two_file_surface_is_derived_from_the_tree():
    """T-2-43's real mitigation: a check that can actually fail when the enumeration is wrong.

    The previous gate asserted `PHASE_TWO_FILE_SURFACE` against itself, which no omission can
    break. This derives the surface from the tree by Phase 2's own file-naming markers and
    compares. When `tests/test_aa4_governed_result_schema.py` was missing from the enumeration,
    this gate fails -- which is what makes it a mitigation rather than a restatement.
    """
    # Recursive, not `iterdir`: a non-recursive scan cannot see `tests/fixtures/`, so a Phase 2
    # file placed in a subdirectory would be invisible to the derivation and the gate would agree
    # with the enumeration by simply not looking (SEC-14).
    discovered = set()
    for directory in _PHASE_TWO_SEARCH_DIRS:
        for path in sorted((REPO_ROOT / directory).rglob("*")):
            if not path.is_file() or path.suffix not in _PHASE_TWO_SOURCE_SUFFIXES:
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            if any(part in _PHASE_TWO_IGNORED_DIRS for part in path.parts):
                continue
            if any(marker in path.name for marker in _PHASE_TWO_NAME_MARKERS):
                discovered.add(entry)

    assert discovered == set(PHASE_TWO_FILE_SURFACE), (
        "phase 2 file surface disagrees with the tree -- "
        f"missing from enumeration: {sorted(discovered - set(PHASE_TWO_FILE_SURFACE))}; "
        f"enumerated but absent from tree: {sorted(set(PHASE_TWO_FILE_SURFACE) - discovered)}"
    )

    # Non-vacuity: the markers must actually match something in each searched directory, or the
    # derivation could agree with the enumeration by discovering nothing at all.
    for directory in _PHASE_TWO_SEARCH_DIRS:
        assert any(entry.startswith(directory + "/") for entry in discovered), (
            f"no phase 2 file discovered under {directory} -- derivation is vacuous"
        )

# Special-cased entries in the confinement scan below -- each is treated specially, and none is
# excluded from the existence checks, only from (parts of) the byte-content literal scan.
_BINDING_ARTIFACT_ENTRY = "schemas/aa4_ctrl039_target_binding.json"  # D2-02's committed artifact:
# the one place the target values belong -- the whole point of D2-02. Skipped entirely.
_PINNING_TEST_ENTRY = "tests/test_aa4_live_runtime.py"  # Carries the single permitted pinning
# test (D2-04); scanned, but occurrences are confined to that test's own AST line span.
_PINNING_TEST_NAME = "test_frozen_binding_matches_target_tuple"
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()  # This file itself
# carries the needles as detector constants (_TARGET_LITERALS); skipped from the byte-content scan
# only, per this file's module docstring.


def _pinning_test_span(source: str) -> tuple[int, int]:
    """Parse `source` and return the (lineno, end_lineno) span of the sole `FunctionDef` named
    `_PINNING_TEST_NAME`. Asserting exactly one such definition was found is load-bearing: a
    renamed or deleted pinning test must fail this gate, not make it vacuously pass.
    """
    tree = ast.parse(source)
    matches = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == _PINNING_TEST_NAME
    ]
    assert len(matches) == 1, (
        f"expected exactly one definition of {_PINNING_TEST_NAME}, found {len(matches)}"
    )
    func = matches[0]
    return func.lineno, func.end_lineno


def test_target_literals_confined_to_the_artifact_and_the_single_pinning_test():
    """The phase-wide form of D2-04, and the check every other Phase 2 plan's threat model cites.

    Across every Phase 2 file plus the shared envelope schema, the target values occur only in
    the committed data artifact (`_BINDING_ARTIFACT_ENTRY`, skipped entirely -- D2-02) and inside
    the single pinning test's own AST line span in `_PINNING_TEST_ENTRY`. This file itself
    (`_THIS_FILE_ENTRY`) is skipped from the byte-content scan only, since it carries the needles
    as detector constants. This is the executable form of D2-04 -- the phase's target values exist
    in exactly two places, a committed data file and one deliberately-documented test -- and this
    gate is what makes "exactly" true rather than aspirational.
    """
    for entry in PHASE_TWO_FILE_SURFACE:
        if entry in (_BINDING_ARTIFACT_ENTRY, _THIS_FILE_ENTRY):
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        if entry == _PINNING_TEST_ENTRY:
            start, end = _pinning_test_span(text)
            offending = [line for line in _needle_lines(text) if not (start <= line <= end)]
            assert offending == [], (
                f"target literal found outside {_PINNING_TEST_NAME}'s span "
                f"({start}-{end}) in {entry} at lines: {offending}"
            )
        else:
            assert _contains_target_material(text) == [], f"target literal found in {entry}"

    # Non-vacuity, mandatory, control 1: the synthetic-needle control, as above.
    synthetic_control = "\n".join(
        f"FAKE_ASSIGNMENT_{i} = \"{needle.upper()}\"" for i, needle in enumerate(_TARGET_LITERALS)
    )
    assert _contains_target_material(synthetic_control) == list(_TARGET_LITERALS)

    # Non-vacuity, mandatory, control 2: a span control -- a needle placed on a known line of a
    # synthetic multi-line string must be reported at that exact line number.
    synthetic_multiline = 'line one\nline two\nfake = "bluto"\nline four\n'
    assert _needle_lines(synthetic_multiline) == [3]


def test_phase_two_files_exist_and_carry_no_key_material():
    """Mirrors `test_no_key_material_in_repository`. Sweeps all eight Phase 2 owned files with the
    imported `_contains_key_material` detector, reusing it rather than redeclaring the six
    patterns -- so this file never carries them as literals and needs no self-exclusion for this
    scan. Closes the residual risk plan 02-01's threat register accepted pending this plan
    (T-2-21).
    """
    for entry in PHASE_TWO_FILES_OWNED:
        assert (REPO_ROOT / entry).is_file(), f"phase-two owned file missing: {entry}"

    for entry in PHASE_TWO_FILES_OWNED:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: the imported detector must find its own patterns.
    synthetic_control = "\n".join(_KEY_MATERIAL_PATTERNS)
    assert _contains_key_material(synthetic_control) is True


def test_phase_two_owned_files_are_inside_the_repository_root():
    """Same origin-guard discipline as `test_first_party_origin_outside_repo_is_rejected` in
    `tests/test_aa4_launcher_purity.py`, applied to the enumeration rather than to a module spec:
    a path escaping the repository root must fail loudly rather than being scanned silently from
    elsewhere.
    """
    for entry in PHASE_TWO_FILES_OWNED:
        _require_in_repo(REPO_ROOT / entry, entry)
