"""ACQUIRE-01, ACQUIRE-03: the pure evidence-acquisition orchestrator's own test file.

The orchestrator under test composes plan 24-06's repository seam and plan 24-04's platform seam
through injected zero-argument callables, and reaches the approved profile only through the Phase
23 gate -- which this test module imports and the pure module never can.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_evidence_acquisition.py
"""

from __future__ import annotations

import ast
import inspect
import itertools
import re
import types
from pathlib import Path
from typing import Final, Protocol

import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import (
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    FORBIDDEN_CALLS,
    _targets,
    assert_pure,
    import_closure,
)
from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    _contract_for,
    _recipe_entry,
    _registration_for,
)

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_evidence_acquisition as acquisition
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_platform_evidence_provider as platform_provider
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo1a_repository_evidence_provider as repository_provider
from hayes_verify import demo1a_target_resolution as target

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-20T00:00:00Z"

_ACQUISITION_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_evidence_acquisition"
_ACQUISITION_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_evidence_acquisition.py"
)

# D24-06's four out-of-scope controls, written as literals here so the derivation below has
# something to be checked against. The test derives the same set from the approved profile and
# asserts the two agree; the literals are the pin that catches a profile change, and the
# derivation is what stops the test and the profile drifting apart.
_OTHER_CLASS_CONTROL_IDS: Final[frozenset[str]] = frozenset(
    {"EMS-CTRL-030", "EMS-CTRL-052", "EMS-CTRL-062", "EMS-CTRL-075"}
)
_OTHER_CLASS_EVIDENCE_CLASSES: Final[frozenset[str]] = frozenset(
    {
        "EMS_SERVICE_EVIDENCE",
        "EMS_ORGANIZATIONAL_EVIDENCE",
        "EMS_APPLICATION_EVIDENCE",
        "EMS_EMS_EVIDENCE",
    }
)

_EXPECTED_ACQUISITION_CODES: Final[tuple[str, ...]] = (
    "EVIDENCE_TARGET_NOT_RESOLVED",
    "EVIDENCE_PROFILE_UNUSABLE",
    "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
    "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE",
    "EVIDENCE_REPOSITORY_COMMIT_MISMATCH",
    "EVIDENCE_NOTHING_ACQUIRED",
    "EVIDENCE_RECORD_NOT_FIXTURE_MARKED",
    "EVIDENCE_RECORD_MALFORMED",
    "EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE",
)


def test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain() -> None:
    """T-24-96 (IN-01): the declared code tuple is the enforced chain's own order, derived by
    comprehension rather than retyped, so the two cannot drift. Every code's value equals its own
    name, and every named predicate resolves to a callable on the module.

    The count moved from nine to ten when D24-10's `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` was
    inserted at chain position 5; the pin stays at equality, so a further code arriving without a
    driver and a firing leg fails here first."""
    assert acquisition.ACQUISITION_REFUSAL_CODES == tuple(
        code for code, _predicate in acquisition._ACQUISITION_CHECKS
    )
    assert acquisition.ACQUISITION_REFUSAL_CODES == _EXPECTED_ACQUISITION_CODES
    assert len(set(acquisition.ACQUISITION_REFUSAL_CODES)) == 10
    for code, predicate_name in acquisition._ACQUISITION_CHECKS:
        assert getattr(acquisition, code) == code
        assert callable(getattr(acquisition, predicate_name))

    assert acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES == (
        "EMS_REPOSITORY_EVIDENCE",
        "EMS_PLATFORM_EVIDENCE",
    )


# ---------------------------------------------------------------------------------------------
# Task 2 -- the composed happy path over both real seams, and D24-06's acquisition-scope proof
# ---------------------------------------------------------------------------------------------


def _approved_profile() -> dict:
    """The developer-approved profile, reached only through the Phase 23 gate -- never by reading
    the document. The pure orchestrator cannot do this; only this test module can."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    return gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)


def _real_seams(tmp_path: Path, *, bind_repository_to_root_commit: bool = False) -> dict:
    """The four zero-argument callables `acquire_repository_evidence` declares, each closing over a
    real capability holder rather than a stub.

    Every one takes no argument at all, so the orchestrator's own contract is exercised as
    declared: the fixture repository, the contracted commit, the declared evidence paths, the
    fixture directory and the Phase 23 gate's arguments are all bound here, on this side of the
    seam, and none of them crosses into the pure module.

    Returned under the entry point's own keyword names, so a caller writes
    `acquire_repository_evidence(**_real_seams(tmp_path))` and cannot mis-wire a seam.

    `bind_repository_to_root_commit` is the one wiring this helper can produce that no other test
    here wants: the target seam still contracts for the recipe's **head** commit while the
    repository seam -- a real `RepositoryEvidenceSource`, not a stub -- is bound to the same
    repository's **root** commit. It is the composition D24-10's chain position exists for, and it
    is spelled as a parameter of the shared builder rather than as a second builder so that every
    other aspect of the composition is provably the one the happy path uses. Defaulting to `False`
    keeps the invariant every other caller relies on: both seams named the same contracted commit.
    """
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    assert len(shas) >= 2 and shas[0] != shas[-1], (
        "the recipe must build at least two distinct commits, or the wrong-commit binding below "
        "would bind to the contracted one and measure nothing"
    )
    repository_commit_sha = shas[0] if bind_repository_to_root_commit else shas[-1]

    def profile_seam() -> dict:
        return _approved_profile()

    def target_seam() -> dict:
        return {
            "refusal": target.target_resolution_refusal(contract, registry=registry),
            "repository_name": contract["repository"]["repository_name"],
            "commit_sha": contract["repository"]["commit_sha"],
        }

    repository_seam = repository_provider.RepositoryEvidenceSource(
        repository_root=registration.repository_root,
        commit_sha=repository_commit_sha,
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    platform_seam = platform_provider.PlatformEvidenceSource(
        recorded_at_utc=_FIXED_RECORDED_AT_UTC
    )

    return {
        "profile_provider": profile_seam,
        "target_provider": target_seam,
        "repository_evidence_provider": repository_seam,
        "platform_evidence_provider": platform_seam,
    }


def test_the_composed_acquisition_returns_every_fixture_marked_record(tmp_path: Path) -> None:
    """The composed happy path over both real seams (T-24-86, T-24-87, T-24-88, T-24-100).

    Every record is asserted `fixture:`-marked, uniquely identified and valid against the frozen
    `$defs/evidence_record`, and `acquired_classes` is asserted equal to
    `ACQUIRED_EVIDENCE_SOURCE_CLASSES` -- which the module derives from the classes actually
    present among the returned records, so this is a measurement rather than a restatement of the
    declaration. No per-control association is asserted here: Phase 24 acquires per evidence-source
    class, which is the stated limit the module docstring carries.
    """
    seams = _real_seams(tmp_path)
    expected_count = len(seams["repository_evidence_provider"]()["records"]) + len(
        seams["platform_evidence_provider"]()["records"]
    )
    assert expected_count > 0, "both seams returned nothing -- the proof would be vacuous"

    result = acquisition.acquire_repository_evidence(**seams)

    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED
    assert result["primary_reason"] is None
    assert result["reasons"] == ()
    assert result["module"] == acquisition.MODULE_NAME
    assert result["mode"] == acquisition.MODE

    records = result["records"]
    assert len(records) == expected_count

    identifiers = [record["evidence_record_id"] for record in records]
    assert len(identifiers) == len(set(identifiers))

    for record in records:
        assert record["source"].startswith(acquisition.FIXTURE_SOURCE_PREFIX)
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors

    assert result["acquired_classes"] == acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES


def test_the_four_other_class_controls_have_no_acquisition_attempted(tmp_path: Path) -> None:
    """D24-06's named scope test (T-24-92). Acquisition covers exactly two evidence-source classes;
    the profile's four other-class controls have no acquisition attempted and no refusal code.

    The out-of-scope set is **derived** from the approved profile -- every control whose single
    `evidence_source_classes` member falls outside `ACQUIRED_EVIDENCE_SOURCE_CLASSES` -- and only
    then asserted equal to the four literal control ids, so the test and the profile cannot drift
    apart while the literals still catch a profile change.

    The last arm is what makes "no new refusal code" a measurement rather than a claim: no member
    of `ACQUISITION_REFUSAL_CODES` names any of the four control ids or their four classes, in
    either the hyphenated or the underscored spelling.
    """
    profile = _approved_profile()
    derived = {
        control["control_id"]: control["evidence_source_classes"][0]
        for control in profile["controls"]
        if control["evidence_source_classes"][0]
        not in acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
    }
    assert set(derived) == _OTHER_CLASS_CONTROL_IDS
    assert set(derived.values()) == _OTHER_CLASS_EVIDENCE_CLASSES

    result = acquisition.acquire_repository_evidence(**_real_seams(tmp_path))
    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED

    unacquired = result["unacquired_controls"]
    assert {entry["control_id"] for entry in unacquired} == _OTHER_CLASS_CONTROL_IDS
    assert {entry["evidence_source_class"] for entry in unacquired} == _OTHER_CLASS_EVIDENCE_CLASSES
    assert all(entry["acquisition_attempted"] is False for entry in unacquired)

    acquired = result["acquired_controls"]
    assert all(entry["acquisition_attempted"] is True for entry in acquired)
    assert len(acquired) == len(profile["controls"]) - len(_OTHER_CLASS_CONTROL_IDS)
    assert len(acquired) == 17
    assert {entry["control_id"] for entry in acquired} == {
        control["control_id"] for control in profile["controls"]
    } - _OTHER_CLASS_CONTROL_IDS

    forbidden_tokens = {
        token
        for identifier in _OTHER_CLASS_CONTROL_IDS | _OTHER_CLASS_EVIDENCE_CLASSES
        for token in (identifier, identifier.replace("-", "_"))
    }
    for code in acquisition.ACQUISITION_REFUSAL_CODES:
        naming = sorted(token for token in forbidden_tokens if token in code)
        assert naming == [], f"{code} names an out-of-scope control or class: {naming}"


def test_the_four_other_class_controls_resolve_through_the_existing_authority_absent_fallback(
) -> None:
    """The other half of D24-06 (T-24-93): the four out-of-scope controls are resolved by the
    **existing** Phase 23 fallback, not by anything this phase built.

    Exercised over every member of `AUTHORITY_ABSENT_REASONS` and `AUTHORITY_PRESENT_REASONS`, not
    a sampled one. This test lives in the test module rather than in the orchestrator because the
    pure orchestrator cannot import the gate -- the module docstring says so, and
    `test_evidence_acquisition_does_not_import_its_providers` enforces it.
    """
    profile = _approved_profile()
    controls = [
        control
        for control in profile["controls"]
        if control["control_id"] in _OTHER_CLASS_CONTROL_IDS
    ]
    assert len(controls) == 4
    assert gate.AUTHORITY_ABSENT_REASONS and gate.AUTHORITY_PRESENT_REASONS

    for control in controls:
        declared = control["when_authority_absent"]
        assert declared == "UNSUPPORTED"
        assert declared in gate.UNRESOLVED_FALLBACK_OUTCOMES
        for reason in gate.AUTHORITY_ABSENT_REASONS:
            assert gate.outcome_when_authority_absent(control, reason) == declared
        for reason in gate.AUTHORITY_PRESENT_REASONS:
            assert gate.outcome_when_authority_absent(control, reason) is None


def test_the_seams_are_each_called_exactly_once(tmp_path: Path) -> None:
    """T-24-95: each of the four seams is called exactly once per acquisition. A seam called twice
    is how a fixture read becomes non-deterministic, and how a future live transport would double a
    request."""
    seams = _real_seams(tmp_path)
    counts: dict[str, int] = {name: 0 for name in seams}

    def _counting(name: str, seam):
        def _wrapped() -> dict:
            counts[name] += 1
            return seam()

        return _wrapped

    wrapped = {name: _counting(name, seam) for name, seam in seams.items()}
    result = acquisition.acquire_repository_evidence(**wrapped)

    assert result["state"] == acquisition.ACQUISITION_STATE_ACQUIRED
    assert counts == {name: 1 for name in seams}


def test_the_acquisition_never_raises_when_a_seam_raises(tmp_path: Path) -> None:
    """T-24-94 (D-05): a provider exception is contained and turned into a governed refusal, never
    propagated out of the pure orchestrator. Repeated for each of the four seams, each with the
    code its own chain position carries."""
    expected_by_seam = {
        "profile_provider": acquisition.EVIDENCE_PROFILE_UNUSABLE,
        "target_provider": acquisition.EVIDENCE_TARGET_NOT_RESOLVED,
        "repository_evidence_provider": acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
        "platform_evidence_provider": acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE,
    }

    def _raiser() -> dict:
        raise RuntimeError("the seam could not answer")

    seams = _real_seams(tmp_path)
    assert set(expected_by_seam) == set(seams)

    for name, expected_code in expected_by_seam.items():
        result = acquisition.acquire_repository_evidence(**{**seams, name: _raiser})
        assert isinstance(result, dict)
        assert result["state"] == acquisition.ACQUISITION_STATE_REFUSED
        assert result["primary_reason"] == expected_code
        assert result["records"] == ()


# ---------------------------------------------------------------------------------------------
# Task 3 -- the purity proof, the non-import proof, and the guards that keep them honest
# ---------------------------------------------------------------------------------------------

# The five first-party modules the orchestrator reaches only through an injected seam, or not at
# all. Written out in full rather than derived, because the point of the check is that this exact
# set never appears in an `import` statement of that module.
_FORBIDDEN_PROVIDER_MODULES: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_repository_evidence_provider",
        "hayes_verify.demo1a_platform_evidence_provider",
        "hayes_verify.demo1a_target_resolution",
        "hayes_verify.demo1a_profile_approval_gate",
        "hayes_verify.demo1a_contracts",
    }
)

# The two enforcing checks the module docstring names, and the sentence that carries its stated
# limit. Held here so the docstring gate below compares against one declaration rather than
# repeating string literals inside the assertions.
_NAMED_ENFORCING_CHECKS: Final[tuple[str, ...]] = (
    "test_evidence_acquisition_import_closure_is_allowlisted",
    "test_evidence_acquisition_does_not_import_its_providers",
)
_STATED_LIMIT_SENTENCE: Final[str] = (
    "Phase 24 acquires per evidence-source class, not per control."
)


def _top_level_function_names(path: Path) -> set[str]:
    """Every top-level `def` in `path`, found with `ast` rather than by import, so a name a test
    module merely references cannot be mistaken for one it defines."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def _provider_imports(source: str, module_name: str = _ACQUISITION_MODULE_NAME) -> set[str]:
    """Every member of `_FORBIDDEN_PROVIDER_MODULES` that `source` imports, under any alias.

    AST-based, never a substring scan: the orchestrator's own docstring legitimately names its
    providers and the Phase 23 gate in prose, and a substring scan would flag that intentional
    documentation. The import-target derivation is `test_aa4_launcher_purity._targets`, imported
    rather than re-implemented, so `import X as Y` and `from X import Y` are both resolved by the
    analyser this repository has already proved non-vacuous.
    """
    tree = ast.parse(source)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            targets.update(_targets(node, module_name))
    return targets & _FORBIDDEN_PROVIDER_MODULES


