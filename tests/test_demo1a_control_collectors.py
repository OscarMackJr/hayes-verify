"""EVALUATE-01: `demo1a_control_collectors`'s own test file (D25-02, D25-03, D25-04).

The collector module under test composes plan 24-07's pure orchestrator,
`demo1a_evidence_acquisition.acquire_repository_evidence`, through its own single first-party
import. Per D25-04, the import-set test is this file's first task, and its firing leg is observed
RED against a planted stray import before the check is trusted -- quoted verbatim in
`.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_collectors.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity
import test_demo1a_profile_boundaries
from test_aa4_launcher_purity import (
    FIRST_PARTY,
    _targets,
    import_closure,
)
from test_demo1a_evidence_acquisition import (
    _approved_profile,
    _raising_seam,
    _real_seams,
)
from test_demo1a_reconciliation import _PHASE_FIFTEEN_TOKENS

from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_evidence_acquisition as acquisition

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_COLLECTOR_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_control_collectors"
_COLLECTOR_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_control_collectors.py"
)

# Orchestrator decision OQ1 (2026-09-22, taken under the developer's standing ruling of
# 2026-09-17 -- NOT a developer ruling): the single first-party module either Phase 25 module
# (this one, or plan 25-02's evaluators module) may import. Neither module imports
# `demo1a_contracts` -- its transitive closure reaches a filesystem-capable call site
# (`aa4_run_record_sink.open`), transitively reachable capability this layer's whole purpose does
# not carry. Plan 25-02's evaluators module reads its vocabulary as pinned local constants rather
# than importing `demo1a_contracts`, so this allowlist grants no permission that any module in this
# phase leaves unused.
PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_evidence_acquisition"}
)

COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_evidence_acquisition"}
)

COLLECTOR_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "hayes_verify"}
)

# Copied in shape from `tests/test_demo1a_platform_evidence_provider.py`'s
# `_NETWORK_CAPABLE_MODULES`.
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

# The nine modules this collector must never import directly, under any alias (T-25-02, widened by
# plan 26-05/T-26-45 to name the two filesystem-capable modules phase 26 wrote: a collector
# importing either would reach real file I/O the pure orchestrator this module composes must never
# hold).
_FORBIDDEN_PROVIDER_MODULES: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_repository_evidence_provider",
        "hayes_verify.demo1a_platform_evidence_provider",
        "hayes_verify.demo1a_target_resolution",
        "hayes_verify.demo1a_profile_approval_gate",
        "hayes_verify.demo1a_applicability_resolution",
        "hayes_verify.demo1a_git_reader",
        "hayes_verify.demo1a_control_evaluators",
        "hayes_verify.demo1a_assessment_package_writer",
        "hayes_verify.demo1a_run_entrypoint",
    }
)


def _direct_first_party_imports(source: str, module_name: str) -> set[str]:
    """Every dotted `hayes_verify.<module>` `source` imports directly, resolving a relative
    import against `module_name`. Built on `test_aa4_launcher_purity._targets`, the same resolver
    `import_closure` itself uses, so `from hayes_verify import x` and `import hayes_verify.x` are
    both resolved identically here and in the closure walk.
    """
    tree = ast.parse(source)
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for target in _targets(node, module_name):
                if target != FIRST_PARTY and target.startswith(FIRST_PARTY + "."):
                    found.add(target)
    return found


def _provider_imports(source: str, module_name: str = _COLLECTOR_MODULE_NAME) -> set[str]:
    """Every member of `_FORBIDDEN_PROVIDER_MODULES` that `source` imports, under any alias."""
    tree = ast.parse(source)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            targets.update(_targets(node, module_name))
    return targets & _FORBIDDEN_PROVIDER_MODULES


def _assert_collector_import_set(path: Path, module_name: str) -> None:
    """The three things the collector's import set must be true together: its direct first-party
    imports are exactly the declared seam, that set is a subset of the phase-wide allowlist, and
    the transitive import closure carries no wider top-level package, no network-capable module and
    no dynamic call site.
    """
    source = path.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, module_name)
    assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    assert direct <= PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST, sorted(
        direct - PHASE_TWENTY_FIVE_FIRST_PARTY_ALLOWLIST
    )
    tops, dynamic = import_closure(path, module_name)
    assert tops <= COLLECTOR_ALLOWED_IMPORTS, tops - COLLECTOR_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_collector_direct_first_party_imports_are_the_declared_seam() -> None:
    """T-25-01. The collector's only direct first-party import is the acquisition seam."""
    source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
    direct = _direct_first_party_imports(source, _COLLECTOR_MODULE_NAME)
    assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)


