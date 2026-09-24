"""EVALUATE-02/03: `demo1a_control_evaluators`'s own test file (D25-01, D25-06, D25-07).

The evaluator module under test is the phase's one genuinely new piece of domain logic: the
evidence-quality judgement, and the frozen Phase 21 `control_result` it emits. Per D25-04's narrow
import boundary (OQ1), this module imports `demo1a_contracts` freely -- the production module never
can -- and proves by membership that the production module's pinned local constants agree with the
contracts vocabulary.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_evaluators.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
import test_demo1a_profile_boundaries as boundaries
from test_aa4_launcher_purity import FIRST_PARTY, _targets, import_closure
from test_demo1a_control_collectors import (
    PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST,
    _direct_first_party_imports,
)
from test_demo1a_evidence_acquisition import _approved_profile
from test_demo1a_reconciliation import _PHASE_FIFTEEN_TOKENS

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_control_evaluators as evaluators
from hayes_verify import demo1a_profile_approval_gate as gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_EVALUATOR_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_control_evaluators"
_EVALUATOR_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_control_evaluators.py"
)

# OQ1's narrow set, identical to the collectors' -- the single first-party import Phase 25's
# evaluators module may hold.
EVALUATOR_EXPECTED_FIRST_PARTY_IMPORTS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_evidence_acquisition"}
)

EVALUATOR_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "hayes_verify"}
)

_NETWORK_CAPABLE_MODULES: Final[frozenset[str]] = frozenset(
    {
        "socket",
        "ssl",
        "http",
        "urllib",
        "urllib3",
        "requests",
        "httpx",
        "ftplib",
        "smtplib",
        "asyncio",
        "subprocess",
    }
)

# The evaluators must never import the collectors module or any provider -- they receive the
# collectors' output as data (D25-04). Widened to nine by plan 26-05/T-26-45 to name the two
# filesystem-capable modules phase 26 wrote: an evaluator importing either would reach real file
# I/O the pure evaluation layer must never hold.
_FORBIDDEN_MODULES: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_control_collectors",
        "hayes_verify.demo1a_repository_evidence_provider",
        "hayes_verify.demo1a_platform_evidence_provider",
        "hayes_verify.demo1a_target_resolution",
        "hayes_verify.demo1a_profile_approval_gate",
        "hayes_verify.demo1a_applicability_resolution",
        "hayes_verify.demo1a_git_reader",
        "hayes_verify.demo1a_assessment_package_writer",
        "hayes_verify.demo1a_run_entrypoint",
    }
)


def _forbidden_imports(source: str, module_name: str = _EVALUATOR_MODULE_NAME) -> set[str]:
    tree = ast.parse(source)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            targets.update(_targets(node, module_name))
    return targets & _FORBIDDEN_MODULES


def _assert_evaluator_import_set(path: Path, module_name: str) -> None:
    """The three things the evaluator's import set must be true together, in
    `test_demo1a_control_collectors._assert_collector_import_set`'s own shape."""
    source = path.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, module_name)
    assert direct == EVALUATOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    assert direct <= PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST, sorted(
        direct - PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST
    )
    tops, dynamic = import_closure(path, module_name)
    assert tops <= EVALUATOR_ALLOWED_IMPORTS, tops - EVALUATOR_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_evaluator_direct_first_party_imports_are_the_declared_seams() -> None:
    """T-25-21/T-25-22: the evaluator's only direct first-party import is the acquisition seam."""
    source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, _EVALUATOR_MODULE_NAME)
    assert direct == EVALUATOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)


def test_the_evaluator_import_closure_is_the_measured_set() -> None:
    """T-25-21: the transitive proof, over `import_closure` -- tops equal the allowed set by
    equality, not containment, and the dynamic call sites are exactly empty (OQ1): no
    filesystem-capable site is reachable from this module at all."""
    tops, dynamic = import_closure(_EVALUATOR_SOURCE_PATH, _EVALUATOR_MODULE_NAME)
    assert tops == EVALUATOR_ALLOWED_IMPORTS, tops
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_evaluator_import_set_check_fires_on_a_planted_stray_import(tmp_path: Path) -> None:
    """Non-vacuity leg, and D25-04's RED-first requirement: a planted stray import of
    `demo1a_git_reader`, appended to a copy of the real module source, is reported by the identical
    `_assert_evaluator_import_set` computation.

    The appended line is built from string fragments at call time, so this file's own source never
    carries the planted import as a real one, and the planted copy lives only in `tmp_path`.
    """
    planted_target = "hayes_verify." + "demo1a_git_reader"
    planted = tmp_path / "demo1a_control_evaluators.py"
    planted.write_text(
        _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
        + "\n"
        + "im" + "port " + planted_target + " as _p\n",
        encoding="utf-8",
    )

    with pytest.raises(AssertionError, match="demo1a_git_reader"):
        _assert_evaluator_import_set(planted, "planted.demo1a_control_evaluators")


def test_the_evaluators_do_not_import_the_collectors_or_any_provider() -> None:
    """T-25-22: an AST scan of nine forbidden modules under any alias -- the evaluators receive
    the collectors' output as data (D25-04). Widened from seven to nine by plan 26-05/T-26-45 to
    name the writer and the entry point (T-26-53)."""
    source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
    assert _forbidden_imports(source) == set()
    assert len(_FORBIDDEN_MODULES) == 9


