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
import types
from pathlib import Path
from typing import Final, Protocol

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
    "EVIDENCE_RECORD_NOT_FIXTURE_MARKED",
    "EVIDENCE_RECORD_MALFORMED",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE",
)


def test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain() -> None:
    """T-24-96 (IN-01): the declared code tuple is the enforced chain's own order, derived by
    comprehension rather than retyped, so the two cannot drift. Every code's value equals its own
    name, and every named predicate resolves to a callable on the module."""
    assert acquisition.ACQUISITION_REFUSAL_CODES == tuple(
        code for code, _predicate in acquisition._ACQUISITION_CHECKS
    )
    assert acquisition.ACQUISITION_REFUSAL_CODES == _EXPECTED_ACQUISITION_CODES
    assert len(set(acquisition.ACQUISITION_REFUSAL_CODES)) == 7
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


def _real_seams(tmp_path: Path) -> dict:
    """The four zero-argument callables `acquire_repository_evidence` declares, each closing over a
    real capability holder rather than a stub.

    Every one takes no argument at all, so the orchestrator's own contract is exercised as
    declared: the fixture repository, the contracted commit, the declared evidence paths, the
    fixture directory and the Phase 23 gate's arguments are all bound here, on this side of the
    seam, and none of them crosses into the pure module.

    Returned under the entry point's own keyword names, so a caller writes
    `acquire_repository_evidence(**_real_seams(tmp_path))` and cannot mis-wire a seam.
    """
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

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
        commit_sha=shas[-1],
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
    this gate **together with** the zero-argument seam contract, whose enforcing check is
    `tests/test_demo1a_evidence_acquisition.py::test_every_acquisition_seam_call_signature_is_zero_argument`
    -- named here so a reader can find the other half.
    """
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
    assert_pure(_ACQUISITION_SOURCE_PATH, _ACQUISITION_MODULE_NAME)

    tops, dynamic = import_closure(_ACQUISITION_SOURCE_PATH, _ACQUISITION_MODULE_NAME)
    assert tops == {"__future__", "typing"}, sorted(tops)
    assert dynamic == [], dynamic


def test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half() -> None:
    """The enforcing check for the gate above's own docstring, following
    `tests/test_aa4_real_evidence_purity.py::test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`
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
