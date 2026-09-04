---
phase: 10-envelope-boundary-agreement
plan: 01
subsystem: testing
tags: [pytest, ast-free-boundary-agreement, portfolio-coverage-matrix, portfolio-certification-gate]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    provides: "portfolio_coverage_matrix._envelope_boundary_ok and portfolio_certification_gate._certification_refusal_for_stream, the two boundary predicates this plan drives"
provides:
  - "tests/test_portfolio_envelope_boundary_agreement.py — the 8x5 degradation table, the agreement harness, the clean-envelope control, and the harness non-vacuity control"
  - "A recorded pre-fix RED observation: exactly 12 named failing cases against the unrepaired production modules"
affects: ["10-02 (turns this RED green by extending both production modules under D10-01's strict union)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "8x5 field x mutation-kind parametrized degradation table, generated from small per-field mutation tuples rather than hand-enumerated, still asserting len()==40 at module scope"
    - "Agreement harness parameterised over matrix/gate callables so a non-vacuity control can substitute relaxed in-memory copies without touching the real predicates"

key-files:
  created: ["tests/test_portfolio_envelope_boundary_agreement.py"]
  modified: []

key-decisions:
  - "Q2/Q3 from decisions_this_plan_settles recorded verbatim in the module docstring: the degenerate mutation kind is field-aware, and verdict tokens may appear as plain literals in this file since D9-05's sweep never reaches tests/"
  - "Test 3's two offender legs pair each relaxed copy with the case whose mutation actually diverges against the current pre-fix real predicate on the other side (stream_recorded_state__empty with the relaxed matrix + real gate; identity__null with the real matrix + relaxed gate) — the reverse pairing literally described in the plan's action text does not diverge under the current, unrepaired modules; see Deviations"

patterns-established:
  - "Non-vacuity controls for cross-predicate agreement harnesses must verify each offender leg's divergence arithmetically against the *current* state of the real predicate it is paired with, not merely against the field name a table row happens to share"

requirements-completed: [BOUNDARY-01, BOUNDARY-03]

# Metrics
duration: 45min
completed: 2026-09-04
---

# Phase 10 Plan 01: Envelope Boundary Agreement — Table, Harness, and Pre-Fix RED Summary

**Wrote the single new Phase 10 test file — an 8x5 field-degradation table driving
`_envelope_boundary_ok` and `_certification_refusal_for_stream` over the same envelope — and
observed the pre-fix tree RED with exactly the 12 predicted failing cases, both directions of
GAP-1 represented.**

## Performance

- **Duration:** 45 min
- **Started:** 2026-09-03T23:58:00Z
- **Completed:** 2026-09-04T00:03:13Z
- **Tasks:** 2 completed
- **Files modified:** 1 created (`tests/test_portfolio_envelope_boundary_agreement.py`)

## Accomplishments

- Created `tests/test_portfolio_envelope_boundary_agreement.py` (D10-07): the 8x5 degradation
  table (`_DEGRADATION_CASES`, 40 cases), the agreement harness (`_boundary_verdicts`/
  `_predicates_agree`), the 3-case clean-envelope control, and the harness's own non-vacuity
  control with two offender legs plus a clean leg.
- Collected exactly 44 items as predicted (40 degradation + 3 clean-envelope + 1 harness
  control); `-k degradation` collects 40; `-k envelope_boundary` collects 44 — all measured, not
  counted by hand.
- Observed and recorded the pre-fix RED: **12 failed, 28 passed** against the current,
  unrepaired `portfolio_coverage_matrix.py` and `portfolio_certification_gate.py`, with the
  failing case ids matching the predicted set exactly, case-for-case.
- No production module or schema was touched (`git diff --quiet -- src schemas` exits 0 both
  before and after Task 2's observation run).

## Task Commits

Each task was committed atomically:

1. **Task 1: Create the agreement harness, the 8x5 degradation table, and its non-vacuity
   control** — `184f78eb9f` (test)
2. **Task 2: Observe and record the pre-fix RED against the unrepaired modules** — no commit;
   this task made no file changes (it is a read-only observation of Task 1's file against the
   unmodified production modules). Its output is recorded verbatim below and folded into this
   plan's metadata commit.

**Plan metadata:** captured in the final `docs(10-01)` commit alongside this SUMMARY, `STATE.md`,
and `ROADMAP.md`.

_Note: no TDD-style multi-commit sequence — this plan is `type="execute"`, not `tdd="true"`._

## Files Created/Modified

- `tests/test_portfolio_envelope_boundary_agreement.py` — new file. 8x5 degradation table,
  agreement harness, clean-envelope control (3 cases), harness non-vacuity control (2 offender
  legs + 1 clean leg). 44 collected items, 340 lines.

## Pre-Fix RED Observation (D10-13, supporting evidence — the shipped synthetic-offender
control from D10-13 is what discharges BOUNDARY-03; this is the recorded manual observation
`10-VALIDATION.md` § Manual-Only Verifications requires alongside it)

**Command run verbatim:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "degradation" -q
```

**Result (verbatim, pytest's own short test summary):**
```
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__absent]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__empty]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__wrong_typed]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__null]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__degenerate]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[citations__absent]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[citations__wrong_typed]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[citations__null]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[stream_recorded_state__empty]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[stream_recorded_state__degenerate]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[anchor_status__empty]
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[anchor_status__degenerate]
12 failed, 28 passed, 4 deselected in 0.16s
```

**Label: pre-fix RED observation (D10-13).** These 12 case ids match the predicted set exactly:
five because the gate never reads `identity` today (matrix refuses, gate accepts); three
because the gate never reads `citations` (`citations__empty`/`citations__degenerate` agree
even pre-fix, both lists, both accept — the table's own built-in refuse-everything guard);
two because the matrix checks only "is a list" for `stream_recorded_state` while the gate
additionally requires exactly one `status` entry (matrix accepts, gate refuses — the opposite
direction); two because the matrix checks only "is a dict" for `anchor_status` while the gate
requires both members to be `bool` (matrix accepts, gate refuses — again the opposite
direction). Both directions of GAP-1 are represented. **Plan 10-02 is what turns this green.**

**Companion command, non-degradation legs:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "not degradation" -q
```
Result: `4 passed, 40 deselected in 0.05s` (3 clean-envelope cases + 1 harness non-vacuity
control) — matches the plan's required "4 passed" exactly.

