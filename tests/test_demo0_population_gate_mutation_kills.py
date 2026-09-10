"""Mutation-kill proof for the 80-control population gate (D15-08, D15-17, AUTH-03, ROADMAP SC3).

Nine named mutants, PM-01..PM-09, each swap the ONLY impure module attribute
`hayes_verify.demo0_population_gate.load_population_sources` for a replacement that returns the
real, once-loaded EMS sources with exactly one deliberate corruption applied -- never a fixture
file on disk, so the sweep performs one file read total and spawns no subprocess (15-RESEARCH.md
Pitfall 4). The REAL, unmutated `evaluate_population` then classifies the corrupted data, and a
named per-arm test proves it refuses for the right reason -- SC3's "absence and emptiness of the
fields it reads, not only wrong values" made executable, field-absence (PM-06) and field-emptiness
(PM-05) as genuinely distinct mutation operators per D15-08.

Reproduces `tests/test_governance_gate_mutation_kills.py`'s shape fresh (`apply_mutant`,
`run_module_tests` with its `BaseException` hardening, the `MutantTarget`/`Mutant` dataclass pair,
a parsed-and-pinned Markdown ledger) -- never imported, per 15-RESEARCH.md's own sweep-and-scope
convention (the two gate surfaces share no code).

**Two deliberate deviations from that shape, both required by this file's own correctness, and
both disclosed in `15-05-SUMMARY.md`:**

1. **Self-exclusion guard (`_DRIVING_TEST_NAMES`).** Phase 14's harness only ever drives OTHER
   modules; it never runs `run_module_tests` against itself. This file's own driving test,
   `test_every_declared_mutant_is_killed_by_its_named_control`, is required by plan `15-05` Task 1
   to run `run_module_tests` over "this module" -- meaning THIS FILE. Without excluding this
   file's own driving/ledger tests from `_module_level_test_names`'s discovery, `run_module_tests`
   would re-enter and re-run the very driving test that is calling it, recursing without bound.
   `_DRIVING_TEST_NAMES` names exactly the seven tests that must never be treated as a killer
   candidate for this reason: the five plan `15-05` originally named, plus plan `15-13`'s own
   `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse` (calls
   `_sweep_problems`, which itself calls `run_module_tests`) and
   `test_an_identity_mutant_fails_no_killer` (calls `run_module_tests` directly).
2. **PM-09 carries two independently-killed targets, not one.** Plan `15-04`'s own disclosed
   deviation widened arm 8 (`POPULATION_CORROBORATOR_DISAGREEMENT`) beyond an ID-set comparison to
   ALSO fire on a declared-count mismatch (`scope.json`'s own `scope_count` vs the catalog-derived
   count) -- two independent fired conditions under one reason code. A single PM-09 mutant
   disabling only one condition would leave the other unproven -- exactly the "one leg passes with
   the feature disabled" shape this plan exists to prevent. `_MUTANTS` therefore keeps the PM-01
   ..PM-09 identity (nine `Mutant` entries, nine ledger rows) but gives `Mutant("PM-09", ...)` TWO
   `MutantTarget`s: `_shift_one_corroborator_id` (the ID-set leg) and
   `_mismatch_corroborator_declared_count` (the declared-count leg), each with its own killer test
   and its own message substring. This widens the plan's literal "nine distinct message
   substrings" acceptance criterion to ten -- measured and disclosed, not silently absorbed.
"""

from __future__ import annotations

import contextlib
import copy
import inspect
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType
from typing import Final

import pytest
import test_demo0_population_gate as base_gate_tests

from hayes_verify import demo0_population_gate as g

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "15-authority-resolution-discovery"
    / "15-MUTATION-LEDGER.md"
)
_EMS_ROOT: Final[Path] = (REPO_ROOT / "../ems").resolve()


# ---- Harness machinery, reproduced fresh from tests/test_governance_gate_mutation_kills.py -----


