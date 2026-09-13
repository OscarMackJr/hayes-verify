"""Mutation-kill proof that every one of `derive_component_reuse_state`'s nine inputs, its three
precedence-ordering pairs, and the `FROZEN_TARGET_TOKENS` constant are load-bearing (Phase 18 plan
18-02, D18-07, T-18-12, T-18-13, T-18-15, T-18-20, T-18-21).

Thirteen named mutants, M18-01..M18-13. M18-01..M18-09 (kind "input") swap the module's
`derive_component_reuse_state` for a wrapper that silently forces one named input field to a fixed
value before delegating to the real predicate -- simulating a defect where that field is never
actually consulted (a "decorative" input, T-18-12). M18-10..M18-12 (kind "ordering") swap the same
function for a wrapper that, when two specific arms are simultaneously satisfiable, returns the
LATER arm's answer directly instead of the earlier one -- simulating a precedence-order regression
(T-18-13). M18-13 (kind "constant") swaps `frozen_binding_facts` for a wrapper that always reports
no hits, simulating `FROZEN_TARGET_TOKENS` being consulted decoratively.

Every killer below is ALSO an ordinary correctness test: called with nothing swapped (the common
case, exercised on every full-suite run), each one passes against the real, unmutated
`hayes_verify.demo0_component_reuse_matrix` module -- proving real code handles that input or
ordering pair correctly. Called while its mutant is applied, the SAME killer makes the SAME
`m.derive_component_reuse_state` (or `m.frozen_binding_facts`) call, but that name now resolves to
the swapped-in defect, so the killer's own assertion fails -- the kill. This reproduces
`tests/test_demo0_control_support_matrix_mutation_kills.py`'s harness shape fresh (a frozen `Mutant`
dataclass, `apply_constant_mutant`, a parsed-and-`==`-pinned Markdown ledger, an `observe_red`
one-liner helper); the two module surfaces share no code, per that file's own sweep-and-scope
convention.

Deviation from this plan's own text, disclosed in full in `18-02-SUMMARY.md`: the plan describes
M18-01 through M18-12 as needing "no module swap" (a pure input-dict comparison). Implemented
literally, that framing cannot produce a genuine, non-fabricated RED observation -- feeding a
correctly-flipped input into the REAL, correct predicate always returns the REAL, correct answer,
so nothing ever fails, and this plan's own prohibition forbids "a RED observation that was not
run." Every mutant here instead swaps a real module attribute with a genuinely broken replacement,
exactly like this repository's own Phase 16/17 mutation harnesses already do. Every mutant keeps its
D18-07-mandated identity (one declared input, or one declared arm pair, or the one declared
constant, per mutant) -- only the mechanical means of producing a real, observable defect changed.

No test in this file names, publishes, or activates anything, and no test writes to `schemas/`,
`generated/`, `contracts/`, or `src/hayes_verify/` -- every mutation here is an in-process module
attribute swap, restored in a `finally`, and `test_the_harness_restores_every_swapped_attribute`
asserts the restoration held.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_component_reuse_matrix_mutation_kills.py --basetemp=.pytest-temp-18
"""

from __future__ import annotations

import contextlib
import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_component_reuse_matrix as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
GENERATED_MATRIX_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_component_reuse_matrix.json"
)
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "18-aa4-reuse-runtime-gap-classification"
    / "18-MUTATION-LEDGER.md"
)

# The real target-binding declaration (spec_item 1) -- the one row whose real carrier contains a
# FROZEN_TARGET_TOKENS hit (CTRL-039), used by M18-13's killer.
_TARGET_BINDING_DECLARATION: Final = next(
    d for d in m.DECLARED_REUSE_COMPONENTS if d.spec_item == 1
)

# Two real, freshly-measured paths (never hand-asserted) -- one PUBLISHED, one CANDIDATE -- used by
# the supersession-admission legs (M18-08, M18-09, M18-12). Re-measured, not assumed:
# `./.venv/Scripts/python.exe -c "..."` this session confirmed both classifications exactly.
_REAL_PUBLISHED_PATH: Final[str] = "docs/aa4-d8-corrected-readiness-declaration.md"
_REAL_CANDIDATE_PATH: Final[str] = "schemas/aa4_release_approver_authority.schema.json"


