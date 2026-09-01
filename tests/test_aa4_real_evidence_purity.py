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
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from test_aa4_launcher_purity import (
    _KEY_MATERIAL_PATTERNS,
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    FORBIDDEN_CALLS,
    REPO_ROOT,
    _contains_key_material,
    _require_in_repo,
    assert_pure,
    import_closure,
)

from hayes_verify.aa4_fixture_evidence_provider import (
    FixtureAuthorizationSource,
    FixtureEvidenceSource,
    GovernedProvenanceSource,
)
from hayes_verify.aa4_real_evidence import acquire_governed_evidence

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
    "tests/test_aa4_real_evidence_checkpoint_record.py",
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
assert len(PHASE_THREE_FILES_OWNED) == 19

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


# ---- D3-24: zero-network proof by import-graph assertion, not monkeypatching (D-19) -----------
# Gate F-1, F-2, F-3.


def test_real_evidence_import_closure_is_allowlisted():
    """Gate F-1. `assert_pure` is the same function `tests/test_aa4_launcher_purity.py:155-178`
    proves rejects eight distinct violation mechanisms and accepts a known-clean control -- see
    `test_purity_analyser_is_the_launcher_gates_analyser` above -- so this gate is non-vacuous by
    inheritance, not by construction here.

    **The narrower true claim, stated because the wider one would be false:** `assert_pure` does
    not detect an injected `Path` with `.read_text()` -- `read_text` is not among the nine
    `FORBIDDEN_CALLS` -- so this gate bounds `aa4_real_evidence.py`'s *imports and call sites*,
    never its capability in general. The capability claim this gate contributes to rests on this
    gate **together with** the zero-argument seam contract, whose enforcing check is
    `tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument`
    -- named here so a reader can find the other half.
    """
    assert_pure(REAL_EVIDENCE_MODULE, "hayes_verify.aa4_real_evidence")


def test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half():
    """T-3-56's enforcing check. The register row required Gate F-1's docstring to state the
    narrower true claim and to name the other half the capability claim rests on -- but named no
    test, no schema constraint, and no runnable command, so nothing failed if the docstring stopped
    saying it. Under `CLAUDE.md` that made the row a description of intention rather than a
    mitigation. This is that mitigation.

    Asserted against `__doc__`, never file text, so a comment cannot satisfy the check -- the
    mechanism `tests/test_aa4_suite_offline.py`'s own docstring gate established for exactly this
    shape of requirement.

    Three arms, because the requirement has three separable ways to rot:

    1. the narrow claim is stated (delete the sentence and this fails);
    2. the other half is named in resolvable `path::name` notation, and that function actually
       exists;
    3. **the claim is still factually true.** `read_text` must remain absent from `FORBIDDEN_CALLS`.
       If someone later added it, `assert_pure` would begin detecting an injected `Path` read, the
       docstring's careful understatement would become false, and a reader would be misled in the
       *opposite* direction -- an under-claim presented as a limit. Arm 3 is what makes this a gate
       over the property rather than a string comparison over prose.
    """
    doc = test_real_evidence_import_closure_is_allowlisted.__doc__
    assert doc is not None

    # Arm 1 -- the narrower true claim itself.
    assert "read_text" in doc
    assert "FORBIDDEN_CALLS" in doc
    assert "imports and call sites" in doc
    assert "never its capability in general" in doc

    # Arm 2 -- the other half, named and resolvable.
    cited = (
        "tests/test_aa4_fixture_evidence_provider.py::"
        "test_every_seam_call_signature_is_zero_argument"
    )
    assert cited.replace("tests/test_aa4_fixture_evidence_provider.py::", "") in doc
    cited_path, cited_name = cited.split("::")
    cited_source = (REPO_ROOT / cited_path).read_text(encoding="utf-8")
    assert f"def {cited_name}(" in cited_source, (
        f"Gate F-1's docstring cites {cited} as the other half of the capability claim, but that "
        f"function is not defined in {cited_path}"
    )

    # Arm 3 -- the claim is still true. Nine names, and `read_text` is not one of them.
    assert "read_text" not in FORBIDDEN_CALLS, (
        "Gate F-1's docstring states that `assert_pure` does not detect an injected Path read "
        "because `read_text` is not among FORBIDDEN_CALLS. It now is, so the docstring understates "
        "the gate and must be corrected rather than left to mislead in the opposite direction."
    )
    assert len(FORBIDDEN_CALLS) == 9, (
        f"the docstring says 'the nine FORBIDDEN_CALLS'; there are now {len(FORBIDDEN_CALLS)}"
    )