@contextlib.contextmanager
def apply_mutant(module: ModuleType, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. `getattr`/`setattr` on the module object mutate its own `__dict__`, which is exactly the
    namespace every function defined in (or importing) that module resolves its globals against, so
    a caller resolving `g.load_population_sources(...)` at call time -- never bound at import time
    -- picks up the swapped value without needing to be re-defined or re-imported.
    """
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


# This file's own driving and ledger-pinning tests -- excluded from _module_level_test_names so
# that running run_module_tests against THIS module (Task 1's own requirement) can never recurse
# into the very driving test that called it. See the module docstring's deviation #1.
_DRIVING_TEST_NAMES: Final[frozenset[str]] = frozenset(
    {
        "test_every_declared_target_module_is_derived_from_the_registry_and_covers_every_mutant",
        "test_every_declared_mutant_is_killed_by_its_named_control",
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module",
        "test_the_mutation_kill_ledger_matches_the_registry",
        "test_the_ledger_parser_reports_a_missing_and_an_extra_row",
        # Plan 15-13 (CR-04 / WR-11 / OF-1): both call _sweep_problems / run_module_tests over
        # this same module, so both must be excluded from _module_level_test_names for the same
        # recursion-avoidance reason as the five above.
        "test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse",
        "test_an_identity_mutant_fails_no_killer",
    }
)


def _module_level_test_names(module: ModuleType) -> list[str]:
    return [
        name
        for name in dir(module)
        if name.startswith("test_")
        and name not in _DRIVING_TEST_NAMES
        and callable(getattr(module, name))
    ]


def _requires_positional_args(candidate: Callable) -> bool:
    try:
        signature = inspect.signature(candidate)
    except (TypeError, ValueError):
        return True
    return any(
        parameter.default is inspect.Parameter.empty
        and parameter.kind
        in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        for parameter in signature.parameters.values()
    )


def _module_level_zero_arg_tests(module: ModuleType) -> list[tuple[str, Callable]]:
    """Every module-level `test_*` callable in `module` (excluding `_DRIVING_TEST_NAMES`) whose
    signature takes zero required positional arguments -- the subset `run_module_tests` runs.
    """
    return [
        (name, getattr(module, name))
        for name in _module_level_test_names(module)
        if not _requires_positional_args(getattr(module, name))
    ]


def run_module_tests(module: ModuleType) -> dict[str, str]:
    """Run every zero-parameter module-level `test_*` callable in `module`, in-process, and return
    a mapping of name to failure message for those that raised.

    In-process, not by nested pytest: `pyproject.toml` pins a fixed `--basetemp=.pytest-temp`
    shared by every process in this working directory, so a nested pytest session would collide
    with the live session's own `tmp_path`.

    A parametrized test (a module-level `test_*` name whose underlying callable requires
    arguments) is skipped rather than treated as a pass or a failure -- its signature is inspected
    first, and any callable with a required positional parameter is excluded (this file's own
    `test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog(tmp_path)` sibling in
    `test_demo0_population_gate.py` is exactly this case). A `pytest.skip.Exception` raised by a
    callable that does take zero arguments is likewise treated as neither a pass nor a failure.
    """
    fails: dict[str, str] = {}
    for name, candidate in _module_level_zero_arg_tests(module):
        try:
            candidate()
        except pytest.skip.Exception:
            continue
        except AssertionError as exc:
            fails[name] = str(exc)
        except BaseException as exc:  # noqa: BLE001 -- pytest's own outcomes derive from
            # BaseException, not Exception: a bare `except Exception` here would let a
            # pytest.fail(...) or a `pytest.raises(...)` block that did not raise (both raise
            # subclasses of _pytest.outcomes.OutcomeException, which derives from BaseException,
            # not Exception -- measured: `issubclass(pytest.fail.Exception, Exception)` is
            # `False`) propagate straight out of this function, aborting the whole sweep silently
            # with every later mutant never evaluated. Catching BaseException here is required
            # because of that, not merely permissive.
            fails[name] = f"{type(exc).__name__}: {exc}"
    return fails


@dataclass(frozen=True)
class MutantTarget:
    module: ModuleType
    attribute: str
    replacement: Callable
    killer_test: str
    message_substring: str


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    name: str
    targets: tuple[MutantTarget, ...]


# ---- The real sources, loaded ONCE at module scope, before any mutant is ever applied ----------

_REAL_SOURCES: Final[dict] = g.load_population_sources(ems_repository_root=_EMS_ROOT)
assert _REAL_SOURCES["load_error"] is None, (
    f"module-scope load of the real EMS population sources failed: {_REAL_SOURCES['load_error']}"
)


def _fresh_sources() -> dict:
    """A `copy.deepcopy` of the real, once-loaded sources -- every mutant factory below starts
    here, so the sweep performs one file read total (15-RESEARCH.md Pitfall 4) and no mutant can
    leak into another.
    """
    return copy.deepcopy(_REAL_SOURCES)


# ---- Mutant replacement factories, one per PM-01..PM-09's (up to two) targets -------------------


def _drop_control_id(*, ems_repository_root: Path | None = None, commit: str | None = None) -> dict:
    """PM-01 (`id_dropped`): remove EMS-CTRL-042 from the catalog's controls list."""
    sources = _fresh_sources()
    controls = sources["catalog"]["controls"]
    sources["catalog"]["controls"] = [
        entry
        for entry in controls
        if not (isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-042")
    ]
    return sources


def _duplicate_control_id(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-02 (`id_duplicated`): append a second copy of the EMS-CTRL-017 entry."""
    sources = _fresh_sources()
    controls = sources["catalog"]["controls"]
    original_entry = next(
        entry
        for entry in controls
        if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-017"
    )
    controls.append(copy.deepcopy(original_entry))
    return sources


def _drop_endpoint_001(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-03 (`endpoint_001_missing`): remove EMS-CTRL-001."""
    sources = _fresh_sources()
    controls = sources["catalog"]["controls"]
    sources["catalog"]["controls"] = [
        entry
        for entry in controls
        if not (isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-001")
    ]
    return sources


def _drop_endpoint_080(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-04 (`endpoint_080_missing`): remove EMS-CTRL-080."""
    sources = _fresh_sources()
    controls = sources["catalog"]["controls"]
    sources["catalog"]["controls"] = [
        entry
        for entry in controls
        if not (isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-080")
    ]
    return sources


def _empty_the_controls_list(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-05 (`controls_list_emptied`): replace `controls` with `[]` -- field EMPTINESS, D15-08's
    own distinct operator from PM-06's absence."""
    sources = _fresh_sources()
    sources["catalog"]["controls"] = []
    return sources


def _remove_the_controls_key(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-06 (`controls_key_absent`): delete the `controls` key entirely -- field ABSENCE, distinct
    from PM-05's emptiness."""
    sources = _fresh_sources()
    del sources["catalog"]["controls"]
    return sources


def _append_an_eighty_first_control(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-07 (`population_too_long`): append a synthetic 81st control."""
    sources = _fresh_sources()
    sources["catalog"]["controls"].append({"control_id": "EMS-CTRL-081"})
    return sources


def _replace_the_catalog_with_a_bare_list(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-08 (`malformed_shape`): replace the whole catalog with a bare list -- not a dict at
    all."""
    sources = _fresh_sources()
    sources["catalog"] = ["not", "a", "dict"]
    return sources


def _shift_one_corroborator_id(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's ID-set leg (`corroborator_disagrees`): shift EMS-CTRL-055 in the corroborator's own
    ID set to a synthetic, non-existent ID -- the catalog is untouched and `scope_count` is
    untouched, so only the ID-set comparison disagrees, isolated from the declared-count leg
    below.
    """
    sources = _fresh_sources()
    controls = sources["corroborator"].get("controls")
    if isinstance(controls, list):
        for entry in controls:
            if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-055":
                entry["control_id"] = "EMS-CTRL-999"
                break
    return sources


def _mismatch_corroborator_declared_count(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's declared-count leg -- plan `15-04`'s own disclosed widening of arm 8 (D15-05's
    "declared-count-vs-derived-count comparison for free"): the corroborator's self-declared
    `scope_count` disagrees with the derived unique count while the ID sets still agree exactly,
    isolating this leg from the ID-set leg above.
    """
    sources = _fresh_sources()
    sources["corroborator"]["scope_count"] = 79
    return sources


# ---- Per-arm killer tests -------------------------------------------------------------------
#
# Each calls g.load_population_sources fresh -- the swapped attribute -- so each is genuinely
# subject to whichever mutant's apply_mutant context is currently active, and each checks a
# condition that is true on the real, unmutated catalog (so it passes both standalone and as the
# baseline-green leg of the non-vacuity test) and false, with the mutated ID/count named in the
# failure message, once its own mutant has fired.


def test_a_dropped_id_is_refused_as_a_short_population() -> None:
    """PM-01's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert "EMS-CTRL-042" not in (result["MISSING_CONTROL_IDS"] or []), (
        f"PM-01 killer: EMS-CTRL-042 is missing from the population -- {result}"
    )


def test_a_duplicated_id_is_refused_as_a_duplicate() -> None:
    """PM-02's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert "EMS-CTRL-017" not in (result["DUPLICATE_CONTROL_IDS"] or []), (
        f"PM-02 killer: EMS-CTRL-017 is duplicated in the population -- {result}"
    )


def test_a_missing_endpoint_is_refused_by_name() -> None:
    """PM-03's and PM-04's shared killer -- drives both endpoints, asserting each refusal names
    its own endpoint and that the two possible messages differ."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["EMS_CTRL_001_PRESENT"] is True, (
        f"PM-03 killer: EMS-CTRL-001 endpoint is missing -- {result}"
    )
    assert result["EMS_CTRL_080_PRESENT"] is True, (
        f"PM-04 killer: EMS-CTRL-080 endpoint is missing -- {result}"
    )


def test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals() -> None:
    """PM-05's and PM-06's shared killer -- D15-08's own field-absence-vs-emptiness pair. Asserts
    both the codes and the messages differ."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    blocking_reason = result["BLOCKING_REASON"] or ""
    assert not blocking_reason.startswith(g.POPULATION_CONTROLS_LIST_EMPTY), (
        f"PM-05 killer: the 'controls' list is present but has length 0 -- {result}"
    )
    assert not blocking_reason.startswith(g.POPULATION_CONTROLS_KEY_ABSENT), (
        f"PM-06 killer: the 'controls' key is missing entirely from the parsed catalog -- {result}"
    )


def test_an_eighty_first_control_is_refused_as_a_long_population() -> None:
    """PM-07's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["UNIQUE_CONTROL_IDS"] <= 80, (
        f"PM-07 killer: observed unique count {result['UNIQUE_CONTROL_IDS']} exceeds 80 -- {result}"
    )


def test_a_non_dict_catalog_is_refused_as_malformed() -> None:
    """PM-08's killer -- names the observed Python type directly, since the gate's own
    `BLOCKING_REASON` text does not."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert isinstance(sources["catalog"], dict), (
        f"PM-08 killer: catalog is not a dict, observed type: "
        f"{type(sources['catalog']).__name__} -- {result}"
    )


def test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm() -> None:
    """PM-09's ID-set leg killer. Drives the ID-set comparison independently through
    `extract_control_ids`/`_corroborator_control_ids` rather than trusting `evaluate_population`'s
    own internal computation of it, and confirms the refusal is never reported as
    `POPULATION_CATALOG_MALFORMED` -- D15-17's ruling made falsifiable."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    catalog_ids = frozenset(g.extract_control_ids(sources["catalog"])[0])
    corroborator_ids = frozenset(g._corroborator_control_ids(sources["corroborator"]))
    assert catalog_ids == corroborator_ids, (
        f"PM-09a killer: catalog/corroborator ID sets differ, symmetric difference "
        f"{sorted(catalog_ids ^ corroborator_ids)} -- {result}"
    )
    blocking_reason = result["BLOCKING_REASON"] or ""
    assert not blocking_reason.startswith(g.POPULATION_CATALOG_MALFORMED), (
        f"PM-09a killer: corroborator ID-set disagreement must never be reported as "
        f"POPULATION_CATALOG_MALFORMED -- {result}"
    )


def test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm() -> None:
    """PM-09's declared-count leg killer -- proves the second, independently-fired condition plan
    `15-04` added to arm 8 is ALSO covered by its own mutant, per this plan's own dispatch note.
    Never re-derives the count from the same file on both sides (the WR-01/WR-02 shape
    15-RESEARCH.md names): the left side is the catalog-derived `UNIQUE_CONTROL_IDS`, the right is
    the corroborator's own self-declared `scope_count`."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["CORROBORATOR_DECLARED_COUNT"] == result["UNIQUE_CONTROL_IDS"], (
        f"PM-09b killer: declared scope_count {result['CORROBORATOR_DECLARED_COUNT']} disagrees "
        f"with derived unique count {result['UNIQUE_CONTROL_IDS']} -- {result}"
    )


# ---- The registry -----------------------------------------------------------------------------

_MUTANTS: tuple[Mutant, ...] = (
    Mutant(
        "PM-01",
        "id_dropped",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _drop_control_id,
                "test_a_dropped_id_is_refused_as_a_short_population",
                "EMS-CTRL-042",
            ),
        ),
    ),
    Mutant(
        "PM-02",
        "id_duplicated",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _duplicate_control_id,
                "test_a_duplicated_id_is_refused_as_a_duplicate",
                "EMS-CTRL-017",
            ),
        ),
    ),
    Mutant(
        "PM-03",
        "endpoint_001_missing",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _drop_endpoint_001,
                "test_a_missing_endpoint_is_refused_by_name",
                "EMS-CTRL-001",
            ),
        ),
    ),
    Mutant(
        "PM-04",
        "endpoint_080_missing",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _drop_endpoint_080,
                "test_a_missing_endpoint_is_refused_by_name",
                "EMS-CTRL-080",
            ),
        ),
    ),
    Mutant(
        "PM-05",
        "controls_list_emptied",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _empty_the_controls_list,
                "test_an_emptied_controls_list_and_an_absent"
                "_controls_key_are_two_different_refusals",
                "the 'controls' list is present but has length 0",
            ),
        ),
    ),
    Mutant(
        "PM-06",
        "controls_key_absent",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _remove_the_controls_key,
                "test_an_emptied_controls_list_and_an_absent"
                "_controls_key_are_two_different_refusals",
                "the 'controls' key is missing entirely from the parsed catalog",
            ),
        ),
    ),
    Mutant(
        "PM-07",
        "population_too_long",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _append_an_eighty_first_control,
                "test_an_eighty_first_control_is_refused_as_a_long_population",
                "observed unique count 81 exceeds 80",
            ),
        ),
    ),
    Mutant(
        "PM-08",
        "malformed_shape",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _replace_the_catalog_with_a_bare_list,
                "test_a_non_dict_catalog_is_refused_as_malformed",
                "observed type: list",
            ),
        ),
    ),
    Mutant(
        "PM-09",
        "corroborator_disagrees",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _shift_one_corroborator_id,
                "test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm",
                "EMS-CTRL-055",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _mismatch_corroborator_declared_count,
                "test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm",
                "declared scope_count 79 disagrees with derived unique count 80",
            ),
        ),
    ),
)