def test_the_evaluators_do_not_import_the_contracts_module() -> None:
    """T-25-21: an `ast` scan asserting no `Import`/`ImportFrom` node names `demo1a_contracts`
    under any alias, and that the identifier appears in no attribute access or bare name either.
    This states the narrow OQ1 rule directly: the vocabulary is agreed from the test side, never
    reached from the production side."""
    source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert "demo1a_contracts" not in alias.name
        elif isinstance(node, ast.ImportFrom):
            assert "demo1a_contracts" not in (node.module or "")
            for alias in node.names:
                assert "demo1a_contracts" not in alias.name
        elif isinstance(node, ast.Attribute):
            assert node.attr != "demo1a_contracts"
        elif isinstance(node, ast.Name):
            assert node.id != "demo1a_contracts"


def test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary() -> None:
    """T-25-21A: a table of (constant, must-be-in, must-not-be-in) rows -- one row today
    (`STOP_OUTCOME`); plan 25-03 widens this same test to the run-status and resolved-outcome
    constants it adds (T-25-42)."""
    rows: tuple[tuple[str, frozenset[str], frozenset[str]], ...] = (
        (evaluators.STOP_OUTCOME, contracts.UNRESOLVED_OUTCOMES, contracts.RESOLVED_OUTCOMES),
    )
    for value, must_be_in, must_not_be_in in rows:
        assert value in contracts.CONTROL_OUTCOMES
        assert value in must_be_in
        assert value not in must_not_be_in

    run_statuses = {
        evaluators.NO_CONTROL_RESOLVED,
        evaluators.ALL_SCOPED_CONTROLS_RESOLVED,
        evaluators.SOME_SCOPED_CONTROLS_UNRESOLVED,
    }
    assert run_statuses == set(contracts.RUN_STATUSES)
    assert set(evaluators.RESOLVED_OUTCOME_TOKENS) == set(contracts.RESOLVED_OUTCOMES)


def test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback() -> None:
    """T-25-25: for each of the 21 approved-profile controls and every member of
    `gate.AUTHORITY_ABSENT_REASONS`, `gate.outcome_when_authority_absent` equals `STOP_OUTCOME`;
    for every member of `gate.AUTHORITY_PRESENT_REASONS` it is `None`. Also asserts, with `ast`,
    that the set of non-docstring string constants in the module source that are members of
    `contracts.CONTROL_OUTCOMES` equals `{STOP_OUTCOME}` plus `RESOLVED_OUTCOME_TOKENS` (plan
    25-03 widens the sanctioned set: `RESOLVED_OUTCOME_TOKENS` is D21-04's resolved-outcome
    vocabulary spelled here rather than imported, OQ1, so `PASS`/`FAIL`/`NOT_APPLICABLE` are now
    legitimate literals too, derived nowhere else). This is what earns the `_ROUTING_ALLOWLIST`
    entry in `tests/test_demo1a_profile_boundaries.py`."""
    profile = _approved_profile()
    assert len(profile["controls"]) == 21
    for control in profile["controls"]:
        for reason in gate.AUTHORITY_ABSENT_REASONS:
            assert gate.outcome_when_authority_absent(control, reason) == evaluators.STOP_OUTCOME
        for reason in gate.AUTHORITY_PRESENT_REASONS:
            assert gate.outcome_when_authority_absent(control, reason) is None

    source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source)
    docstrings = boundaries._docstring_nodes(tree)
    outcomes = set(contracts.CONTROL_OUTCOMES)
    literal_outcomes = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and node.value in outcomes
        and id(node) not in docstrings
    }
    assert literal_outcomes == {evaluators.STOP_OUTCOME} | set(evaluators.RESOLVED_OUTCOME_TOKENS)


def _top_level_evaluator_function_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("evaluator_ems_ctrl_")
    }


def test_every_profiled_evaluator_id_has_exactly_one_evaluator_function() -> None:
    """T-25-06: the top-level `evaluator_ems_ctrl_*` functions equal the names derived from the
    approved profile's `evaluator_id` values."""
    profile = _approved_profile()
    expected = {
        evaluators._evaluator_function_name(control["evaluator_id"])
        for control in profile["controls"]
    }
    assert None not in expected
    found = _top_level_evaluator_function_names(_EVALUATOR_SOURCE_PATH)
    assert found == expected
    assert len(found) == 21


# ---------------------------------------------------------------------------------------------
# Fixture bundles (the collectors' own output shape)
# ---------------------------------------------------------------------------------------------

_CONTROL_ID: Final[str] = "EMS-CTRL-009"
_COLLECTOR_ID: Final[str] = "hayes.collector.ems_ctrl_009"
_EVALUATOR_ID: Final[str] = "hayes.evaluator.ems_ctrl_009"
_EVIDENCE_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-22T00:00:00Z"


def _record(**overrides: object) -> dict:
    record = {
        "evidence_record_id": "EV-0001",
        "evidence_source_class": _EVIDENCE_CLASS,
        "source": "fixture:repository/synthetic",
        "acquisition_method": "DEMO1A_SYNTHETIC_RECORDED_RESPONSE",
        "recorded_at_utc": _FIXED_RECORDED_AT_UTC,
        "content_sha256": "a" * 64,
    }
    record.update(overrides)
    return record


def _bundle(**overrides: object) -> dict:
    """The collectors' own bundle shape (`demo1a_control_collectors._class_evidence_bundle`),
    all-clear by default: two consistent, well-formed records of the declared class."""
    bundle = {
        "control_id": _CONTROL_ID,
        "collector_id": _COLLECTOR_ID,
        "evaluator_id": _EVALUATOR_ID,
        "profile_entry": {"control_id": _CONTROL_ID, "control_version": "1.0.0"},
        "evidence_source_class": _EVIDENCE_CLASS,
        "acquisition_attempted": True,
        "records": (_record(), _record(evidence_record_id="EV-0002")),
        "missing_paths": (),
        "acquisition_state": "ACQUIRED",
        "acquisition_primary_reason": None,
        "binding_problem": None,
    }
    bundle.update(overrides)
    return bundle