def _base_inputs(**overrides: object) -> dict:
    """A baseline predicate-input dict producing REUSE_AS_IS with nothing else in play. Every
    mutant overrides exactly the fields its own scenario needs."""
    base = {
        "discovery_status": demo0_component_discovery.FOUND,
        "carrier_path": "schemas/aa4_governed_result.schema.json",
        "carrier_authority_admitted": True,
        "governing_authority_admitted": True,
        "superseded_by": None,
        "superseded_by_admitted": None,
        "reuse_context_relevant": True,
        "design_value_only": False,
        "hard_bound_to_frozen_target": False,
    }
    base.update(overrides)
    return base


@contextlib.contextmanager
def apply_constant_mutant(module: object, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names."""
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
    kind: str  # "input" | "ordering" | "constant"


# ---- The real, unmutated predicate, captured before any mutant is ever applied ------------------

_REAL_DERIVE: Final = m.derive_component_reuse_state


def _ignoring(field: str, forced_value: object) -> Callable[[dict], dict]:
    """Returns a replacement for `derive_component_reuse_state` that silently overrides
    `inputs[field]` to `forced_value` before delegating to the real predicate -- simulating a
    defect where that one field is never actually consulted (T-18-12's "decorative input")."""

    def _broken(inputs: dict) -> dict:
        patched = dict(inputs)
        patched[field] = forced_value
        return _REAL_DERIVE(patched)

    return _broken


def _broken_ignoring_no_carrier(inputs: dict) -> dict:
    """M18-05's replacement: forces `discovery_status`/`carrier_path` back to a real-looking
    found state before delegating, so the no-carrier refusal arm never fires."""
    patched = dict(inputs)
    patched["discovery_status"] = demo0_component_discovery.FOUND
    if patched.get("carrier_path") is None:
        patched["carrier_path"] = "src/hayes_verify/aa4_live_runtime.py"
    return _REAL_DERIVE(patched)


def _broken_design_before_authority(inputs: dict) -> dict:
    """M18-10's replacement: when both the authority arm and the design arm are satisfiable,
    returns the design arm's answer directly -- simulating the design check running first."""
    authority_blocked = not inputs.get("carrier_authority_admitted", True) or not inputs.get(
        "governing_authority_admitted", True
    )
    if authority_blocked and inputs.get("design_value_only"):
        return {
            "classification": m.REFERENCE_PATTERN_ONLY,
            "arm": m.DESIGN_VALUE_ONLY,
            "rationale": "BROKEN: design arm checked before the authority arm",
        }
    return _REAL_DERIVE(inputs)


def _broken_hard_bound_before_design(inputs: dict) -> dict:
    """M18-11's replacement: when both the design arm and the hard-bound arm are satisfiable,
    returns the hard-bound arm's answer directly -- simulating the hard-bound check running
    first."""
    if inputs.get("design_value_only") and inputs.get("hard_bound_to_frozen_target"):
        return {
            "classification": m.GENERALIZE,
            "arm": m.HARD_BOUND_TO_FROZEN_TARGET,
            "rationale": "BROKEN: hard-bound arm checked before the design arm",
        }
    return _REAL_DERIVE(inputs)


def _broken_authority_before_supersession(inputs: dict) -> dict:
    """M18-12's replacement: when both the supersession arm and the authority arm are
    satisfiable, returns the authority arm's answer directly -- simulating the authority check
    running before the supersession check."""
    superseded_by = inputs.get("superseded_by")
    supersedable = superseded_by is not None and inputs.get("superseded_by_admitted")
    authority_blocked = not inputs.get("carrier_authority_admitted", True)
    if supersedable and authority_blocked:
        return {
            "classification": m.BLOCKED_PENDING_AUTHORITY,
            "arm": m.AUTHORITY_BLOCKED,
            "rationale": "BROKEN: authority arm checked before the supersession arm",
        }
    return _REAL_DERIVE(inputs)


def _broken_frozen_binding_facts_always_empty(path: str, *, repository_root: Path) -> tuple:
    """M18-13's replacement for `frozen_binding_facts`: always reports no hits, regardless of
    `FROZEN_TARGET_TOKENS`'s real content or the real carrier text -- simulating the token set
    being consulted decoratively."""
    return ()


def _broken_row_inputs_first_path_only(
    declaration, discovery_row: dict, *, repository_root: Path
) -> dict:
    """M18-29's replacement for `row_inputs`: rebuilds the result reduced to the first discovered
    path only -- the exact pre-CR-02 behaviour (every governance value driven by
    `discovered_paths[0]` alone, the other declared carriers of a `cardinality="set"` row silently
    ignored)."""
    discovered_paths = discovery_row["discovered_paths"]
    carrier_path = discovered_paths[0] if discovered_paths else None
    single_path_set = (carrier_path,) if carrier_path is not None else ()
    facts = m.carrier_facts(single_path_set, repository_root=repository_root)
    frozen = m.frozen_binding_facts_over_set(single_path_set, repository_root=repository_root)
    aggregated = m.aggregate_carrier_inputs(facts, frozen)

    governing_authority_admitted = m._governing_authority_admitted(
        declaration.governing_authority_path, repository_root=repository_root
    )
    superseded_by_admitted = (
        None
        if declaration.superseded_by is None
        else m._governing_authority_admitted(
            declaration.superseded_by, repository_root=repository_root
        )
    )
    return {
        "discovery_status": discovery_row["status"],
        "carrier_path": carrier_path,
        "carrier_facts": facts,
        "aa4_governed_surface": aggregated["aa4_governed_surface"],
        "carrier_classification": aggregated["carrier_classification"],
        "carrier_authority_admitted": aggregated["carrier_authority_admitted"],
        "governing_authority_admitted": governing_authority_admitted,
        "superseded_by": declaration.superseded_by,
        "superseded_by_admitted": superseded_by_admitted,
        "hard_bound_to_frozen_target": aggregated["hard_bound_to_frozen_target"],
        "reuse_context_relevant": declaration.reuse_context_relevant,
        "design_value_only": declaration.design_value_only,
    }


def _broken_aggregate_carrier_inputs_any_admission(facts: tuple, frozen_facts: tuple) -> dict:
    """M18-30's replacement for `aggregate_carrier_inputs`: computes `carrier_authority_admitted`
    with `any()` instead of `all()` -- simulating one admitted member carrying a whole
    `cardinality="set"` row past the authority gate."""
    if not facts:
        return {
            "carrier_classification": None,
            "carrier_authority_admitted": True,
            "aa4_governed_surface": False,
            "hard_bound_to_frozen_target": bool(frozen_facts),
        }
    ordered = sorted(facts, key=lambda fact: fact["path"])
    carrier_authority_admitted = any(fact["authority_admitted"] for fact in ordered)
    aa4_governed_surface = any(fact["aa4_governed_surface"] for fact in ordered)
    hard_bound_to_frozen_target = bool(frozen_facts)
    non_admitted = [fact for fact in ordered if not fact["authority_admitted"]]
    carrier_classification = (
        non_admitted[0]["classification"] if non_admitted else ordered[0]["classification"]
    )
    return {
        "carrier_classification": carrier_classification,
        "carrier_authority_admitted": carrier_authority_admitted,
        "aa4_governed_surface": aa4_governed_surface,
        "hard_bound_to_frozen_target": hard_bound_to_frozen_target,
    }


# ---- Killers --------------------------------------------------------------------------------
# Each killer is an ordinary correctness assertion against `m.derive_component_reuse_state` (or,
# for M18-13, the `row_inputs` pipeline) -- when nothing is swapped it passes against the real
# predicate; when swapped via `apply_mutant`, the SAME call resolves to the broken replacement and
# the SAME assertion fails.


def _kill_m18_01() -> None:
    """M18-01: superseded_by_admitted must gate the SUPERSEDED return -- a set superseded_by with
    admitted=False must raise, never return SUPERSEDED."""
    inputs = _base_inputs(superseded_by=_REAL_CANDIDATE_PATH, superseded_by_admitted=False)
    try:
        result = m.derive_component_reuse_state(inputs)
    except m.ComponentReuseMatrixRefusedError:
        return
    raise AssertionError(
        "expected a ComponentReuseMatrixRefusedError (superseded_by_admitted=False must never "
        f"reach SUPERSEDED), got {result}"
    )


def _kill_m18_02() -> None:
    """M18-02: carrier_authority_admitted must gate BLOCKED_PENDING_AUTHORITY/AUTHORITY_BLOCKED."""
    inputs = _base_inputs(carrier_authority_admitted=False)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY, (
        f"expected BLOCKED_PENDING_AUTHORITY, got {result}"
    )
    assert result["arm"] == m.AUTHORITY_BLOCKED, result


def _kill_m18_03() -> None:
    """M18-03: governing_authority_admitted must gate BLOCKED_PENDING_AUTHORITY /
    AUTHORITY_BLOCKED."""
    inputs = _base_inputs(governing_authority_admitted=False)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY, (
        f"expected BLOCKED_PENDING_AUTHORITY, got {result}"
    )
    assert result["arm"] == m.AUTHORITY_BLOCKED, result


def _kill_m18_04() -> None:
    """M18-04: reuse_context_relevant must gate NOT_RELEVANT_TO_DEMO/OUTSIDE_REUSE_CONTEXT."""
    inputs = _base_inputs(reuse_context_relevant=False)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.NOT_RELEVANT_TO_DEMO, (
        f"expected NOT_RELEVANT_TO_DEMO, got {result}"
    )
    assert result["arm"] == m.OUTSIDE_REUSE_CONTEXT, result


def _kill_m18_05() -> None:
    """M18-05: discovery_status=absent with carrier_path=None must raise on NO_CARRIER_IN_TREE."""
    inputs = _base_inputs(discovery_status=demo0_component_discovery.ABSENT, carrier_path=None)
    try:
        result = m.derive_component_reuse_state(inputs)
    except m.ComponentReuseMatrixRefusedError:
        return
    raise AssertionError(
        "expected a ComponentReuseMatrixRefusedError (no carrier, no authority blocker -- "
        f"NO_CARRIER_IN_TREE), got {result}"
    )


def _kill_m18_06() -> None:
    """M18-06: design_value_only must gate REFERENCE_PATTERN_ONLY/DESIGN_VALUE_ONLY."""
    inputs = _base_inputs(design_value_only=True)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.REFERENCE_PATTERN_ONLY, (
        f"expected REFERENCE_PATTERN_ONLY, got {result}"
    )
    assert result["arm"] == m.DESIGN_VALUE_ONLY, result


def _kill_m18_07() -> None:
    """M18-07: hard_bound_to_frozen_target must gate GENERALIZE/HARD_BOUND_TO_FROZEN_TARGET."""
    inputs = _base_inputs(hard_bound_to_frozen_target=True)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.GENERALIZE, f"expected GENERALIZE, got {result}"
    assert result["arm"] == m.HARD_BOUND_TO_FROZEN_TARGET, result


def _kill_m18_08() -> None:
    """M18-08: a superseded_by naming a real, freshly-measured PUBLISHED path, with
    superseded_by_admitted True, must return SUPERSEDED/SUPERSEDED_BY_PUBLISHED."""
    inputs = _base_inputs(superseded_by=_REAL_PUBLISHED_PATH, superseded_by_admitted=True)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.SUPERSEDED, f"expected SUPERSEDED, got {result}"
    assert result["arm"] == m.SUPERSEDED_BY_PUBLISHED, result


def _kill_m18_09() -> None:
    """M18-09: a superseded_by naming a real, freshly-measured non-admitted (CANDIDATE) path must
    raise, and the message must name that path."""
    inputs = _base_inputs(superseded_by=_REAL_CANDIDATE_PATH, superseded_by_admitted=False)
    try:
        result = m.derive_component_reuse_state(inputs)
    except m.ComponentReuseMatrixRefusedError as exc:
        assert _REAL_CANDIDATE_PATH in str(exc), str(exc)
        return
    raise AssertionError(
        f"expected a ComponentReuseMatrixRefusedError naming {_REAL_CANDIDATE_PATH!r}, got "
        f"{result}"
    )


def test_the_authority_arm_outranks_the_design_arm() -> None:
    """Kills M18-10: carrier_authority_admitted=False and design_value_only=True together must
    classify BLOCKED_PENDING_AUTHORITY, never REFERENCE_PATTERN_ONLY."""
    inputs = _base_inputs(carrier_authority_admitted=False, design_value_only=True)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY, (
        f"expected BLOCKED_PENDING_AUTHORITY, got {result}"
    )
    assert result["arm"] == m.AUTHORITY_BLOCKED, result


def test_the_design_arm_outranks_the_hard_bound_arm() -> None:
    """Kills M18-11: design_value_only=True and hard_bound_to_frozen_target=True together must
    classify REFERENCE_PATTERN_ONLY, never GENERALIZE."""
    inputs = _base_inputs(design_value_only=True, hard_bound_to_frozen_target=True)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.REFERENCE_PATTERN_ONLY, (
        f"expected REFERENCE_PATTERN_ONLY, got {result}"
    )
    assert result["arm"] == m.DESIGN_VALUE_ONLY, result


def test_the_supersession_arm_outranks_the_authority_arm() -> None:
    """Kills M18-12: an admitted superseded_by and carrier_authority_admitted=False together must
    classify SUPERSEDED, never BLOCKED_PENDING_AUTHORITY."""
    inputs = _base_inputs(
        carrier_authority_admitted=False,
        superseded_by=_REAL_PUBLISHED_PATH,
        superseded_by_admitted=True,
    )
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.SUPERSEDED, f"expected SUPERSEDED, got {result}"
    assert result["arm"] == m.SUPERSEDED_BY_PUBLISHED, result


def _target_binding_row_inputs() -> dict:
    discovery_row = demo0_component_discovery.discover_component(
        _TARGET_BINDING_DECLARATION.discovery, repository_root=REPO_ROOT
    )
    return m.row_inputs(_TARGET_BINDING_DECLARATION, discovery_row, repository_root=REPO_ROOT)


def test_the_frozen_target_token_set_is_load_bearing() -> None:
    """Kills M18-13. Two legs: (1) row 1's real carrier genuinely hits FROZEN_TARGET_TOKENS,
    producing GENERALIZE -- re-asserted every time this runs, so a defect that makes
    `frozen_binding_facts` report no hits regardless of the real token set (the M18-13 mutant) is
    caught here. (2) Genuinely emptying FROZEN_TARGET_TOKENS (no mutant involved -- this leg
    always holds for correct code) moves the row off GENERALIZE, proving the token set is
    consulted rather than merely declared (D18-05, D18-07)."""
    inputs = _target_binding_row_inputs()
    assert inputs["hard_bound_to_frozen_target"] is True, (
        f"expected row 1's real carrier to hit FROZEN_TARGET_TOKENS, got {inputs}"
    )
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.GENERALIZE, f"expected GENERALIZE, got {result}"

    with apply_constant_mutant(m, "FROZEN_TARGET_TOKENS", ()):
        emptied_inputs = _target_binding_row_inputs()
    assert emptied_inputs["hard_bound_to_frozen_target"] is False, (
        "expected hard_bound_to_frozen_target to become False once FROZEN_TARGET_TOKENS was "
        f"emptied, got {emptied_inputs}"
    )
    emptied_result = m.derive_component_reuse_state(emptied_inputs)
    assert emptied_result["classification"] != m.GENERALIZE, (
        "expected the row to move off GENERALIZE once FROZEN_TARGET_TOKENS was emptied, got "
        f"{emptied_result}"
    )


# The real spec-item-4 declaration (cardinality="set", three real carriers) -- used by M18-29's
# and M18-30's killers, which both need a real, multi-carrier row (CR-02).
_GITHUB_CLIENT_DECLARATION: Final = next(
    d for d in m.DECLARED_REUSE_COMPONENTS if d.spec_item == 4
)


def _kill_m18_29_every_declared_carrier_is_derived() -> None:
    """M18-29: `row_inputs` must derive one `carrier_facts` entry per discovered path -- never
    reduce a `cardinality="set"` row to its first member alone (CR-02)."""
    discovery_row = demo0_component_discovery.discover_component(
        _GITHUB_CLIENT_DECLARATION.discovery, repository_root=REPO_ROOT
    )
    result = m.row_inputs(_GITHUB_CLIENT_DECLARATION, discovery_row, repository_root=REPO_ROOT)
    assert len(result["carrier_facts"]) == len(discovery_row["discovered_paths"]), (
        f"expected {len(discovery_row['discovered_paths'])} carrier_facts entries, got "
        f"{result['carrier_facts']!r}"
    )


def _kill_m18_30_the_set_admission_is_worst_case() -> None:
    """M18-30: item 4's real set carries one admitted member
    (`pilots/github_collectors.py`) and two non-admitted -- the row must classify
    `BLOCKED_PENDING_AUTHORITY` (worst-case conjunction), never let the one admitted member carry
    the whole set past the authority gate."""
    discovery_row = demo0_component_discovery.discover_component(
        _GITHUB_CLIENT_DECLARATION.discovery, repository_root=REPO_ROOT
    )
    inputs = m.row_inputs(_GITHUB_CLIENT_DECLARATION, discovery_row, repository_root=REPO_ROOT)
    result = m.derive_component_reuse_state(inputs)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY, (
        f"expected BLOCKED_PENDING_AUTHORITY, got {result}"
    )


# ---- The registry -----------------------------------------------------------------------------

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M18-01", "derive_component_reuse_state", "superseded_by_admitted: True -> False",
        "_kill_m18_01", "ComponentReuseMatrixRefusedError", "input",
    ),
    Mutant(
        "M18-02", "derive_component_reuse_state", "carrier_authority_admitted: True -> False",
        "_kill_m18_02", "BLOCKED_PENDING_AUTHORITY", "input",
    ),
    Mutant(
        "M18-03", "derive_component_reuse_state", "governing_authority_admitted: True -> False",
        "_kill_m18_03", "BLOCKED_PENDING_AUTHORITY", "input",
    ),
    Mutant(
        "M18-04", "derive_component_reuse_state", "reuse_context_relevant: True -> False",
        "_kill_m18_04", "NOT_RELEVANT_TO_DEMO", "input",
    ),
    Mutant(
        "M18-05", "derive_component_reuse_state",
        "discovery_status -> absent, carrier_path -> None",
        "_kill_m18_05", "ComponentReuseMatrixRefusedError", "input",
    ),
    Mutant(
        "M18-06", "derive_component_reuse_state", "design_value_only: False -> True",
        "_kill_m18_06", "REFERENCE_PATTERN_ONLY", "input",
    ),
    Mutant(
        "M18-07", "derive_component_reuse_state", "hard_bound_to_frozen_target: False -> True",
        "_kill_m18_07", "GENERALIZE", "input",
    ),
    Mutant(
        "M18-08", "derive_component_reuse_state",
        f"superseded_by: None -> {_REAL_PUBLISHED_PATH} (PUBLISHED, admitted)",
        "_kill_m18_08", "SUPERSEDED", "input",
    ),
    Mutant(
        "M18-09", "derive_component_reuse_state",
        f"superseded_by: None -> {_REAL_CANDIDATE_PATH} (CANDIDATE, not admitted)",
        "_kill_m18_09", _REAL_CANDIDATE_PATH, "input",
    ),
    Mutant(
        "M18-10", "derive_component_reuse_state",
        "carrier_authority_admitted=False AND design_value_only=True together",
        "test_the_authority_arm_outranks_the_design_arm", "BLOCKED_PENDING_AUTHORITY", "ordering",
    ),
    Mutant(
        "M18-11", "derive_component_reuse_state",
        "design_value_only=True AND hard_bound_to_frozen_target=True together",
        "test_the_design_arm_outranks_the_hard_bound_arm", "REFERENCE_PATTERN_ONLY", "ordering",
    ),
    Mutant(
        "M18-12", "derive_component_reuse_state",
        "admitted superseded_by AND carrier_authority_admitted=False together",
        "test_the_supersession_arm_outranks_the_authority_arm", "SUPERSEDED", "ordering",
    ),
    Mutant(
        "M18-13", "frozen_binding_facts",
        "forced to always return no hits, simulating FROZEN_TARGET_TOKENS being decorative",
        "test_the_frozen_target_token_set_is_load_bearing", "FROZEN_TARGET_TOKENS", "constant",
    ),
    Mutant(
        "M18-29", "row_inputs",
        "reduces every row to its first discovered path only (the exact pre-CR-02 behaviour)",
        "_kill_m18_29_every_declared_carrier_is_derived", "carrier_facts", "aggregation",
    ),
    Mutant(
        "M18-30", "aggregate_carrier_inputs",
        "carrier_authority_admitted computed with any() instead of all()",
        "_kill_m18_30_the_set_admission_is_worst_case", "BLOCKED_PENDING_AUTHORITY", "aggregation",
    ),
)