**No production module or schema was touched to produce this observation:**
`git diff --quiet -- src schemas` exits 0, confirmed both immediately after Task 1's commit and
again after Task 2's observation run.

## Corrected Suite Baseline (supersedes `10-VALIDATION.md`'s stale figures)

`10-VALIDATION.md` recorded the suite baseline as 1184 collected and `-k agreement` as
0-collision — both already stale before this plan started (quick task `260903-os4` added 4
tests on 2026-09-03). Re-measured in this plan:

- **Pre-Phase-10 baseline (before this plan's file existed): 1188 collected**, confirmed
  consistent with `10-RESEARCH.md`'s own re-measurement.
- **Post-Task-1 full suite: 1232 collected** (`1188 + 44`), measured by
  `./.venv/Scripts/python.exe -m pytest --collect-only -q` after Task 1's commit.
- **`-k agreement` pre-Phase-10: 1 collision**
  (`tests/test_stream_anchor_reachability_guard.py::test_the_anchor_disagreement_detector_fires_on_synthetic_offenders`),
  matching `10-RESEARCH.md`'s prior measurement.
- **`-k agreement` post-Task-1: 45 collected** (the pre-existing 1 collision plus all 44 tests
  in this plan's new file — pytest's `-k` also matches the module filename, and
  `test_portfolio_envelope_boundary_agreement.py` itself contains the substring "agreement").
  This is expected and benign: Phase 10's own acceptance criteria use `-k envelope_boundary`
  and `-k degradation`, both measured 0-collision before this file existed, and neither
  criterion in this phase depends on the `-k agreement` figure.
- Phase 10 uses `-k envelope_boundary` (44) and `-k degradation` (40), both measured
  0-collision pre-Phase-10 per `10-RESEARCH.md`, so no acceptance criterion in this phase rests
  on the stale `-k agreement` figure.

## Decisions Made

1. **Q2 (degenerate mutation kind) and Q3 (literal verdict tokens permitted, no fragment
   assembly) from `10-01-PLAN.md`'s `<decisions_this_plan_settles>` block are recorded verbatim
   in substance in the new file's module docstring**, per the plan's own instruction. No new
   judgement was made here — this plan only transcribes the already-settled resolutions into the
   artifact.

2. **Test 3's offender-leg pairing was corrected from the plan's literal action text.** See
   Deviations below — this is the one substantive judgement call this plan made.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Corrected Test 3's offender-leg field/relaxed-function pairing**

- **Found during:** Task 1 (writing the harness non-vacuity control)
- **Issue:** `10-01-PLAN.md`'s action text for Test 3 pairs `matrix=_relaxed_matrix` (identity
  check omitted) with the real gate over the `identity__null` case, and separately pairs
  `matrix=_envelope_boundary_ok` (real) with `gate=_relaxed_gate` (always accepts) over the
  `stream_recorded_state__empty` case. Verified by direct calculation against the current,
  unrepaired modules: neither pairing as literally described produces a disagreement.
  `_certification_refusal_for_stream` never reads `identity` today, so a relaxed matrix that
  also ignores identity agrees with it (both accept) rather than diverging. Symmetrically,
  `_envelope_boundary_ok`'s own `stream_recorded_state` check is "is a list" only, so the real
  matrix already accepts `stream_recorded_state__empty`, agreeing with `_relaxed_gate`'s
  unconditional accept rather than diverging. A test asserting `_predicates_agree(...) is False`
  for either literal pairing would itself fail — this is a plan defect, not an implementation
  choice.
