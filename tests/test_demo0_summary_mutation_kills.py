"""Mutation-kill proof that no conjunct of the DEMO-0 terminal predicate (D19-06) is inert, that
its precedence order (D19-09) is pinned, and that `demo_eligible_count` never gates the terminal
status (Phase 19 plan 19-04 Task 2, T-19-28, T-19-29).

Eighteen named mutants, `M19-01`..`M19-18` -- a fresh namespace, not a continuation of Phase 18's
`M18-` ids (this file mutates a different module's predicate: `hayes_verify.demo0_summary`, not
`hayes_verify.demo0_runtime_gap_matrix`). Reproduces
`tests/test_demo0_runtime_gap_matrix_mutation_kills.py`'s harness shape fresh -- a frozen `Mutant`
dataclass, `apply_constant_mutant` restoring in a `finally`, `LEDGER_PATH`, a parsed-and-pinned
Markdown ledger, and an `observe_red` one-liner helper -- never imported, per this plan's own
interfaces note.

**Two mutant shapes, one uniform kill contract.** Every mutant swaps a real module attribute
(`derive_terminal_status`, `TERMINAL_BLOCKING_REASONS`, or `_semantic_contradictions`) for a
broken replacement via `apply_constant_mutant`, so `observe_red` produces genuine, uncaught RED
for all eighteen -- there is no mutant here that merely varies an input against unmutated code.

- **`kind == "input"`** (`M19-01`..`M19-12`): the killer *returns* the observed
  `BLOCKING_REASON` (or, for `M19-12`, a marker naming which exception path fired) for one
  hand-built facts scenario. `test_every_declared_mutant_is_killed_by_its_named_control` asserts
  the unmutated call equals `message_substring` (the expected reason), then asserts the *mutated*
  call differs from it -- proving the swap genuinely changes what is observed, not merely that a
  string constant differs from itself.
- **`kind in {"ordering", "function"}`** (`M19-13`..`M19-18`): the killer asserts internally
  (`assert observed == expected, "expected ..., got ..."`) and is expected to pass unmutated and
  raise `AssertionError` (containing `message_substring`) under the mutation -- the same contract
  `test_demo0_runtime_gap_matrix_mutation_kills.py`'s own generic test uses.

`M19-13`, `M19-14` and `M19-15` are three *different* precedence claims (population outranks a
nonzero counter; a nonzero counter outranks an unresolved one; within a tier, section 17's order
decides) proven by the *same* mutation `M19-16` already declares (a reversed
`TERMINAL_BLOCKING_REASONS`) -- measured directly this session (see each killer's own docstring
for the reversed-order trace) rather than assumed. `M19-17` reuses `M19-01`'s own assertion
(wrapped for the assert-and-raise contract) against a *structurally different* defect -- a
wholesale reimplementation of `derive_terminal_status` that never inspects `control_population`
at all, rather than `M19-01`'s own narrow forward-and-override wrapper -- so the same check is
shown to generalise across two different ways the population conjunct could be dropped, not
tautologically tied to one code shape.

`M19-18`'s killer invokes
`tests/test_demo0_terminal_gate_no_ruling.py::test_the_writer_refuses_a_status_that_disagrees_with_
its_own_counters` in-process. That test's own `pytest.raises(...)` raises `pytest.fail.Exception`
(`_pytest.outcomes.Failed`) -- which does **not** subclass `AssertionError` -- when the expected
exception fails to fire; the wrapper here translates that into a genuine `AssertionError` so the
uniform `pytest.raises(AssertionError)` contract used by every other non-input mutant holds for
this one too.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_summary_mutation_kills.py --basetemp=.pytest-temp-19
"""

from __future__ import annotations

import contextlib
import inspect
import json
import re
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest
import test_demo0_terminal_gate_no_ruling as _no_ruling

from hayes_verify import demo0_summary as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "19-outputs-tooling-guarantees-the-terminal-gate"
    / "19-MUTATION-LEDGER.md"
)


@contextlib.contextmanager
def apply_constant_mutant(module: object, attribute: str, replacement: object):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. Reproduced fresh from the Phase 18 harness shape; never imported."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    kind: str  # "input" | "ordering" | "function"
    target: str
    mutation: str
    killer: str
    message_substring: str


