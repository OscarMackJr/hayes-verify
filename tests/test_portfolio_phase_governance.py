"""Phase 9's own governance surface: interpreter binding, prior-gate non-widening, name-marker
clearance, and the CPP3 approver-identifier sweep.

**Why this file exists.** No shipped gate's glob reaches a `portfolio_*` or `test_portfolio_*`
stem: `tests/test_aa4_suite_offline.py` and its Phase-5 siblings scope to `aa4_`/`test_aa4_`;
`tests/test_stream_phase_governance.py` scopes to `stream_`/`test_stream_`
(`tests/test_stream_phase_governance.py:1-10` states this convention explicitly for Phase 7). Phase
9's own file names are fixed to the `portfolio_` stem (09-PATTERNS.md), so none of those sweeps
confines this phase at all -- no existing gate reaches it. Copying the sweep *mechanism* and
scoping it to Phase 9's own surface, rather than widening a closed prior phase's gate, is this
repository's standing convention (06-CONTEXT.md); this file is that copy, written first rather
than last -- Phase 8 had to write its own interpreter-binding gate late, after a security audit
found seven threat rows across seven plans naming a gate that had never been scoped to that phase.
The invariant held anyway, which is exactly why it was worth writing (`CLAUDE.md`'s rule that a
`mitigate` row must name the check that enforces it).

**Interpreter scanner: imported, never copied.** `Invocation`, `_python_invocations` and
`_bare_python_invocations` are imported from `test_d8_closure_interpreter_binding` by a single
`from ... import ...` statement. A copied scanner forks the gate the moment either file's regex or
binding logic changes independently of the other -- the same discipline
`tests/test_stream_phase_governance.py` already follows for its own Phase 7 and Phase 8
interpreter-binding blocks. `PHASE_DIR`, `PLAN_GLOB` and `EXPECTED_PLAN_COUNT` inside that module
are scoped to Phase 6's own seven plans and are not touched; this file declares its own scoping
constants below, following `_phase_eight_plan_files`'s exact shape.

**The corrected D9-12 analog.** `09-CONTEXT.md` Section Canonical References names
`tests/aa4_suite_coverage_analyser.py` as "the `PORT_`-scoped reason-code coverage gate". That is a
factual error, corrected by `09-RESEARCH.md` Section Common Pitfalls Pitfall 1 and independently
re-verified by `09-PATTERNS.md`: `aa4_suite_coverage_analyser.py`'s `MODULE_REASON_PREFIXES` has
exactly four entries (`LAUNCH_`, `RUNTIME_`, `EVIDENCE_`, `ORCH_`) and no `PORT_` entry at all --
it is architecturally the wrong file, purpose-built for the four v1.0 AA4 modules, and this file
must never widen it. The real `PORT_`-scoped gate is
`tests/test_stream_phase_governance.py`'s `_declared_port_codes` / `_phase_test_surface` pair,
re-imported read-only below to re-confirm it is unwidened by this phase (T-9-h). Both facts are
pinned here by measured equality rather than left as prose, so a future widening of either file
turns this gate red instead of resting on a citation nobody re-checks.

**T-9-i / T-9-n (added by Task 2 of this plan).** Name-marker clearance against the D5-16 collision
surface, and the CPP3 approver-identifier sweep scoped to Phase 9's own derived file surface -- see
the second half of this file for both.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from aa4_suite_coverage_analyser import MODULE_REASON_PREFIXES
from test_d8_closure_interpreter_binding import (
    Invocation,
    _bare_python_invocations,
    _python_invocations,
)
from test_stream_phase_governance import _declared_port_codes, _phase_test_surface

REPO_ROOT = Path(__file__).resolve().parents[1]

_PHASE_NINE_DIR = (
    REPO_ROOT / ".planning" / "phases" / "09-coverage-matrix-portfolio-certification-gate"
)
_PHASE_NINE_PLAN_GLOB = "09-*-PLAN.md"
_PHASE_NINE_EXPECTED_PLAN_COUNT = 7


def _phase_nine_plan_files(phase_dir: Path = _PHASE_NINE_DIR) -> tuple[Path, ...]:
    """The phase's own seven plan documents, or fail loudly rather than scan a short or empty set.

    Mirrors `_phase_eight_plan_files`'s exact discipline
    (`tests/test_stream_phase_governance.py:565-585`): a scan over zero or a shrunken input set is
    indistinguishable, at the final assertion, from a scan over a genuinely clean set, so the input
    set is checked here, before anything is scanned. `phase_dir` defaults to Phase 9's own real
    directory but is overridable -- what
    `test_the_phase_nine_plan_set_derivation_is_not_vacuous` below drives against a `tmp_path`.
    """
    plans = tuple(sorted(phase_dir.glob(_PHASE_NINE_PLAN_GLOB)))
    if len(plans) != _PHASE_NINE_EXPECTED_PLAN_COUNT:
        raise AssertionError(
            f"expected exactly {_PHASE_NINE_EXPECTED_PLAN_COUNT} {_PHASE_NINE_PLAN_GLOB} "
            f"documents under {phase_dir}, found {len(plans)}: "
            f"{[plan.name for plan in plans]} -- a scan over a missing or shrunken input set "
            "passes vacuously and proves nothing"
        )
    empty = [plan.name for plan in plans if not plan.read_text(encoding="utf-8").strip()]
    if empty:
        raise AssertionError(
            f"these plan documents are empty and would contribute nothing to the scan: {empty}"
        )
    return plans


def _phase_nine_python_invocations() -> list[Invocation]:
    """Every `python`-as-a-command occurrence across the phase's own seven plan documents."""
    return _python_invocations(_phase_nine_plan_files())