def _seam_signature_offenders(module: object) -> list[str]:
    """Every public class the module itself defines whose `__call__` takes a parameter list other
    than exactly `("self",)`. Restricted by `__module__` equality, so a class imported into the
    module's namespace is never mistaken for one it defines."""
    offenders: list[str] = []
    for name, obj in vars(module).items():
        if name.startswith("_") or not isinstance(obj, type):
            continue
        if obj.__module__ != getattr(module, "__name__", None):
            continue
        if "__call__" not in obj.__dict__:
            continue
        if tuple(inspect.signature(obj.__dict__["__call__"]).parameters) != ("self",):
            offenders.append(name)
    return offenders


def test_evidence_acquisition_import_closure_is_allowlisted() -> None:
    """T-24-89. `assert_pure` is the launcher gate's own analyser, which
    `tests/test_aa4_launcher_purity.py` proves rejects nine distinct violation mechanisms and
    accepts a known-clean control -- see `test_the_purity_analyser_is_the_launcher_gates_analyser`
    below -- so this gate is non-vacuous by inheritance rather than by construction here. It is
    applied with the launcher's own `ALLOWED_IMPORTS`, `{"__future__", "typing"}`, unmodified:
    this module makes the same zero-capability claim the launcher does, unlike the two providers,
    which needed wider allowlists of their own.

    **The narrower true claim, stated because the wider one would be false:** `assert_pure` does
    not detect an injected `Path` with `.read_text()` -- `read_text` is not among the nine
    `FORBIDDEN_CALLS` -- so what this gate bounds is this module's
    imports and call sites, never its capability in general.
    The capability claim this gate contributes to rests on
    this gate **together with** the zero-argument seam contract, whose enforcing check is in
    `tests/test_demo1a_evidence_acquisition.py`, the test
    `test_every_acquisition_seam_call_signature_is_zero_argument`
    -- named here so a reader can find the other half.
    """
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
    assert_pure(_ACQUISITION_SOURCE_PATH, _ACQUISITION_MODULE_NAME)

    tops, dynamic = import_closure(_ACQUISITION_SOURCE_PATH, _ACQUISITION_MODULE_NAME)
    assert tops == {"__future__", "typing"}, sorted(tops)
    assert dynamic == [], dynamic


def test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half() -> None:
    """The enforcing check for the gate above's own docstring, following
    `tests/test_aa4_real_evidence_purity.py`, the test
    `test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`
    verbatim in shape. A docstring requirement nothing tests is a description of an intention, which
    is the failure class CLAUDE.md's threat-model rule exists to catch.

    Asserted against `__doc__`, never file text, so a comment cannot satisfy it. Three arms:

    1. the narrow claim is stated (delete the sentence and this fails);
    2. the other half is named in resolvable `path::name` notation and that function exists;
    3. **the claim is still factually true** -- `read_text` remains absent from `FORBIDDEN_CALLS`.
       If it were added, `assert_pure` would begin detecting an injected `Path` read, the
       docstring's understatement would become false, and a reader would be misled in the opposite
       direction.
    """
    doc = test_evidence_acquisition_import_closure_is_allowlisted.__doc__
    assert doc is not None

    assert "read_text" in doc
    assert "FORBIDDEN_CALLS" in doc
    assert "imports and call sites" in doc
    assert "never its capability in general" in doc

    cited = (
        "tests/test_demo1a_evidence_acquisition.py::"
        "test_every_acquisition_seam_call_signature_is_zero_argument"
    )
    cited_path, cited_name = cited.split("::")
    assert cited_name in doc
    assert cited_name in _top_level_function_names(REPO_ROOT / cited_path)

    assert "read_text" not in FORBIDDEN_CALLS, (
        "this gate's docstring states that `assert_pure` does not detect an injected Path read "
        "because `read_text` is not among FORBIDDEN_CALLS. It now is, so the docstring understates "
        "the gate and must be corrected rather than left to mislead."
    )
    assert len(FORBIDDEN_CALLS) == 9, (
        f"the docstring says 'the nine FORBIDDEN_CALLS'; there are now {len(FORBIDDEN_CALLS)}"
    )


def test_evidence_acquisition_does_not_import_its_providers() -> None:
    """T-24-90: the direct statement of the fact the import-closure gate proves by implication.
    The orchestrator imports neither evidence provider, nor the target resolver, nor the Phase 23
    approval gate, nor the contracts module -- so the four injected seams are the only route to any
    of them, and a live transport can later replace a provider without changing orchestration."""
    source = _ACQUISITION_SOURCE_PATH.read_text(encoding="utf-8")
    assert _provider_imports(source) == set()

    # The module's own docstring does name its providers in prose; the check must be reading
    # imports, not text, or the assertion above would be false for the wrong reason.
    assert "demo1a_profile_approval_gate" in source