_EXPECTED_MUTANT_IDS: Final[tuple[str, ...]] = tuple(
    f"M18-{i:02d}" for i in range(1, 14)
) + ("M18-29", "M18-30")
assert tuple(mt.mutant_id for mt in _MUTANTS) == _EXPECTED_MUTANT_IDS, (
    "_MUTANTS lost, gained, or reordered an entry -- the id range is deliberately "
    "non-contiguous: M18-14..M18-28 live in the runtime-gap registry "
    "(tests/test_demo0_runtime_gap_matrix_mutation_kills.py), not this file"
)

_REPLACEMENTS: Final[dict[str, Callable]] = {
    "M18-01": _ignoring("superseded_by_admitted", True),
    "M18-02": _ignoring("carrier_authority_admitted", True),
    "M18-03": _ignoring("governing_authority_admitted", True),
    "M18-04": _ignoring("reuse_context_relevant", True),
    "M18-05": _broken_ignoring_no_carrier,
    "M18-06": _ignoring("design_value_only", False),
    "M18-07": _ignoring("hard_bound_to_frozen_target", False),
    "M18-08": _ignoring("superseded_by", None),
    "M18-09": _ignoring("superseded_by_admitted", True),
    "M18-10": _broken_design_before_authority,
    "M18-11": _broken_hard_bound_before_design,
    "M18-12": _broken_authority_before_supersession,
    "M18-13": _broken_frozen_binding_facts_always_empty,
    "M18-29": _broken_row_inputs_first_path_only,
    "M18-30": _broken_aggregate_carrier_inputs_any_admission,
}
assert set(_REPLACEMENTS) == {mt.mutant_id for mt in _MUTANTS}, (
    "_REPLACEMENTS drifted from _MUTANTS' id set"
)

