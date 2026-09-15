---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 13
subsystem: testing
tags: [pytest, full-suite, governance, TEST-03, D19-36, D19-37, D19-38]

# Dependency graph
requires:
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: "19-12's gap-closure DEMO-0 gate (§ J), the G3 precondition this plan's Task 1 re-checked before preparing run 2"
provides:
  - "One new qualifying full-suite run (run 2), taken once with no --basetemp, reconciled against D19-36 as MET"
  - "The developer's verbatim removal ruling for run 2 (§ L), recorded with its relay path before any directory was touched"
  - "§§ K-N of 19-CLOSE-MEASUREMENTS.md, appended after § H, which stays byte-identical and UNMET"
affects: [gsd-verify-work, requirements-traceability]

# Actuals (#2632)
actuals:
  tokens: 4329
  tasks: 3
  commits: 3
plan_head_before: 87aaae3c65bbe72e68f83d6279440b6320afa07f

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Governed one-shot full-suite run: pre-registered prediction committed before the removal ruling, ruling committed before removal, removal before the run, output written outside the repository and polled in the background"

key-files:
  created: []
  modified:
    - ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md"

key-decisions:
  - "§ L records the developer's 2026-09-15 ruling verbatim: approve removal of exactly .pytest-temp-19-full, no python process left running for run 2"
  - "Run 2 carried no --basetemp, so pyproject.toml's gitignored .pytest-temp applied, and the credential sweep's read-accounting failure that made § H UNMET did not recur"
  - "D19-36 verdict for run 2 is MET (2481 passed, both failures exactly the two accepted-residual node IDs); § H's own UNMET verdict is unchanged and stands beside it, replaced by nothing"

patterns-established: []

requirements-completed: [TEST-03]

coverage:
  - id: D1
    description: "Developer's verbatim removal ruling for run 2, with relay path and form, recorded in § L before any directory was touched"
    requirement: "TEST-03"
    verification:
      - kind: other
        ref: "Task 3 second verify one-liner (RULING_RECORDED True, REMOVALS_NAMED_IN_RULING True)"
        status: pass
    human_judgment: false
  - id: D2
    description: "Only the developer-named directory (.pytest-temp-19-full) removed after its three per-name checks; precondition re-measured and recorded in § M"
    requirement: "TEST-03"
    verification:
      - kind: other
        ref: "Task 3 first verify one-liner (PRECONDITION_MARKERS_OK True)"
        status: pass
    human_judgment: false
  - id: D3
    description: "Exactly one run 2 taken in the background with no --basetemp, reconciled against D19-36 by node ID as MET, recorded in § N beside § H's unchanged UNMET verdict"
    requirement: "TEST-03"
    verification:
      - kind: other
        ref: "Task 3 first verify one-liner (COMPLETE_RUN_OK True, VERDICT_CONSISTENT True); Task 3 second verify one-liner (PREFIX_UNCHANGED True, ORIGINAL_VERDICT ['UNMET'])"
        status: pass
    human_judgment: false