def test_the_non_import_check_fires_on_a_planted_provider_import(tmp_path: Path) -> None:
    """Non-vacuity leg for the check above: one forbidden import appended to a copy of the module's
    own source, run through the identical scan, is reported. The appended line is built from
    fragments at call time, so this file's source never carries it as a real import."""
    planted_target = "hayes_verify." + "demo1a_platform_evidence_provider"
    assert planted_target in _FORBIDDEN_PROVIDER_MODULES

    planted = tmp_path / "planted_provider_import.py"
    planted.write_text(
        _ACQUISITION_SOURCE_PATH.read_text(encoding="utf-8")
        + "\n"
        + "im" + "port " + planted_target + " as _p\n",
        encoding="utf-8",
    )

    assert _provider_imports(planted.read_text(encoding="utf-8")) == {planted_target}


def test_every_acquisition_seam_call_signature_is_zero_argument() -> None:
    """T-24-89's other half. Every one of the four `Protocol` seams takes only `self`.

    This is the half an import-closure check cannot supply: a seam typed `(path: Path)` that calls
    a filesystem method on its argument imports nothing forbidden and would leave the purity gate
    green while handing this module full filesystem capability."""
    seams = (
        acquisition.ProfileProvider,
        acquisition.TargetProvider,
        acquisition.RepositoryEvidenceProvider,
        acquisition.PlatformEvidenceProvider,
    )
    assert len(seams) == 4
    for seam in seams:
        parameters = tuple(inspect.signature(seam.__call__).parameters)
        assert parameters == ("self",), (seam.__name__, parameters)

    # And nothing else the module defines carries a wider `__call__` either.
    assert _seam_signature_offenders(acquisition) == []


def test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam() -> None:
    """Non-vacuity leg for the check above: a throwaway seam whose `__call__` takes a second
    parameter -- the exact `(path: Path)` shape the claim is about -- run through the identical
    computation, is reported."""

    class PlantedSeam(Protocol):
        def __call__(self, repository_root: object) -> object:
            ...

    assert tuple(inspect.signature(PlantedSeam.__call__).parameters) != ("self",)

    PlantedSeam.__module__ = "planted_module"
    fake_module = types.ModuleType("planted_module")
    fake_module.PlantedSeam = PlantedSeam  # type: ignore[attr-defined]
    assert _seam_signature_offenders(fake_module) == ["PlantedSeam"]


def test_the_purity_analyser_is_the_launcher_gates_analyser() -> None:
    """A future "fix" that pastes a local copy of the analyser rather than importing it must fail
    loudly here, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures (T-1-19 / T-1-22's failure class)."""
    assert assert_pure is test_aa4_launcher_purity.assert_pure
    assert import_closure is test_aa4_launcher_purity.import_closure


def test_the_module_docstring_names_both_enforcing_checks() -> None:
    """T-24-91, T-24-100: the module docstring names two enforcing gates and states one limit, and
    all three claims are checked here rather than merely written.

    A docstring naming a gate that does not exist is exactly the Phase 1 failure CLAUDE.md's
    threat-model section records -- three mitigations asserting a gate nobody had written. A
    docstring asserting coverage the code does not have is its twin. Both are forbidden here: each
    named check must be a real top-level `def` in this file, and the stated per-class limit must
    still be present.
    """
    doc = acquisition.__doc__
    assert doc is not None

    defined = _top_level_function_names(Path(__file__).resolve())
    for name in _NAMED_ENFORCING_CHECKS:
        assert name in doc, f"the module docstring no longer names {name}"
        assert name in defined, (
            f"the module docstring names {name}, which this file does not define"
        )

    assert _STATED_LIMIT_SENTENCE in doc, (
        "the module docstring no longer carries its stated per-class limit; Phase 24 acquires per "
        "evidence-source class and nothing here may claim per-control coverage"
    )
    assert "EVALUATE-01" in doc


# Every test file a docstring in the orchestrator may cite by name. Two, because the entry point's
# acquisition-gap paragraph cites the repository seam's own check for the property it now carries
# through -- a citation across the seam, and exactly the kind a single-file gate would report as
# unresolved.
_CITABLE_TEST_FILES: Final[tuple[str, ...]] = (
    "tests/test_demo1a_evidence_acquisition.py",
    "tests/test_demo1a_repository_evidence_provider.py",
)


def _docstrings_of(module: object) -> list[str]:
    """Every docstring the module itself carries: its own, one per top-level object it defines, and
    one per member of each class it defines.

    Read from `__doc__` and never from file text, the shape
    `test_the_module_docstring_names_both_enforcing_checks` set, so a comment can never satisfy the
    gate below. Restricted by `__module__` equality, so a name imported into the module's namespace
    never contributes its own docstring.
    """
    module_name = getattr(module, "__name__", None)
    collected: list[object] = [getattr(module, "__doc__", None)]
    for obj in vars(module).values():
        if getattr(obj, "__module__", None) != module_name:
            continue
        collected.append(getattr(obj, "__doc__", None))
        if isinstance(obj, type):
            collected.extend(getattr(member, "__doc__", None) for member in vars(obj).values())
    return [doc for doc in collected if isinstance(doc, str)]


def test_every_check_the_orchestrator_cites_by_name_exists() -> None:
    """IN-07's shape, widened to the whole module: **every** `test_*` name cited by any docstring
    in the orchestrator must resolve to something real, not the two a hand-kept tuple happens to
    hold.

    `test_the_module_docstring_names_both_enforcing_checks` pins two names; the module docstring
    cited four before this pass and cites several more after it, and a gate that covers some of
    what it is for is the shape CLAUDE.md § Threat models rejects -- *"a citation to a test that
    does not exist reads exactly like a citation to one that does"*. Deriving the cited set from
    the docstrings themselves means a citation added tomorrow is covered without anyone remembering
    to widen a tuple.

    A name resolves if it is a real top-level `def` in one of the two citable test files, or is one
    of their file stems (the module cites its own test file by path). That is the same rule the
    Phase 24 threat-register audit applied to every Mitigation Plan cell.
    """
    cited: set[str] = set()
    for doc in _docstrings_of(acquisition):
        cited.update(re.findall(r"test_[a-z0-9_]+", doc))
    assert len(cited) >= 5, sorted(cited)

    defined: set[str] = set()
    stems: set[str] = set()
    for relative in _CITABLE_TEST_FILES:
        path = REPO_ROOT / relative
        assert path.is_file(), relative
        defined |= _top_level_function_names(path)
        stems.add(path.stem)

    unresolved = sorted(name for name in cited if name not in defined and name not in stems)
    assert unresolved == [], (
        f"the orchestrator cites {unresolved}, which resolve to no top-level def in "
        f"{list(_CITABLE_TEST_FILES)} and to no test-file stem"
    )


def test_the_citation_gate_fires_on_a_planted_citation() -> None:
    """Non-vacuity leg for the gate above: a docstring citing a check that does not exist is
    reported. The planted name is assembled from fragments at call time, so no file in this tree
    ever carries it as a real citation, and the module's own docstrings are never edited -- the
    resolution step is run against a throwaway docstring rather than against `acquisition`.
    """
    planted = "test_" + "a_gate_nobody_ever_wrote"
    defined: set[str] = set()
    stems: set[str] = set()
    for relative in _CITABLE_TEST_FILES:
        path = REPO_ROOT / relative
        defined |= _top_level_function_names(path)
        stems.add(path.stem)

    cited = set(re.findall(r"test_[a-z0-9_]+", f"Enforced by `{planted}`."))
    assert cited == {planted}
    assert sorted(name for name in cited if name not in defined and name not in stems) == [planted]


# ---------------------------------------------------------------------------------------------
# Plan 24-08 Task 1 -- one driving test per declared acquisition refusal code
# ---------------------------------------------------------------------------------------------
#
# Every driver below degrades exactly one seam of `_real_seams` and leaves the rest of the
# composition real, so the code it produces is produced by that degradation and not by an
# incidentally broken neighbour. There is one stated exception, `_drive_nothing_acquired`, which
# must empty both record channels because the property it drives is a property of the *merged*
# tuple; its own docstring says so, and says why neither of its two degradations is a breakage.
# The drivers are module-level functions rather than inline test
# bodies because Task 2's legs re-run the very same driver with one predicate neutralised: a leg
# that re-derived its own driver could drift from the test it is the leg for, and the drift would
# always be in the direction of passing.

_SYNTHETIC_PLATFORM_SOURCE: Final[str] = "fixture:platform/synthetic_record"
_SECOND_SYNTHETIC_PLATFORM_SOURCE: Final[str] = "fixture:platform/synthetic_record_two"

# Deliberately not `fixture:`-prefixed. This is the shape ACQUIRE-03's refusal exists for: a record
# whose source reads as a live platform response, which CLAUDE.md's Scope section authorises in no
# phase of this milestone.
_UNMARKED_PLATFORM_SOURCE: Final[str] = "live:platform/response"

_SYNTHETIC_DIGEST: Final[str] = "a" * 64

# The EV-9000 band, outside the repository seam's EV-0001+ and the platform seam's EV-1001+, so a
# synthetic record can never collide with a real one by accident -- and the duplicate-identifier
# driver's collision is the only collision any test here produces.
_SYNTHETIC_RECORD_ID: Final[str] = "EV-9001"
_SECOND_SYNTHETIC_RECORD_ID: Final[str] = "EV-9002"

# Two declared evidence paths absent from the contracted commit's blob inventory. The envelope they
# appear in is the one `RepositoryEvidenceSource` itself returns in that case -- the records it
# found, the paths it did not, and `read_error` still `None` -- which is why an acquisition gap is
# invisible in `read_error` and has to be carried on its own member.
_ABSENT_DECLARED_PATH: Final[str] = "docs/declared_but_absent_at_the_contracted_commit.md"
_SECOND_ABSENT_DECLARED_PATH: Final[str] = "docs/second_declared_but_absent.md"