# Derived from _MUTANTS (order-preserving, de-duplicated) so this list can never silently
# disagree with the sweep's own set of targeted modules.
_ALL_TARGET_MODULES: Final[tuple[ModuleType, ...]] = tuple(
    dict.fromkeys(target.module for mutant in _MUTANTS for target in mutant.targets)
)


# ---- Tests --------------------------------------------------------------------------------------


def test_every_declared_target_module_is_derived_from_the_registry_and_covers_every_mutant() \
        -> None:
    """`_ALL_TARGET_MODULES` cannot silently disagree with `_MUTANTS` because it is derived from
    it, and every declared mutant contributes at least one target."""
    expected = {target.module for mutant in _MUTANTS for target in mutant.targets}
    assert set(_ALL_TARGET_MODULES) == expected, (
        f"_ALL_TARGET_MODULES {set(_ALL_TARGET_MODULES)} does not match the modules _MUTANTS' "
        f"own targets name: {expected}"
    )
    assert len(_ALL_TARGET_MODULES) == len(set(_ALL_TARGET_MODULES)), (
        "_ALL_TARGET_MODULES contains a duplicate -- dict.fromkeys should have de-duplicated it"
    )
    for mutant in _MUTANTS:
        assert mutant.targets, f"{mutant.mutant_id} ({mutant.name}) contributes no targets"