def test_the_collector_import_closure_is_allowlisted() -> None:
    """T-25-01, split from the direct-set test above so a closure failure and a direct-set failure
    read differently: this one is the transitive proof, over `import_closure` -- the launcher
    gate's own analyser, proved non-vacuous in `tests/test_aa4_launcher_purity.py` -- rather than a
    restatement of the direct-import check."""
    tops, dynamic = import_closure(_COLLECTOR_SOURCE_PATH, _COLLECTOR_MODULE_NAME)
    assert tops <= COLLECTOR_ALLOWED_IMPORTS, tops - COLLECTOR_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
    assert dynamic == [], dynamic


def test_the_import_set_check_fires_on_a_planted_stray_import(tmp_path: Path) -> None:
    """Non-vacuity leg for the two tests above, and D25-04's RED-first requirement: a planted
    stray import of `demo1a_git_reader`, appended to a copy of the real module source, is reported
    by the identical `_assert_collector_import_set` computation.

    The appended line is built from string fragments at call time, so this file's own source never
    carries the planted import as a real one, and the planted copy lives only in `tmp_path`, never
    in `src/`.
    """
    planted_target = "hayes_verify." + "demo1a_git_reader"
    planted = tmp_path / "demo1a_control_collectors.py"
    planted.write_text(
        _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
        + "\n"
        + "im" + "port " + planted_target + " as _p\n",
        encoding="utf-8",
    )

    with pytest.raises(AssertionError, match="demo1a_git_reader"):
        _assert_collector_import_set(planted, "planted.demo1a_control_collectors")


def test_the_collector_does_not_import_its_providers() -> None:
    """T-25-02: the direct statement of the fact the import-closure gate proves by implication --
    an AST scan of seven forbidden modules under any alias."""
    source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
    assert _provider_imports(source) == set()


def test_the_purity_analyser_is_the_launcher_gates_analyser() -> None:
    """T-25-03: a future 'fix' that pastes a local copy of the analyser rather than importing it
    must fail loudly here, rather than silently substituting an unproved analyser for the one
    Phase 1 proved non-vacuous against nine violator fixtures (T-1-19 / T-1-22's failure class)."""
    assert import_closure is test_aa4_launcher_purity.import_closure


# ---------------------------------------------------------------------------------------------
# Task 2 -- the binding table, the 21 collector functions, and the one-call assembly
# ---------------------------------------------------------------------------------------------