# One evidence-source class outside D24-06's two acquisition classes. Drawn from the four the
# approved profile actually carries rather than invented, and pinned against both sets at the point
# of use so a change to either is visible here.
_OUT_OF_SCOPE_RECORD_CLASS: Final[str] = "EMS_SERVICE_EVIDENCE"


def _stub_seam(value: object):
    """A zero-argument callable returning `value`.

    Zero-argument because that is the seam contract the orchestrator declares and
    `test_every_acquisition_seam_call_signature_is_zero_argument` pins: a degraded seam must
    exercise the same call shape a real one does, or the degradation would be measuring a
    different orchestrator from the one that ships.
    """

    def _seam() -> object:
        return value

    return _seam


def _raising_seam():
    """A zero-argument callable that raises. Two of the seam codes below have a raising case as
    well as a wrong-shape case, and both must produce the same code with nothing propagating."""

    def _seam() -> dict:
        raise RuntimeError("the degraded seam could not answer")

    return _seam


# `_real_seams` builds a throwaway fixture repository at a fixed name under the directory it is
# given, with `Path.mkdir()` and no `exist_ok`, so calling it twice against one `tmp_path` raises
# `FileExistsError`. Several tests below compose more than one acquisition, and the reachability
# sweep composes seven. Each build therefore gets its own numbered child directory of `tmp_path`.
# The counter is per-process and never reset: two builds in one test must not share a directory
# either. Deliberately not fixed by relaxing `_real_seams` -- that helper is plan 24-07's and is
# shared, and a silent `exist_ok=True` there would let two compositions reuse one repository.
_SEAM_BUILD_COUNTER: Final[itertools.count] = itertools.count()


def _seams_with(tmp_path: Path, **overrides) -> dict:
    """`_real_seams` over a fresh child of `tmp_path`, with the named seams replaced and nothing
    else changed.

    A keyword naming no declared seam is rejected rather than silently ignored: a mistyped seam
    name would otherwise leave the composition entirely real, the acquisition would succeed, and
    the driver would be measuring nothing at all.
    """
    build_root = tmp_path / f"seam-build-{next(_SEAM_BUILD_COUNTER)}"
    build_root.mkdir()
    seams = _real_seams(build_root)
    unknown = sorted(set(overrides) - set(seams))
    assert unknown == [], f"no such seam on acquire_repository_evidence: {unknown}"
    seams.update(overrides)
    return seams


def _well_formed_record(**overrides) -> dict:
    """One synthetic platform evidence record carrying exactly the six frozen required fields.

    The field list is asserted equal to `EVIDENCE_RECORD_REQUIRED_FIELDS` rather than retyped, so
    a change to the frozen shape fails here rather than quietly leaving a driver degrading a field
    the module no longer requires.
    """
    record = {
        "evidence_record_id": _SYNTHETIC_RECORD_ID,
        "evidence_source_class": "EMS_PLATFORM_EVIDENCE",
        "source": _SYNTHETIC_PLATFORM_SOURCE,
        "acquisition_method": "DEMO1A_SYNTHETIC_RECORDED_RESPONSE",
        "recorded_at_utc": _FIXED_RECORDED_AT_UTC,
        "content_sha256": _SYNTHETIC_DIGEST,
    }
    assert tuple(record) == acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS, sorted(record)
    record.update(overrides)
    return record


def _platform_envelope(*records: dict) -> dict:
    """The platform seam's own envelope shape around `records`."""
    return {"records": tuple(records), "read_error": None}


def _repository_envelope(
    *,
    commit_sha: str,
    records: tuple = (),
    missing_paths: tuple = (),
    read_error: str | None = None,
) -> dict:
    """The repository seam's own four-member envelope shape, `missing_paths` and `commit_sha`
    included.

    Spelled with all four members always present, because the two this helper exists to exercise
    are the ones a stub is most likely to omit: an envelope shape that omitted `missing_paths`
    would let a test pass over a seam that never reported a gap at all, and one that omitted
    `commit_sha` would be indistinguishable from a seam bound to the wrong commit, which chain
    position 5 refuses. `commit_sha` is required rather than defaulted for that second reason: a
    default would be a commit nobody chose, and every stub here must say, deliberately, which
    commit it is standing in for.
    """
    return {
        "records": tuple(records),
        "missing_paths": tuple(missing_paths),
        "read_error": read_error,
        "commit_sha": commit_sha,
    }


def _contracted_commit(seams: dict) -> str:
    """The commit the composed target seam contracts for, read back out of the composition itself
    rather than threaded through from the builder.

    Every stub repository envelope names this value, so a test that means to degrade one thing
    degrades one thing: the fixture repository's commits are built with `commit-tree` at test time
    and are therefore different in every build, and a hard-coded or re-derived commit would make
    every such stub an unintended second degradation.
    """
    commit = seams["target_provider"]()["commit_sha"]
    assert isinstance(commit, str) and len(commit) == 40, commit
    return commit


def _acquire_with(tmp_path: Path, **overrides) -> dict:
    """One acquisition over `_real_seams(tmp_path)` with the named seams degraded."""
    return acquisition.acquire_repository_evidence(**_seams_with(tmp_path, **overrides))


def _acquire_with_repository_envelope(
    tmp_path: Path,
    *,
    records: tuple = (),
    missing_paths: tuple = (),
    read_error: str | None = None,
    **overrides,
) -> dict:
    """One acquisition whose repository seam is a stub envelope of the named shape, carrying the
    same commit the composed target seam contracts for, with any further named seams degraded.

    The commit is wired here rather than at each call site so that a test stubbing the repository
    envelope is measuring the member it names and never, accidentally, the commit binding."""
    seams = _seams_with(tmp_path, **overrides)
    seams["repository_evidence_provider"] = _stub_seam(
        _repository_envelope(
            commit_sha=_contracted_commit(seams),
            records=records,
            missing_paths=missing_paths,
            read_error=read_error,
        )
    )
    return acquisition.acquire_repository_evidence(**seams)


def _seams_bound_to_another_commit(tmp_path: Path) -> dict:
    """`_real_seams` over a fresh child of `tmp_path`, with the repository seam bound to the
    fixture repository's root commit while the target seam contracts for its head commit."""
    build_root = tmp_path / f"seam-build-{next(_SEAM_BUILD_COUNTER)}"
    build_root.mkdir()
    return _real_seams(build_root, bind_repository_to_root_commit=True)


def _drive_target_not_resolved(tmp_path: Path) -> dict:
    """The target seam answers, but reports a refusal of its own -- a real member of
    `demo1a_target_resolution.TARGET_RESOLUTION_REFUSAL_CODES`, read from that tuple rather than
    retyped, so a rename there fails here instead of leaving this driver degrading nothing.

    The stub names the same commit the real target seam contracts for, so the refusal member is the
    only thing degraded. It named forty zeros before chain position 5 existed, which was harmless
    while nothing compared the contract's commit with the repository seam's and is a second
    degradation now: this driver would produce its own code *and*
    `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, and its leg would measure the wrong follow-on."""
    assert target.TARGET_RESOLUTION_REFUSAL_CODES, "no target refusal code to draw on"
    refusal = target.TARGET_RESOLUTION_REFUSAL_CODES[0]
    seams = _seams_with(tmp_path)
    seams["target_provider"] = _stub_seam(
        {
            "refusal": refusal,
            "repository_name": FIXTURE_REPOSITORY_NAME,
            "commit_sha": _contracted_commit(seams),
        }
    )
    return acquisition.acquire_repository_evidence(**seams)


def _drive_profile_unusable(tmp_path: Path) -> dict:
    """The profile seam answers with a dict carrying no `controls` key at all."""
    return _acquire_with(tmp_path, profile_provider=_stub_seam({"schema_version": "1.0.0"}))


def _drive_repository_provider_unavailable(tmp_path: Path) -> dict:
    """The repository seam answers with something that is not a dict, so it did not answer."""
    return _acquire_with(
        tmp_path, repository_evidence_provider=_stub_seam(["not", "an", "envelope"])
    )


def _drive_platform_provider_unavailable(tmp_path: Path) -> dict:
    """The platform seam answers with something that is not a dict, so it did not answer."""
    return _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(["not", "an", "envelope"])
    )


def _drive_nothing_acquired(tmp_path: Path) -> dict:
    """Both seams answer cleanly and return no record at all, the repository seam reporting two
    declared paths absent at the contracted commit.

    The one driver here that degrades two seams rather than one, and necessarily: non-emptiness is
    a property of the *merged* tuple, so a single surviving real seam would mask it and this driver
    would measure nothing. Neither degradation is a breakage -- both envelopes are exactly the
    shape a healthy seam returns when it finds nothing, which is the state
    `RepositoryEvidenceSource` reaches against a commit where every declared evidence path is
    absent. That is what makes this reachable through the shipped code and not only through a stub.

    The stub envelope names the contracted commit, as the real seam's own envelope does: a seam
    that found nothing at the right commit is this driver's subject, and one that named no commit
    at all would be stopped a position earlier, at `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`.
    """
    return _acquire_with_repository_envelope(
        tmp_path,
        missing_paths=(_ABSENT_DECLARED_PATH, _SECOND_ABSENT_DECLARED_PATH),
        platform_evidence_provider=_stub_seam(_platform_envelope()),
    )


def _drive_repository_commit_mismatch(tmp_path: Path) -> dict:
    """D24-10's driver, and the only one here that degrades **nothing**: all four seams are real
    capability holders, and the composition differs from the happy path in one wiring choice --
    the repository seam is bound to the fixture repository's root commit while the target contract
    names its head commit.

    That is what makes this position's reachability a statement about the shipped code rather than
    about a stub. The records the seam returns are genuine, schema-valid, `fixture:`-marked records
    recomputed from real committed blobs; they are simply evidence about the wrong commit. The
    root commit of this recipe's fixture repository even carries a `README.md` whose bytes are
    identical to the head commit's, so one of those records is byte-for-byte what a correct
    acquisition would have produced -- which is precisely why nothing downstream could have
    detected this by inspecting the records.
    """
    return acquisition.acquire_repository_evidence(**_seams_bound_to_another_commit(tmp_path))