def test_an_all_clear_bundle_yields_the_undeclared_criterion_stop() -> None:
    """T-25-34: a bundle carrying an in-scope class and `EVIDENCE_MINIMUM_RECORD_COUNT` mutually
    consistent records yields outcome `STOP_OUTCOME` with condition codes exactly
    `[EVALUATION_CRITERION_UNDECLARED]`."""
    result = evaluators.evaluate_control_evidence(_bundle())
    assert result["input_problem"] is None
    control_result = result["control_result"]
    assert control_result["outcome"] == evaluators.STOP_OUTCOME
    assert control_result["rationale"]["condition_codes"] == [
        evaluators.EVALUATION_CRITERION_UNDECLARED
    ]


def _all_evidence_fixtures() -> tuple[dict, ...]:
    """Every fixture this module's own `_defective_`-prefixed evidence-*bundle* cases plus the
    all-clear case produce -- grows as later tasks add cases.

    Excludes `_defective_applicability_*` (plan 25-03, Task 1): those are a distinct namespace,
    applicability *records*, not evidence bundles -- one is not even a mapping and one is a
    sequence of two records, not a single fixture. Driving them through
    `evaluate_control_evidence` as if they were bundles is exercised directly by
    `test_no_governed_outcome_raises_uncaught` (proving totality, never raising); it is not this
    helper's job, and one of them (a well-shaped `control_id` with no `collector_id`/`evaluator_id`)
    would otherwise produce a schema-invalid `control_result` here, because it is not the bundle
    shape this schema-validation sweep assumes."""
    fixtures: list[dict] = [_bundle()]
    namespace = globals()
    for name in sorted(namespace):
        if (
            name.startswith("_defective_")
            and not name.startswith("_defective_applicability_")
            and callable(namespace[name])
        ):
            fixtures.append(namespace[name]())
    return tuple(fixtures)


def test_every_evidence_result_validates_against_the_frozen_control_result_schema() -> None:
    """T-25-23: over every fixture `_all_evidence_fixtures()` returns, each emitted
    `control_result` validates against `$defs/control_result`, and each emitted
    `unresolved_condition` validates against `$defs/condition`."""
    for fixture in _all_evidence_fixtures():
        result = evaluators.evaluate_control_evidence(fixture)
        if result["control_result"] is None:
            assert result["input_problem"] is not None
            continue
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "control_result", result["control_result"]
        )
        assert errors == [], (fixture, errors)
        condition_errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "condition", result["unresolved_condition"]
        )
        assert condition_errors == [], (fixture, condition_errors)


# ---------------------------------------------------------------------------------------------
# Task 2 -- the four conditions and their precedence, five RED observations, the no-raise proof
# ---------------------------------------------------------------------------------------------


def _defective_evidence_missing() -> dict:
    return _bundle(records=())


def _defective_evidence_missing_path() -> dict:
    return _bundle(missing_paths=("path/declared/but/absent.json",))


def _defective_evidence_conflicting() -> dict:
    return _bundle(
        records=(
            _record(
                evidence_record_id="EV-0001",
                source="fixture:repository/one",
                content_sha256="a" * 64,
            ),
            _record(
                evidence_record_id="EV-0002",
                source="fixture:repository/one",
                content_sha256="b" * 64,
            ),
        )
    )


def _defective_evidence_insufficient() -> dict:
    return _bundle(records=(_record(),))


def _defective_evidence_unsupported() -> dict:
    return _bundle(
        evidence_source_class="EMS_SERVICE_EVIDENCE", acquisition_attempted=False, records=()
    )


def _defective_precedence_unsupported_over_missing() -> dict:
    """A bundle exhibiting both an out-of-scope class and zero records: `EVIDENCE_UNSUPPORTED`
    must outrank `EVIDENCE_MISSING`."""
    return _bundle(
        evidence_source_class="EMS_ORGANIZATIONAL_EVIDENCE", acquisition_attempted=False, records=()
    )


def _defective_precedence_conflicting_over_insufficient() -> dict:
    """A single record of the wrong class: below the minimum count (insufficient), but the class
    mismatch must outrank it as conflicting."""
    return _bundle(records=(_record(evidence_source_class="EMS_PLATFORM_EVIDENCE"),))


def _defective_bundle_not_a_mapping() -> object:
    return ["not", "a", "mapping"]


def _defective_records_not_a_sequence() -> dict:
    return _bundle(records={"not": "a sequence"})


def _defective_record_id_unhashable() -> dict:
    return _bundle(records=(_record(evidence_record_id=["unhashable"]),))


def _defective_profile_entry_absent() -> dict:
    return _bundle(profile_entry=None)


def _defective_control_id_malformed() -> dict:
    return _bundle(control_id="not-a-control-id")


def test_zero_records_yield_evidence_missing() -> None:
    result = evaluators.evaluate_control_evidence(_defective_evidence_missing())
    assert result["control_result"]["rationale"]["condition_codes"] == [evaluators.EVIDENCE_MISSING]


def test_a_declared_path_absent_yields_evidence_missing_with_the_path_in_detail() -> None:
    bundle = _defective_evidence_missing_path()
    result = evaluators.evaluate_control_evidence(bundle)
    assert result["control_result"]["rationale"]["condition_codes"] == [evaluators.EVIDENCE_MISSING]
    assert bundle["missing_paths"][0] in result["unresolved_condition"]["detail"]


def test_disagreeing_records_yield_evidence_conflicting() -> None:
    result = evaluators.evaluate_control_evidence(_defective_evidence_conflicting())
    assert result["control_result"]["rationale"]["condition_codes"] == [
        evaluators.EVIDENCE_CONFLICTING
    ]