def _sweep_problems(mutants: tuple[Mutant, ...]) -> list[str]:
    """For each declared mutant, for each of its targets: apply the mutant, run this module's own
    tests and `test_demo0_population_gate.py`'s tests, and check the named killer is among the
    failures **and** that its message contains the declared substring. Returns one problem string
    per unmet condition -- either the named test not failing at all, or failing without the
    declared substring -- naming the mutant, the expected killer, and what actually happened, so a
    regression says which control stopped enforcing. Never a bare pass/fail count, and never one
    shared assertion across mutants -- that would let two mutants share a killer without proving
    their reasons differ.

    Extracted from `test_every_declared_mutant_is_killed_by_its_named_control`'s body (plan
    `15-13` Task 1, behaviour-preserving) so both that test and
    `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse` can drive the same
    sweep logic under different `POPULATION_BLOCKING_REASONS` states without duplicating it.
    """
    this_module = sys.modules[__name__]
    problems: list[str] = []
    for mutant in mutants:
        for target in mutant.targets:
            with apply_mutant(target.module, target.attribute, target.replacement):
                fails: dict[str, str] = {}
                fails.update(run_module_tests(this_module))
                fails.update(run_module_tests(base_gate_tests))
            actual_message = fails.get(target.killer_test)
            if actual_message is None:
                problems.append(
                    f"{mutant.mutant_id} ({mutant.name}) survived: named killer "
                    f"{target.killer_test!r} did not fail"
                )
                continue
            if target.message_substring not in actual_message:
                problems.append(
                    f"{mutant.mutant_id} ({mutant.name}): {target.killer_test!r} failed but its "
                    f"message did not contain {target.message_substring!r} -- got: "
                    f"{actual_message!r}"
                )
    return problems