# ---- Task 1: interpreter binding and prior-gate non-widening -----------------------------------


def test_no_phase_nine_plan_invokes_a_bare_python() -> None:
    """T-9-l's enforcing check. No `09-*-PLAN.md` instructs a reader to run an unbound
    interpreter -- the T-1-28 sibling-worktree shadowing hazard
    `test_d8_closure_interpreter_binding.py`'s own module docstring documents in full."""
    invocations = _phase_nine_python_invocations()

    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "the scan found no bound `./.venv/Scripts/python` invocation in any of the seven "
        "Phase 9 plans -- the scanner reached nothing, so the offender assertion below would "
        "pass vacuously"
    )

    offenders = _bare_python_invocations(_phase_nine_plan_files())
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(
        f"  {offender.located()}" for offender in offenders
    )


def test_every_phase_nine_plan_is_reached_by_the_interpreter_scanner() -> None:
    """Per-file coverage: every one of the seven plans yields at least one bound invocation. A
    global count floor is satisfied by a scanner that reads one plan deeply and the other six not
    at all; per-file coverage is what makes the gate's silence meaningful."""
    plans = _phase_nine_plan_files()
    invocations = _phase_nine_python_invocations()

    per_plan = {
        plan.name: sum(1 for i in invocations if i.path == plan and i.bound) for plan in plans
    }
    unreached = sorted(name for name, count in per_plan.items() if count == 0)
    assert not unreached, (
        f"no bound interpreter invocation was found in {unreached} -- either the plan carries no "
        f"command at all or the scanner is not reading it. Per-plan counts: {per_plan}"
    )


def test_the_phase_nine_plan_set_derivation_is_not_vacuous(tmp_path: Path) -> None:
    """The mandatory non-vacuity control for `_phase_nine_plan_files`'s own input-set guard.

    Drives the real function against a `tmp_path` directory holding zero plans, then two, and
    asserts it raises `AssertionError` in both cases -- a scan over a missing or shrunken input
    set must never pass silently (CLAUDE.md's threat-model rule). This is the only test in this
    phase's own governance surface that uses `tmp_path`; `pyproject.toml` pins a fixed
    `--basetemp`, so there is no intra-session contention with any other test in this file.
    """
    with pytest.raises(AssertionError) as empty_case:
        _phase_nine_plan_files(tmp_path)
    assert "found 0" in str(empty_case.value)

    for name in ("09-01-PLAN.md", "09-02-PLAN.md"):
        tmp_path.joinpath(name).write_text(
            "Run `./.venv/Scripts/python.exe -m pytest -q`.\n", encoding="utf-8"
        )
    with pytest.raises(AssertionError) as short_case:
        _phase_nine_plan_files(tmp_path)
    assert "found 2" in str(short_case.value)


def test_the_shipped_port_gate_is_not_widened_by_phase_nine() -> None:
    """T-9-h's enforcing check, first leg. Re-confirms, from Phase 9's own file, that
    `tests/test_stream_phase_governance.py`'s `PORT_` gate still declares exactly 28 codes, and
    that its own phase-test-surface glob (`tests/test_stream_*.py`) reaches no `test_portfolio_*`
    file -- so Phase 9's own governance surface is proven to lie outside that glob rather than
    merely assumed to."""
    declared = _declared_port_codes()
    assert len(declared) == 28, (
        f"the shipped PORT_ gate's declared code count drifted from 28: {sorted(declared)}"
    )

    surface = _phase_test_surface()
    assert surface, "the shipped PORT_ gate's own phase test surface derivation is vacuous"
    portfolio_named = [path.name for path in surface if path.name.startswith("test_portfolio_")]
    assert portfolio_named == [], (
        f"the shipped PORT_ gate's glob unexpectedly reached Phase 9 file(s): {portfolio_named} "
        "-- Phase 9's own governance surface must lie outside tests/test_stream_*.py"
    )


def test_the_suite_coverage_analyser_carries_no_port_prefix() -> None:
    """T-9-h's enforcing check, second leg -- the executable form of 09-CONTEXT.md's corrected
    reference. Pins `aa4_suite_coverage_analyser.MODULE_REASON_PREFIXES` to its exact four-entry
    mapping by measured equality. If a future agent widens that analyser to reach a `PORT_` or
    other Phase 9 code, this turns red."""
    assert MODULE_REASON_PREFIXES == {
        "aa4_github_app_launcher": "LAUNCH_",
        "aa4_live_runtime": "RUNTIME_",
        "aa4_real_evidence": "EVIDENCE_",
        "aa4_run_orchestration": "ORCH_",
    }, sorted(MODULE_REASON_PREFIXES.items())