def test_records_below_the_minimum_yield_evidence_insufficient() -> None:
    result = evaluators.evaluate_control_evidence(_defective_evidence_insufficient())
    assert result["control_result"]["rationale"]["condition_codes"] == [
        evaluators.EVIDENCE_INSUFFICIENT
    ]


def test_a_class_without_a_provider_yields_evidence_unsupported() -> None:
    result = evaluators.evaluate_control_evidence(_defective_evidence_unsupported())
    assert result["control_result"]["rationale"]["condition_codes"] == [
        evaluators.EVIDENCE_UNSUPPORTED
    ]


def test_unsupported_outranks_missing() -> None:
    result = evaluators.evaluate_control_evidence(_defective_precedence_unsupported_over_missing())
    assert result["control_result"]["rationale"]["condition_codes"] == [
        evaluators.EVIDENCE_UNSUPPORTED
    ]


def test_conflicting_outranks_insufficient() -> None:
    fixture = _defective_precedence_conflicting_over_insufficient()
    result = evaluators.evaluate_control_evidence(fixture)
    assert result["control_result"]["rationale"]["condition_codes"] == [
        evaluators.EVIDENCE_CONFLICTING
    ]


def test_the_evidence_quality_codes_are_declared_in_ruled_precedence() -> None:
    """D25-01: the declared order is the enforced order, derived rather than restated."""
    assert evaluators.EVIDENCE_QUALITY_CODES == (
        evaluators.EVIDENCE_UNSUPPORTED,
        evaluators.EVIDENCE_MISSING,
        evaluators.EVIDENCE_CONFLICTING,
        evaluators.EVIDENCE_INSUFFICIENT,
    )
    assert evaluators.EVIDENCE_QUALITY_CODES == tuple(
        code for code, _predicate in evaluators._EVIDENCE_QUALITY_CHECKS
    )


def test_the_insufficient_minimum_is_pinned_and_bounded() -> None:
    """OQ2's both-sides requirement: the minimum is `2`; one record is insufficient; two
    consistent records are neither insufficient nor missing; zero records is missing, never
    insufficient."""
    assert evaluators.EVIDENCE_MINIMUM_RECORD_COUNT == 2

    one = evaluators.evaluate_control_evidence(_bundle(records=(_record(),)))
    one_codes = one["control_result"]["rationale"]["condition_codes"]
    assert one_codes == [evaluators.EVIDENCE_INSUFFICIENT]

    two = evaluators.evaluate_control_evidence(_bundle())
    two_codes = two["control_result"]["rationale"]["condition_codes"]
    assert evaluators.EVIDENCE_INSUFFICIENT not in two_codes
    assert two_codes == [evaluators.EVALUATION_CRITERION_UNDECLARED]

    zero = evaluators.evaluate_control_evidence(_bundle(records=()))
    zero_codes = zero["control_result"]["rationale"]["condition_codes"]
    assert zero_codes == [evaluators.EVIDENCE_MISSING]
    assert evaluators.EVIDENCE_INSUFFICIENT not in zero_codes


def test_every_evidence_quality_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """For each of the four predicates in turn, monkeypatch the module global to a callable
    returning `False` and assert that its own fixture no longer produces its code. Because the
    chain resolves predicates through `globals()`, the rebinding is observed."""
    cases: tuple[tuple[str, str, object], ...] = (
        (
            "_unsupported_evidence",
            evaluators.EVIDENCE_UNSUPPORTED,
            _defective_evidence_unsupported(),
        ),
        ("_missing_evidence", evaluators.EVIDENCE_MISSING, _defective_evidence_missing()),
        (
            "_conflicting_evidence",
            evaluators.EVIDENCE_CONFLICTING,
            _defective_evidence_conflicting(),
        ),
        (
            "_insufficient_evidence",
            evaluators.EVIDENCE_INSUFFICIENT,
            _defective_evidence_insufficient(),
        ),
    )
    for predicate_name, code, fixture in cases:
        monkeypatch.setattr(evaluators, predicate_name, lambda _bundle: False)
        result = evaluators.evaluate_control_evidence(fixture)
        assert code not in result["control_result"]["rationale"]["condition_codes"]
        monkeypatch.undo()


def _defective_applicability_record_not_a_mapping() -> object:
    return ["not", "a", "mapping"]


def _defective_applicability_code_absent() -> dict:
    return {
        "control_id": _CONTROL_ID,
        "applicability": "APPLICABILITY_UNRESOLVED",
        "code": None,
        "applicability_rule_citations": [],
    }


def _defective_applicability_citations_malformed() -> dict:
    return {
        "control_id": _CONTROL_ID,
        "applicability": "APPLICABILITY_UNRESOLVED",
        "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
        "applicability_rule_citations": ({"ems_commit": "a" * 40},),
    }


def _defective_applicability_duplicate_control_id() -> tuple[dict, ...]:
    """Not a single record like the three above: an applicability-record *sequence* holding two
    records that carry the same `control_id`, driven only through `evaluate_every_control` -- the
    only entry point that matches records to bundles and so the only one that can observe a
    duplicate id."""
    base = {
        "control_id": _CONTROL_ID,
        "applicability": "APPLICABILITY_UNRESOLVED",
        "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
        "applicability_rule_citations": [],
    }
    return (dict(base), dict(base))


_PINNED_DEFECTIVE_CASE_COUNT: Final[int] = 16


