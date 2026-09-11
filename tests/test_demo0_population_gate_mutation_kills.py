"""Mutation-kill proof for the 80-control population gate (D15-08, D15-17, AUTH-03, ROADMAP SC3).

Eleven named mutants, PM-01..PM-11, each swap the ONLY impure module attribute
`hayes_verify.demo0_population_gate.load_population_sources` for a replacement that returns the
real, once-loaded EMS sources with exactly one deliberate corruption applied -- never a fixture
file on disk, so the sweep performs one file read total and spawns no subprocess (15-RESEARCH.md
Pitfall 4). GC-IN-04 (gap-closure plan `15-19`): the reason a per-arm refusal is genuinely proven
is `_sweep_problems`'s own steps 2-3 (below), which call the REAL, unmutated `evaluate_population`
independently of any killer test and check its `DEMO_0_STATUS`/`BLOCKING_REASON` directly against
each target's declared `expected_reason_code`/`message_substring`. Every named killer test shares
one uniform body shape -- "load fresh, call the gate, assert READY" -- so steps 4-5 (a killer
fails, and its own message contains the gate's exact `BLOCKING_REASON`) can tell that *some*
declared mutant killed it, never *which* one; the per-arm guarantee is carried entirely by steps
2-3, not by the killer's own text. The current counts, 11 mutants and 17 targets, are pinned to
`_MUTANTS` by `test_the_module_docstring_figures_match_the_registry`, never hand-counted
(`total_targets = sum(len(mutant.targets) for mutant in _MUTANTS)`), so this docstring's own
figures cannot silently drift from `_MUTANTS` the way this same opening paragraph once did
(GC-IN-04 measured this paragraph's mutant count and ID range stale, still naming only the first
nine mutants, when the registry already held eleven; GC2-IN-05 measured this same paragraph
citing a test that asserted neither figure, and PM-09's own count below stale at "three").
SC3's "absence and emptiness of the fields it reads, not only wrong values" is made executable
here as field-absence (PM-06) and field-emptiness (PM-05), genuinely distinct mutation operators
per D15-08.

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
2. **PM-09 carries more than one independently-killed target.** Plan `15-04`'s own disclosed
   deviation widened arm 9 (`POPULATION_CORROBORATOR_DISAGREEMENT`) beyond an ID-set comparison to
   ALSO fire on a declared-count mismatch -- two independent fired conditions under one reason
   code. A single PM-09 mutant disabling only one condition would leave the other unproven --
   exactly the "one leg passes with the feature disabled" shape this plan exists to prevent.
   `_MUTANTS` therefore keeps the PM-01..PM-11 identity (eleven `Mutant` entries, eleven ledger
   rows) but gives `Mutant("PM-09", ...)` SIX `MutantTarget`s, each with its own killer test
   (four distinct killers, some shared across legs, pinned by
   `test_the_module_docstring_figures_match_the_registry`) and its own message substring: leg a
   (`_shift_one_corroborator_id`, ID-set disagreement), leg b
   (`_mismatch_corroborator_declared_count`, declared-count disagreement), legs c/d
   (`_drop_corroborator_scope_count_key` / `_empty_corroborator_scope_count_value`, WR-03's
   unreadable-`scope_count` shapes), and legs e/f
   (`_append_unusable_corroborator_entry` / `_append_duplicate_corroborator_entry`, GC-WR-05's
   unusable/duplicate corroborator entries, gap-closure plan `15-19`). PM-11 similarly carries two
   targets sharing one killer (CR-03's ABSENT/EMPTY `control_id` legs on the catalog side). This
   widens the original plan's literal "nine distinct message substrings" acceptance criterion to
   fifteen at plan `15-13`'s close and seventeen after plan `15-19` -- measured and disclosed, not
   silently absorbed.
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
from hayes_verify.demo0_git_reader import resolve_head_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "15-authority-resolution-discovery"
    / "15-MUTATION-LEDGER.md"
)
_EMS_ROOT: Final[Path] = (REPO_ROOT / "../ems").resolve()

# IN-07, harness half: the harness reads the real sources at the resolved EMS HEAD commit -- a
# blob read, never the working tree -- so `_REAL_SOURCES` below (and every killer's own fresh
# `g.load_population_sources` call) is proven against the same authoritative content D15-01 names,
# not against `CANDIDATE` content that could differ from it.
_EMS_IDENTITY: Final[dict] = resolve_head_commit(repository_root=_EMS_ROOT)
assert _EMS_IDENTITY["provider_error"] is None, (
    f"module-scope resolution of the EMS HEAD commit failed: {_EMS_IDENTITY['provider_error']}"
)
_EMS_COMMIT: Final[str] = _EMS_IDENTITY["commit"]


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
    # CR-04: the reason code the gate's own BLOCKING_REASON must start with -- checked
    # independently of the killer test's own assertion message (see _sweep_problems).
    expected_reason_code: str
    # Text that must appear inside the gate's BLOCKING_REASON, e.g.
    # "POPULATION_SHORT: observed unique count 79" -- never text the killer wrote itself.
    message_substring: str


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    name: str
    targets: tuple[MutantTarget, ...]


# ---- The real sources, loaded ONCE at module scope, before any mutant is ever applied ----------
# IN-07 (harness half): loaded at the resolved commit -- a BLOB read, never CANDIDATE.

_REAL_SOURCES: Final[dict] = g.load_population_sources(
    ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT
)
assert _REAL_SOURCES["load_error"] is None, (
    f"module-scope load of the real EMS population sources failed: {_REAL_SOURCES['load_error']}"
)
assert _REAL_SOURCES["read_mode"] == g.READ_MODE_BLOB, (
    f"module-scope load of the real EMS population sources was not a blob read -- {_REAL_SOURCES}"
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


def _drop_corroborator_scope_count_key(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's ABSENT scope_count leg (`c`, WR-03): the corroborator's `scope_count` key is
    deleted entirely -- an unreadable declared count must itself disagree, never silently switch
    the declared-count leg off. The ID sets are untouched, isolating this leg from PM-09a/b."""
    sources = _fresh_sources()
    sources["corroborator"].pop("scope_count", None)
    return sources