# Metrics
duration: ~25min (continuation from Task 1's prior commit)
completed: 2026-09-15
status: complete
---

# Phase 19 Plan 13: Gap-Closure Run 2 — Removal Ruling, Single Qualifying Full-Suite Run, D19-36 Reconciliation Summary

**One developer-approved directory removed, one new full-suite run taken with no `--basetemp`, D19-36 reconciled as MET (2481 passed, both failures exactly the two accepted-residual node IDs) while § H's original UNMET verdict stays unchanged on the record.**

## Performance

- **Started:** 2026-09-15 (Task 1 committed prior to this continuation, `bb0f11ef6f`)
- **Completed:** 2026-09-15T14:07:00Z (approx; run 2 itself ran 927.23s)
- **Tasks:** 3/3
- **Files modified:** 1 (`19-CLOSE-MEASUREMENTS.md`, §§ K-N appended; §§ A-H byte-unchanged)

## Accomplishments

- Task 1 (already committed at dispatch, `bb0f11ef6f`): § K recorded run 2's pre-gate environment (stray directory `.pytest-temp-19-full`, 0 python processes, 17.58 GB free RAM, HEAD) and the pre-registered prediction (N2 = 2483, predicted passed 2481, failures exactly the two accepted-residual node IDs), committed before any ruling or removal.
- Task 2 (this continuation): § L records the developer's verbatim ruling, relayed from the orchestrating session's own `AskUserQuestion` (no subagent between question and answer) — approve removal of exactly `.pytest-temp-19-full`, no python process left running for run 2. Committed (`9f94c5c7eb`) before any directory was touched.
- Task 3 (this continuation): § M ran the three per-name checks on `.pytest-temp-19-full` (all passed), removed it (`EXIT=0`), and re-measured the precondition (no stray directory, 0 python processes, 17.14 GB free) — met. § N took run 2 once, in the background, with no `--basetemp`, and reconciled it against D19-36: `2 failed, 2481 passed in 927.23s (0:15:27)`, both `FAILED` node IDs exactly the two accepted-residual IDs, collected total 2483 matching § K's prediction exactly. Verdict `R2_D19_36_VERDICT: MET`. § H's own run and its `D19_36_VERDICT: UNMET` remain unchanged; run 2's verdict is recorded beside it, replacing nothing. Committed (`53a3e14e70`).
- `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW is reached and not performed; no outcome of it is recorded here.` — closes § N verbatim, matching § H's own sentence. `generated/demo/demo_0_summary.json#/next_gate_record/gate_state` remains `REACHED_NOT_PERFORMED`, confirmed by both the acceptance test and Task 3's second verify one-liner.
- Notably, run 2's `FAILED` lines do **not** include the credential-sweep read-accounting failure that made § H's run `UNMET` — that failure was caused by § H's own mandatory `--basetemp=.pytest-temp-19-full`, and run 2 carries no `--basetemp`, so `pyproject.toml`'s gitignored `.pytest-temp` applied instead. This is recorded in § N as an observation, not as a fix, a re-investigation, or a re-litigation of § H's own verdict.

## Task Commits

Each task was committed atomically, in order, § L before any removal and § M/§ N together after it:

1. **Task 1: Tracer — run 2's pre-gate environment and pre-registered prediction** — `bb0f11ef6f` (docs) — completed and committed before this continuation was dispatched.
2. **Task 2: Developer ruling — which stray `.pytest-temp-*` directories may be removed before run 2** — `9f94c5c7eb` (docs) — § L, the developer's verbatim ruling.
3. **Task 3: Remove only what was ruled, re-measure the precondition, take run 2 once, and reconcile it against D19-36** — `53a3e14e70` (docs) — §§ M and N.

No plan-metadata commit was made per this plan's own override G-5, which forbids `state.*`, `roadmap.*`, `requirements.mark-complete` and `phase.complete` calls and forbids editing `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` or `WINDOWS.md`. The orchestrator updates tracking by hand.

## Files Created/Modified

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` — §§ K (Task 1, prior), L, M, N appended. §§ A-H byte-identical to `deef01b49c`, confirmed by both Task 3 verify one-liners (`PREFIX_UNCHANGED True`).

## Decisions Made

- § L: developer approved removal of exactly `.pytest-temp-19-full`, no other name; no python process to be left running for run 2. Recorded verbatim with its relay path, per CLAUDE.md's "Human checkpoints" rule — an agent may prepare but never rule, and a relayed ruling's absence from this executor's own transcript is the relay mechanism operating as designed, not evidence of fabrication.
- Run 2's D19-36 verdict is `MET`. This does not supersede, restate, or re-litigate § H's own `UNMET` verdict — both stand on the record, § H unchanged and § N beside it, per this plan's own prohibitions and D19-38 as amended (2026-09-15, Question 3: "one new governed run").

## Deviations from Plan

None — plan executed exactly as written. Both Task 3 verify one-liners exited 0 on the first attempt; no auto-fix was needed.

## Issues Encountered

None. Run 2 completed in 927.23s (0:15:27), polled in four background checks (none exceeding the 600-second no-output watchdog), and produced exactly the predicted shape: two failures, both the accepted-residual node IDs, collected total matching § K's pre-registered N2 exactly.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- TEST-03's full-suite criterion is now measured MET via run 2 (D19-36), while § H's original UNMET run stays on the record unchanged, per this plan's own design (two runs, neither overwriting the other).
- `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` remains reached and not performed — no outcome of it was recorded, inferred, or prepared by this plan, consistent with the developer's 2026-09-15 Question 1 ruling ("Defer until gaps close").
- Per this plan's dispatch instructions, this SUMMARY does not tick `TEST-03` in `REQUIREMENTS.md`; `requirements-completed: [TEST-03]` is recorded here in the frontmatter only, since D19-36 is MET, for the orchestrator to act on by hand after its own re-verification. No `state.*`, `roadmap.*`, `requirements.mark-complete` or `phase.complete` helper was called by this executor.
- `.pytest-temp-19-full` no longer exists; only the gitignored `.pytest-temp` remains at the repository root. `git status --porcelain` is 265 lines, one less than the 266 at dispatch (the removed directory's single untracked line), with the tracked `19-CLOSE-MEASUREMENTS.md` line resolved by this plan's own commits.

## Self-Check

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` — FOUND, holds §§ K-N.
- Commit `bb0f11ef6f` — FOUND (`git log --oneline --all | grep bb0f11ef6f`).
- Commit `9f94c5c7eb` — FOUND.
- Commit `53a3e14e70` — FOUND.
- `.pytest-temp-19-full` absent from the repository root — FOUND (confirmed absent).
- Both Task 3 verify one-liners re-run and confirmed exit 0 before this SUMMARY was written.
- Acceptance test `tests/test_demo0_summary_schema.py::test_the_gate_state_cannot_claim_the_gate_was_performed` — 1 passed.

## Self-Check: PASSED

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-15*