def _top_level_collector_function_names(path: Path) -> set[str]:
    """Every top-level `collector_ems_ctrl_*` function `path` defines, found with `ast` rather
    than by import."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("collector_ems_ctrl_")
    }


def test_the_binding_table_equals_the_approved_profile() -> None:
    """T-25-04: `CONTROL_BINDINGS` is exactly the approved profile's 21 triples, sorted by
    `control_id`, read through the Phase 23 gate rather than the document."""
    profile = _approved_profile()
    derived = tuple(
        sorted(
            (control["control_id"], control["collector_id"], control["evaluator_id"])
            for control in profile["controls"]
        )
    )
    assert collectors.CONTROL_BINDINGS == derived
    assert len(collectors.CONTROL_BINDINGS) == 21


def test_every_bound_collector_id_has_exactly_one_collector_function() -> None:
    """T-25-04: the set of top-level `collector_ems_ctrl_*` functions equals the names derived
    from the binding table -- one small function per control (D25-02)."""
    expected = {
        collectors._collector_function_name(collector_id)
        for _control_id, collector_id, _evaluator_id in collectors.CONTROL_BINDINGS
    }
    assert None not in expected
    found = _top_level_collector_function_names(_COLLECTOR_SOURCE_PATH)
    assert found == expected
    assert len(found) == 21


def test_an_unknown_control_id_is_a_governed_stop_not_a_key_error() -> None:
    """T-25-05: `control_binding` never raises, for any of six shapes including an unhashable
    `list` and `dict`. Every one reports `COLLECTOR_BINDING_ABSENT`."""
    for control_id in ("EMS-CTRL-999", "", None, 7, [], {}):
        result = collectors.control_binding(control_id)
        assert isinstance(result, dict)
        assert result["binding_problem"] == collectors.COLLECTOR_BINDING_ABSENT


def test_the_collectors_call_the_acquisition_seam_once_per_run(tmp_path: Path, monkeypatch) -> None:
    """T-25-06: over `_real_seams(tmp_path)`, `assemble_control_evidence` calls
    `acquire_repository_evidence` exactly once, and each of the four seams -- including the one the
    collector wraps in a closure rather than passing straight through -- exactly once."""
    seams = _real_seams(tmp_path)
    counts: dict[str, int] = {name: 0 for name in seams}

    def _counting(name: str, seam):
        def _wrapped() -> dict:
            counts[name] += 1
            return seam()

        return _wrapped

    wrapped = {name: _counting(name, seam) for name, seam in seams.items()}

    acquire_calls = {"n": 0}
    real_acquire = acquisition.acquire_repository_evidence

    def _counting_acquire(**kwargs):
        acquire_calls["n"] += 1
        return real_acquire(**kwargs)

    monkeypatch.setattr(acquisition, "acquire_repository_evidence", _counting_acquire)

    result = collectors.assemble_control_evidence(**wrapped)

    assert acquire_calls["n"] == 1
    assert counts == {name: 1 for name in seams}
    assert len(result["control_evidence"]) == 21


def test_every_profiled_control_receives_its_class_records(tmp_path: Path) -> None:
    """T-25-08: every profiled control appears exactly once in `control_evidence`; two sibling
    controls of the same evidence-source class (EMS-CTRL-009, EMS-CTRL-010) receive equal
    `records` tuples (the class-level association, RESEARCH Pitfall 4); and the four literal
    no-provider ids equal the set derived from the profile (D24-06)."""
    result = collectors.assemble_control_evidence(**_real_seams(tmp_path))
    bundles_by_control = {bundle["control_id"]: bundle for bundle in result["control_evidence"]}
    assert set(bundles_by_control) == {
        control_id for control_id, _collector_id, _evaluator_id in collectors.CONTROL_BINDINGS
    }

    assert (
        bundles_by_control["EMS-CTRL-009"]["records"]
        == bundles_by_control["EMS-CTRL-010"]["records"]
    )

    no_provider_ids = {
        control_id
        for control_id, bundle in bundles_by_control.items()
        if bundle["acquisition_attempted"] is False
    }
    profile = _approved_profile()
    expected_no_provider_ids = {
        control["control_id"]
        for control in profile["controls"]
        if control["evidence_source_classes"][0]
        not in acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
    }
    assert no_provider_ids == expected_no_provider_ids
    assert no_provider_ids == {"EMS-CTRL-030", "EMS-CTRL-052", "EMS-CTRL-062", "EMS-CTRL-075"}
    for control_id in no_provider_ids:
        assert bundles_by_control[control_id]["records"] == ()


def test_the_collectors_never_raise_when_a_seam_raises(tmp_path: Path) -> None:
    """T-25-07: looping over all four seams in turn, replacing each with `_raising_seam`, never
    raises out of `assemble_control_evidence`."""
    seams = _real_seams(tmp_path)
    for name in seams:
        degraded = dict(seams)
        degraded[name] = _raising_seam()
        result = collectors.assemble_control_evidence(**degraded)
        assert isinstance(result, dict)
        assert len(result["control_evidence"]) == 21


# ---------------------------------------------------------------------------------------------
# Task 3 -- docstring honesty, the banned-token check, and the profile-boundary gates
# ---------------------------------------------------------------------------------------------

_NAMED_ENFORCING_CHECKS: Final[tuple[str, ...]] = (
    "test_the_collector_direct_first_party_imports_are_the_declared_seam",
    "test_the_collector_import_closure_is_allowlisted",
    "test_the_collector_does_not_import_its_providers",
)
_STATED_LIMIT_SENTENCE: Final[str] = (
    "Records associate with a control by evidence-source class, not per control"
)


def _top_level_function_names(path: Path) -> set[str]:
    """Every top-level `def` in `path`, found with `ast` rather than by import."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def test_the_collectors_module_assigns_no_outcome_and_consumes_no_profile() -> None:
    """T-25-09: this makes the Task 2 criterion a standing test rather than a one-off command."""
    source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")
    assert test_demo1a_profile_boundaries._assigns_an_outcome(source) is False
    assert test_demo1a_profile_boundaries._consumes_a_profile(source) is False