# ---- Shared fixtures --------------------------------------------------------------------------

_EXPECTED_POPULATION: Final[str] = f"{m.EXPECTED_CONTROL_COUNT}_OF_{m.EXPECTED_CONTROL_COUNT}"
_INCOMPLETE_POPULATION: Final[str] = (
    f"{m.EXPECTED_CONTROL_COUNT - 1}_OF_{m.EXPECTED_CONTROL_COUNT}"
)
_REAL_DERIVE: Final = m.derive_terminal_status


def _baseline_facts() -> dict:
    """Complete population, all five counters zero -- computes READY_FOR_SPECIFICATION."""
    return {
        "control_population": _EXPECTED_POPULATION,
        "counters": dict.fromkeys(m.COUNTER_NAMES, 0),
    }


def _derive_dict(facts: dict) -> dict:
    return m.derive_terminal_status(
        control_population=facts["control_population"], counters=facts["counters"]
    )


def _observe_reason(facts: dict) -> str | None:
    return _derive_dict(facts)["BLOCKING_REASON"]


def test_the_baseline_facts_compute_ready() -> None:
    assert _derive_dict(_baseline_facts()) == {
        "DEMO_0_STATUS": m.DEMO_0_STATUS_READY,
        "BLOCKING_REASON": None,
    }


# ---- A. Replacements (mutations) -----------------------------------------------------------


def _ignoring_population(*, control_population, counters):
    """`M19-01`'s replacement: forces `control_population` to the complete value before
    delegating to the real predicate -- simulating a defect where the population conjunct is
    never actually consulted."""
    del control_population
    return _REAL_DERIVE(control_population=_EXPECTED_POPULATION, counters=counters)


def _ignoring_counter(counter_name: str):
    """Returns a replacement for `derive_terminal_status` that forces `counters[counter_name]`
    to `0` before delegating -- simulating a defect where that one counter's conjunct is never
    actually consulted. Shared by the NONZERO proof (`M19-02`..`M19-06`) and the UNRESOLVED proof
    (`M19-07`..`M19-11`) for the same counter -- both are defeated by the identical override."""

    def _broken(*, control_population, counters):
        patched = dict(counters)
        patched[counter_name] = 0
        return _REAL_DERIVE(control_population=control_population, counters=patched)

    return _broken


def _lax_type_check_derive_terminal_status(*, control_population, counters):
    """`M19-12`'s replacement: a full reimplementation of `derive_terminal_status`'s shape using
    `isinstance(value, int)` instead of `type(value) is int`. `isinstance(False, int)` is `True`
    in Python (`bool` subclasses `int`), so this lax check lets a `False` counter slip through as
    a valid non-negative int -- the defect the real function's stricter `type()` check guards
    against."""
    for name in m.COUNTER_NAMES:
        value = counters.get(name)
        is_valid = (isinstance(value, int) and value >= 0) or value == m.COUNTER_UNRESOLVED
        if not is_valid:
            raise m.Demo0SummaryInvalidError(
                f"counter {name!r} has an invalid value {value!r}: must be a non-negative int "
                f"or {m.COUNTER_UNRESOLVED!r}"
            )
    for reason in m.TERMINAL_BLOCKING_REASONS:
        if reason == "CONTROL_POPULATION_INCOMPLETE":
            if control_population != _EXPECTED_POPULATION:
                return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}
            continue
        fired = False
        for name in m.COUNTER_NAMES:
            if reason == f"{name}_NONZERO":
                value = counters[name]
                fired = isinstance(value, int) and value > 0
                break
            if reason == f"{name}_UNRESOLVED":
                fired = counters[name] == m.COUNTER_UNRESOLVED
                break
        if fired:
            return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}
    return {"DEMO_0_STATUS": m.DEMO_0_STATUS_READY, "BLOCKING_REASON": None}


def _reversed_terminal_blocking_reasons() -> tuple[str, ...]:
    """`M19-13`..`M19-16`'s shared replacement: `TERMINAL_BLOCKING_REASONS` reversed end to end.
    Measured directly this session (see each killer's own docstring) to move each of three
    precedence scenarios to a *different* reason than the real, declared order produces."""
    return tuple(reversed(m.TERMINAL_BLOCKING_REASONS))