def test_no_governed_outcome_raises_uncaught() -> None:
    """D25-06's named check: discovers every module-level `_defective_`-prefixed callable in this
    test module by name prefix, asserts the count equals a pinned literal so a deleted case is
    noticed, drives each through `evaluate_control_evidence` and `evaluate_control` -- except the
    duplicate-applicability-record case, which is driven through `evaluate_every_control` instead,
    the only entry point that can observe a duplicate id (plan 25-03) -- and asserts each returns a
    mapping never carrying anything but the declared keys, and never raises. Also asserts that no
    `_defective_` name appears in the evaluators module source and that no name in
    `CONTROL_BINDINGS` resolves to one."""
    namespace = globals()
    defective_names = sorted(
        name for name in namespace if name.startswith("_defective_") and callable(namespace[name])
    )
    assert len(defective_names) == _PINNED_DEFECTIVE_CASE_COUNT, defective_names

    for name in defective_names:
        fixture = namespace[name]()
        result = evaluators.evaluate_control_evidence(fixture)
        assert isinstance(result, dict)
        assert set(result) == {"control_result", "unresolved_condition", "input_problem"}

        if name == "_defective_applicability_duplicate_control_id":
            run = evaluators.evaluate_every_control(
                collected=(_bundle(),), applicability_records=fixture
            )
            assert isinstance(run, dict)
            assert set(run) == {
                "schema_version",
                "module",
                "control_results",
                "unresolved_conditions",
                "input_problems",
                "run_status",
            }
        else:
            driven = evaluators.evaluate_control(_bundle(), fixture)
            assert isinstance(driven, dict)
            assert set(driven) == {"control_result", "unresolved_condition", "input_problem"}

    evaluator_source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")
    assert "_defective_" not in evaluator_source

    for _control_id, _collector_id, evaluator_id in collectors.CONTROL_BINDINGS:
        function_name = evaluators._evaluator_function_name(evaluator_id)
        assert function_name is not None
        assert not function_name.startswith("_defective_")


# ---------------------------------------------------------------------------------------------
# Plan 25-03, Task 1 -- the D25-05 applicability gate, its call-counting proof, and the run entry
# ---------------------------------------------------------------------------------------------