def test_real_evidence_does_not_import_its_providers():
    """The direct statement of the same fact Gate F-1 proves by implication: `aa4_real_evidence.py`
    never imports `hayes_verify.aa4_fixture_evidence_provider` or `hayes_verify.aa4_evidence_
    contract`, so the four injected Protocol seams are the only route to fixtures, the clock, and
    contracts validation (D3-20).

    AST-based, not a raw substring scan: the pure module's own docstring legitimately names its
    sibling modules in prose (D3-20 documentation), and a substring scan would flag that
    intentional, frozen documentation. This plan modifies no source file.
    """
    source = REAL_EVIDENCE_MODULE.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"real evidence module imports first-party targets: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "import hayes_verify.aa4_fixture_evidence_provider\n"
    assert "hayes_verify.aa4_fixture_evidence_provider" in _import_targets(synthetic_source)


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


def test_phase_three_network_capable_imports_are_confined():
    """Gate F-2, over the derived Phase 3 surface -- strictly stronger than Phase 2's sweep
    (`tests/test_aa4_live_runtime_purity.py::test_git_provider_module_is_the_only_subprocess_
    importer_in_phase_two`), which could only confine `subprocess` to one file because Phase 2's
    provider legitimately needed it. Phase 3's impure modules (`aa4_fixture_evidence_provider.py`,
    `aa4_evidence_contract.py`) are filesystem-and-schema-only and need none of the ten
    network-capable modules below, so the phase can assert the absence outright.

    The comparison is on both the full dotted import target and its dotted head, so a submodule
    form (`from urllib import request`, whose target is `urllib.request`) is caught by the head
    (`urllib`) even where the full target string itself does not equal a forbidden name.
    """
    scanned = [entry for entry in PHASE_THREE_FILES_OWNED if entry.endswith(".py")]
    assert len(scanned) >= 5, f"network-import scan set suspiciously small: {scanned}"

    offenders: dict[str, set[str]] = {}
    for entry in scanned:
        targets = _import_targets((REPO_ROOT / entry).read_text(encoding="utf-8"))
        heads = {target.split(".")[0] for target in targets}
        found = (targets | heads) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = found
    assert offenders == {}, f"network-capable import found in phase 3 file(s): {offenders}"

    # Non-vacuity, mandatory: one synthetic control per forbidden family.
    assert "subprocess" in _import_targets("import subprocess\n")
    assert "socket" in _import_targets("import socket\n")
    assert "urllib.request" in _import_targets("from urllib import request\n")
    assert "asyncio" in _import_targets("import asyncio\n")


def test_every_record_source_is_a_declared_local_fixture():
    """Gate F-3. Derives the declared local-fixture set from `EVIDENCE_FIXTURE_DIR` by globbing
    `evidence_*.json` -- never a module-declared list compared to another module-declared list,
    which is exactly the T-2-43 shape. Then runs the real record-producing path (D3-03) and asserts
    every produced record's `source` names a member of that independently-derived set.
    """
    declared = {
        path.resolve().relative_to(REPO_ROOT).as_posix()
        for path in EVIDENCE_FIXTURE_DIR.glob("evidence_*.json")
    }
    assert len(declared) >= 2, f"declared local-fixture derivation found too few files: {declared}"

    envelope = acquire_governed_evidence(
        authorization_provider=FixtureAuthorizationSource(
            EVIDENCE_FIXTURE_DIR / "authorization_synthetic_active_NOT_A_REAL_GRANT.json"
        ),
        clock_provider=lambda: "2026-01-01T00:00:00+00:00",
        evidence_provider=FixtureEvidenceSource(
            request_id="gate-f3-request",
            collected_at_utc="2026-01-01T00:00:00+00:00",
            repository_commit_sha="0" * 40,
        ),
        provenance_provider=GovernedProvenanceSource(
            collected_at_utc="2026-01-01T00:00:00+00:00",
            repository_commit_sha="0" * 40,
        ),
    )
    assert envelope["state"] == "READY_STATIC", envelope
    records = envelope["detail"]["evidence_records"]
    assert records, "gate F-3's real record-producing path yielded no records"

    def _is_offending_source(source: object) -> bool:
        if not isinstance(source, str) or not source.startswith("fixture:"):
            return True
        return source[len("fixture:") :] not in declared

    offenders = [
        record.get("source") for record in records if _is_offending_source(record.get("source"))
    ]
    assert offenders == [], f"record source is not a declared local fixture: {offenders}"

    # Non-vacuity, mandatory: a synthetic github: offender must be reported as offending.
    assert _is_offending_source("github:OscarMackJr/bluto") is True


