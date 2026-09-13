"""Mutation-kill proof that every one of `RUNTIME_GAP_CRITERIA`'s nine criteria, the status rule's
arm ordering, the `evidence` admission gate and the AA4 candidate-surface membership rule are
load-bearing (Phase 18 plan 18-06, D18-11 step 3, D18-12, D18-13, D18-15, T-18-57..T-18-66).

Eighteen named mutants, continuing plan 18-02's `M18-` id namespace from `M18-14`. Reproduces plan
18-02's harness shape fresh (`tests/test_demo0_component_reuse_matrix_mutation_kills.py` -- a frozen
`Mutant` dataclass, `apply_constant_mutant` restoring in a `finally`, a parsed-and-pinned Markdown
ledger, an `observe_red` one-liner helper) -- never imported, per this plan's own interfaces note.

**M18-31, M18-32, M18-33 (kind "fact_function", plan 18-09's own gap-closure correction).**
`18-REVIEW.md`'s warnings found `representation_carries_two_or_more_typed_sources` (G2-C1),
`blocked_run_persistence_is_fail_closed` (G3-C2) and `_test_is_collectable` used brittle
whole-file substring/co-occurrence heuristics despite their own docstrings describing structural
tracing. Plan 18-09 replaced all three with genuine `ast` structural extractors
(`_typed_sources_combined_in_function`, `_unpersisted_blocked_run_paths`, and a `tree.body`-only
search respectively); these three mutants swap the NEW extractor itself -- never a criterion's
already-derived outcome value, the class of defect `M18-14`..`M18-22` can never prove -- and each
killer calls the REAL fact function or extractor directly, exactly as `_kill_g2_c3_discovery_is_
load_bearing` (`M18-28`) does.

**M18-28 (kind "discovery", target `_discover_representation_combiner_path`), added by the
2026-09-13 code-review correction (CR-1).** M18-14..M18-27 all pre-date the fix to
`representation_reachable_from_aa4_governed_surface` (G2-C3): the review found that function's
carrier path was a hand-typed literal, so M18-19 (which only force-flips the criterion's
*outcome value*) could never prove the fact *function itself* -- specifically its now-real
`_discover_representation_combiner_path` discovery step -- load-bearing. M18-28 swaps that
discovery function for one returning `stream_adapter_aa4.py` (a real, tracked file living
outside every `AA4_SURFACE_PREFIXES` member -- this module's own G2-C3 docstring already names
it as the contrasting Phase 7 adapter outside the AA4 surface), and asserts the REAL,
un-forced `representation_reachable_from_aa4_governed_surface` -- called directly, never through
a `_FACT_FUNCTIONS` outcome-forcing wrapper -- reports `NOT_SATISFIED` under that mutation,
proving the `NOT_SATISFIED` branch this criterion's own fact function can produce is genuinely
reachable from repository state, closing the tautology class CR-1 identified.

**M18-14..M18-22 (kind "criterion", one per `RUNTIME_GAP_CRITERIA` entry, target
`_FACT_FUNCTIONS`).** Measured directly this session: swapping the criterion's own bare module
attribute (`setattr(g, criterion.fact_name, wrapper)`) has NO observable effect, because
`criterion_outcome` dispatches through the module-level `_FACT_FUNCTIONS` dict, itself built once
at import time as a snapshot of function OBJECTS -- the bare attribute is never re-read through
that path. `_FACT_FUNCTIONS` itself, by contrast, IS re-read fresh from the module's globals on
every call (exactly like `GAP_STATUS_RULE` inside `derive_gap_status`), so each mutant instead
swaps a shallow copy of the whole `_FACT_FUNCTIONS` dict with exactly its own criterion's entry
replaced by a wrapper: the wrapper calls the real fact function (so its `citations`/`facts` stay
genuine) and then force-overwrites just its `"outcome"` key to the opposite value (`SATISFIED` <->
`NOT_SATISFIED`, or for the gap-3 completeness criterion `OPEN_PENDING_UNPERFORMED_RULING` ->
`SATISFIED`) -- simulating a defect where that one criterion's real answer is never actually
consulted. Every OTHER criterion's entry in the patched dict is untouched. The shared killer
re-derives its gap's status from `gap_outcome_vector`/`derive_gap_status` and asserts the result
still equals the REAL, pre-mutation recorded (status, arm) -- unmutated, this holds trivially;
mutated, it holds only if the flipped criterion does NOT move the gap across an arm boundary.

**Four of the nine are honestly UNKILLED, not dropped (see `## Decorative criteria` in
`18-MUTATION-LEDGER.md`).** `G1-C1`/`G1-C2`: gap 1's real vector is already mixed (one SATISFIED,
two NOT_SATISFIED, arm `SOME_SATISFIED`) -- flipping either NOT_SATISFIED criterion alone still
leaves the vector mixed, so the arm does not move. `G3-C1`/`G3-C2`: gap 3's real vector carries
`OPEN_PENDING_UNPERFORMED_RULING` on `G3-C3`, and `RULING_OPEN_CAPS_AT_PARTIAL`'s own predicate
(`"OPEN_PENDING_UNPERFORMED_RULING" in outcomes`) fires regardless of the other two criteria's
values -- exactly D18-12's own intended dominance, which necessarily mutes `G3-C1`/`G3-C2` while the
ruling stays open. Both facts were measured by running the real, unmutated code (see the module
docstring's own worked table below), not asserted -- this file's `_MUTANTS` registry still declares
all nine, with `expected_kill=False` on these four, and `test_every_declared_mutant_is_killed_by_
its_named_control` asserts NO exception for them rather than silently omitting the check.

**M18-23, M18-25 (kind "ordering", target `derive_gap_status`).** Disclosed deviation from a literal
reading of this plan's own action text, in the same spirit as `18-02-SUMMARY.md`'s disclosed
"no module swap" deviation: a PURE reorder of `GAP_STATUS_RULE`'s tuple (swapping only
`RULING_OPEN_CAPS_AT_PARTIAL` and `ALL_SATISFIED`'s positions, or only `NONE_SATISFIED` and
`SOME_SATISFIED`'s) produces NO observable difference in `derive_gap_status`'s real output, because
each of these two arm pairs' predicates is mutually exclusive by construction (`ALL_SATISFIED`
requires every outcome literally equal `SATISFIED`; `RULING_OPEN_CAPS_AT_PARTIAL` requires at least
one `OPEN_PENDING_UNPERFORMED_RULING`; `NONE_SATISFIED` requires zero `SATISFIED` outcomes;
`SOME_SATISFIED` requires at least one `SATISFIED`) -- measured directly this session before
committing to this design. Each mutant instead swaps `derive_gap_status` itself for a wrapper that
intercepts exactly the vector shape the plan's own text names and returns the arm that a NAIVE,
weaker predicate (`ALL_SATISFIED` as "no NOT_SATISFIED present", or `SOME_SATISFIED` as "no
SATISFIED present and no OPEN present" -- both plausible, easy real-world bugs) would wrongly reach
if evaluated ahead of the cap; every other vector shape delegates to the real, captured
`derive_gap_status`. This demonstrates exactly what D18-12's arm ordering defends against: a cap
placed above a naive implementation of the arm it caps, not merely a cap placed above a strict one
(which, being disjoint from the cap by construction, needs no ordering defense at all).

**M18-24 (kind "ordering", target `GAP_STATUS_RULE`).** `SUPERSEDED_BY_PUBLISHED` and
`RULING_OPEN_CAPS_AT_PARTIAL` are NOT mutually exclusive (a `superseding_artifact` can be supplied
regardless of the vector's own contents), so swapping their relative positions in the REAL
`GAP_STATUS_RULE` tuple -- via `apply_constant_mutant`, restored in a `finally`, never editing the
declaration -- IS directly observable through the real, unmodified `derive_gap_status`: this is the
one ordering mutant that needed no function-swap trick.

**M18-26 (kind "admission", target `eligibility_authority_admission`).** Swaps
`demo0_source_classifier.eligibility_authority_admission` as imported into this module's own
namespace for a version that admits any classification, and asserts `evidence_citation` then
accepts `ROADMAP_DOCUMENT_PATH` (the September roadmap document, measured `CANDIDATE`/
`SOURCE_UNTRACKED`, refused by the real gate) instead of raising `RuntimeGapMatrixRefusedError`.

**M18-27 (kind "admission", target `derive_aa4_candidate_surface`).** Swaps the whole function for
one that walks the repository and treats a bare `*.candidate.json` filename suffix as membership,
ignoring classification and admission entirely -- this phase's own Critical Finding (D18-15),
reproduced as a permanent, killable control. The killer asserts the derived membership then differs
from `DECLARED_AA4_CANDIDATE_SURFACE`.

No test in this file names, publishes, or activates anything, and no test writes to `schemas/`,
`generated/`, `contracts/`, or `src/hayes_verify/` -- every mutation here is an in-process module
attribute swap, restored in a `finally`, and `test_the_harness_restores_every_swapped_attribute`
asserts the restoration held (including the four frozen, never-edited constants and the criteria
digest).

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_runtime_gap_matrix_mutation_kills.py --basetemp=.pytest-temp-18
"""