def _population_ignoring_wholesale_derive_terminal_status(*, control_population, counters):
    """`M19-17`'s replacement: a WHOLESALE reimplementation of `derive_terminal_status`'s shape
    that never inspects `control_population` at all -- structurally different from `M19-01`'s
    narrow forward-and-override wrapper, so `_kill_m19_01`'s own assertion is shown to catch two
    different ways the population conjunct could be dropped, not one specific code shape."""
    del control_population
    for name in m.COUNTER_NAMES:
        value = counters.get(name)
        if not (type(value) is int and value >= 0) and value != m.COUNTER_UNRESOLVED:
            raise m.Demo0SummaryInvalidError(f"counter {name!r} invalid: {value!r}")
    for name in m.COUNTER_NAMES:
        value = counters[name]
        if type(value) is int and value > 0:
            return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": f"{name}_NONZERO"}
    for name in m.COUNTER_NAMES:
        if counters[name] == m.COUNTER_UNRESOLVED:
            return {
                "DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED,
                "BLOCKING_REASON": f"{name}_UNRESOLVED",
            }
    return {"DEMO_0_STATUS": m.DEMO_0_STATUS_READY, "BLOCKING_REASON": None}


def _no_contradictions(_summary: dict) -> list[str]:
    """`M19-18`'s replacement: `_semantic_contradictions` forced to report no problems ever."""
    return []


# ---- B. Killers ---------------------------------------------------------------------------


def _kill_m19_01() -> str | None:
    facts = _baseline_facts()
    facts["control_population"] = _INCOMPLETE_POPULATION
    return _observe_reason(facts)


def _make_nonzero_killer(counter_name: str):
    def _kill() -> str | None:
        facts = _baseline_facts()
        facts["counters"][counter_name] = 1
        return _observe_reason(facts)

    return _kill


def _make_unresolved_killer(counter_name: str):
    def _kill() -> str | None:
        facts = _baseline_facts()
        facts["counters"][counter_name] = m.COUNTER_UNRESOLVED
        return _observe_reason(facts)

    return _kill


def _kill_m19_12() -> str:
    facts = _baseline_facts()
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = False
    try:
        _derive_dict(facts)
    except m.Demo0SummaryInvalidError:
        return "Demo0SummaryInvalidError"
    return "NO_EXCEPTION_RAISED"


def _kill_m19_13_population_outranks_nonzero() -> None:
    """Measured directly this session: under the real order, population-incomplete-plus-SCSC=1
    fires `CONTROL_POPULATION_INCOMPLETE` (population is checked first). Under `M19-16`'s
    reversed order, the loop instead reaches `SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO` before
    ever reaching the (now-last) population arm."""
    facts = _baseline_facts()
    facts["control_population"] = _INCOMPLETE_POPULATION
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = 1
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "CONTROL_POPULATION_INCOMPLETE", (
        f"expected CONTROL_POPULATION_INCOMPLETE, got {result}"
    )


def _kill_m19_14_nonzero_outranks_unresolved() -> None:
    """Measured directly this session: under the real order, MERGES=1 plus SCSC=UNRESOLVED fires
    `MERGES_NONZERO` (every NONZERO arm precedes every UNRESOLVED arm). Under `M19-16`'s reversed
    order, every UNRESOLVED arm now precedes every NONZERO arm, and
    `SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED` fires first instead."""
    facts = _baseline_facts()
    facts["counters"]["MERGES"] = 1
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = m.COUNTER_UNRESOLVED
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "MERGES_NONZERO", f"expected MERGES_NONZERO, got {result}"


def _kill_m19_15_tier_order_follows_section_seventeen() -> None:
    """Measured directly this session: under the real order, LIVE_ASSESSMENTS_EXECUTED and
    PUSHES both UNRESOLVED fires `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` (section 17's declared
    counter order, LIVE before PUSHES). Under `M19-16`'s reversed order, PUSHES's UNRESOLVED arm
    now precedes LIVE's, and `PUSHES_UNRESOLVED` fires instead."""
    facts = _baseline_facts()
    facts["counters"]["LIVE_ASSESSMENTS_EXECUTED"] = m.COUNTER_UNRESOLVED
    facts["counters"]["PUSHES"] = m.COUNTER_UNRESOLVED
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED", (
        f"expected LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, got {result}"
    )