# ---- Gate B-1: EVIDENCE-05's automated half (AUTHORITY.md:16) ---------------------------------


def _called_names(source_text: str) -> set[str]:
    """Parse `source_text` and return every called-or-attribute name, mirroring
    `tests/test_aa4_launcher_purity.py:137-140`'s detection of a forbidden call by
    `getattr(node.func, "id", None) or getattr(node.func, "attr", None)`, plus every bare
    `ast.Attribute` access -- so `b.validate_result(r)` is caught by the call form and
    `handle.promote` (an attribute reference never called) would be caught too."""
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


def _string_literals(source_text: str) -> set[str]:
    """Parse `source_text` and return every string constant, including docstrings, f-string
    literal segments' surrounding constants, and plain literals."""
    tree = ast.parse(source_text)
    literals: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            literals.add(node.value)
    return literals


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


# The forbidden sets, populated exactly as `03-RESEARCH.md` § B and this plan's <interfaces> give
# them.
_FORBIDDEN_PROMOTION_IMPORTS: frozenset[str] = frozenset(
    {
        "hayes_verify.orchestration",
        "hayes_verify.pilots.orchestration",
        "hayes_verify.evaluators",
        "hayes_verify.evaluator_registry",
        "hayes_verify.pilots.github_evaluators",
    }
)
_FORBIDDEN_PROMOTION_CALLS: frozenset[str] = frozenset(
    {
        "promote",
        "promote_evidence",
        "publish",
        "publish_evidence",
        "persist",
        "persist_evidence",
        "accept_result",
        "validate_result",
        "run_evaluation",
    }
)
_FORBIDDEN_PROMOTION_LITERALS: frozenset[str] = frozenset({"PROMOTED", "QUALIFIED_NOT_PROMOTED"})


def test_no_phase_three_file_reaches_a_promotion_surface():
    """Gate B-1 -- EVIDENCE-05's automated half, `AUTHORITY.md:16` ("may not ... promote evidence
    into the EMS authoritative evidence set"). Sweeps every `.py` entry in
    `PHASE_THREE_FILES_OWNED` for three independent things: an import reaching a promotion/
    evaluation surface, a call or attribute access named like a promotion/acceptance verb
    (`validate_result` and `run_evaluation` are here because constructing a `wave2d_evaluation_
    result` -- reachable one attribute access away from a `ContractBundle` -- is simultaneously
    "accepting results on behalf of EMS" and the EVIDENCE-03 violation, D3-13), and a literal
    naming the frozen result schema's `promotion_state` vocabulary.

    This file itself (`_THIS_FILE_ENTRY`) is excluded from the **literal** scan only -- it
    necessarily carries both promotion-vocabulary strings as its own forbidden-set constants and
    in its own synthetic control below (the `_THIS_FILE_ENTRY` precedent from plan 01-05). It is
    **not** excluded from the import or call scans: neither this file's own imports nor its own
    called names are forbidden, so leaving it in those two scans costs nothing and covers it like
    every other Phase 3 file.
    """
    scanned = [entry for entry in PHASE_THREE_FILES_OWNED if entry.endswith(".py")]
    assert len(scanned) >= 5, f"promotion-surface scan set suspiciously small: {scanned}"

    offenders: dict[str, dict[str, list[str]]] = {}
    for entry in scanned:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        targets = _import_targets(text)
        import_hits = sorted(
            target
            for target in targets
            if target in _FORBIDDEN_PROMOTION_IMPORTS
            or any(
                target.startswith(forbidden + ".") for forbidden in _FORBIDDEN_PROMOTION_IMPORTS
            )
        )
        call_hits = sorted(_called_names(text) & _FORBIDDEN_PROMOTION_CALLS)

        entry_offenses: dict[str, list[str]] = {}
        if import_hits:
            entry_offenses["imports"] = import_hits
        if call_hits:
            entry_offenses["calls"] = call_hits
        if entry != _THIS_FILE_ENTRY:
            literal_hits = sorted(_string_literals(text) & _FORBIDDEN_PROMOTION_LITERALS)
            if literal_hits:
                entry_offenses["literals"] = literal_hits
        if entry_offenses:
            offenders[entry] = entry_offenses

    assert offenders == {}, f"phase 3 file reaches a promotion surface: {offenders}"

    # Non-vacuity, mandatory, three arms -- the gate makes three independent claims and a control
    # covering only one of them would leave the other two unproved.
    synthetic = (
        "import hayes_verify.orchestration\n"
        "\n"
        "\n"
        "def f(bundle, r):\n"
        "    bundle.validate_result(r)\n"
        "    return {'promotion_state': 'PROMOTED'}\n"
    )
    assert _import_targets(synthetic) & _FORBIDDEN_PROMOTION_IMPORTS
    assert _called_names(synthetic) & _FORBIDDEN_PROMOTION_CALLS
    assert _string_literals(synthetic) & _FORBIDDEN_PROMOTION_LITERALS