def _drive_record_class_out_of_scope(tmp_path: Path) -> dict:
    """One `fixture:`-marked, uniquely identified, schema-valid record whose evidence-source class
    is outside D24-06's two acquisition classes."""
    out_of_scope = _well_formed_record(evidence_source_class=_OUT_OF_SCOPE_RECORD_CLASS)
    return _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(out_of_scope))
    )


def _drive_record_not_fixture_marked(tmp_path: Path) -> dict:
    """One otherwise-valid record whose `source` reads as a live platform response."""
    unmarked = _well_formed_record(source=_UNMARKED_PLATFORM_SOURCE)
    return _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(unmarked))
    )


def _drive_record_malformed(tmp_path: Path) -> dict:
    """One record missing `recorded_at_utc`, the field named by deriving it from the frozen
    required-field tuple rather than by retyping a field list here."""
    field = "recorded_at_utc"
    assert field in acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS, field
    record = _well_formed_record()
    del record[field]
    return _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(record))
    )


def _drive_record_id_not_unique(tmp_path: Path) -> dict:
    """Two individually well-formed records carrying the same `evidence_record_id`."""
    first = _well_formed_record()
    second = _well_formed_record(source=_SECOND_SYNTHETIC_PLATFORM_SOURCE)
    assert second["evidence_record_id"] == first["evidence_record_id"]
    return _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(first, second))
    )


# The (code, driver) table the reachability sweep walks. Module-level rather than local to that
# test because the named legs below each re-run their own code's driver: one table, one driver per
# code, so a leg and its driving test can never be about different degradations.
_ACQUISITION_CODE_DRIVERS: Final[tuple[tuple[str, object], ...]] = (
    (acquisition.EVIDENCE_TARGET_NOT_RESOLVED, _drive_target_not_resolved),
    (acquisition.EVIDENCE_PROFILE_UNUSABLE, _drive_profile_unusable),
    (
        acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
        _drive_repository_provider_unavailable,
    ),
    (acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE, _drive_platform_provider_unavailable),
    (acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH, _drive_repository_commit_mismatch),
    (acquisition.EVIDENCE_NOTHING_ACQUIRED, _drive_nothing_acquired),
    (acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED, _drive_record_not_fixture_marked),
    (acquisition.EVIDENCE_RECORD_MALFORMED, _drive_record_malformed),
    (acquisition.EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE, _drive_record_class_out_of_scope),
    (acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE, _drive_record_id_not_unique),
)


def _assert_refused_with(result: dict, code: str) -> None:
    """The three things every refusal must say: the state, the governing reason, and that nothing
    was handed downstream. A refused acquisition returning records would be the worst of the three
    failures, because a caller reading `records` without reading `state` would never see it."""
    assert result["state"] == acquisition.ACQUISITION_STATE_REFUSED, result["state"]
    assert result["primary_reason"] == code, (result["primary_reason"], result["reasons"])
    assert result["records"] == (), result["records"]


def test_an_unresolved_target_refuses_the_acquisition(tmp_path: Path) -> None:
    """T-24-102, chain position 1. A target that did not resolve makes an acquisition pointless,
    so the orchestrator refuses rather than acquiring evidence about an unverified repository."""
    _assert_refused_with(
        _drive_target_not_resolved(tmp_path), acquisition.EVIDENCE_TARGET_NOT_RESOLVED
    )


def test_an_unusable_profile_refuses_the_acquisition(tmp_path: Path) -> None:
    """T-24-102, chain position 2, in two shapes: a profile dict with no `controls` key, and one
    whose `controls` is present but is not a list. Both are unreadable as a profile, and both must
    report the same code -- a second code for the second shape would be a distinction the caller
    cannot act on."""
    _assert_refused_with(
        _drive_profile_unusable(tmp_path), acquisition.EVIDENCE_PROFILE_UNUSABLE
    )

    not_a_list = _acquire_with(
        tmp_path, profile_provider=_stub_seam({"controls": "EMS-CTRL-001"})
    )
    _assert_refused_with(not_a_list, acquisition.EVIDENCE_PROFILE_UNUSABLE)


def test_an_unavailable_repository_provider_refuses_the_acquisition(tmp_path: Path) -> None:
    """T-24-102, chain position 3, in two shapes: the seam returns a non-dict, and the seam
    raises. Both report the same code, and in neither case does anything propagate out of the
    orchestrator -- the call below returning a dict at all is that assertion."""
    _assert_refused_with(
        _drive_repository_provider_unavailable(tmp_path),
        acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
    )

    raised = _acquire_with(tmp_path, repository_evidence_provider=_raising_seam())
    assert isinstance(raised, dict), "the provider's exception propagated out of the orchestrator"
    _assert_refused_with(raised, acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE)


def test_an_unavailable_platform_provider_refuses_the_acquisition(tmp_path: Path) -> None:
    """T-24-102, chain position 4 -- the same two shapes against the other seam, kept as its own
    code so the two evidence channels can never be collapsed into one diagnosis."""
    _assert_refused_with(
        _drive_platform_provider_unavailable(tmp_path),
        acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE,
    )

    raised = _acquire_with(tmp_path, platform_evidence_provider=_raising_seam())
    assert isinstance(raised, dict), "the provider's exception propagated out of the orchestrator"
    _assert_refused_with(raised, acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE)