def test_the_collector_module_docstring_names_its_enforcing_checks() -> None:
    """T-25-12: the module docstring names three enforcing gates and states its class-level limit
    (T-24-91's shape), and all four claims are checked here rather than merely written."""
    doc = collectors.__doc__
    assert doc is not None

    defined = _top_level_function_names(Path(__file__).resolve())
    for name in _NAMED_ENFORCING_CHECKS:
        assert name in doc, f"the module docstring no longer names {name}"
        assert name in defined, (
            f"the module docstring names {name}, which this file does not define"
        )

    assert _STATED_LIMIT_SENTENCE in doc, (
        "the module docstring no longer carries its stated class-level limit sentence"
    )


def test_no_phase_twenty_five_collector_file_carries_a_phase_fifteen_signature_token(
    tmp_path: Path,
) -> None:
    """T-25-10 (D24-01, Phase 15 collision): neither this test module's source, the collectors
    module's source, nor any key of a bundle `assemble_control_evidence` returns over
    `_real_seams(tmp_path)` contains any of the five banned discovery tokens. Read at run time from
    `_PHASE_FIFTEEN_TOKENS` -- this test's own name and body carry no token."""
    assert len(_PHASE_FIFTEEN_TOKENS) == 5

    this_source = Path(__file__).resolve().read_text(encoding="utf-8")
    collector_source = _COLLECTOR_SOURCE_PATH.read_text(encoding="utf-8")

    result = collectors.assemble_control_evidence(**_real_seams(tmp_path))
    keys: set[str] = set(result.keys())
    for bundle in result["control_evidence"]:
        keys.update(bundle.keys())

    for token in _PHASE_FIFTEEN_TOKENS:
        assert token not in this_source, (token, "this test module's source")
        assert token not in collector_source, (token, "the collectors module's source")
        offending_keys = sorted(key for key in keys if token in key)
        assert offending_keys == [], (token, offending_keys)


# ---------------------------------------------------------------------------------------------
# Plan 25-04 (gap closure) -- CR-01: missing_paths must be class-scoped like records
# ---------------------------------------------------------------------------------------------
#
# The acquisition seam returns ONE repository-provider-scoped `missing_paths`. `records` is already
# narrowed per control by that control's own `evidence_record_ids`, but `missing_paths` was copied
# into all 21 bundles verbatim. `demo1a_control_evaluators._missing_evidence` treats any non-empty
# `missing_paths` as EVIDENCE_MISSING, so the two EMS_PLATFORM_EVIDENCE controls -- which never
# touch the repository provider -- were judged MISSING for another provider's absent paths, and the
# rationale quoted repository paths irrelevant to them.
#
# Masked in the live DEMO-1A run only because D25-05 stops every control at applicability before an
# evaluator runs; it would fire as soon as applicability resolution changes.