_KILLERS: Final[dict[str, Callable[[], None]]] = {
    "M18-01": _kill_m18_01,
    "M18-02": _kill_m18_02,
    "M18-03": _kill_m18_03,
    "M18-04": _kill_m18_04,
    "M18-05": _kill_m18_05,
    "M18-06": _kill_m18_06,
    "M18-07": _kill_m18_07,
    "M18-08": _kill_m18_08,
    "M18-09": _kill_m18_09,
    "M18-10": test_the_authority_arm_outranks_the_design_arm,
    "M18-11": test_the_design_arm_outranks_the_hard_bound_arm,
    "M18-12": test_the_supersession_arm_outranks_the_authority_arm,
    "M18-13": test_the_frozen_target_token_set_is_load_bearing,
    "M18-29": _kill_m18_29_every_declared_carrier_is_derived,
    "M18-30": _kill_m18_30_the_set_admission_is_worst_case,
}
assert set(_KILLERS) == {mt.mutant_id for mt in _MUTANTS}, (
    "_KILLERS drifted from _MUTANTS' id set"
)


@contextlib.contextmanager
def apply_mutant(mutant: Mutant):
    """Applies `mutant`'s registered replacement over its declared `target`, restoring the
    original in a `finally`."""
    with apply_constant_mutant(m, mutant.target, _REPLACEMENTS[mutant.mutant_id]):
        yield


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (not a `test_*` name): applies the named mutant and calls its killer
    WITHOUT catching, so the defect's `AssertionError` propagates straight to the caller -- a
    bound-interpreter one-liner invoking this by name can be observed failing, non-interactively,
    before the killer is trusted (18-MUTATION-LEDGER.md)."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.mutant_id]
    with apply_mutant(mutant):
        killer()