def test_a_repository_seam_bound_to_another_commit_refuses_the_acquisition(
    tmp_path: Path,
) -> None:
    """**D24-10's driving test**, chain position 5, proven in both directions.

    The developer ruled the contracted-SHA binding a governed stop on 2026-09-21, closing the gap
    the phase's validate-phase audit recorded as ACQUIRE-01(b): the repository seam proved it reads
    the commit it was constructed with, and nothing past the seam related that commit to the one
    the target contract names. The invariant held by caller discipline alone -- every caller in the
    suite wired the same SHA into both seams -- which is the "the design makes it impossible" shape
    CLAUDE.md § Threat models rejects.

    Measured against the shipped module before this position existed, over exactly this
    composition: `state` of `ACQUIRED`, `primary_reason` of `None`, three records, and the
    contracted commit present nowhere in the result. The arms below are that measurement inverted.

    1. The mismatch refuses, names this code, and hands nothing downstream.
    2. The refusal is legible: both commits are on the result, they are real, distinct, forty-hex
       object names, and the one the seam reports is the one it was bound to.
    3. The refusal is **not** about emptiness or malformation. The same seam, called directly,
       returns real schema-valid records -- so every later chain position would have answered
       `True` over them, and this position is the only thing between evidence read at the wrong
       commit and a caller that cannot tell.
    4. The other direction: the identical composition with both seams naming the contracted commit
       acquires, and reports the two commits as equal. The thing measured is the disagreement, not
       the substitution.
    """
    seams = _seams_bound_to_another_commit(tmp_path)
    contracted = _contracted_commit(seams)
    envelope = seams["repository_evidence_provider"]()
    reported = envelope["commit_sha"]

    result = acquisition.acquire_repository_evidence(**seams)
    _assert_refused_with(result, acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH)

    assert result["contracted_commit"] == contracted
    assert result["repository_commit"] == reported
    assert reported != contracted
    for commit in (contracted, reported):
        assert len(commit) == 40 and all(character in "0123456789abcdef" for character in commit)

    assert envelope["read_error"] is None
    assert envelope["records"], "the seam returned nothing, so arm 3 would be vacuous"
    for record in envelope["records"]:
        assert record["source"].startswith(acquisition.FIXTURE_SOURCE_PREFIX)
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors

    matched = acquisition.acquire_repository_evidence(**_seams_with(tmp_path))
    assert matched["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, matched["reasons"]
    assert matched["contracted_commit"] == matched["repository_commit"]
    assert _answer_for(matched, acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH) is True


def test_the_commit_comparison_refuses_every_shape_it_cannot_compare(tmp_path: Path) -> None:
    """The fail-closed half of chain position 5, asserted directly on the predicate rather than
    through a composition, because two of these shapes are refused earlier in the chain and would
    never reach it in a composed run.

    A position that answered `True` for a state it cannot compare would be a control that enforces
    nothing on its own, relying instead on some earlier position having refused -- which is the
    dependency this chain is ordered to avoid. The last case is the one that matters in shipped
    code: a repository envelope that carries records but names no commit at all.
    """
    predicate = acquisition._repository_commit_matches_the_contract
    contracted = "a" * 40

    assert predicate({"contracted_commit": contracted, "repository_commit": contracted}) is True
    assert predicate({"contracted_commit": contracted, "repository_commit": "b" * 40}) is False
    assert predicate({}) is False
    assert predicate({"contracted_commit": contracted}) is False
    assert predicate({"repository_commit": contracted}) is False
    assert predicate({"contracted_commit": contracted, "repository_commit": ""}) is False
    assert predicate({"contracted_commit": contracted, "repository_commit": None}) is False
    assert predicate({"contracted_commit": None, "repository_commit": contracted}) is False

    # And the state member itself is derived from the envelope rather than trusted: a non-string
    # commit is read as no commit, never compared by identity with a string.
    assert acquisition._commit_of({"commit_sha": contracted}) == contracted
    assert acquisition._commit_of({"commit_sha": 17}) is None
    assert acquisition._commit_of({"records": ()}) is None
    assert acquisition._commit_of(["not", "an", "envelope"]) is None
    assert acquisition._contracted_commit_of({"commit_sha": contracted}) == contracted
    assert acquisition._contracted_commit_of({"commit_sha": 17}) is None
    assert acquisition._contracted_commit_of("not a target report") is None

    no_commit = _acquire_with(
        tmp_path,
        repository_evidence_provider=_stub_seam(
            {
                "records": (_well_formed_record(),),
                "missing_paths": (),
                "read_error": None,
            }
        ),
    )
    _assert_refused_with(no_commit, acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH)
    assert no_commit["repository_commit"] is None
    assert no_commit["contracted_commit"] is not None


def test_an_acquisition_that_returned_no_evidence_refuses(tmp_path: Path) -> None:
    """CR-02's closure, chain position 6, proven in both directions.

    Two seams answering cleanly and returning nothing is not a successful acquisition of zero
    records; it is an acquisition that produced no evidence, and this position is what makes it a
    governed stop. The middle arm is the reason the position has to exist at all, asserted rather
    than argued: over an empty record tuple every later record position answers `True`, having
    examined nothing. Before this position existed those three vacuous answers were the whole of
    the record-level protection in exactly the case where there was nothing to protect.

    The last arm is the other direction -- one record back and the position answers `True` -- so
    the thing being measured is the emptiness and not the substitution.
    """
    result = _drive_nothing_acquired(tmp_path)
    _assert_refused_with(result, acquisition.EVIDENCE_NOTHING_ACQUIRED)

    for later in (
        acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED,
        acquisition.EVIDENCE_RECORD_MALFORMED,
        acquisition.EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE,
        acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE,
    ):
        assert _answer_for(result, later) is True, (
            f"{later} answered False over an empty record tuple; this arm is asserting that it "
            "answers True vacuously, which is why position 6 exists"
        )

    assert result["acquired_classes"] == ()
    assert result["missing_paths"] == (_ABSENT_DECLARED_PATH, _SECOND_ABSENT_DECLARED_PATH), (
        "the acquisition gap must survive the refusal it caused"
    )

    one_record = _acquire_with(
        tmp_path,
        platform_evidence_provider=_stub_seam(_platform_envelope(_well_formed_record())),
    )
    assert one_record["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, one_record["reasons"]
    assert _answer_for(one_record, acquisition.EVIDENCE_NOTHING_ACQUIRED) is True


def test_an_unmarked_evidence_record_refuses_the_acquisition(tmp_path: Path) -> None:
    """**ACQUIRE-03's refusal** (T-24-104), chain position 7, proven in both directions.

    Why this position is early in the chain: the `fixture:` marker is what stops a record ever
    being read as live evidence downstream, and CLAUDE.md § Scope authorises no live evidence
    acquisition in any phase of this milestone. A record that reaches a package unmarked is the one
    failure that cannot be detected later by inspecting the package, because by then the record
    looks exactly like a live observation. It is therefore checked before the structural shape and
    before the cross-record property, both of which a reader can re-derive from the package itself.

    The second half is what makes the code driven by the marker and by nothing else: the identical
    record with `source` restored to its `fixture:`-prefixed value is **not** refused. The two
    records differ in exactly one key, and the schema validation of each is asserted alongside, so
    neither half can be passing for an unrelated reason.
    """
    unmarked = _well_formed_record(source=_UNMARKED_PLATFORM_SOURCE)
    marked = _well_formed_record()
    assert {
        key for key in marked if marked[key] != unmarked.get(key)
    } == {"source"}, "the two halves differ in more than the marker"

    assert not unmarked["source"].startswith(acquisition.FIXTURE_SOURCE_PREFIX)
    assert marked["source"].startswith(acquisition.FIXTURE_SOURCE_PREFIX)

    schema = contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME
    assert contracts.definition_errors(schema, "evidence_record", marked) == []
    assert contracts.definition_errors(schema, "evidence_record", unmarked) != []

    _assert_refused_with(
        _drive_record_not_fixture_marked(tmp_path),
        acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED,
    )

    restored = _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(marked))
    )
    assert restored["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, restored["reasons"]
    assert restored["primary_reason"] is None
    assert marked in restored["records"]


def test_a_malformed_evidence_record_refuses_the_acquisition(tmp_path: Path) -> None:
    """T-24-105, chain position 8, in three shapes: a record missing a required field, a
    sixty-three-character digest, and a digest carrying an uppercase hex digit.

    The missing-field case names its field by membership in `EVIDENCE_RECORD_REQUIRED_FIELDS`
    rather than by retyping a field list, and the whole tuple is swept so no required field is
    accidentally optional -- a field the chain does not actually require would pass a
    one-field-sampled version of this test.
    """
    _assert_refused_with(
        _drive_record_malformed(tmp_path), acquisition.EVIDENCE_RECORD_MALFORMED
    )

    for field in acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS:
        record = _well_formed_record()
        del record[field]
        result = _acquire_with(
            tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(record))
        )
        assert result["state"] == acquisition.ACQUISITION_STATE_REFUSED, field
        assert result["records"] == (), field
        # Dropping `source` also trips the earlier fixture-marker position, so the *governing*
        # reason is that earlier code for that one field. What is asserted for all six is that
        # position 8 reported the malformation -- which is the statement this test is about.
        assert acquisition.EVIDENCE_RECORD_MALFORMED in result["reasons"], (
            field,
            result["reasons"],
        )

    short = _well_formed_record(content_sha256=_SYNTHETIC_DIGEST[:63])
    assert len(short["content_sha256"]) == 63
    _assert_refused_with(
        _acquire_with(
            tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(short))
        ),
        acquisition.EVIDENCE_RECORD_MALFORMED,
    )

    upper = _well_formed_record(content_sha256="A" + _SYNTHETIC_DIGEST[1:])
    assert len(upper["content_sha256"]) == 64
    _assert_refused_with(
        _acquire_with(
            tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(upper))
        ),
        acquisition.EVIDENCE_RECORD_MALFORMED,
    )


def test_an_out_of_scope_evidence_class_refuses_the_acquisition(tmp_path: Path) -> None:
    """WR-01's closure, chain position 9: D24-06's two-class boundary enforced on the **record**
    side, proven in both directions.

    `test_the_four_other_class_controls_have_no_acquisition_attempted` measures the boundary on the
    *profile* side -- which controls are acquired for. Nothing measured the record side, so the
    boundary held by the two providers' good behaviour rather than by this module's enforcement,
    which is the "the design makes it impossible" argument CLAUDE.md § Threat models rejects. The
    consequence was a single report that said `acquisition_attempted: False` for a control while
    carrying a record of that same control's class, attributed to nothing.

    The schema arm is what makes the position necessary rather than redundant: the out-of-scope
    record is **valid** against the frozen `$defs/evidence_record`, whose `evidence_source_class`
    is shape-constrained and not enumerated, so no schema check anywhere can catch this and the
    orchestrator is the only place it can be caught.

    The two records differ in exactly one key, and the in-scope one is acquired, so the class is
    what is being measured. That the new code names no out-of-scope control or class is asserted
    where that statement belongs, over the whole declared tuple, in
    `test_the_four_other_class_controls_have_no_acquisition_attempted`'s last arm.
    """
    assert _OUT_OF_SCOPE_RECORD_CLASS in _OTHER_CLASS_EVIDENCE_CLASSES
    assert _OUT_OF_SCOPE_RECORD_CLASS not in acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES

    out_of_scope = _well_formed_record(evidence_source_class=_OUT_OF_SCOPE_RECORD_CLASS)
    in_scope = _well_formed_record()
    assert {
        key for key in in_scope if in_scope[key] != out_of_scope.get(key)
    } == {"evidence_source_class"}, "the two halves differ in more than the class"

    schema = contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME
    assert contracts.definition_errors(schema, "evidence_record", out_of_scope) == [], (
        "the frozen record shape does not enumerate evidence-source classes, which is why this "
        "chain position is the only thing that can refuse an out-of-scope record"
    )

    refused = _drive_record_class_out_of_scope(tmp_path)
    _assert_refused_with(refused, acquisition.EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE)
    assert acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED not in refused["reasons"]
    assert acquisition.EVIDENCE_RECORD_MALFORMED not in refused["reasons"]

    restored = _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(in_scope))
    )
    assert restored["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, restored["reasons"]
    assert in_scope in restored["records"]


def test_two_records_sharing_an_identifier_refuse_the_acquisition(tmp_path: Path) -> None:
    """T-24-106, chain position 10, proven in both directions. A shared identifier is how one
    record silently displaces another downstream, so the pair is refused; the same pair with
    distinct identifiers is not, which is what makes the identifier the thing being measured."""
    _assert_refused_with(
        _drive_record_id_not_unique(tmp_path), acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE
    )

    first = _well_formed_record()
    second = _well_formed_record(
        evidence_record_id=_SECOND_SYNTHETIC_RECORD_ID,
        source=_SECOND_SYNTHETIC_PLATFORM_SOURCE,
    )
    assert first["evidence_record_id"] != second["evidence_record_id"]
    distinct = _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(first, second))
    )
    assert distinct["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, distinct["reasons"]
    assert distinct["primary_reason"] is None
    identifiers = [record["evidence_record_id"] for record in distinct["records"]]
    assert len(identifiers) == len(set(identifiers))


# The four identifier shapes CR-03 is about. The first three are **unhashable**, which is what
# made `set()` over them raise `TypeError` straight out of the pure orchestrator; the last two are
# hashable but are not strings, and are included so the guard is shown to be about the declared
# type and not only about the crash.
_NON_STRING_RECORD_IDENTIFIERS: Final[tuple[object, ...]] = (
    ["EV-0001"],
    {"evidence_record_id": "EV-0001"},
    {"EV-0001"},
    17,
    None,
)


def test_a_non_string_record_identifier_refuses_rather_than_raising(tmp_path: Path) -> None:
    """CR-03's closure: `_every_record_id_is_unique` is total over the values a seam may return,
    not only over the exceptions it may raise.

    The four `Protocol` seams type an envelope as `dict` and nothing more, so a record field's
    value is an input to the orchestrator rather than an assumption of it. `set()` over an
    unhashable identifier raised `TypeError` out of a module whose own predicate-block header says
    every predicate "returns a bool for any shape of input" and whose entry point says "never a
    raise for a governance-relevant condition". Both claims are now true.

    The governing reason is the **earlier** structural position, which requires the same field to
    be a non-empty string; position 10 reports it as well. That the two agree is the point: the
    refusal is governed by the chain rather than produced incidentally by whichever position
    happened to touch the value first.
    """
    for identifier in _NON_STRING_RECORD_IDENTIFIERS:
        record = _well_formed_record(evidence_record_id=identifier)
        result = _acquire_with(
            tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(record))
        )
        assert isinstance(result, dict), identifier
        _assert_refused_with(result, acquisition.EVIDENCE_RECORD_MALFORMED)
        assert acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE in result["reasons"], (
            identifier,
            result["reasons"],
        )
        assert _answer_for(result, acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE) is False