from __future__ import annotations

import contextlib
import json
import re
import shutil
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest
import test_demo0_component_reuse_matrix_mutation_kills as _plan_18_02

from hayes_verify import demo0_runtime_gap_matrix as g

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
GENERATED_MATRIX_PATH: Final[Path] = g.DEFAULT_OUTPUT_PATH
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "18-aa4-reuse-runtime-gap-classification"
    / "18-MUTATION-LEDGER.md"
)


@contextlib.contextmanager
def apply_constant_mutant(module: object, attribute: str, replacement: object):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. Reproduced fresh from plan 18-02's own harness; never imported (this file's own
    interfaces note)."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    target: str
    mutation: str
    killer: str
    message_substring: str
    kind: str  # "criterion" | "ordering" | "admission"
    expected_kill: bool = True


# ---- Real baselines, captured before any mutant is ever applied ---------------------------------


def _real_gap_status(gap_number: int) -> tuple[str, str]:
    vector = g.gap_outcome_vector(gap_number, repository_root=REPO_ROOT)
    derived = g.derive_gap_status(vector)
    return derived["status"], derived["arm"]


_REAL_GAP_STATUS_BY_NUMBER: Final[dict[int, tuple[str, str]]] = {
    gap_number: _real_gap_status(gap_number) for gap_number in (1, 2, 3)
}


def _real_outcome_by_criterion() -> dict[str, str]:
    outcomes: dict[str, str] = {}
    for gap_number in (1, 2, 3):
        vector = g.gap_outcome_vector(gap_number, repository_root=REPO_ROOT)
        for entry in vector:
            outcomes[entry["criterion_id"]] = entry["outcome"]
    return outcomes