def test_repository_missing_paths_do_not_reach_other_class_bundles(
    tmp_path: Path, monkeypatch
) -> None:
    """CR-01: `missing_paths` reaches only EMS_REPOSITORY_EVIDENCE bundles.

    Observed RED against the unfixed collector, which carried the planted paths into all 21
    bundles -- 25-RED-OBSERVATIONS.md section 25-04 Task 2."""
    seams = _real_seams(tmp_path)
    real_acquire = acquisition.acquire_repository_evidence
    planted = ("declared/but/absent.json",)

    def _with_missing_paths(**kwargs):
        result = dict(real_acquire(**kwargs))
        result["missing_paths"] = planted
        return result

    monkeypatch.setattr(acquisition, "acquire_repository_evidence", _with_missing_paths)
    bundles = {
        bundle["control_id"]: bundle
        for bundle in collectors.assemble_control_evidence(**seams)["control_evidence"]
    }

    repository_class = "EMS_REPOSITORY_EVIDENCE"
    repository = [b for b in bundles.values() if b["evidence_source_class"] == repository_class]
    other = [b for b in bundles.values() if b["evidence_source_class"] != repository_class]
    assert repository and other, "both populations must be non-empty for this test to discriminate"

    for bundle in repository:
        assert tuple(bundle["missing_paths"]) == planted, bundle["control_id"]
    for bundle in other:
        assert tuple(bundle["missing_paths"]) == (), (
            bundle["control_id"],
            bundle["evidence_source_class"],
        )


def test_the_repository_evidence_class_token_agrees_with_the_acquisition_seam() -> None:
    """CR-01's drift guard. OQ1 keeps the collectors module from importing a vocabulary module, so
    `_REPOSITORY_EVIDENCE_CLASS` is a pinned local literal. This test -- which may import freely --
    holds it to the seam's own declared class tuple, so the pin cannot silently diverge."""
    assert (
        collectors._REPOSITORY_EVIDENCE_CLASS
        in acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES
    )


def test_no_phase_twenty_five_module_carries_a_bare_assert() -> None:
    """WR-01's standing guard. An `assert` statement is stripped under an optimised interpreter,
    so a load-bearing invariant written as one is not enforced at all -- the IN-06 doctrine
    `demo1a_profile_ancestry._require_cardinality` already documents and follows. Both Phase 25
    production modules must carry zero `ast.Assert` nodes, so neither can regress to an assert.

    Observed RED against `demo1a_control_collectors.py`'s bare
    `assert len(CONTROL_BINDINGS) == 21` -- 25-RED-OBSERVATIONS.md section 25-04 Task 3."""
    for module_path in (
        Path(collectors.__file__),
        Path(collectors.__file__).with_name("demo1a_control_evaluators.py"),
    ):
        tree = ast.parse(module_path.read_text(encoding="utf-8"))
        offenders = [
            node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)
        ]
        assert offenders == [], (module_path.name, offenders)


def test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table() -> None:
    """WR-01's negative control. The pin is only a control if rejection actually fires, so drive
    `_require_binding_cardinality` with a table one short and one long, mirroring the same proof
    `test_demo1a_profile_ancestry.py` gives for `PathSetCardinalityError`."""
    assert issubclass(collectors.ControlBindingCardinalityError, ValueError)

    short = collectors.CONTROL_BINDINGS[:-1]
    with pytest.raises(collectors.ControlBindingCardinalityError) as short_error:
        collectors._require_binding_cardinality("SHORT", short, len(collectors.CONTROL_BINDINGS))
    assert "20" in str(short_error.value) and "21" in str(short_error.value)

    long = collectors.CONTROL_BINDINGS + (collectors.CONTROL_BINDINGS[0],)
    with pytest.raises(collectors.ControlBindingCardinalityError) as long_error:
        collectors._require_binding_cardinality("LONG", long, len(collectors.CONTROL_BINDINGS))
    assert "22" in str(long_error.value) and "21" in str(long_error.value)

    # And the real table passes the same call that rejects those two.
    collectors._require_binding_cardinality(
        "CONTROL_BINDINGS", collectors.CONTROL_BINDINGS, len(collectors.CONTROL_BINDINGS)
    )