def _identifier_uniqueness_without_the_string_guard(state: dict) -> bool:
    """`_every_record_id_is_unique` exactly as it stood before the totality fix, kept here and used
    by one leg and nothing else.

    A deliberate copy of superseded code rather than a re-derivation: the leg's whole statement is
    that *this* body raises where the shipped one refuses, so the body has to be the one that
    shipped. It is unreachable from any other test, and the shipped predicate is never compared
    against it -- only its behaviour on one input is.
    """
    identifiers = [
        record.get("evidence_record_id")
        for record in state.get("records", ())
        if isinstance(record, dict)
    ]
    return len(identifiers) == len(set(identifiers))


def test_the_record_identifier_string_guard_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The firing leg for the check above, in the shape the seven code legs use: the same input,
    the shipped predicate rebound through the module's globals to its pre-fix body, and the
    governed refusal replaced by the `TypeError` CR-03 measured against the shipped module.

    A totality guard cannot be legged by neutralising it to `True` -- that would prove nothing
    about a raise -- so this leg substitutes the body the guard replaced and asserts the raise
    escapes, which is the consequence of removing the control.
    """
    record = _well_formed_record(evidence_record_id=["EV-0001"])
    envelope = _stub_seam(_platform_envelope(record))

    governed = _acquire_with(tmp_path, platform_evidence_provider=envelope)
    assert governed["state"] == acquisition.ACQUISITION_STATE_REFUSED

    monkeypatch.setattr(
        acquisition, "_every_record_id_is_unique", _identifier_uniqueness_without_the_string_guard
    )

    with pytest.raises(TypeError) as raised:
        _acquire_with(tmp_path, platform_evidence_provider=envelope)
    assert "unhashable" in str(raised.value), str(raised.value)


def test_a_declared_path_missing_at_the_contracted_commit_is_surfaced(tmp_path: Path) -> None:
    """CR-01's closure, in four directions.

    Plan 24-06's repository seam reports a declared evidence path absent at the contracted commit
    on its own `missing_paths` member, with `read_error` left at `None`, and wrote
    `test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` to prove it
    never drops one. This orchestrator then declared that member in its own `Protocol` contract and
    never read it, so the property the seam proved was lost one function call later: a caller could
    not tell fifteen declared paths read from fifteen declared paths absent.

    1. A reported gap is surfaced, verbatim, on the returned dict.
    2. With the real seam, the key is present and empty -- so it is a measurement of what the seam
       said, not a constant.
    3. The gap survives a refusal. `records` is emptied on refusal because a refused acquisition
       hands no evidence downstream; `missing_paths` carries no evidence and is not emptied,
       because a caller reading a refusal needs the gap at least as much as one reading a success.
    4. A member that is not a string is carried through as its `repr`, never dropped. Dropping an
       entry from the disclosure about dropped paths would be the same defect one level down, and
       the count a caller reads is always the count the seam reported.
    """
    gapped = _acquire_with_repository_envelope(
        tmp_path, missing_paths=(_ABSENT_DECLARED_PATH,)
    )
    assert gapped["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, gapped["reasons"]
    assert gapped["missing_paths"] == (_ABSENT_DECLARED_PATH,)

    clean = acquisition.acquire_repository_evidence(**_seams_with(tmp_path))
    assert clean["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, clean["reasons"]
    assert clean["missing_paths"] == (), clean["missing_paths"]

    first = _well_formed_record()
    second = _well_formed_record(source=_SECOND_SYNTHETIC_PLATFORM_SOURCE)
    refused = _acquire_with_repository_envelope(
        tmp_path,
        missing_paths=(_ABSENT_DECLARED_PATH,),
        platform_evidence_provider=_stub_seam(_platform_envelope(first, second)),
    )
    _assert_refused_with(refused, acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE)
    assert refused["missing_paths"] == (_ABSENT_DECLARED_PATH,)

    odd = _acquire_with_repository_envelope(
        tmp_path, missing_paths=(_ABSENT_DECLARED_PATH, 17)
    )
    assert len(odd["missing_paths"]) == 2, odd["missing_paths"]
    assert odd["missing_paths"] == (_ABSENT_DECLARED_PATH, repr(17))


def _drops_the_missing_paths(_envelope: object) -> tuple[str, ...]:
    """`_missing_paths_of` as the orchestrator behaved before the carry-through: whatever the
    repository seam reported, nothing reaches the caller. Used by one leg and nothing else."""
    return ()


def test_the_missing_path_disclosure_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The firing leg for the disclosure above. With `_missing_paths_of` rebound through the
    module's globals to the pre-fix behaviour, the gap disappears from the returned dict -- and the
    two acquisitions the disclosure exists to distinguish, one with a declared path absent and one
    with none, become **equal reports**. That equality is the defect stated as a measurement, and
    it is asserted rather than described.
    """
    seams = _seams_with(tmp_path)
    commit = _contracted_commit(seams)
    gapped_seam = _stub_seam(
        _repository_envelope(commit_sha=commit, missing_paths=(_ABSENT_DECLARED_PATH,))
    )
    clean_seam = _stub_seam(_repository_envelope(commit_sha=commit))

    def _over(repository_seam) -> dict:
        return acquisition.acquire_repository_evidence(
            **{**seams, "repository_evidence_provider": repository_seam}
        )

    # All three acquisitions run over **one** composition. Each used to build its own fixture
    # repository, whose commits are made with `commit-tree` at test time and therefore differ in
    # every build; with the contracted commit now on the result, two builds could never produce
    # equal reports and the last arm would pass for a reason that has nothing to do with the gap.
    before = _over(gapped_seam)
    assert before["missing_paths"] == (_ABSENT_DECLARED_PATH,)

    monkeypatch.setattr(acquisition, "_missing_paths_of", _drops_the_missing_paths)

    after = _over(gapped_seam)
    assert after["missing_paths"] == ()
    assert after["state"] == before["state"]

    no_gap = _over(clean_seam)
    assert after == no_gap, "the two reports must be indistinguishable once the gap is dropped"


def test_each_declared_acquisition_code_is_individually_reachable(tmp_path: Path) -> None:
    """T-24-102. Every declared code is produced by some condition, and no two conditions produce
    the same one.

    A code no driver can produce reads as a control while enforcing nothing -- the shape CLAUDE.md
    § Threat models exists to catch. The collected set is compared against
    `set(ACQUISITION_REFUSAL_CODES)`, the module's own derived declaration, never against a list
    retyped here: a code added to the chain with no driver fails this test on the next run.
    """
    assert len(_ACQUISITION_CODE_DRIVERS) == len(acquisition.ACQUISITION_REFUSAL_CODES)

    collected: list[str] = []
    for code, driver in _ACQUISITION_CODE_DRIVERS:
        result = driver(tmp_path)
        _assert_refused_with(result, code)
        collected.append(result["primary_reason"])

    assert len(collected) == len(set(collected)), f"two drivers returned the same code: {collected}"
    assert set(collected) == set(acquisition.ACQUISITION_REFUSAL_CODES), {
        "undriven": sorted(set(acquisition.ACQUISITION_REFUSAL_CODES) - set(collected)),
        "undeclared": sorted(set(collected) - set(acquisition.ACQUISITION_REFUSAL_CODES)),
    }


# ---------------------------------------------------------------------------------------------
# Plan 24-08 Task 2 -- a load-bearing leg for every acquisition code, and for the chain itself
# ---------------------------------------------------------------------------------------------
#
# A control with no leg that fires when it is removed is a comment. Each leg below runs its own
# code's Task 1 driver twice: once against the shipped chain, where the refusal must appear, and
# once with that one predicate rebound through the module's globals, where it must disappear and
# be replaced by a **named** follow-on answer. Naming the answer is what stops a leg passing
# because some unrelated failure moved the result: mere inequality would be satisfied by any
# change at all, including a change the rebinding did not cause.
#
# The rebinding works because `acquire_repository_evidence` resolves each predicate through
# `namespace = globals()` at call time rather than closing over it at import time -- the property
# `src/hayes_verify/demo1a_profile_approval_gate.py` states first, and the reason a default
# argument is never used for a value a test must rebind.


def _neutralised(_state: dict) -> bool:
    """The neutral predicate form every leg rebinds its own check to: answers `True` for any
    state, so that one chain position can no longer refuse anything. A named function rather than
    a lambda, so a traceback names what was substituted."""
    return True


def _answer_for(result: dict, code: str) -> bool:
    """The boolean answer the returned `checks` collection records for `code`."""
    answers = [entry["answer"] for entry in result["checks"] if entry["code"] == code]
    assert len(answers) == 1, f"{code} has {len(answers)} entries in checks, expected exactly one"
    return answers[0]