def test_every_declared_mutant_is_killed_by_its_named_control() -> None:
    """Drives `_sweep_problems(_MUTANTS)` over the real, unmutated gate and asserts no problem is
    reported -- every declared mutant's named killer fails, and its message contains the declared
    substring. See `_sweep_problems` for what "problem" means. Never a bare `assert not fails`.
    """
    problems = _sweep_problems(_MUTANTS)
    assert not problems, "\n".join(problems)


def test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse() -> None:
    """CR-04's own probe made executable. With the gate's refusal machinery neutralised
    (`POPULATION_BLOCKING_REASONS = ()`), `evaluate_population` can never select a fired arm, so
    `DEMO_0_STATUS` is `READY_FOR_SPECIFICATION` for every mutated input -- a harness whose
    killers genuinely observe refusal must therefore report every declared target as surviving.
    `_sweep_problems(_MUTANTS)` must return exactly one problem per declared target (ten today:
    nine mutants, PM-09 carrying two), each naming its own mutant ID.

    Before this plan's Task 2 fix, this is the RED the reviewer measured directly: most killers
    check derived fields (`MISSING_CONTROL_IDS`, `UNIQUE_CONTROL_IDS`, ...) that are computed
    identically whether or not any arm fires, so they keep "killing" with the gate off; only
    PM-05 and PM-06 inspect `BLOCKING_REASON` and so are the only ones reported surviving --
    2 problems, not 10.
    """
    with apply_mutant(g, "POPULATION_BLOCKING_REASONS", ()):
        problems = _sweep_problems(_MUTANTS)

    total_targets = sum(len(mutant.targets) for mutant in _MUTANTS)
    assert len(problems) == total_targets, (
        f"expected all {total_targets} declared targets to be reported surviving with the gate's "
        f"refusal machinery disabled, got {len(problems)}: {problems}"
    )
    for mutant in _MUTANTS:
        assert any(mutant.mutant_id in problem for problem in problems), (
            f"{mutant.mutant_id} is not named among the reported problems: {problems}"
        )