_REAL_OUTCOME_BY_CRITERION: Final[dict[str, str]] = _real_outcome_by_criterion()

_REAL_DERIVE_GAP_STATUS: Final = g.derive_gap_status

_FLIP: Final[dict[str, str]] = {
    "SATISFIED": "NOT_SATISFIED",
    "NOT_SATISFIED": "SATISFIED",
    "OPEN_PENDING_UNPERFORMED_RULING": "SATISFIED",
}

# Measured directly (see module docstring's worked explanation): flipping either of these four
# criteria alone does not move its gap across an arm boundary, given the REAL vectors this session
# measured. Declared honestly rather than dropped (D18-11 step 3's own requirement).
_DECORATIVE_CRITERION_IDS: Final[frozenset[str]] = frozenset({"G1-C1", "G1-C2", "G3-C1", "G3-C2"})


# ---- A. Criterion mutants (M18-14..M18-22) -------------------------------------------------------


def _forced_outcome_fact(real_func: Callable[..., dict], forced_outcome: str) -> Callable:
    """Returns a replacement fact function that calls the real one (for genuine `citations`/
    `facts`) and then force-overwrites `"outcome"` -- simulating a defect where this one
    criterion's real answer is never actually consulted."""

    def _wrapped(*, repository_root: Path) -> dict:
        real_result = real_func(repository_root=repository_root)
        patched = dict(real_result)
        patched["outcome"] = forced_outcome
        patched["reason"] = f"MUTATED: outcome forced to {forced_outcome!r} (criterion mutant)"
        return patched

    return _wrapped


def _make_criterion_killer(criterion) -> Callable[[], None]:
    recorded = _REAL_GAP_STATUS_BY_NUMBER[criterion.gap_number]

    def _kill() -> None:
        vector = g.gap_outcome_vector(criterion.gap_number, repository_root=REPO_ROOT)
        derived = g.derive_gap_status(vector)
        current = (derived["status"], derived["arm"])
        assert current == recorded, (
            f"{criterion.criterion_id}: gap {criterion.gap_number} derived {current}, but the "
            f"recorded (pre-mutation) status/arm is {recorded}"
        )

    return _kill


def _criterion_mutants() -> tuple[Mutant, ...]:
    mutants: list[Mutant] = []
    for offset, criterion in enumerate(g.RUNTIME_GAP_CRITERIA):
        mutant_id = f"M18-{14 + offset:02d}"
        real_outcome = _REAL_OUTCOME_BY_CRITERION[criterion.criterion_id]
        forced = _FLIP[real_outcome]
        mutants.append(
            Mutant(
                mutant_id=mutant_id,
                # NOT criterion.fact_name: `criterion_outcome` dispatches through the module-level
                # `_FACT_FUNCTIONS` dict, built once at import time as a snapshot of function
                # OBJECTS -- `setattr(g, criterion.fact_name, ...)` alone never reaches that
                # dispatch (measured directly this session: the naive per-function swap produced
                # no observable effect at all). `_FACT_FUNCTIONS` itself IS read fresh from the
                # module's globals on every call, so swapping the whole dict (one entry patched)
                # is the genuinely observable mutation target.
                target="_FACT_FUNCTIONS",
                mutation=f"{criterion.criterion_id}: {real_outcome} -> {forced} (forced)",
                killer=f"_kill_{criterion.criterion_id.lower().replace('-', '_')}",
                message_substring=criterion.criterion_id,
                kind="criterion",
                expected_kill=criterion.criterion_id not in _DECORATIVE_CRITERION_IDS,
            )
        )
    return tuple(mutants)


_CRITERION_MUTANTS: Final[tuple[Mutant, ...]] = _criterion_mutants()
assert tuple(mt.mutant_id for mt in _CRITERION_MUTANTS) == tuple(
    f"M18-{i:02d}" for i in range(14, 23)
), "_CRITERION_MUTANTS lost, gained, or reordered an entry"

_CRITERION_KILLERS: Final[dict[str, Callable[[], None]]] = {
    mutant.mutant_id: _make_criterion_killer(criterion)
    for mutant, criterion in zip(_CRITERION_MUTANTS, g.RUNTIME_GAP_CRITERIA, strict=True)
}


def _patched_fact_functions(criterion) -> dict[str, Callable]:
    """A shallow copy of the real `_FACT_FUNCTIONS` dict with exactly `criterion`'s own entry
    replaced by its forced-outcome wrapper -- every other criterion's fact function is untouched
    and still reads real, unmutated facts."""
    real_outcome = _REAL_OUTCOME_BY_CRITERION[criterion.criterion_id]
    wrapped = _forced_outcome_fact(getattr(g, criterion.fact_name), _FLIP[real_outcome])
    patched = dict(g._FACT_FUNCTIONS)
    patched[criterion.criterion_id] = wrapped
    return patched


_CRITERION_REPLACEMENTS: Final[dict[str, dict[str, Callable]]] = {
    mutant.mutant_id: _patched_fact_functions(criterion)
    for mutant, criterion in zip(_CRITERION_MUTANTS, g.RUNTIME_GAP_CRITERIA, strict=True)
}


# ---- B. Ordering mutants (M18-23, M18-24, M18-25) ------------------------------------------------