_EVALUATION_RESULT_SCHEMA_NAME = "wave2d_evaluation_result.schema.json"
_FORBIDDEN_RESULT_DICT_KEYS: frozenset[str] = frozenset({"result_state", "promotion_state"})

# Plan 03-06's behavioural D3-16 proof, `test_no_envelope_carries_an_evaluation_result_shape`,
# and the same file's `test_expired_authorization_yields_blocked_never_a_verdict`, legitimately
# assert `not _contains_key(envelope, "result_state")` -- proving the literal's ABSENCE from
# every produced envelope, which is the opposite of the construction this gate exists to catch.
# Excluded from the 'result_state' string-literal arm ONLY, by file rather than by function span
# (the literal recurs across two separate test functions there), and never from the dict-key or
# schema-filename-reference arms below, which that file also does not trip.
_D316_BEHAVIOURAL_PROOF_ENTRY = "tests/test_aa4_real_evidence.py"


def test_phase_three_emits_no_evaluation_result():
    """The D3-16 boundary as a named check. The frozen result schema's `result_state` is required
    and enumerated `["PASS","WARNING","FAIL"]`, and the status vocabulary's `NOT_EVALUATED` is
    rejected by it -- so the moment a Phase 3 file constructs a `wave2d_evaluation_result` it is
    *forced* to choose PASS, WARNING, or FAIL. That is the inferred verdict EVIDENCE-03 forbids,
    and it is unavoidable once that schema is entered, which converts a prose rule into a
    structural one. By contrast, the AA4 governed envelope this phase actually emits is safe: its
    `state` enum is `["READY_STATIC", "BLOCKED"]`, with no `PASS` or `FAIL` at all. Note that
    `checks[].verdict` on that envelope **is** `PASS`/`FAIL`, but that is a per-check verdict,
    never an assessment result.

    This file itself is excluded from this scan entirely (like the literal arm of Gate B-1 above)
    because it necessarily carries `result_state`/`promotion_state` as literal text throughout its
    own docstrings, constants, and this test's own synthetic control.
    `_D316_BEHAVIOURAL_PROOF_ENTRY` (`tests/test_aa4_real_evidence.py`) is excluded from the
    'result_state' string-literal arm only, for the reason documented at that constant's
    definition; it fully participates in the dict-key and schema-filename arms.
    """
    scanned = [
        entry
        for entry in PHASE_THREE_FILES_OWNED
        if entry.endswith(".py") and entry != _THIS_FILE_ENTRY
    ]
    assert len(scanned) >= 5, f"evaluation-result scan set suspiciously small: {scanned}"

    offenders: dict[str, list[str]] = {}
    for entry in scanned:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        reasons: list[str] = []
        if entry != _D316_BEHAVIOURAL_PROOF_ENTRY and "result_state" in _string_literals(text):
            reasons.append("string literal 'result_state'")
        dict_key_hits = sorted(_dict_literal_keys(text) & _FORBIDDEN_RESULT_DICT_KEYS)
        if dict_key_hits:
            reasons.append(f"dict literal key(s) {dict_key_hits}")
        reference_pool = _string_literals(text) | _import_targets(text)
        if any(_EVALUATION_RESULT_SCHEMA_NAME in candidate for candidate in reference_pool):
            reasons.append("reference to the forbidden evaluation-result schema filename")
        if reasons:
            offenders[entry] = reasons

    assert offenders == {}, f"phase 3 file references the evaluation-result shape: {offenders}"

    # Non-vacuity, mandatory: the dict-key predicate must report a synthetic offender.
    synthetic = "def f():\n    return {'result_state': 'PASS'}\n"
    assert "result_state" in _dict_literal_keys(synthetic)