def _install_evaluator_call_counter(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """Installs a zero-argument-counting stub over every `evaluator_ems_ctrl_*` global of the
    evaluators module, returning a one-element mutable list holding the running tally
    (`tally[0]`). T-25-35/T-25-36's own proof mechanism: the gate's non-vacuity in both
    directions."""
    tally = [0]

    def _counting_stub(_bundle: object) -> tuple[str, ...]:
        tally[0] += 1
        return ()

    for name in dir(evaluators):
        if name.startswith("evaluator_ems_ctrl_"):
            monkeypatch.setattr(evaluators, name, _counting_stub)
    return tally


_SYNTHETIC_APPLICABILITY_CITATION: Final[dict] = {
    "ems_commit": "6" * 40,
    "path": "registry/archive_assessment_applicability_authority.json",
    "blob": "7" * 40,
}

_UNRESOLVED_APPLICABILITY: Final[dict] = {
    "control_id": _CONTROL_ID,
    "applicability": "APPLICABILITY_UNRESOLVED",
    "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "applicability_rule_citations": [_SYNTHETIC_APPLICABILITY_CITATION],
}

_RESOLVED_APPLICABLE_APPLICABILITY: Final[dict] = {
    "control_id": _CONTROL_ID,
    "applicability": "APPLICABLE",
    "code": "RESOLVED_APPLICABLE",
    "applicability_rule_citations": [],
}

_RESOLVED_NOT_APPLICABLE_APPLICABILITY: Final[dict] = {
    "control_id": _CONTROL_ID,
    "applicability": "NOT_APPLICABLE",
    "code": "RESOLVED_NOT_APPLICABLE",
    "applicability_rule_citations": [_SYNTHETIC_APPLICABILITY_CITATION],
}


def test_an_unresolved_applicability_stops_before_the_evaluator(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-25-35 (D25-05's invocation figure): a call-counting stub over all 21
    `evaluator_ems_ctrl_*` globals records zero calls for an `APPLICABILITY_UNRESOLVED` record, and
    the stop carries the resolver's own reason and citations. RED-observed in
    `25-RED-OBSERVATIONS.md` at one call, before `_is_resolved_applicable` existed."""
    tally = _install_evaluator_call_counter(monkeypatch)
    result = evaluators.evaluate_control(_bundle(), _UNRESOLVED_APPLICABILITY)
    assert tally[0] == 0
    control_result = result["control_result"]
    assert control_result["outcome"] == evaluators.STOP_OUTCOME
    assert control_result["rationale"]["condition_codes"] == [
        "APPLICABILITY_UNRESOLVED",
        "EMS_NOT_APPLICABLE_RULE_ABSENT",
        evaluators.EVALUATOR_NOT_INVOKED,
    ]
    assert control_result["evidence_citations"] == []
    assert (
        control_result["applicability_rule_citations"]
        == _UNRESOLVED_APPLICABILITY["applicability_rule_citations"]
    )


def test_a_resolved_applicable_control_invokes_its_evaluator_exactly_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-25-36: the non-vacuity of the counter at the unit level -- a `RESOLVED_APPLICABLE` record
    calls the control's evaluator exactly once, and the result's own `applicability_rule_citations`
    is empty (OQ3)."""
    tally = _install_evaluator_call_counter(monkeypatch)
    result = evaluators.evaluate_control(_bundle(), _RESOLVED_APPLICABLE_APPLICABILITY)
    assert tally[0] == 1
    assert result["control_result"]["applicability_rule_citations"] == []


def test_applicability_rule_citations_are_carried_only_for_applicability_stops() -> None:
    """T-25-37 (OQ3): the resolver's citations are carried only on the applicability-stop path,
    and every evidence-quality fixture's result carries none."""
    stop = evaluators.evaluate_control(_bundle(), _UNRESOLVED_APPLICABILITY)
    assert (
        stop["control_result"]["applicability_rule_citations"]
        == _UNRESOLVED_APPLICABILITY["applicability_rule_citations"]
    )
    assert stop["control_result"]["applicability_rule_citations"] != []

    for fixture in _all_evidence_fixtures():
        result = evaluators.evaluate_control(fixture, _RESOLVED_APPLICABLE_APPLICABILITY)
        if result["control_result"] is None:
            continue
        assert result["control_result"]["applicability_rule_citations"] == []


def test_a_malformed_applicability_record_is_a_governed_stop() -> None:
    """T-25-38: a non-mapping record, one with no `code`, one whose citations are malformed, and
    an absent record each yield a governed stop and no evaluator call; the duplicate-id case,
    driven only through `evaluate_every_control`, yields `APPLICABILITY_RECORD_MALFORMED` for the
    control both records name."""
    malformed_cases: tuple[object, ...] = (
        _defective_applicability_record_not_a_mapping(),
        _defective_applicability_code_absent(),
        _defective_applicability_citations_malformed(),
        None,
    )
    for applicability in malformed_cases:
        result = evaluators.evaluate_control(_bundle(), applicability)
        control_result = result["control_result"]
        codes = control_result["rationale"]["condition_codes"]
        assert evaluators.EVALUATOR_NOT_INVOKED in codes
        assert control_result["applicability_rule_citations"] == []
        assert control_result["evidence_citations"] == []

    duplicate_records = _defective_applicability_duplicate_control_id()
    run = evaluators.evaluate_every_control(
        collected=(_bundle(),), applicability_records=duplicate_records
    )
    (control_result,) = run["control_results"]
    assert (
        evaluators.APPLICABILITY_RECORD_MALFORMED
        in control_result["rationale"]["condition_codes"]
    )
    assert control_result["applicability_rule_citations"] == []


def test_a_resolved_not_applicable_record_is_recorded_as_a_stop_not_an_outcome(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The planner choice, pinned: a resolved `NOT_APPLICABLE` record is a stop carrying that
    resolver code, never a `NOT_APPLICABLE` outcome, and the evaluator is never invoked."""
    tally = _install_evaluator_call_counter(monkeypatch)
    result = evaluators.evaluate_control(_bundle(), _RESOLVED_NOT_APPLICABLE_APPLICABILITY)
    assert tally[0] == 0
    control_result = result["control_result"]
    assert control_result["outcome"] == evaluators.STOP_OUTCOME
    assert control_result["outcome"] != "NOT_APPLICABLE"
    assert control_result["rationale"]["condition_codes"] == [
        "NOT_APPLICABLE",
        "RESOLVED_NOT_APPLICABLE",
        evaluators.EVALUATOR_NOT_INVOKED,
    ]


def test_the_run_status_is_derived_from_resolved_outcomes() -> None:
    """All three members of `contracts.RUN_STATUSES` are produced from hand-built result tuples,
    and the returned value is always a member."""
    all_stop_results = (
        {"control_id": "EMS-CTRL-009", "outcome": "UNSUPPORTED"},
        {"control_id": "EMS-CTRL-010", "outcome": "UNSUPPORTED"},
    )
    assert evaluators.run_status_of(all_stop_results) == evaluators.NO_CONTROL_RESOLVED
    assert evaluators.run_status_of(all_stop_results) in contracts.RUN_STATUSES

    mixed_results = (
        {"control_id": "EMS-CTRL-009", "outcome": "UNSUPPORTED"},
        {"control_id": "EMS-CTRL-010", "outcome": "PASS"},
    )
    assert (
        evaluators.run_status_of(mixed_results) == evaluators.SOME_SCOPED_CONTROLS_UNRESOLVED
    )
    assert evaluators.run_status_of(mixed_results) in contracts.RUN_STATUSES

    all_resolved_results = (
        {"control_id": "EMS-CTRL-009", "outcome": "PASS"},
        {"control_id": "EMS-CTRL-010", "outcome": "FAIL"},
    )
    assert (
        evaluators.run_status_of(all_resolved_results) == evaluators.ALL_SCOPED_CONTROLS_RESOLVED
    )
    assert evaluators.run_status_of(all_resolved_results) in contracts.RUN_STATUSES

    assert evaluators.run_status_of(("not-a-dict",)) == evaluators.NO_CONTROL_RESOLVED
    assert evaluators.run_status_of(()) == evaluators.NO_CONTROL_RESOLVED
    assert evaluators.run_status_of("not-a-sequence") == evaluators.NO_CONTROL_RESOLVED


def test_the_applicability_tokens_match_the_resolvers_own_constants() -> None:
    """T-25-39: the module's spelled tokens equal `demo1a_applicability_resolution`'s own
    constants, as that module declares them. The resolver is imported by the test, never by the
    module (D25-04)."""
    assert evaluators.RESOLVER_APPLICABILITY_UNRESOLVED == resolution.APPLICABILITY_UNRESOLVED
    assert evaluators.RESOLVER_APPLICABLE == resolution.APPLICABLE
    assert evaluators.RESOLVER_RESOLVED_APPLICABLE == resolution.RESOLVED_APPLICABLE
    assert evaluators.RESOLVER_RESOLVED_NOT_APPLICABLE == resolution.RESOLVED_NOT_APPLICABLE


# ---------------------------------------------------------------------------------------------
# Plan 25-03, Task 2 -- D25-07 determinism, with the unsorted-order RED leg
# ---------------------------------------------------------------------------------------------

_DETERMINISM_BUNDLES: Final[tuple[dict, ...]] = (
    _bundle(
        control_id="EMS-CTRL-010",
        collector_id="hayes.collector.ems_ctrl_010",
        evaluator_id="hayes.evaluator.ems_ctrl_010",
        profile_entry={"control_id": "EMS-CTRL-010", "control_version": "1.0.0"},
    ),
    _bundle(
        control_id="EMS-CTRL-009",
        collector_id="hayes.collector.ems_ctrl_009",
        evaluator_id="hayes.evaluator.ems_ctrl_009",
        profile_entry={"control_id": "EMS-CTRL-009", "control_version": "1.0.0"},
    ),
)

_DETERMINISM_APPLICABILITY: Final[tuple[dict, ...]] = (
    {
        "control_id": "EMS-CTRL-010",
        "applicability": "APPLICABILITY_UNRESOLVED",
        "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
        "applicability_rule_citations": [
            {
                "ems_commit": "6" * 40,
                "path": "registry/archive_assessment_applicability_authority.json",
                "blob": "7" * 40,
            }
        ],
    },
    {
        "control_id": "EMS-CTRL-009",
        "applicability": "APPLICABILITY_UNRESOLVED",
        "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
        "applicability_rule_citations": [],
    },
)


def _run_document_of(collected: object, applicability_records: object) -> dict:
    """The run's document as a mapping of `control_results` and `unresolved_conditions` only --
    D25-07's own determinism claim is about the results tuple, not the run-level scalar fields."""
    run = evaluators.evaluate_every_control(
        collected=collected, applicability_records=applicability_records
    )
    return {
        "control_results": run["control_results"],
        "unresolved_conditions": run["unresolved_conditions"],
    }


def test_two_runs_over_unchanged_fixtures_are_byte_identical() -> None:
    """D25-07: two runs of `evaluate_every_control` over the same inputs give byte-identical
    `canonical_json_bytes`; a run over the same bundles supplied in reversed order gives the same
    bytes too."""
    forward = _run_document_of(_DETERMINISM_BUNDLES, _DETERMINISM_APPLICABILITY)
    forward_again = _run_document_of(_DETERMINISM_BUNDLES, _DETERMINISM_APPLICABILITY)
    assert contracts.canonical_json_bytes(forward) == contracts.canonical_json_bytes(
        forward_again
    )

    reversed_bundles = tuple(reversed(_DETERMINISM_BUNDLES))
    reversed_records = tuple(reversed(_DETERMINISM_APPLICABILITY))
    reversed_run = _run_document_of(reversed_bundles, reversed_records)
    assert contracts.canonical_json_bytes(forward) == contracts.canonical_json_bytes(
        reversed_run
    )


def test_the_determinism_check_fires_on_an_unsorted_emission(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """D25-07's unsorted-order RED leg: with `_ordered_results` monkeypatched to the identity, the
    forward- and reversed-order runs diverge; without the monkeypatch they do not. RED-observed in
    `25-RED-OBSERVATIONS.md` with the two byte strings differing, before this test was inverted
    into its standing form."""
    reversed_bundles = tuple(reversed(_DETERMINISM_BUNDLES))
    reversed_records = tuple(reversed(_DETERMINISM_APPLICABILITY))

    monkeypatch.setattr(evaluators, "_ordered_results", lambda results: tuple(results))
    forward_unsorted = _run_document_of(_DETERMINISM_BUNDLES, _DETERMINISM_APPLICABILITY)
    reversed_unsorted = _run_document_of(reversed_bundles, reversed_records)
    assert contracts.canonical_json_bytes(forward_unsorted) != contracts.canonical_json_bytes(
        reversed_unsorted
    )
    monkeypatch.undo()

    forward_sorted = _run_document_of(_DETERMINISM_BUNDLES, _DETERMINISM_APPLICABILITY)
    reversed_sorted = _run_document_of(reversed_bundles, reversed_records)
    assert contracts.canonical_json_bytes(forward_sorted) == contracts.canonical_json_bytes(
        reversed_sorted
    )


def test_every_whole_run_result_and_condition_validates_against_the_frozen_schema() -> None:
    """Over the whole-run output: every `control_result` validates against `$defs/control_result`
    with `contracts.definition_errors` returning `[]`; every entry of `unresolved_conditions`
    validates against `$defs/condition`; every `UNSUPPORTED` result has a matching condition entry
    (RESULT-04); `control_results` is sorted and unique by `control_id` (the package's own semantic
    rule)."""
    run = evaluators.evaluate_every_control(
        collected=_DETERMINISM_BUNDLES, applicability_records=_DETERMINISM_APPLICABILITY
    )
    for result in run["control_results"]:
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "control_result", result
        )
        assert errors == [], (result, errors)
    for condition in run["unresolved_conditions"]:
        condition_errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "condition", condition
        )
        assert condition_errors == [], (condition, condition_errors)

    unsupported_ids = {
        result["control_id"]
        for result in run["control_results"]
        if result["outcome"] == "UNSUPPORTED"
    }
    condition_ids = {condition["control_id"] for condition in run["unresolved_conditions"]}
    assert unsupported_ids <= condition_ids

    control_ids = [result["control_id"] for result in run["control_results"]]
    assert control_ids == sorted(control_ids)
    assert len(control_ids) == len(set(control_ids))


# ---------------------------------------------------------------------------------------------
# Task 3 -- the capability-to-test table, the rationale proof, the plan's full-suite gates
# ---------------------------------------------------------------------------------------------

_PINNED_CAPABILITY_GATE_COUNT: Final[int] = 17

_NAMED_ENFORCING_CHECKS: Final[tuple[str, ...]] = (
    "test_no_governed_outcome_raises_uncaught",
    "test_the_evaluator_import_closure_is_the_measured_set",
    "test_every_evidence_quality_check_is_load_bearing",
)
_STATED_NO_PASS_SENTENCE: Final[str] = "does not emit `PASS` or `FAIL`"
_STATED_MINIMUM_RATIONALE_SUBSTRING: Final[str] = "evaluator-owned policy, not an EMS declaration"


def _top_level_function_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """T-25-26: every second element of a `CAPABILITY_CONTROL_GATES` pair is a top-level function
    in this test module, found with `ast`; every first element is a real name in the evaluators
    module. The pair count is pinned so a silently dropped pair is visible."""
    assert len(evaluators.CAPABILITY_CONTROL_GATES) == _PINNED_CAPABILITY_GATE_COUNT
    defined_here = _top_level_function_names(Path(__file__).resolve())
    for control_name, gate_name in evaluators.CAPABILITY_CONTROL_GATES:
        assert hasattr(evaluators, control_name), control_name
        assert gate_name in defined_here, gate_name


def test_the_summary_is_built_only_from_the_results_own_fields() -> None:
    """T-25-24: over every fixture, the emitted `rationale.summary` equals the module's own
    `_summary_of` recomputed from the result's other fields; every condition code in the result
    appears in the summary; and no member of `EVIDENCE_QUALITY_CODES` absent from
    `condition_codes` appears in the summary text."""
    for fixture in _all_evidence_fixtures():
        result = evaluators.evaluate_control_evidence(fixture)
        control_result = result["control_result"]
        if control_result is None:
            continue
        recomputed = evaluators._summary_of(control_result)
        assert control_result["rationale"]["summary"] == recomputed
        codes = control_result["rationale"]["condition_codes"]
        for code in codes:
            assert code in control_result["rationale"]["summary"]
        for code in evaluators.EVIDENCE_QUALITY_CODES:
            if code not in codes:
                assert code not in control_result["rationale"]["summary"]


def test_the_evaluator_module_docstring_names_its_enforcing_checks() -> None:
    """T-25-26: the docstring carries the three named enforcing checks, each a real top-level
    function here, plus OQ2's minimum rationale sentence and the sentence recording that no PASS
    is emitted."""
    doc = evaluators.__doc__
    assert doc is not None
    defined = _top_level_function_names(Path(__file__).resolve())
    for name in _NAMED_ENFORCING_CHECKS:
        assert name in doc, f"the module docstring no longer names {name}"
        assert name in defined, (
            f"the module docstring names {name}, which this file does not define"
        )
    assert _STATED_MINIMUM_RATIONALE_SUBSTRING in doc
    assert _STATED_NO_PASS_SENTENCE in doc


def test_no_phase_twenty_five_evaluator_file_carries_a_phase_fifteen_signature_token() -> None:
    """T-25-28 (D24-01): neither this test module's source, the evaluators module's source, nor
    any key of an emitted `control_result` or condition entry contains any of the five banned
    discovery tokens."""
    assert len(_PHASE_FIFTEEN_TOKENS) == 5

    this_source = Path(__file__).resolve().read_text(encoding="utf-8")
    evaluator_source = _EVALUATOR_SOURCE_PATH.read_text(encoding="utf-8")

    keys: set[str] = set()
    for fixture in _all_evidence_fixtures():
        result = evaluators.evaluate_control_evidence(fixture)
        keys.update(result.keys())
        if result["control_result"] is not None:
            keys.update(result["control_result"].keys())
        if result["unresolved_condition"] is not None:
            keys.update(result["unresolved_condition"].keys())

    for token in _PHASE_FIFTEEN_TOKENS:
        assert token not in this_source, (token, "this test module's source")
        assert token not in evaluator_source, (token, "the evaluators module's source")
        offending_keys = sorted(key for key in keys if token in key)
        assert offending_keys == [], (token, offending_keys)


# ---------------------------------------------------------------------------------------------
# Plan 25-04 (gap closure) -- EVALUATE-03's evidence-record-ID clause
# ---------------------------------------------------------------------------------------------
#
# EVALUATE-03 requires every per-control result to carry machine-readable rationale citing "the
# evidence record IDs and eligibility conditions behind it". The eligibility-conditions half was
# already proven by the eighteen `condition_codes` assertions above. The evidence-record-ID half
# was not: every `evidence_citations` assertion in this module read `== []`, and the composed
# DEMO-1A run reaches none of them because all 21 controls stop at applicability before an
# evaluator is invoked (D25-05), so each of those results carries empty citations by construction.
#
# The frozen schema cannot stand in for the missing test either. Its RESULT-02 rule
# (`evidence_citations: {"minItems": 1}`) fires only under `if outcome in ["PASS", "FAIL"]`,
# and Phase 25 emits neither outcome by planner decision, so that constraint is structurally
# unreachable here.
#
# `_control_result_of` derives citations as `sorted(set(usable_ids))` over the usable records
# it considered. This drives that derivation through the public entry with a bundle whose two
# usable records disagree, and pins the citations to those records' own ids.


def test_an_evidence_quality_result_cites_the_record_ids_it_considered() -> None:
    """EVALUATE-03: an evidence-quality stop cites, by id, every usable record behind it.

    Observed RED against a neutralised `_control_result_of` (citations forced to `[]`)
    before being trusted -- 25-RED-OBSERVATIONS.md § 25-04 Task 1."""
    result = evaluators.evaluate_control_evidence(_defective_evidence_conflicting())
    control_result = result["control_result"]

    assert control_result["rationale"]["condition_codes"] == [evaluators.EVIDENCE_CONFLICTING]
    assert control_result["evidence_citations"] == ["EV-0001", "EV-0002"]
    # OQ3's other half: an evidence-quality result carries no applicability citations.
    assert control_result["applicability_rule_citations"] == []