def _broken_cap_below_all(vector, *, superseding_artifact=None):
    """M18-23's replacement for `derive_gap_status`: intercepts a vector with no `NOT_SATISFIED`
    present but at least one `OPEN_PENDING_UNPERFORMED_RULING` -- an all-satisfied-plus-open vector
    -- and returns `RESOLVED`/`ALL_SATISFIED`, simulating `ALL_SATISFIED` implemented as "no
    failures" and checked ahead of the ruling-open cap. Every other vector delegates to the real,
    captured function."""
    outcomes = tuple(entry["outcome"] if isinstance(entry, dict) else entry for entry in vector)
    if (
        superseding_artifact is None
        and outcomes
        and not any(outcome == "NOT_SATISFIED" for outcome in outcomes)
        and "OPEN_PENDING_UNPERFORMED_RULING" in outcomes
    ):
        return {
            "status": "RESOLVED",
            "arm": "ALL_SATISFIED",
            "rationale": "BROKEN: ALL_SATISFIED (no failures) checked before the ruling-open cap",
        }
    return _REAL_DERIVE_GAP_STATUS(vector, superseding_artifact=superseding_artifact)


def _broken_none_before_some(vector, *, superseding_artifact=None):
    """M18-25's replacement for `derive_gap_status`: intercepts an all-`NOT_SATISFIED` vector (no
    `SATISFIED`, no `OPEN_PENDING_UNPERFORMED_RULING`) and returns `PARTIALLY_RESOLVED`/
    `SOME_SATISFIED`, simulating `SOME_SATISFIED` implemented without its own "at least one
    SATISFIED" clause and checked ahead of `NONE_SATISFIED`. Every other vector delegates to the
    real, captured function."""
    outcomes = tuple(entry["outcome"] if isinstance(entry, dict) else entry for entry in vector)
    if (
        superseding_artifact is None
        and outcomes
        and not any(outcome == "SATISFIED" for outcome in outcomes)
        and "OPEN_PENDING_UNPERFORMED_RULING" not in outcomes
    ):
        return {
            "status": "PARTIALLY_RESOLVED",
            "arm": "SOME_SATISFIED",
            "rationale": (
                "BROKEN: SOME_SATISFIED (no not-empty check) checked before NONE_SATISFIED"
            ),
        }
    return _REAL_DERIVE_GAP_STATUS(vector, superseding_artifact=superseding_artifact)


def _swapped_supersession_below_cap_rule() -> tuple[dict, ...]:
    """M18-24's replacement for `GAP_STATUS_RULE`: a literal reorder swapping
    `SUPERSEDED_BY_PUBLISHED` and `RULING_OPEN_CAPS_AT_PARTIAL`'s positions -- genuinely observable
    through the real, unmodified `derive_gap_status`, since these two predicates are not mutually
    exclusive."""
    rule = list(g.GAP_STATUS_RULE)
    idx_cap = next(i for i, arm in enumerate(rule) if arm["arm"] == "RULING_OPEN_CAPS_AT_PARTIAL")
    idx_sup = next(i for i, arm in enumerate(rule) if arm["arm"] == "SUPERSEDED_BY_PUBLISHED")
    rule[idx_cap], rule[idx_sup] = rule[idx_sup], rule[idx_cap]
    return tuple(rule)


_SWAPPED_SUPERSESSION_BELOW_CAP_RULE: Final[tuple[dict, ...]] = (
    _swapped_supersession_below_cap_rule()
)


def test_the_unperformed_ruling_cap_is_load_bearing() -> None:
    """Kills M18-23. An all-satisfied-plus-one-open vector must reach `PARTIALLY_RESOLVED` via
    `RULING_OPEN_CAPS_AT_PARTIAL`, never `RESOLVED` (D18-12)."""
    vector = ("SATISFIED", "SATISFIED", "OPEN_PENDING_UNPERFORMED_RULING")
    result = g.derive_gap_status(vector)
    assert result["status"] == "PARTIALLY_RESOLVED", f"expected PARTIALLY_RESOLVED, got {result}"
    assert result["arm"] == "RULING_OPEN_CAPS_AT_PARTIAL", result


def _kill_ordering_supersession_below_cap() -> None:
    """Kills M18-24: a supplied, admitted superseding_artifact must win over an open ruling in the
    same vector -- SUPERSEDED_BY_PUBLISHED is checked before RULING_OPEN_CAPS_AT_PARTIAL."""
    vector = ("SATISFIED", "OPEN_PENDING_UNPERFORMED_RULING")
    superseding = {"classification": "PUBLISHED", "authority_admitted": True}
    result = g.derive_gap_status(vector, superseding_artifact=superseding)
    assert result["status"] == "SUPERSEDED", f"expected SUPERSEDED, got {result}"
    assert result["arm"] == "SUPERSEDED_BY_PUBLISHED", result


def _kill_ordering_none_before_some() -> None:
    """Kills M18-25: an all-NOT_SATISFIED vector must reach UNRESOLVED/NONE_SATISFIED, never
    PARTIALLY_RESOLVED/SOME_SATISFIED."""
    vector = ("NOT_SATISFIED", "NOT_SATISFIED", "NOT_SATISFIED")
    result = g.derive_gap_status(vector)
    assert result["status"] == "UNRESOLVED", f"expected UNRESOLVED, got {result}"
    assert result["arm"] == "NONE_SATISFIED", result


# ---- C. Admission mutants (M18-26, M18-27) -------------------------------------------------------