# ---- Tests --------------------------------------------------------------------------------------


def test_every_real_row_confirms_identity() -> None:
    """Green baseline (T-18-12): before any mutant, every row of the committed artifact
    re-derives to its recorded classification and arm. A registry whose killers only pass under
    mutation is worthless if the baseline is already red."""
    record = json.loads(GENERATED_MATRIX_PATH.read_text(encoding="utf-8"))
    for component in record["components"]:
        discovered_paths = component["discovered_paths"]
        carrier_path = discovered_paths[0] if discovered_paths else None
        carrier_facts = component["carrier_facts"]
        carrier_authority_admitted = (
            all(fact["authority_admitted"] for fact in carrier_facts) if carrier_facts else True
        )
        inputs = {
            "discovery_status": component["discovery_status"],
            "carrier_path": carrier_path,
            "carrier_authority_admitted": carrier_authority_admitted,
            "governing_authority_admitted": component["governing_authority_admitted"],
            "superseded_by": component["superseded_by"],
            "superseded_by_admitted": component["superseded_by_admitted"],
            "reuse_context_relevant": component["reuse_context_relevant"],
            "design_value_only": component["design_value_only"],
            "hard_bound_to_frozen_target": bool(component["frozen_binding_facts"]),
        }
        result = m.derive_component_reuse_state(inputs)
        assert result["classification"] == component["classification"], component["spec_item"]
        assert result["arm"] == component["precedence_arm"], component["spec_item"]