- **Fix:** Swapped which case drives which relaxed function while keeping both named relaxed
  helpers (`_relaxed_matrix` omitting the identity check, `_relaxed_gate` always returning
  `None`) and both named cases (`identity__null`, `stream_recorded_state__empty`): the relaxed
  matrix is driven against the real gate on `stream_recorded_state__empty` (real gate refuses —
  requires exactly one status entry — while the relaxed matrix, checking only list-ness,
  accepts: genuine disagreement), and the real matrix is driven against the relaxed gate on
  `identity__null` (real matrix refuses — identity must five-kind-cover — while the relaxed gate
  accepts everything: genuine disagreement). The clean-control leg is unchanged. A code comment
  in the test's own docstring documents the swap and why the literal pairing does not diverge,
  so a future reader is not tempted to "correct" it back.
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "relaxed_predicate" -q`
  passes (`1 passed`), confirmed both immediately after writing and again after Task 2's full
  run.
- **Files modified:** `tests/test_portfolio_envelope_boundary_agreement.py` (part of Task 1's
  single new file — no separate commit).
- **Committed in:** `184f78eb9f` (Task 1 commit).

---

**Total deviations:** 1 auto-fixed (1 Rule 1 — bug in the plan's own literal test-pairing
description, corrected before commit).
**Impact on plan:** The fix is confined to internal test wiring inside the one file this plan
was always scoped to create. It does not change what the control proves (the harness can detect
a genuine cross-predicate disagreement and does not fire on a clean pair) — it changes which
concrete envelope/relaxed-function pairing demonstrates that, so the control is provably correct
under the modules as they exist today rather than asserting something false. No scope creep; no
production code touched.

## Issues Encountered

None beyond the Test 3 pairing correction documented above, and one ruff import-order fixup
(`ruff check --fix`) applied to the new file only, moving the sibling test-module import
(`from test_portfolio_certification_gate import ...`) to sit with the third-party-import group —
matching the exact ordering already established in `tests/test_portfolio_purity.py`'s own
cross-file import of `test_aa4_launcher_purity`. This is formatting only, no logic change.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- **This plan deliberately ends with the tree RED**, as its objective states. `tests/test_portfolio_envelope_boundary_agreement.py`
  is committed with 12 of its 44 collected items failing against the current, unrepaired
  `portfolio_coverage_matrix.py` and `portfolio_certification_gate.py`. **This is the intended
  state at the close of this plan, not a defect.** Do not run `/gsd:verify-work` expecting a
  green suite from this plan alone — the full suite (`./.venv/Scripts/python.exe -m pytest -q`)
  will report 12 failures until plan 10-02 lands.
- Plan 10-02 is what turns this RED green: it extends `portfolio_coverage_matrix.py`'s and
  `portfolio_certification_gate.py`'s boundary checks under D10-01's strict union, and repairs
  the three fixture-builder sites in `tests/test_portfolio_certification_gate.py` D10-16 names
  (`_clean_envelope`, `test_the_gate_accepts_a_synthetic_fully_clean_stream`,
  `test_the_non_refusing_arm_is_reachable_at_all`).
- The new file's docstring already states that plan 10-03 adds the AST field-set gate and plan
  10-04 adds the check-4 unreachability legs and verdict-sweep regression to this same file —
  no placeholder sections were added for those; they simply do not exist yet.
- Every `-k` selector this plan's own acceptance criteria depend on (`degradation`,
  `envelope_boundary`, `relaxed_predicate`) was measured against the real, current tree, not
  counted by hand, per D10-17.

## Self-Check: PASSED

- `tests/test_portfolio_envelope_boundary_agreement.py` — FOUND (confirmed via `git log` and
  file read).
- Commit `184f78eb9f` — FOUND (`git log --oneline --all | grep 184f78eb9f`).
- Collection count 44, `-k degradation` = 40, `-k envelope_boundary` = 44, `-k "not degradation"`
  = 4, `-k degradation` failures = 12 (case ids matching exactly), `git diff --quiet -- src
  schemas` exit 0 — all re-verified against live command output immediately before writing this
  SUMMARY, not quoted from memory.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