def _fake_eligibility_always_admits(classification: object, *, source_path: object) -> dict:
    """M18-26's replacement for `eligibility_authority_admission`: admits any classification,
    simulating the admission set widened to include `CANDIDATE` (and everything else)."""
    return {
        "admitted": True,
        "refusal_reason": None,
        "classification": classification,
        "source_path": source_path,
    }


def test_the_evidence_admission_gate_is_load_bearing() -> None:
    """Kills M18-26. The September roadmap document (measured CANDIDATE/SOURCE_UNTRACKED) must be
    refused by `evidence_citation`, not silently admitted."""
    try:
        g.evidence_citation(
            g.ROADMAP_DOCUMENT_PATH,
            kind=g.ARTIFACT_PATH_CITATION_KIND,
            repository_root=REPO_ROOT,
        )
    except g.RuntimeGapMatrixRefusedError:
        return
    raise AssertionError(
        f"expected a RuntimeGapMatrixRefusedError refusing {g.ROADMAP_DOCUMENT_PATH!r} (not "
        "admitted authority), but evidence_citation returned normally"
    )


def _broken_filename_heuristic_surface(*, repository_root: Path) -> tuple[dict, ...]:
    """M18-27's replacement for `derive_aa4_candidate_surface`: membership decided by a bare
    `*.candidate.json` filename suffix, ignoring classification and admission entirely -- this
    phase's own Critical Finding (D18-15), reproduced as a killable defect."""
    root = Path(repository_root)
    members: list[dict] = []
    for rel in g._walk_repository_files(root):
        if rel.endswith(".candidate.json"):
            members.append(
                {
                    "path": rel,
                    "classification": "CANDIDATE",
                    "reason": "FILENAME_HEURISTIC_MATCH",
                    "authority_admitted": False,
                    "in_aa4_governed_surface": rel.startswith(g.AA4_SURFACE_PREFIXES),
                }
            )
    return tuple(sorted(members, key=lambda member: member["path"]))


def _real_declared_and_derived_paths() -> tuple[tuple[str, ...], tuple[str, ...]]:
    derived = g.derive_aa4_candidate_surface(repository_root=REPO_ROOT)
    derived_paths = tuple(sorted(member["path"] for member in derived))
    declared_paths = tuple(sorted(g.DECLARED_AA4_CANDIDATE_SURFACE))
    return derived_paths, declared_paths


def test_the_candidate_surface_membership_is_not_a_filename_heuristic() -> None:
    """Kills M18-27. The derived AA4 candidate surface must equal the developer-ruled D18-15
    declared surface -- a `*.candidate.json` filename heuristic changes that membership."""
    derived_paths, declared_paths = _real_declared_and_derived_paths()
    assert derived_paths == declared_paths, (derived_paths, declared_paths)


# ---- C2. Discovery mutant (M18-28) -- 2026-09-13 code-review correction (CR-1) -------------------


def _fake_discovery_returns_non_aa4_path(*, repository_root: Path) -> str | None:
    """M18-28's replacement for `_discover_representation_combiner_path`: returns
    `stream_adapter_aa4.py` unconditionally -- a real, tracked file living outside every
    `AA4_SURFACE_PREFIXES` member (this module's own G2-C3 docstring already names it as the
    contrasting Phase 7 adapter outside the AA4 surface) -- simulating a combining representation
    that was discovered, or moved, outside the AA4 governed surface."""
    return "src/hayes_verify/stream_adapter_aa4.py"


def _kill_g2_c3_discovery_is_load_bearing() -> None:
    """Kills M18-28. Calls `representation_reachable_from_aa4_governed_surface` directly -- never
    through a `_FACT_FUNCTIONS` outcome-forcing wrapper (that is what M18-19 already does, and
    what CR-1 found could never fail) -- and asserts it still reaches the recorded real outcome.
    Unmutated this holds trivially (same real system). Under M18-28's mutation, the function's OWN
    discovery step now returns a real path outside the AA4 surface, so the function's own
    (previously impossible) NOT_SATISFIED branch fires for real, breaking this assertion -- proof
    the fact function itself, not merely its forced outcome value, is load-bearing."""
    result = g.representation_reachable_from_aa4_governed_surface(repository_root=REPO_ROOT)
    recorded = _REAL_OUTCOME_BY_CRITERION["G2-C3"]
    assert result["outcome"] == recorded, (
        f"G2-C3 discovery: expected {recorded!r} (recorded real outcome), got "
        f"{result['outcome']!r} -- facts={result['facts']!r}"
    )


def test_g2_c3_discovery_reports_not_satisfied_for_a_combiner_outside_the_aa4_surface() -> None:
    """Green baseline plus a direct, non-mutated demonstration of M18-28's own killer logic: when
    `_discover_representation_combiner_path`'s real return value is treated as a path outside the
    AA4 surface, `representation_reachable_from_aa4_governed_surface` reports `NOT_SATISFIED` with
    `facts["reachable"] is False` -- confirmed here directly against the mutated discovery output,
    independent of `_kill_g2_c3_discovery_is_load_bearing`'s own before/after comparison."""
    with apply_constant_mutant(
        g, "_discover_representation_combiner_path", _fake_discovery_returns_non_aa4_path
    ):
        result = g.representation_reachable_from_aa4_governed_surface(repository_root=REPO_ROOT)
    assert result["outcome"] == "NOT_SATISFIED", result
    assert result["facts"]["path"] == "src/hayes_verify/stream_adapter_aa4.py", result
    assert result["facts"]["reachable"] is False, result