def _empty_corroborator_scope_count_value(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's EMPTY scope_count leg (`d`, WR-03): `scope_count` becomes `""` -- present but not a
    plain `int`, so it must disagree the same way an absent key does. The ID sets are untouched,
    isolating this leg from PM-09a/b."""
    sources = _fresh_sources()
    sources["corroborator"]["scope_count"] = ""
    return sources


def _append_unusable_corroborator_entry(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's UNUSABLE leg (`e`, GC-WR-05): append `{"name": "no id"}` -- an entry with no
    `control_id` at all -- to the real corroborator's `controls`, leaving `scope_count` and every
    existing ID untouched. All 80 real IDs stay intact, so the ID-set comparison alone cannot
    catch it; only naming the unusable entry by index (or the entry-count-vs-scope_count leg)
    can."""
    sources = _fresh_sources()
    sources["corroborator"]["controls"].append({"name": "no id"})
    return sources


def _append_duplicate_corroborator_entry(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-09's DUPLICATE leg (`f`, GC-WR-05): append a second copy of the corroborator's own
    EMS-CTRL-055 entry. The unique ID set is untouched (the duplicate contributes no new ID), so
    the ID-set comparison alone cannot catch it; only the corroborator's own duplicate-ID check
    (or the entry-count-vs-scope_count leg) can."""
    sources = _fresh_sources()
    controls = sources["corroborator"]["controls"]
    for entry in controls:
        if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-055":
            controls.append(dict(entry))
            break
    return sources


def _substitute_control_id(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-10 (`id_substituted`, CR-02): EMS-CTRL-050's entry becomes EMS-CTRL-081 in BOTH the
    catalog and the corroborator. The unique count stays 80 (SHORT/LONG do not fire) and the two
    sources still agree exactly (arm 9 does not fire), so only a direct membership check against
    `EXPECTED_CONTROL_IDS` catches it."""
    sources = _fresh_sources()
    for entry in sources["catalog"]["controls"]:
        if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-050":
            entry["control_id"] = "EMS-CTRL-081"
    corroborator_controls = sources["corroborator"].get("controls")
    if isinstance(corroborator_controls, list):
        for entry in corroborator_controls:
            if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-050":
                entry["control_id"] = "EMS-CTRL-081"
    return sources


def _drop_control_id_key(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-11's ABSENT leg (`control_id_unusable`, CR-03): EMS-CTRL-050's catalog entry loses its
    `control_id` key entirely -- must be refused as malformed by index, never silently dropped."""
    sources = _fresh_sources()
    for entry in sources["catalog"]["controls"]:
        if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-050":
            del entry["control_id"]
            break
    return sources


def _empty_control_id_value(
    *, ems_repository_root: Path | None = None, commit: str | None = None
) -> dict:
    """PM-11's EMPTY leg (`control_id_unusable`, CR-03): EMS-CTRL-050's `control_id` becomes `""`
    -- present but unusable, must be refused as malformed the same way the absent key is."""
    sources = _fresh_sources()
    for entry in sources["catalog"]["controls"]:
        if isinstance(entry, dict) and entry.get("control_id") == "EMS-CTRL-050":
            entry["control_id"] = ""
            break
    return sources


# ---- Per-arm killer tests -------------------------------------------------------------------
#
# CR-04's fix: every killer fails on the GATE's own output -- DEMO_0_STATUS and BLOCKING_REASON --
# never on a derived field or the mutated input itself, so a killer that "passes" with the gate's
# refusal machinery disabled (POPULATION_BLOCKING_REASONS = ()) is a defect, not a feature.
# `_sweep_problems` (below) independently checks each target's `expected_reason_code` and
# `message_substring` against the gate's own `BLOCKING_REASON`; the killer's own job is only to
# fail when the gate does not read READY_FOR_SPECIFICATION with no blocking reason -- never to
# assert which reason fired, so it cannot supply its own text to satisfy the sweep.
# Each calls g.load_population_sources fresh -- the swapped attribute -- so each is genuinely
# subject to whichever mutant's apply_mutant context is currently active, and each passes on the
# real, unmutated catalog (so it passes both standalone and as the baseline-green leg of the
# non-vacuity test).


def test_a_dropped_id_is_refused_as_a_short_population() -> None:
    """PM-01's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-01 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_duplicated_id_is_refused_as_a_duplicate() -> None:
    """PM-02's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-02 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_missing_endpoint_is_refused_by_name() -> None:
    """PM-03's and PM-04's shared killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-03/PM-04 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals() -> None:
    """PM-05's and PM-06's shared killer -- D15-08's own field-absence-vs-emptiness pair. The two
    codes and messages are proven distinct by `_sweep_problems`'s independent per-target
    `expected_reason_code`/`message_substring` check against `BLOCKING_REASON`, not by this
    killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-05/PM-06 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_an_eighty_first_control_is_refused_as_a_long_population() -> None:
    """PM-07's killer."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-07 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_non_dict_catalog_is_refused_as_malformed() -> None:
    """PM-08's killer -- consults the gate's own result. The old version asserted a Python
    `isinstance` check on the mutated catalog directly and never consulted the gate's own output
    at all (CR-04); that check is removed."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-08 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm() -> None:
    """PM-09's ID-set leg killer. `_sweep_problems` independently confirms the refusal is reported
    as `POPULATION_CORROBORATOR_DISAGREEMENT`, never `POPULATION_CATALOG_MALFORMED` -- D15-17's
    ruling made falsifiable against the gate's own `BLOCKING_REASON`, not this killer's own
    recomputed set comparison (CR-04)."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-09a killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm() -> None:
    """PM-09's declared-count leg killer -- proves the second, independently-fired condition plan
    `15-04` added to arm 8 is ALSO covered by its own mutant, per this plan's own dispatch note."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-09b killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_corroborator_without_a_readable_scope_count_is_refused_by_its_own_arm() -> None:
    """PM-09's ABSENT (`c`) and EMPTY (`d`) `scope_count` legs' shared killer (WR-03)."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-09c/PM-09d killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm() -> None:
    """PM-09's UNUSABLE (`e`) and DUPLICATE (`f`) legs' shared killer (GC-WR-05): a corroborator
    entry the gate cannot use, or a duplicated corroborator ID, must never be read as agreement
    through the ID-set comparison alone."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-09e/PM-09f killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_a_substituted_id_is_refused_as_an_id_set_mismatch() -> None:
    """PM-10's killer (CR-02)."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-10 killer -- gate refused: {result['BLOCKING_REASON']}"
    )


def test_an_entry_without_a_usable_control_id_is_refused_as_malformed() -> None:
    """PM-11's ABSENT and EMPTY `control_id` legs' shared killer (CR-03)."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY and result["BLOCKING_REASON"] is None, (
        f"PM-11 killer -- gate refused: {result['BLOCKING_REASON']}"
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
                g.POPULATION_SHORT,
                "observed unique count 79 is short of 80",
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
                g.POPULATION_DUPLICATE_IDS,
                "duplicate control IDs: ['EMS-CTRL-017']",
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
                g.POPULATION_ENDPOINT_MISSING,
                "missing endpoint ID(s): ['EMS-CTRL-001']",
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
                g.POPULATION_ENDPOINT_MISSING,
                "missing endpoint ID(s): ['EMS-CTRL-080']",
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
                g.POPULATION_CONTROLS_LIST_EMPTY,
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
                g.POPULATION_CONTROLS_KEY_ABSENT,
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
                g.POPULATION_LONG,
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
                g.POPULATION_CATALOG_MALFORMED,
                "the parsed catalog is not a dict, or its 'controls' value is present but not "
                "a list",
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
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "ID sets differ, symmetric difference: ['EMS-CTRL-055', 'EMS-CTRL-999']",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _mismatch_corroborator_declared_count,
                "test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm",
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "declared scope_count 79 disagrees with derived unique count 80",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _drop_corroborator_scope_count_key,
                "test_a_corroborator_without_a_readable_scope_count_is_refused_by_its_own_arm",
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "corroborator declares no readable scope_count (observed: key absent)",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _empty_corroborator_scope_count_value,
                "test_a_corroborator_without_a_readable_scope_count_is_refused_by_its_own_arm",
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "corroborator declares no readable scope_count (observed: '')",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _append_unusable_corroborator_entry,
                "test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm",
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "corroborator entries without a usable string control_id at indices [80]",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _append_duplicate_corroborator_entry,
                "test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm",
                g.POPULATION_CORROBORATOR_DISAGREEMENT,
                "duplicate corroborator control IDs: ['EMS-CTRL-055']",
            ),
        ),
    ),
    Mutant(
        "PM-10",
        "id_substituted",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _substitute_control_id,
                "test_a_substituted_id_is_refused_as_an_id_set_mismatch",
                g.POPULATION_ID_SET_MISMATCH,
                "missing: ['EMS-CTRL-050']; unexpected: ['EMS-CTRL-081']",
            ),
        ),
    ),
    Mutant(
        "PM-11",
        "control_id_unusable",
        (
            MutantTarget(
                g,
                "load_population_sources",
                _drop_control_id_key,
                "test_an_entry_without_a_usable_control_id_is_refused_as_malformed",
                g.POPULATION_CATALOG_MALFORMED,
                "catalog entries without a usable string control_id at indices",
            ),
            MutantTarget(
                g,
                "load_population_sources",
                _empty_control_id_value,
                "test_an_entry_without_a_usable_control_id_is_refused_as_malformed",
                g.POPULATION_CATALOG_MALFORMED,
                "catalog entries without a usable string control_id at indices",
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


_NUMBER_WORDS: Final[dict[int, str]] = {
    0: "zero",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
}


def test_the_module_docstring_figures_match_the_registry() -> None:
    """GC2-IN-05 items 3-4: the module docstring's opening paragraph hard-codes "11 mutants and
    17 targets" and names a test that asserts neither figure, and PM-09's own paragraph named a
    killer count of "three" where the measured count is four distinct killers. This test derives
    all three numbers from `_MUTANTS` itself -- `len(_MUTANTS)`, the total target count, and the
    count of distinct `killer_test` names across PM-09's own targets -- and asserts the module
    `__doc__` carries them, so a future change to `_MUTANTS` that does not also update the
    docstring fails here rather than drifting silently."""
    mutant_count = len(_MUTANTS)
    total_targets = sum(len(mutant.targets) for mutant in _MUTANTS)
    pm09 = next(mutant for mutant in _MUTANTS if mutant.mutant_id == "PM-09")
    pm09_distinct_killers = len({target.killer_test for target in pm09.targets})

    doc = __doc__ or ""
    counts_phrase = f"{mutant_count} mutants and {total_targets} targets"
    assert counts_phrase in doc, (counts_phrase, "not found in the module docstring")

    killer_word = _NUMBER_WORDS[pm09_distinct_killers]
    killers_phrase = f"({killer_word} distinct killers"
    assert killers_phrase in doc, (killers_phrase, "not found in the module docstring")


def _sweep_problems(mutants: tuple[Mutant, ...]) -> list[str]:
    """For each declared mutant, for each of its targets: apply the mutant, then (CR-04) check
    FIVE conditions, appending one problem string per unmet condition, naming the mutant, the
    expected killer, and what was actually observed, so a regression says which control stopped
    enforcing:

    1. The gate's own `evaluate_population`, called independently of any killer, on the mutated
       sources returned by `target.replacement` directly -- never trusting a killer's own
       recomputation of the same thing.
    2. `DEMO_0_STATUS` from that independent call is `BLOCKED` -- the mutant must make the real
       gate refuse, not merely make some other field look wrong.
    3. `BLOCKING_REASON` starts with `target.expected_reason_code + ":"` and contains
       `target.message_substring` -- matched against the GATE's own output, never against text a
       killer wrote itself (the CR-04/WR-11 self-fulfilling-substring defect this replaces).
    4. The named `killer_test`, run in-process alongside every other module-level test, is among
       the failures.
    5. That killer's own failure message contains the exact `BLOCKING_REASON` string computed in
       step 1 -- so the killer is provably failing because the real gate refused, not for some
       unrelated reason that happens to also raise.

    Extracted from `test_every_declared_mutant_is_killed_by_its_named_control`'s body (plan
    `15-13` Task 1, behaviour-preserving there; steps 1-3 and 5 added by Task 2) so both that test
    and `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse` can drive the
    same sweep logic under different `POPULATION_BLOCKING_REASONS` states without duplicating it.
    """
    this_module = sys.modules[__name__]
    problems: list[str] = []
    for mutant in mutants:
        for target in mutant.targets:
            label = f"{mutant.mutant_id} ({mutant.name})"
            with apply_mutant(target.module, target.attribute, target.replacement):
                mutated_sources = target.replacement(
                    ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT
                )
                gate_result = g.evaluate_population(
                    mutated_sources["catalog"], mutated_sources["corroborator"]
                )
                fails: dict[str, str] = {}
                fails.update(run_module_tests(this_module))
                fails.update(run_module_tests(base_gate_tests))

            blocking_reason = gate_result["BLOCKING_REASON"]

            if gate_result["DEMO_0_STATUS"] != g.DEMO_0_STATUS_BLOCKED:
                problems.append(
                    f"{label} survived: the gate's own evaluate_population did not refuse -- "
                    f"DEMO_0_STATUS={gate_result['DEMO_0_STATUS']!r}"
                )
                continue

            expected_prefix = f"{target.expected_reason_code}:"
            if blocking_reason is None or not blocking_reason.startswith(expected_prefix):
                problems.append(
                    f"{label}: BLOCKING_REASON {blocking_reason!r} does not start with "
                    f"{expected_prefix!r}"
                )
                continue
            if target.message_substring not in blocking_reason:
                problems.append(
                    f"{label}: BLOCKING_REASON {blocking_reason!r} does not contain the declared "
                    f"substring {target.message_substring!r}"
                )
                continue

            actual_message = fails.get(target.killer_test)
            if actual_message is None:
                problems.append(
                    f"{label} survived: named killer {target.killer_test!r} did not fail even "
                    f"though the gate refused with {blocking_reason!r}"
                )
                continue
            if blocking_reason not in actual_message:
                problems.append(
                    f"{label}: {target.killer_test!r} failed, but its own message did not "
                    f"contain the gate's BLOCKING_REASON {blocking_reason!r} -- got: "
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
    `_sweep_problems(_MUTANTS)` must return exactly one problem per declared target -- the count
    is derived below (`total_targets = sum(len(mutant.targets) for mutant in _MUTANTS)`), never a
    literal this docstring could drift from -- each naming its own mutant ID.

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
    sources_before = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    assert sources_before["read_mode"] == g.READ_MODE_BLOB, sources_before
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

    sources_after = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=_EMS_COMMIT)
    assert sources_after["read_mode"] == g.READ_MODE_BLOB, sources_after
    result_after = g.evaluate_population(sources_after["catalog"], sources_after["corroborator"])
    assert result_after["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, (
        f"baseline is not green after the sweep -- {result_after}"
    )


_LEDGER_ROW_RE = re.compile(r"^\| (PM-\d\d) \|")

# Plan 15-13 (CR-04): the historical `## The nine mutants, killed` table above this heading
# recorded kill claims that were not proof of refusal -- seven of nine "killed" with the gate's
# refusal loop disabled. `_ledger_rows` must never parse it again. Only text after this exact
# heading is the live registry.
#
# Plan 15-19 (GC-WR-05): re-pointed from "## Registry as amended by plan 15-13" to
# "## Registry as amended by plan 15-19" -- PM-09 gained two more legs (e, f), so the 15-13
# section is now itself history, kept byte-identical, superseded by a new amendment section at
# the end of the ledger. The 15-13 heading text is never reused; a fresh heading per amending
# plan is what lets `test_the_mutation_kill_ledger_matches_the_registry` keep proving the LIVE
# registry never drifts from `_MUTANTS`, without ever silently falling back to a stale table.
_LEDGER_AMENDED_HEADING: Final[str] = "## Registry as amended by plan 15-19"


def _ledger_rows(text: str | None = None) -> tuple[tuple[str, str, str, str, str], ...]:
    """Parse `15-MUTATION-LEDGER.md`'s table into `(id, name, surface, control, message)`
    5-tuples, one per row -- **only the text after `_LEDGER_AMENDED_HEADING`**. Raises a named
    `AssertionError` naming the path if the ledger is missing (when `text` is not supplied), and a
    second named `AssertionError` if the heading itself is absent from the text -- a ledger that
    lost its amendment heading must fail loudly, never silently fall back to parsing the
    historical table above it.

    `text`, when supplied, is used instead of reading `LEDGER_PATH` -- the non-vacuity leg in
    `test_the_ledger_parser_reports_a_missing_and_an_extra_row` uses this to prove the parser
    counts correctly, and ignores rows placed above the heading, without needing to write a
    scratch file.
    """
    if text is None:
        assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
        text = LEDGER_PATH.read_text(encoding="utf-8")
    assert _LEDGER_AMENDED_HEADING in text, (
        f"ledger text carries no {_LEDGER_AMENDED_HEADING!r} heading -- refusing to fall back to "
        f"parsing whatever table precedes it"
    )
    amended_text = text.split(_LEDGER_AMENDED_HEADING, 1)[1]
    rows: list[tuple[str, str, str, str, str]] = []
    for line in amended_text.splitlines():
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


_ALL_PM_IDS: Final[tuple[str, ...]] = (
    "PM-01",
    "PM-02",
    "PM-03",
    "PM-04",
    "PM-05",
    "PM-06",
    "PM-07",
    "PM-08",
    "PM-09",
    "PM-10",
    "PM-11",
)


def test_the_ledger_parser_reports_a_missing_and_an_extra_row() -> None:
    """Non-vacuity leg for the ledger parser itself: drives `_ledger_rows` over synthetic in-test
    Markdown strings, each carrying the amendment heading `_ledger_rows` now requires.

    Leg 1 (missing row): one missing PM-05's row -- 10 of `_ALL_PM_IDS`' 11 rows. Leg 2 (extra
    row): all 11 plus a synthetic PM-99 -- 12 rows. Without either leg, a parser that silently
    returned `()` would make the pin test pass over nothing. Leg 3 (plan 15-13, CR-04): a row
    placed ABOVE the heading is never counted -- proving the heading-scoped parse this plan
    added is not itself vacuous.
    """
    missing_pm05 = "\n".join(
        f"| {mutant_id} | name | surface | control | message |"
        for mutant_id in _ALL_PM_IDS
        if mutant_id != "PM-05"
    )
    assert len(_ledger_rows(_LEDGER_AMENDED_HEADING + "\n" + missing_pm05)) == len(_ALL_PM_IDS) - 1

    extra_pm99 = "\n".join(
        f"| {mutant_id} | name | surface | control | message |"
        for mutant_id in (*_ALL_PM_IDS, "PM-99")
    )
    assert len(_ledger_rows(_LEDGER_AMENDED_HEADING + "\n" + extra_pm99)) == len(_ALL_PM_IDS) + 1

    row_above_heading = "| PM-99 | name | surface | control | message |"
    rows_after_heading = "\n".join(
        f"| {mutant_id} | name | surface | control | message |" for mutant_id in _ALL_PM_IDS
    )
    text_with_row_above = (
        f"{row_above_heading}\n{_LEDGER_AMENDED_HEADING}\n{rows_after_heading}"
    )
    parsed = _ledger_rows(text_with_row_above)
    assert len(parsed) == len(_ALL_PM_IDS), (
        f"a row placed above {_LEDGER_AMENDED_HEADING!r} was counted -- got {len(parsed)} rows, "
        f"expected {len(_ALL_PM_IDS)}"
    )
    assert "PM-99" not in {row[0] for row in parsed}, (
        f"the row above the heading (PM-99) leaked into the parse: {parsed}"
    )

    try:
        _ledger_rows(rows_after_heading)
    except AssertionError as exc:
        assert _LEDGER_AMENDED_HEADING in str(exc), (
            f"missing-heading AssertionError did not name the heading: {exc}"
        )
    else:
        raise AssertionError(
            "_ledger_rows accepted text with no amendment heading instead of raising"
        )