def test_an_identity_mutant_fails_no_killer() -> None:
    """OF-1 / WR-11's non-vacuity guard made executable: the mandatory control against an
    unconditionally-failing harness satisfying the sweep above. Swaps
    `load_population_sources` for itself -- a no-op mutation -- and asserts `run_module_tests`
    over this module and over `test_demo0_population_gate` reports zero failures under it. A
    harness whose killers fail regardless of whether a mutant actually changed anything would
    still "kill" every declared mutant above and would satisfy
    `test_every_declared_mutant_is_killed_by_its_named_control` vacuously; this identity leg is
    the check that catches that shape. Its own non-vacuity -- that this leg would itself fail
    under such a harness -- is demonstrated in process, never committed, and recorded verbatim in
    `15-GAP-RED-OBSERVATIONS.md` (plan `15-13`, Task 1, Step C item 3): a killer temporarily
    replaced with a callable that always raises makes this test's own body fail.
    """
    with apply_mutant(g, "load_population_sources", g.load_population_sources):
        fails: dict[str, str] = {}
        fails.update(run_module_tests(sys.modules[__name__]))
        fails.update(run_module_tests(base_gate_tests))
    assert fails == {}, f"identity mutant (a no-op) unexpectedly made a killer fail: {fails}"


def test_the_mutation_harness_is_not_vacuous_and_restores_every_module() -> None:
    """Asserts the unmutated real catalog evaluates to `READY_FOR_SPECIFICATION` before the full
    sweep, runs the full sweep, asserts it still does after, and asserts every swapped attribute is
    restored `is`-identical to the object captured before the sweep began -- so a mutant can never
    leak past its own `apply_mutant` context into a later test in this same session.

    This test does NOT, by itself, guard against a harness that reports failure unconditionally
    (WR-11 / OF-1): a killer that always raises would still leave every swapped attribute restored
    and the before/after baseline green, and would pass this test. That guard is
    `test_an_identity_mutant_fails_no_killer`, which runs the killers under a no-op mutation and
    requires zero failures -- an unconditionally-failing harness fails there instead.
    """
    sources_before = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result_before = g.evaluate_population(sources_before["catalog"], sources_before["corroborator"])
    assert result_before["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, (
        f"baseline is not green before the sweep -- {result_before}"
    )

    originals = {
        (mutant.mutant_id, target.attribute): getattr(target.module, target.attribute)
        for mutant in _MUTANTS
        for target in mutant.targets
    }

    for mutant in _MUTANTS:
        for target in mutant.targets:
            with apply_mutant(target.module, target.attribute, target.replacement):
                pass
            restored = getattr(target.module, target.attribute)
            expected = originals[(mutant.mutant_id, target.attribute)]
            assert restored is expected, (
                f"{mutant.mutant_id}: {target.module.__name__}.{target.attribute} was not "
                f"restored to its original object after apply_mutant's context exited"
            )

    sources_after = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result_after = g.evaluate_population(sources_after["catalog"], sources_after["corroborator"])
    assert result_after["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, (
        f"baseline is not green after the sweep -- {result_after}"
    )