@pytest.mark.parametrize("mutant", _MUTANTS, ids=[mt.mutant_id for mt in _MUTANTS])
def test_every_declared_mutant_is_killed_by_its_named_control(mutant: Mutant) -> None:
    """Applies each declared mutant in turn: the named killer must PASS unmutated (real code is
    correct) and FAIL under the mutation, with `message_substring` present in the failure."""
    killer = _KILLERS[mutant.mutant_id]
    killer()  # unmutated: passes against the real predicate

    with apply_mutant(mutant), pytest.raises(AssertionError) as excinfo:
        killer()
    assert mutant.message_substring in str(excinfo.value), str(excinfo.value)


def test_the_harness_restores_every_swapped_attribute() -> None:
    """After every mutant is applied and released, `derive_component_reuse_state` and
    `frozen_binding_facts` are identical (`is`) to their pre-test values -- so a mutant can never
    leak into a later test in this same session."""
    originals = {mutant.target: getattr(m, mutant.target) for mutant in _MUTANTS}
    for mutant in _MUTANTS:
        with apply_mutant(mutant):
            pass
        restored = getattr(m, mutant.target)
        assert restored is originals[mutant.target], mutant.mutant_id


_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M18-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
    """Parse `18-MUTATION-LEDGER.md`'s table into `(id, kind, target, mutation, killer,
    substring)` 6-tuples, one per row. Raises a named `AssertionError` naming the path if the
    ledger is missing."""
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