# ---- C2. Fact-function mutants (M18-31, M18-32, M18-33) -- plan 18-09's own gap-closure ----------


def _fake_typed_source_extraction_single_class(*_args: object, **_kwargs: object) -> tuple[str]:
    """M18-31's replacement for `_typed_sources_combined_in_function`: always returns a single
    fabricated class name, never genuinely tracing references -- simulating a defect where the
    real structural extraction is never consulted."""
    return ("FABRICATED_TYPED_SOURCE",)


def _kill_m18_31_the_typed_source_extraction_is_load_bearing() -> None:
    """Kills M18-31. Calls the REAL `representation_carries_two_or_more_typed_sources` (G2-C1)
    directly -- never through a `_FACT_FUNCTIONS` outcome-forcing wrapper -- and asserts its
    outcome still equals the recorded real outcome. Under M18-31's mutation, the extraction always
    reports a single fabricated class, so `len(combined_in) >= 2` can never hold and the real
    outcome flips to NOT_SATISFIED, breaking this assertion -- proof the extraction itself, not
    merely a forced outcome value, is load-bearing."""
    result = g.representation_carries_two_or_more_typed_sources(repository_root=REPO_ROOT)
    recorded = _REAL_OUTCOME_BY_CRITERION["G2-C1"]
    assert result["outcome"] == recorded, (
        f"G2-C1: expected {recorded!r} (recorded real outcome), got {result['outcome']!r} -- "
        f"facts={result['facts']!r}"
    )


def _fake_unpersisted_paths_empty(_source: str) -> tuple[dict, ...]:
    """M18-32's replacement for `_unpersisted_blocked_run_paths`: always returns an empty tuple,
    simulating a defect where the real branch-structure scan is never consulted."""
    return ()


def _kill_m18_32_the_unpersisted_path_scan_is_load_bearing() -> None:
    """Kills M18-32. Calls the REAL `blocked_run_persistence_is_fail_closed` (G3-C2) directly and
    asserts its outcome still equals the recorded real outcome. Under M18-32's mutation, the scan
    always reports no unpersisted paths, so the criterion would wrongly flip to SATISFIED,
    breaking this assertion."""
    result = g.blocked_run_persistence_is_fail_closed(repository_root=REPO_ROOT)
    recorded = _REAL_OUTCOME_BY_CRITERION["G3-C2"]
    assert result["outcome"] == recorded, (
        f"G3-C2: expected {recorded!r} (recorded real outcome), got {result['outcome']!r} -- "
        f"facts={result['facts']!r}"
    )


def _fake_test_is_collectable_always_true(_test_file: Path, _test_name: str) -> bool:
    """M18-33's replacement for `_test_is_collectable`: reports collectable unconditionally,
    regardless of nesting -- simulating the pre-WR-04 `ast.walk` over-match."""
    return True


def _kill_m18_33_only_a_top_level_test_is_collectable() -> None:
    """Kills M18-33. Writes a throwaway module into a directory obtained from `tempfile` (never
    the pytest temporary-directory fixture, whose base is pinned repository-wide) containing the
    target test name only as a nested definition, and asserts the REAL `_test_is_collectable`
    reports it not collectable."""
    scratch_dir = Path(tempfile.mkdtemp(prefix="m18-33-"))
    try:
        module_path = scratch_dir / "test_nested_only.py"
        module_path.write_text(
            "def outer():\n"
            "    def test_nested_case():\n"
            "        pass\n"
            "    return test_nested_case\n",
            encoding="utf-8",
        )
        result = g._test_is_collectable(module_path, "test_nested_case")
        assert result is False, (
            f"_test_is_collectable: expected False for a nested-only definition, got {result!r}"
        )
    finally:
        shutil.rmtree(scratch_dir, ignore_errors=True)


_FACT_FUNCTION_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M18-31",
        "_typed_sources_combined_in_function",
        "replaced by one returning a single fabricated class name, never tracing references",
        "_kill_m18_31_the_typed_source_extraction_is_load_bearing",
        "G2-C1",
        "fact_function",
    ),
    Mutant(
        "M18-32",
        "_unpersisted_blocked_run_paths",
        "replaced by one returning an empty tuple unconditionally",
        "_kill_m18_32_the_unpersisted_path_scan_is_load_bearing",
        "G3-C2",
        "fact_function",
    ),
    Mutant(
        "M18-33",
        "_test_is_collectable",
        "replaced by one returning True unconditionally, regardless of nesting",
        "_kill_m18_33_only_a_top_level_test_is_collectable",
        "_test_is_collectable",
        "fact_function",
    ),
)


# ---- D. The combined registry -------------------------------------------------------------------