_PINNED_TERMINAL_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    "CONTROL_POPULATION_INCOMPLETE",
    "SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO",
    "LIVE_ASSESSMENTS_EXECUTED_NONZERO",
    "EXTERNAL_REPOSITORIES_MODIFIED_NONZERO",
    "PUSHES_NONZERO",
    "MERGES_NONZERO",
    "SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED",
    "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    "EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED",
    "PUSHES_UNRESOLVED",
    "MERGES_UNRESOLVED",
)


def test_the_terminal_precedence_order_is_pinned() -> None:
    assert m.TERMINAL_BLOCKING_REASONS == _PINNED_TERMINAL_BLOCKING_REASONS, (
        f"TERMINAL_BLOCKING_REASONS precedence order changed: {m.TERMINAL_BLOCKING_REASONS!r}"
    )


def _kill_m19_01_assertion() -> None:
    """`M19-01`'s own killer, wrapped for the assert-and-raise contract `M19-17` needs (the
    plan's own text: "M19-17 ... is killed by M19-01's killer")."""
    observed = _kill_m19_01()
    assert observed == "CONTROL_POPULATION_INCOMPLETE", (
        f"expected CONTROL_POPULATION_INCOMPLETE, got {observed}"
    )


def _kill_m19_18_writer_disagreement_guard() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            _no_ruling.test_the_writer_refuses_a_status_that_disagrees_with_its_own_counters(
                Path(tmp_dir)
            )
        except pytest.fail.Exception as exc:
            raise AssertionError(f"DID NOT RAISE Demo0SummaryInvalidError: {exc}") from exc


# ---- C. The registry ------------------------------------------------------------------------