def _assert_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    *,
    code: str,
    predicate_name: str,
    driver,
    follow_on_state: str,
    follow_on_reason: str | None,
) -> None:
    """The shared body of the seven legs below: refusal present, predicate neutralised, refusal
    gone and replaced by the named follow-on answer.

    The `(code, predicate_name)` pair is asserted to be a real member of `_ACQUISITION_CHECKS`
    first, so a leg that named a predicate the chain no longer walks fails loudly here instead of
    quietly rebinding an unused module global and reporting success.
    """
    assert (code, predicate_name) in acquisition._ACQUISITION_CHECKS, (code, predicate_name)

    before = driver(tmp_path)
    _assert_refused_with(before, code)
    assert _answer_for(before, code) is False

    monkeypatch.setattr(acquisition, predicate_name, _neutralised)

    after = driver(tmp_path)
    assert after["state"] == follow_on_state, after["reasons"]
    assert after["primary_reason"] == follow_on_reason, after["reasons"]
    assert after["reasons"] == (() if follow_on_reason is None else (follow_on_reason,)), (
        after["reasons"]
    )
    assert _answer_for(after, code) is True


def test_the_evidence_target_not_resolved_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-103, chain position 1. With `_target_resolved` neutralised, a target reporting its own
    refusal no longer stops the acquisition: the named follow-on answer is a full acquisition."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_TARGET_NOT_RESOLVED,
        predicate_name="_target_resolved",
        driver=_drive_target_not_resolved,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_profile_unusable_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-103, chain position 2. With `_profile_usable` neutralised, a dict carrying no
    `controls` key is accepted as a profile and the acquisition proceeds."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_PROFILE_UNUSABLE,
        predicate_name="_profile_usable",
        driver=_drive_profile_unusable,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_repository_provider_unavailable_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-103, chain position 3. With `_repository_provider_answered` neutralised, this
    position's own code disappears from the refusal and its recorded answer flips to `True`, which
    is what makes the position load-bearing.

    **The named follow-on changed when D24-10's position 5 was added, and the reason is worth
    stating.** Until then, neutralising this position produced a silently empty repository-evidence
    half reported as `ACQUIRED` -- the failure this position exists to prevent. It now produces a
    second governed stop instead, `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, because a seam that never
    answered also reports no commit, and position 5 is fail-closed on every shape it cannot
    compare. The silent-success outcome is therefore no longer reachable by removing this position
    alone, which is a strengthening rather than a weakening: the leg still proves this position
    refuses on its own, and the follow-on is named rather than merely different, so a leg passing
    because some unrelated failure moved the result remains impossible.
    """
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE,
        predicate_name="_repository_provider_answered",
        driver=_drive_repository_provider_unavailable,
        follow_on_state=acquisition.ACQUISITION_STATE_REFUSED,
        follow_on_reason=acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH,
    )


def test_the_evidence_platform_provider_unavailable_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-103, chain position 4 -- the same statement about the other seam."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE,
        predicate_name="_platform_provider_answered",
        driver=_drive_platform_provider_unavailable,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_repository_commit_mismatch_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """**D24-10's firing leg**, chain position 5. With `_repository_commit_matches_the_contract`
    neutralised, a real repository seam bound to the fixture repository's root commit, composed
    against a target contract naming its head commit, is reported `ACQUIRED` with no reason at all
    -- and hands downstream genuine, schema-valid, `fixture:`-marked records that are evidence
    about a commit nobody contracted for.

    That follow-on is not hypothetical: it is the measured behaviour of the shipped module before
    this position existed, reproduced here by removing the one thing that changed. A Phase 25
    evaluator reading those records could not tell them from correct ones, because the frozen
    `$defs/evidence_record` carries no commit and D24-10 deliberately did not amend it.
    """
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_REPOSITORY_COMMIT_MISMATCH,
        predicate_name="_repository_commit_matches_the_contract",
        driver=_drive_repository_commit_mismatch,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_nothing_acquired_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """CR-02's leg, chain position 6. With `_at_least_one_record_was_acquired` neutralised, two
    seams that answered cleanly and returned nothing at all are reported `ACQUIRED`, with every
    later record position answering `True` over the empty tuple and no reason recorded. That is
    exactly the measured behaviour of the shipped module before this position existed: an
    acquisition holding no evidence, reported as a success."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_NOTHING_ACQUIRED,
        predicate_name="_at_least_one_record_was_acquired",
        driver=_drive_nothing_acquired,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_record_not_fixture_marked_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-104's leg, chain position 7 -- **ACQUIRE-03's own control.** With
    `_every_record_is_fixture_marked` neutralised, the record whose source reads
    `live:platform/response` is acquired and handed downstream, where nothing later in the
    pipeline distinguishes it from a live observation. That is the whole reason the marker check
    exists, and this leg is the proof that removing it has that consequence."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED,
        predicate_name="_every_record_is_fixture_marked",
        driver=_drive_record_not_fixture_marked,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_record_malformed_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-105's leg, chain position 8. With `_every_record_is_well_formed` neutralised, a record
    missing `recorded_at_utc` is acquired despite being invalid against the frozen
    `$defs/evidence_record`."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_RECORD_MALFORMED,
        predicate_name="_every_record_is_well_formed",
        driver=_drive_record_malformed,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_record_class_out_of_scope_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """WR-01's leg, chain position 9. With `_every_record_class_is_in_scope` neutralised, a record
    whose evidence-source class is outside D24-06's two acquisition classes is acquired and handed
    downstream -- and the same report goes on saying `acquisition_attempted: False` for the control
    of that class, because the profile-side partition is a different computation. One report, two
    contradictory statements, which is what this position exists to prevent."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE,
        predicate_name="_every_record_class_is_in_scope",
        driver=_drive_record_class_out_of_scope,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_evidence_record_id_not_unique_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-106's leg, chain position 10. With `_every_record_id_is_unique` neutralised, two
    records sharing an identifier are both acquired, and one will displace the other wherever
    downstream keys on that identifier."""
    _assert_check_is_load_bearing(
        monkeypatch,
        tmp_path,
        code=acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE,
        predicate_name="_every_record_id_is_unique",
        driver=_drive_record_id_not_unique,
        follow_on_state=acquisition.ACQUISITION_STATE_ACQUIRED,
        follow_on_reason=None,
    )


def test_the_declared_acquisition_chain_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """T-24-103's second half: the chain tuple itself is read at call time, not frozen at import.

    `_ACQUISITION_CHECKS` is rebound to a single pair naming only the last position. A driver that
    would otherwise return the chain's **first** code then acquires, because the position that
    would have refused it is no longer walked; and the one surviving position still refuses its own
    driver, so the rebinding is proved to have installed a working chain rather than an empty one.
    Both halves are needed: an emptied tuple would satisfy the first assertion alone.

    This is what keeps `ACQUISITION_REFUSAL_CODES`'s derivation from being decorative -- a
    declaration derived from a tuple nothing reads at call time would describe an order the code
    does not actually walk.
    """
    last_pair = acquisition._ACQUISITION_CHECKS[-1]
    assert last_pair == (
        acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE,
        "_every_record_id_is_unique",
    )
    monkeypatch.setattr(acquisition, "_ACQUISITION_CHECKS", (last_pair,))

    early = _drive_target_not_resolved(tmp_path)
    assert tuple(entry["code"] for entry in early["checks"]) == (last_pair[0],)
    assert early["state"] == acquisition.ACQUISITION_STATE_ACQUIRED, early["reasons"]
    assert early["primary_reason"] is None
    assert early["reasons"] == ()

    surviving = _drive_record_id_not_unique(tmp_path)
    assert tuple(entry["code"] for entry in surviving["checks"]) == (last_pair[0],)
    _assert_refused_with(surviving, acquisition.EVIDENCE_RECORD_ID_NOT_UNIQUE)


def test_the_reason_list_and_the_primary_reason_agree(tmp_path: Path) -> None:
    """T-24-107. One record that is both unmarked and malformed trips two chain positions at once.

    `primary_reason` must be the **earlier** code in chain order, `reasons` must carry both in
    chain order, and `primary_reason` must be `reasons[0]`. A diagnosis list that disagreed with
    the governing reason is how a refusal record becomes unreadable downstream: a reader sorting or
    de-duplicating `reasons` would report a different cause from the one the acquisition acted on.
    """
    both = _well_formed_record(
        source=_UNMARKED_PLATFORM_SOURCE, content_sha256=_SYNTHETIC_DIGEST[:63]
    )
    result = _acquire_with(
        tmp_path, platform_evidence_provider=_stub_seam(_platform_envelope(both))
    )

    marker = acquisition.EVIDENCE_RECORD_NOT_FIXTURE_MARKED
    malformed = acquisition.EVIDENCE_RECORD_MALFORMED
    declared = acquisition.ACQUISITION_REFUSAL_CODES
    assert declared.index(marker) < declared.index(malformed)

    _assert_refused_with(result, marker)
    assert result["reasons"] == (marker, malformed), result["reasons"]
    assert result["primary_reason"] == result["reasons"][0]

    positions = [declared.index(code) for code in result["reasons"]]
    assert positions == sorted(positions), (result["reasons"], positions)


def test_every_check_entry_records_its_predicate_answer(tmp_path: Path) -> None:
    """T-24-107's other half. The returned `checks` collection holds one entry per pair in
    `_ACQUISITION_CHECKS`, in the same order, each naming its code and its predicate and carrying
    a real boolean answer -- so a refusal record says what every position answered, not only which
    one governed. Asserted over an acquired result and a refused one, because a `checks` list built
    only on the refusal path would satisfy a refusal-only version of this test.
    """
    for result in (
        acquisition.acquire_repository_evidence(**_seams_with(tmp_path)),
        _drive_record_id_not_unique(tmp_path),
    ):
        checks = result["checks"]
        assert len(checks) == len(acquisition._ACQUISITION_CHECKS)
        assert tuple(entry["code"] for entry in checks) == acquisition.ACQUISITION_REFUSAL_CODES
        assert tuple(entry["predicate"] for entry in checks) == tuple(
            predicate for _code, predicate in acquisition._ACQUISITION_CHECKS
        )
        for entry in checks:
            assert set(entry) == {"code", "predicate", "answer"}, sorted(entry)
            assert isinstance(entry["answer"], bool), entry
        refused = result["state"] == acquisition.ACQUISITION_STATE_REFUSED
        assert any(entry["answer"] is False for entry in checks) is refused