_ORDERING_AND_ADMISSION_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M18-23",
        "derive_gap_status",
        "ALL_SATISFIED (no-failures) checked before RULING_OPEN_CAPS_AT_PARTIAL",
        "test_the_unperformed_ruling_cap_is_load_bearing",
        "RESOLVED",
        "ordering",
    ),
    Mutant(
        "M18-24",
        "GAP_STATUS_RULE",
        "SUPERSEDED_BY_PUBLISHED and RULING_OPEN_CAPS_AT_PARTIAL positions swapped",
        "_kill_ordering_supersession_below_cap",
        "PARTIALLY_RESOLVED",
        "ordering",
    ),
    Mutant(
        "M18-25",
        "derive_gap_status",
        "SOME_SATISFIED (no not-empty check) checked before NONE_SATISFIED",
        "_kill_ordering_none_before_some",
        "SOME_SATISFIED",
        "ordering",
    ),
    Mutant(
        "M18-26",
        "eligibility_authority_admission",
        "admits any classification, widening the evidence admission gate",
        "test_the_evidence_admission_gate_is_load_bearing",
        "RuntimeGapMatrixRefusedError",
        "admission",
    ),
    Mutant(
        "M18-27",
        "derive_aa4_candidate_surface",
        "membership decided by a bare *.candidate.json filename suffix",
        "test_the_candidate_surface_membership_is_not_a_filename_heuristic",
        "schemas/aa4_release_approver_authority.schema.json",
        "admission",
    ),
)

# 2026-09-13 code-review correction (CR-1): proves representation_reachable_from_aa4_governed_
# surface's (G2-C3) own FACT FUNCTION load-bearing, distinct from M18-19 (which only force-flips
# the criterion's already-derived outcome value and could never have caught the pre-correction
# hand-typed-literal tautology CR-1 found).
_DISCOVERY_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M18-28",
        "_discover_representation_combiner_path",
        "forced to return stream_adapter_aa4.py -- a real file outside every AA4_SURFACE_PREFIXES "
        "member -- simulating the combining representation discovered outside the AA4 surface",
        "_kill_g2_c3_discovery_is_load_bearing",
        "NOT_SATISFIED",
        "discovery",
    ),
)

_MUTANTS: Final[tuple[Mutant, ...]] = (
    _CRITERION_MUTANTS
    + _ORDERING_AND_ADMISSION_MUTANTS
    + _DISCOVERY_MUTANTS
    + _FACT_FUNCTION_MUTANTS
)

assert tuple(mt.mutant_id for mt in _MUTANTS) == tuple(
    f"M18-{i:02d}" for i in (*range(14, 29), *range(31, 34))
), (
    # M18-29/M18-30 belong to the component reuse matrix's own mutation-kill file (plan 18-08);
    # this file's own id sequence continues M18-14..M18-33, skipping only that pair.
    "_MUTANTS lost, gained, or reordered an entry"
)
assert sum(1 for mt in _MUTANTS if mt.kind == "criterion") == len(g.RUNTIME_GAP_CRITERIA)
assert sum(1 for mt in _MUTANTS if mt.kind == "ordering") == 3
assert sum(1 for mt in _MUTANTS if mt.kind == "admission") == 2
assert sum(1 for mt in _MUTANTS if mt.kind == "discovery") == 1
assert sum(1 for mt in _MUTANTS if mt.kind == "fact_function") == 3

_REPLACEMENTS: Final[dict[str, object]] = {
    **_CRITERION_REPLACEMENTS,
    "M18-23": _broken_cap_below_all,
    "M18-24": _SWAPPED_SUPERSESSION_BELOW_CAP_RULE,
    "M18-25": _broken_none_before_some,
    "M18-26": _fake_eligibility_always_admits,
    "M18-27": _broken_filename_heuristic_surface,
    "M18-28": _fake_discovery_returns_non_aa4_path,
    "M18-31": _fake_typed_source_extraction_single_class,
    "M18-32": _fake_unpersisted_paths_empty,
    "M18-33": _fake_test_is_collectable_always_true,
}
assert set(_REPLACEMENTS) == {mt.mutant_id for mt in _MUTANTS}, (
    "_REPLACEMENTS drifted from _MUTANTS' id set"
)

_KILLERS: Final[dict[str, Callable[[], None]]] = {
    **_CRITERION_KILLERS,
    "M18-23": test_the_unperformed_ruling_cap_is_load_bearing,
    "M18-24": _kill_ordering_supersession_below_cap,
    "M18-25": _kill_ordering_none_before_some,
    "M18-26": test_the_evidence_admission_gate_is_load_bearing,
    "M18-27": test_the_candidate_surface_membership_is_not_a_filename_heuristic,
    "M18-28": _kill_g2_c3_discovery_is_load_bearing,
    "M18-31": _kill_m18_31_the_typed_source_extraction_is_load_bearing,
    "M18-32": _kill_m18_32_the_unpersisted_path_scan_is_load_bearing,
    "M18-33": _kill_m18_33_only_a_top_level_test_is_collectable,
}
assert set(_KILLERS) == {mt.mutant_id for mt in _MUTANTS}, "_KILLERS drifted from _MUTANTS' id set"


@contextlib.contextmanager
def apply_mutant(mutant: Mutant):
    """Applies `mutant`'s registered replacement over its declared `target`, restoring the
    original in a `finally`."""
    with apply_constant_mutant(g, mutant.target, _REPLACEMENTS[mutant.mutant_id]):
        yield


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (not a `test_*` name): applies the named mutant and calls its killer
    WITHOUT catching, so a load-bearing defect's `AssertionError` propagates straight to the
    caller -- a bound-interpreter one-liner invoking this by name can be observed failing,
    non-interactively, before the killer is trusted (18-MUTATION-LEDGER.md). Calling this with a
    declared-decorative mutant's id (`expected_kill=False`) will NOT raise -- that non-failure IS
    the honestly-measured finding, not a harness bug."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.mutant_id]
    with apply_mutant(mutant):
        killer()


# ---- Tests --------------------------------------------------------------------------------------