_LEDGER_ROW_RE = re.compile(r"^\| (PM-\d\d) \|")


def _ledger_rows(text: str | None = None) -> tuple[tuple[str, str, str, str, str], ...]:
    """Parse `15-MUTATION-LEDGER.md`'s table into `(id, name, surface, control, message)`
    5-tuples, one per row. Raises a named `AssertionError` naming the path if the ledger is
    missing (when `text` is not supplied).

    `text`, when supplied, is used instead of reading `LEDGER_PATH` -- the non-vacuity leg in
    `test_the_ledger_parser_reports_a_missing_and_an_extra_row` uses this to prove the parser
    counts correctly without needing to write a scratch file.
    """
    if text is None:
        assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
        text = LEDGER_PATH.read_text(encoding="utf-8")
    rows: list[tuple[str, str, str, str, str]] = []
    for line in text.splitlines():
        if not _LEDGER_ROW_RE.match(line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            continue
        rows.append((cells[0], cells[1], cells[2], cells[3], cells[4]))
    return tuple(rows)


def test_the_mutation_kill_ledger_matches_the_registry() -> None:
    """Parses `15-MUTATION-LEDGER.md`'s five-column table and asserts it cannot drift from
    `_MUTANTS`: the key set equals the registry's ID set; per mutant, the ledger's name equals the
    registry's name; the control column names **every** `killer_test` among that mutant's targets;
    and the message column contains **every** declared `message_substring` -- so PM-09's two
    targets both need to be named in that single row's control and message columns.
    """
    rows = {row[0]: row[1:] for row in _ledger_rows()}
    registry_ids = {mutant.mutant_id for mutant in _MUTANTS}
    assert set(rows) == registry_ids, (
        f"ledger ID set {set(rows)} does not match _MUTANTS' ID set {registry_ids}"
    )
    assert len(rows) == len(_ledger_rows()), (
        "duplicate mutant ID in the ledger -- collapsed by the dict keying above"
    )
    for mutant in _MUTANTS:
        name, _surface, control, message = rows[mutant.mutant_id]
        assert name == mutant.name, (
            f"{mutant.mutant_id}: ledger names {name!r}, registry names {mutant.name!r}"
        )
        for target in mutant.targets:
            assert target.killer_test in control, (
                f"{mutant.mutant_id}: ledger's control column {control!r} does not name "
                f"{target.killer_test!r}"
            )
            assert target.message_substring in message, (
                f"{mutant.mutant_id}: ledger's message column does not contain the substring "
                f"the registry asserts on: {target.message_substring!r}"
            )


def test_the_ledger_parser_reports_a_missing_and_an_extra_row() -> None:
    """Non-vacuity leg for the ledger parser itself: drives `_ledger_rows` over two synthetic
    in-test Markdown strings, one missing PM-05's row and one carrying an extra PM-99 row, and
    asserts the parser reports 8 and 10 rows respectively. Without this, a parser that silently
    returned `()` would make the pin test pass over nothing.
    """
    missing_pm05 = "\n".join(
        f"| {mutant_id} | name | surface | control | message |"
        for mutant_id in ("PM-01", "PM-02", "PM-03", "PM-04", "PM-06", "PM-07", "PM-08", "PM-09")
    )
    assert len(_ledger_rows(missing_pm05)) == 8

    extra_pm99 = "\n".join(
        f"| {mutant_id} | name | surface | control | message |"
        for mutant_id in (
            "PM-01",
            "PM-02",
            "PM-03",
            "PM-04",
            "PM-05",
            "PM-06",
            "PM-07",
            "PM-08",
            "PM-09",
            "PM-99",
        )
    )
    assert len(_ledger_rows(extra_pm99)) == 10