def _minimal_evaluation_result(promotion_state: str | None) -> dict:
    """A minimal document satisfying every OTHER required field of
    `wave2d_evaluation_result.schema.json`, varying only `promotion_state` (or omitting it when
    `None`) -- built here, in a test file that never emits this shape, purely to probe the frozen
    schema's own constraint from outside."""
    document = {
        "contract_version": "1.0",
        "wave": "2D",
        "request_id": "gate-b1-const-negative-control",
        "control_id": "EMS-CTRL-039",
        "target_id": "REPO-001",
        "evaluation_state": "COMPLETE",
        "evidence_state": "SUFFICIENT",
        "result_state": "PASS",
        "evaluated_at_utc": "2026-01-01T00:00:00+00:00",
        "evidence_ids": [],
        "rationale": "gate-b1 promotion_state const negative control",
    }
    if promotion_state is not None:
        document["promotion_state"] = promotion_state
    return document


def test_promotion_state_const_rejects_both_other_vocabulary_values():
    """D3-23(2)'s negative control -- the check that makes the frozen schema's `const
    "NOT_PROMOTED"` citable as a mitigation at all under `CLAUDE.md`, which accepts a schema
    constraint as a mitigation only when the negative control proving rejection fires is present.
    Reads `contracts/schemas/wave2d_evaluation_result.schema.json` only; modifies nothing under
    `contracts/`.
    """
    schema_path = REPO_ROOT / "contracts" / "schemas" / _EVALUATION_RESULT_SCHEMA_NAME
    schema = json.loads(schema_path.read_bytes().decode("utf-8-sig"))
    assert schema["properties"]["promotion_state"]["const"] == "NOT_PROMOTED"

    validator = Draft202012Validator(schema)

    def _promotion_state_errors(document: dict) -> list[str]:
        return [
            error.message
            for error in validator.iter_errors(document)
            if list(error.absolute_path) == ["promotion_state"]
        ]

    for other_value in ("PROMOTED", "QUALIFIED_NOT_PROMOTED"):
        messages = _promotion_state_errors(_minimal_evaluation_result(other_value))
        assert any("'NOT_PROMOTED' was expected" in message for message in messages), (
            f"{other_value}: {messages}"
        )

    assert _promotion_state_errors(_minimal_evaluation_result("NOT_PROMOTED")) == []

    vocabulary_path = REPO_ROOT / "contracts" / "registry" / "evaluation_status_vocabulary.json"
    vocabulary = json.loads(vocabulary_path.read_bytes().decode("utf-8-sig"))
    assert set(vocabulary["promotion_states"]) == {
        "NOT_PROMOTED",
        "QUALIFIED_NOT_PROMOTED",
        "PROMOTED",
    }


# ---- The standing correction for the Phase 1 failure that produced CLAUDE.md ------------------

_GATE_NAMES_CITED_BY_PLAN_THREAT_MODELS: tuple[str, ...] = (
    "test_purity_analyser_is_the_launcher_gates_analyser",
    "test_phase_three_file_surface_is_derived_from_the_tree",
    "test_phase_three_files_exist_and_carry_no_key_material",
    "test_real_evidence_import_closure_is_allowlisted",
    "test_real_evidence_does_not_import_its_providers",
    "test_phase_three_network_capable_imports_are_confined",
    "test_every_record_source_is_a_declared_local_fixture",
    "test_no_phase_three_file_reaches_a_promotion_surface",
    "test_phase_three_emits_no_evaluation_result",
)


def test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist():
    """A named mitigation whose check was never written is prose, not a mitigation (`CLAUDE.md`).
    Plans 03-01 through 03-06 cite every name in `_GATE_NAMES_CITED_BY_PLAN_THREAT_MODELS` as the
    enforcing check living in this file; this test asserts each one is a real, callable attribute
    of this module, so a renamed or deleted gate fails loudly here rather than surviving silently
    as an unchecked citation elsewhere.
    """
    this_module = sys.modules[__name__]
    missing = [
        name
        for name in _GATE_NAMES_CITED_BY_PLAN_THREAT_MODELS
        if not callable(getattr(this_module, name, None))
    ]
    assert missing == [], f"gate name(s) cited by plan threat models do not exist: {missing}"