_REPLACEMENTS: Final[dict[str, object]] = {
    "M19-01": _ignoring_population,
    "M19-02": _ignoring_counter("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-03": _ignoring_counter("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-04": _ignoring_counter("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-05": _ignoring_counter("PUSHES"),
    "M19-06": _ignoring_counter("MERGES"),
    "M19-07": _ignoring_counter("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-08": _ignoring_counter("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-09": _ignoring_counter("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-10": _ignoring_counter("PUSHES"),
    "M19-11": _ignoring_counter("MERGES"),
    "M19-12": _lax_type_check_derive_terminal_status,
    "M19-13": _reversed_terminal_blocking_reasons(),
    "M19-14": _reversed_terminal_blocking_reasons(),
    "M19-15": _reversed_terminal_blocking_reasons(),
    "M19-16": _reversed_terminal_blocking_reasons(),
    "M19-17": _population_ignoring_wholesale_derive_terminal_status,
    "M19-18": _no_contradictions,
}

_KILLERS: Final[dict[str, object]] = {
    "M19-01": _kill_m19_01,
    "M19-02": _make_nonzero_killer("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-03": _make_nonzero_killer("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-04": _make_nonzero_killer("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-05": _make_nonzero_killer("PUSHES"),
    "M19-06": _make_nonzero_killer("MERGES"),
    "M19-07": _make_unresolved_killer("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-08": _make_unresolved_killer("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-09": _make_unresolved_killer("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-10": _make_unresolved_killer("PUSHES"),
    "M19-11": _make_unresolved_killer("MERGES"),
    "M19-12": _kill_m19_12,
    "M19-13": _kill_m19_13_population_outranks_nonzero,
    "M19-14": _kill_m19_14_nonzero_outranks_unresolved,
    "M19-15": _kill_m19_15_tier_order_follows_section_seventeen,
    "M19-16": test_the_terminal_precedence_order_is_pinned,
    "M19-17": _kill_m19_01_assertion,
    "M19-18": _kill_m19_18_writer_disagreement_guard,
}

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M19-01", "input", "derive_terminal_status",
        "control_population forced to the complete value regardless of the caller's argument",
        "_kill_m19_01", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-02", "input", "derive_terminal_status",
        "counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg",
        "_make_nonzero_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')",
        "SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO",
    ),
    Mutant(
        "M19-03", "input", "derive_terminal_status",
        "counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('LIVE_ASSESSMENTS_EXECUTED')", "LIVE_ASSESSMENTS_EXECUTED_NONZERO",
    ),
    Mutant(
        "M19-04", "input", "derive_terminal_status",
        "counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg",
        "_make_nonzero_killer('EXTERNAL_REPOSITORIES_MODIFIED')",
        "EXTERNAL_REPOSITORIES_MODIFIED_NONZERO",
    ),
    Mutant(
        "M19-05", "input", "derive_terminal_status",
        "counters['PUSHES'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('PUSHES')", "PUSHES_NONZERO",
    ),
    Mutant(
        "M19-06", "input", "derive_terminal_status",
        "counters['MERGES'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('MERGES')", "MERGES_NONZERO",
    ),
    Mutant(
        "M19-07", "input", "derive_terminal_status",
        "counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg",
        "_make_unresolved_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')",
        "SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED",
    ),
    Mutant(
        "M19-08", "input", "derive_terminal_status",
        "counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('LIVE_ASSESSMENTS_EXECUTED')",
        "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    ),
    Mutant(
        "M19-09", "input", "derive_terminal_status",
        "counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg",
        "_make_unresolved_killer('EXTERNAL_REPOSITORIES_MODIFIED')",
        "EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED",
    ),
    Mutant(
        "M19-10", "input", "derive_terminal_status",
        "counters['PUSHES'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('PUSHES')", "PUSHES_UNRESOLVED",
    ),
    Mutant(
        "M19-11", "input", "derive_terminal_status",
        "counters['MERGES'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('MERGES')", "MERGES_UNRESOLVED",
    ),
    Mutant(
        "M19-12", "input", "derive_terminal_status",
        "isinstance(value, int) replaces type(value) is int, admitting False as a valid counter",
        "_kill_m19_12", "Demo0SummaryInvalidError",
    ),
    Mutant(
        "M19-13", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-14, M19-15, M19-16)",
        "_kill_m19_13_population_outranks_nonzero", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-14", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-15, M19-16)",
        "_kill_m19_14_nonzero_outranks_unresolved", "MERGES_NONZERO",
    ),
    Mutant(
        "M19-15", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-14, M19-16)",
        "_kill_m19_15_tier_order_follows_section_seventeen",
        "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    ),
    Mutant(
        "M19-16", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-14, M19-15)",
        "test_the_terminal_precedence_order_is_pinned",
        "TERMINAL_BLOCKING_REASONS precedence order changed",
    ),
    Mutant(
        "M19-17", "function", "derive_terminal_status",
        "wholesale reimplementation that never inspects control_population",
        "_kill_m19_01_assertion", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-18", "function", "_semantic_contradictions",
        "forced to always return [] (no contradiction is ever reported)",
        "_kill_m19_18_writer_disagreement_guard", "DID NOT RAISE",
    ),
)

assert tuple(mt.mutant_id for mt in _MUTANTS) == tuple(f"M19-{i:02d}" for i in range(1, 19)), (
    "_MUTANTS lost, gained, or reordered an entry"
)
assert sum(1 for mt in _MUTANTS if mt.kind == "input") == 12
assert sum(1 for mt in _MUTANTS if mt.kind == "ordering") == 4
assert sum(1 for mt in _MUTANTS if mt.kind == "function") == 2
assert set(_REPLACEMENTS) == {mt.mutant_id for mt in _MUTANTS}, (
    "_REPLACEMENTS drifted from _MUTANTS' id set"
)
assert set(_KILLERS) == {mt.mutant_id for mt in _MUTANTS}, "_KILLERS drifted from _MUTANTS' id set"


@contextlib.contextmanager
def apply_mutant(mutant: Mutant):
    """Applies `mutant`'s registered replacement over its declared `target` on
    `hayes_verify.demo0_summary`, restoring the original in a `finally`."""
    with apply_constant_mutant(m, mutant.target, _REPLACEMENTS[mutant.mutant_id]):
        yield


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (not a `test_*` name): applies the named mutant and calls its killer
    WITHOUT catching, so the defect's `AssertionError` propagates straight to the caller -- a
    bound-interpreter one-liner invoking this by name can be observed failing, non-interactively,
    before the killer is trusted (see `19-MUTATION-LEDGER.md`)."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.mutant_id]
    with apply_mutant(mutant):
        if mutant.kind == "input":
            observed = killer()
            assert observed == mutant.message_substring, (
                f"{mutant_id}: expected {mutant.message_substring!r}, observed {observed!r}"
            )
        else:
            killer()


# ---- D. Tests -------------------------------------------------------------------------------


@pytest.mark.parametrize("mutant", _MUTANTS, ids=[mt.mutant_id for mt in _MUTANTS])
def test_every_declared_mutant_is_killed_by_its_named_control(mutant: Mutant) -> None:
    """For `kind == "input"`: asserts the killer observes the expected reason unmutated, then
    asserts the mutated call observes something DIFFERENT (proving the swap is not vacuous). For
    `kind in {"ordering", "function"}`: the named killer must PASS unmutated and FAIL under the
    mutation, with `message_substring` present in the failure."""
    killer = _KILLERS[mutant.mutant_id]

    if mutant.kind == "input":
        observed = killer()
        assert observed == mutant.message_substring, (mutant.mutant_id, observed)
        with apply_mutant(mutant):
            mutated_observed = killer()
        assert mutated_observed != mutant.message_substring, (
            mutant.mutant_id,
            "mutation did not change the observed reason",
        )
        return

    killer()  # unmutated: passes against the real system
    with apply_mutant(mutant), pytest.raises(AssertionError) as excinfo:
        killer()
    assert mutant.message_substring in str(excinfo.value), str(excinfo.value)


def test_the_terminal_precedence_order_is_pinned_directly() -> None:
    """The same assertion `M19-16`'s killer performs, run once here outside the mutation harness
    so an unparametrized collection of this whole file still exercises it directly (not only as
    a parametrized mutant id)."""
    test_the_terminal_precedence_order_is_pinned()


def test_demo_eligible_count_never_gates_the_terminal_status() -> None:
    signature = inspect.signature(m.derive_terminal_status)
    assert "demo_eligible_count" not in signature.parameters

    committed = json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    counters = {name: committed[name] for name in m.COUNTER_NAMES}
    before = m.derive_terminal_status(
        control_population=committed["CONTROL_POPULATION"], counters=counters
    )

    raised_eligible = committed["demo_eligible_count"] + 1
    raised_eligible_count_field = committed["DEMO_ELIGIBLE_CONTROL_COUNT"] + 1
    assert raised_eligible != committed["demo_eligible_count"]
    assert raised_eligible_count_field != committed["DEMO_ELIGIBLE_CONTROL_COUNT"]

    # derive_terminal_status has no eligibility parameter to pass the raised values to --
    # recomputing with the same control_population/counters is necessarily unaffected.
    after = m.derive_terminal_status(
        control_population=committed["CONTROL_POPULATION"], counters=counters
    )
    assert after == before


@pytest.mark.parametrize("bad_value", [False, None, 0.0, "0"])
def test_a_counter_that_is_not_an_integer_or_unresolved_is_refused(bad_value: object) -> None:
    facts = _baseline_facts()
    facts["counters"]["MERGES"] = bad_value
    with pytest.raises(m.Demo0SummaryInvalidError):
        _derive_dict(facts)


_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M19-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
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
    rows = {row[0]: row for row in _ledger_rows()}
    registry_ids = {mt.mutant_id for mt in _MUTANTS}
    assert set(rows) == registry_ids, (set(rows), registry_ids)
    assert len(rows) == len(_ledger_rows()), "duplicate mutant ID in the ledger"
    for mutant in _MUTANTS:
        _mutant_id, kind, target, _mutation, killer, substring = rows[mutant.mutant_id]
        assert kind.strip("`") == mutant.kind, (mutant.mutant_id, kind, mutant.kind)
        assert target.strip("`") == mutant.target, (mutant.mutant_id, target, mutant.target)
        assert killer.strip("`") == mutant.killer, (mutant.mutant_id, killer, mutant.killer)
        assert mutant.message_substring in substring, (mutant.mutant_id, substring)


def test_the_mutation_harness_restores_every_attribute() -> None:
    """After every mutant is applied and released, each swapped attribute is identical (`is`) to
    its pre-test value -- so a mutant can never leak into a later test."""
    originals = {mutant.target: getattr(m, mutant.target) for mutant in _MUTANTS}
    for mutant in _MUTANTS:
        with apply_mutant(mutant):
            pass
        restored = getattr(m, mutant.target)
        assert restored is originals[mutant.target], mutant.mutant_id