def test_every_real_gap_confirms_identity() -> None:
    """Green baseline: before any mutant, each of the three gaps in the committed artifact
    re-derives to its recorded `status` and `status_arm`. A registry whose killers only pass under
    mutation is worthless if the baseline is already red."""
    record = json.loads(GENERATED_MATRIX_PATH.read_text(encoding="utf-8"))
    for gap in record["gaps"]:
        vector = g.gap_outcome_vector(gap["gap_number"], repository_root=REPO_ROOT)
        derived = g.derive_gap_status(vector)
        assert derived["status"] == gap["status"], gap["gap_number"]
        assert derived["arm"] == gap["status_arm"], gap["gap_number"]


@pytest.mark.parametrize("mutant", _MUTANTS, ids=[mt.mutant_id for mt in _MUTANTS])
def test_every_declared_mutant_is_killed_by_its_named_control(mutant: Mutant) -> None:
    """Applies each declared mutant in turn. For a load-bearing mutant (`expected_kill=True`) the
    named killer must PASS unmutated and FAIL under the mutation, with `message_substring` present
    in the failure. For a declared-decorative mutant (`expected_kill=False`) the SAME killer must
    PASS both unmutated and mutated -- the flip genuinely changes nothing, and that is the honestly
    reported finding, not a dropped mutant."""
    killer = _KILLERS[mutant.mutant_id]
    killer()  # unmutated: passes against the real system

    if mutant.expected_kill:
        with apply_mutant(mutant), pytest.raises(AssertionError) as excinfo:
            killer()
        assert mutant.message_substring in str(excinfo.value), str(excinfo.value)
    else:
        with apply_mutant(mutant):
            killer()  # decorative: must NOT raise


def test_the_harness_restores_every_swapped_attribute() -> None:
    """After every mutant is applied and released, each swapped attribute is identical (`is`) to
    its pre-test value, and the four never-edited constants (`GAP_STATUS_RULE_ARMS`,
    `GAP_STATUS_RULE`, `RUNTIME_GAP_CRITERIA`, `DECLARED_AA4_CANDIDATE_SURFACE`) plus
    `criteria_digest()` are unchanged -- so a mutant can never leak into a later test."""
    originals = {mutant.target: getattr(g, mutant.target) for mutant in _MUTANTS}
    pre_arms = tuple(g.GAP_STATUS_RULE_ARMS)
    pre_rule = tuple(g.GAP_STATUS_RULE)
    pre_criteria = tuple(g.RUNTIME_GAP_CRITERIA)
    pre_surface = tuple(g.DECLARED_AA4_CANDIDATE_SURFACE)

    for mutant in _MUTANTS:
        with apply_mutant(mutant):
            pass
        restored = getattr(g, mutant.target)
        assert restored is originals[mutant.target], mutant.mutant_id

    assert g.GAP_STATUS_RULE_ARMS == pre_arms
    assert g.GAP_STATUS_RULE == pre_rule
    assert g.RUNTIME_GAP_CRITERIA == pre_criteria
    assert g.DECLARED_AA4_CANDIDATE_SURFACE == pre_surface
    assert g.criteria_digest() == g.RUNTIME_GAP_CRITERIA_DIGEST


_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M18-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
    """Parse `18-MUTATION-LEDGER.md`'s six-column tables (plan 18-02's own table plus this plan's
    appended `## Runtime gap matrix` table) into `(id, kind, target, mutation, killer, substring)`
    6-tuples, one per row, across the WHOLE file -- both tables share one row shape."""
    assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
    text = LEDGER_PATH.read_text(encoding="utf-8")
    rows: list[tuple[str, ...]] = []
    for line in text.splitlines():
        if not _LEDGER_ROW_RE.match(line):
            continue
        cells = tuple(cell.strip() for cell in line.strip().strip("|").split("|"))
        if len(cells) != 6:
            continue
        rows.append(cells)
    return tuple(rows)


def test_the_mutation_ledger_matches_both_registries() -> None:
    """Parses `18-MUTATION-LEDGER.md`'s six-column tables and asserts the ledger cannot drift from
    the UNION of plan 18-02's own `_MUTANTS` registry and this file's own `_MUTANTS` registry, in
    both directions -- D15-08's own precedent, applied across a phase-wide ledger spanning two
    matrices. Plan 18-02's own registry is imported by basename (its containing directory is on
    `sys.path` under pytest's own rootdir-insertion, exactly as the module's `sys.path.insert(0,
    'tests')` reproduction commands rely on) for the comparison only -- its harness is never
    reused."""
    rows = {row[0]: row for row in _ledger_rows()}
    all_mutants = tuple(_plan_18_02._MUTANTS) + tuple(_MUTANTS)
    registry_ids = {mt.mutant_id for mt in all_mutants}
    assert set(rows) == registry_ids, (
        f"ledger ID set {set(rows)} does not match the combined registries' ID set {registry_ids}"
    )
    assert len(rows) == len(_ledger_rows()), "duplicate mutant ID in the ledger"
    for mutant in all_mutants:
        _mutant_id, kind, target, _mutation, killer, substring = rows[mutant.mutant_id]
        assert kind.strip("`") == mutant.kind, (mutant.mutant_id, kind, mutant.kind)
        assert target.strip("`") == mutant.target, (mutant.mutant_id, target, mutant.target)
        assert killer.strip("`") == mutant.killer, (mutant.mutant_id, killer, mutant.killer)
        assert mutant.message_substring in substring, (mutant.mutant_id, substring)