def test_the_mutation_ledger_matches_the_registry() -> None:
    """Parses `18-MUTATION-LEDGER.md`'s six-column table and asserts THIS file's own `_MUTANTS`
    entries cannot drift from it: every one of this file's ids has a matching ledger row, and per
    mutant the (kind, target, killer, message substring) tuple matches exactly.

    [Rule 3 - Deviation, plan 18-06] Originally an exact-set check (`set(rows) == registry_ids`).
    `18-MUTATION-LEDGER.md` is phase-wide (its own header) and plan 18-06 appends a second table
    under its own `## Runtime gap matrix` section with a disjoint `M18-14`..`M18-27` id range, per
    that plan's own explicit instruction to extend this SAME file rather than create a new one.
    Both tables share this file's own six-column row shape, so `_ledger_rows()` -- unavoidably --
    parses rows from both tables regardless of which file runs it. This test only ever owned its
    own thirteen ids (`M18-01`..`M18-13`); it is relaxed to a subset check so a later plan's rows
    extending the SAME file are not treated as drift in THIS file's own ids. No check on any of
    this file's own thirteen mutants was removed or weakened: every one of them still requires an
    exact-matching row, and a MISSING or WRONG row for any of them still fails this test. Plan
    18-06's own `tests/test_demo0_runtime_gap_matrix_mutation_kills.py::test_the_mutation_ledger_
    matches_both_registries` is what pins the ledger `==`, in both directions, against the union of
    both files' registries -- that is the test that would catch an ORPHANED or UNDECLARED row."""
    rows = {row[0]: row for row in _ledger_rows()}
    registry_ids = {mutant.mutant_id for mutant in _MUTANTS}
    missing = registry_ids - set(rows)
    assert not missing, f"ledger is missing a row for these _MUTANTS ids: {missing}"
    assert len(rows) == len(_ledger_rows()), "duplicate mutant ID in the ledger"
    for mutant in _MUTANTS:
        _mutant_id, kind, target, _mutation, killer, substring = rows[mutant.mutant_id]
        assert kind.strip("`") == mutant.kind, (mutant.mutant_id, kind, mutant.kind)
        assert target.strip("`") == mutant.target, (mutant.mutant_id, target)
        assert killer.strip("`") == mutant.killer, (mutant.mutant_id, killer)
        assert mutant.message_substring in substring, (mutant.mutant_id, substring)
