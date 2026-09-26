---
phase: 27-certification-the-closing-review-gate
plan: 15
subsystem: governance
tags: [certification, re-certification, pre-registration, r27-01, r27-03, demo1a, ci]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-14)
    provides: the re-certifying commit `11fbac04aa88ff26ef69806fbf4600dddcc2a601`, the pre-measurement
      confirmation run and its recorded window assertion line
provides:
  - "A committed ledger section (`## 27-15 Task 1 -- re-certifying run, preconditions and
    prediction`) recording nine measured preconditions, the R27-03 (1) window stated as measured,
    and a pre-registered prediction (summary line, three failed node ids, the D27-13 timeout note,
    and the predicted window assertion line computed by a Write-tool scratch script from
    `git rev-parse` only, confirmed equal to 27-14 Task 3's recorded line)"
  - "The exact orchestrator-launch command and output path for the repeated certifying full suite"
affects: [27-16, 27-17]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Prediction before measurement, proven by commit order: the prediction commit
      (4e5478e136bf5f4bcd0e60bc6396e894742c86a1) is HEAD before the orchestrator launches the run,
      so the run cannot predate the prediction (T-27-95)"
    - "The predicted window assertion line is computed by a scratch script that shells out to
      `git rev-parse`, never typed by hand, and its output is compared against the prior observed
      line rather than assumed equal"

key-files:
  created: []
  modified:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "N (net new tests since 074858bff6) is summed from the five 27-10..27-14 SUMMARYs' own recorded
    net new test counts (4, 9, 7, 6, 5 = 31), not merely trusted from the plan's own placeholder
    figure; each SUMMARY citation is quoted in the ledger section."
  - "The three predicted failed node ids (DI-26-01, DI-26-02, the window test) were read from
    `docs/demo1a/DEMO_1A_CERTIFICATION.json`'s `close_run_failures` and cross-checked against
    `suite_bar.v3_0_failed_node_ids`, rather than retyped from memory."

requirements-completed: [CERTIFY-03]

# Metrics
duration: ~15min
completed: 2026-09-26
---

# Phase 27 Plan 15: Re-certifying Run Preconditions and Pre-registered Prediction Summary

**Nine measured preconditions and a pre-registered prediction for the repeated certifying full
suite are committed as the launch HEAD, with the predicted window assertion line computed from
`git rev-parse` and confirmed equal to 27-14 Task 3's recorded line -- the run itself is left for
the orchestrator to launch.**

## Performance

- **Duration:** ~15 min
- **Started:** 2026-09-26 (session start; HEAD at dispatch `ca2b3d18f2c4b96a795ce3a93a02abe13abfd6c3`)
- **Completed:** 2026-09-26
- **Tasks:** 1
- **Files modified:** 1 (plus this SUMMARY)

## Accomplishments

- Measured and recorded, in `27-RED-OBSERVATIONS.md`'s new `## 27-15 Task 1` section: the G1
  process probe (`0`), the `.pytest-temp*` listing (only `.pytest-temp`), `evidence/` absence
  (`False`), the porcelain count (`265`), `git rev-parse HEAD`
  (`ca2b3d18f2c4b96a795ce3a93a02abe13abfd6c3`), and the digested-path diff against the
  re-certifying commit over all 25 of the certification's own `groups` paths (`EXIT=0`).
- Confirmed the R27-03 (1) window stated as measured: `git log -1 --format=%H --
  docs/demo1a/DEMO_1A_CERTIFICATION.json` equals the `RE-CERTIFYING COMMIT`
  (`11fbac04aa88ff26ef69806fbf4600dddcc2a601`), while
  `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`'s `certifying_commit` still reads
  `f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`.
- Summed `N = 31` net new tests from the five 27-10..27-14 SUMMARYs' own recorded figures
  (4 + 9 + 7 + 6 + 5), matching the planner's own figure, and derived the predicted summary line
  `3 failed, 4041 passed, 1 skipped` (4014 collected at `074858bff6`, `4014 + 31 - 4 = 4041`).
- Spelled out the three predicted failed node ids in full, read from
  `docs/demo1a/DEMO_1A_CERTIFICATION.json`'s `close_run_failures` and cross-checked against
  `suite_bar.v3_0_failed_node_ids`:
  1. `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (DI-26-01)
  2. `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (DI-26-02)
  3. `tests/test_demo1a_certification_gate_record.py::test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification` (the R27-03 (1) window test)
- Recorded the D27-13 note (two possible `TimeoutExpired` failures in
  `tests/test_demo0_terminal_determinism.py`, DI-26-06) and that DI-25-03b's node id is predicted
  to pass (the developer's resolution).
- Computed the predicted window assertion line with a Write-tool scratch script
  (`p2715_predict_line.py`, scratchpad-only, never committed) that shells out to
  `git rev-parse f8d913d32d...:docs/demo1a/DEMO_1A_CERTIFICATION.json` and
  `git rev-parse 11fbac04aa...:docs/demo1a/DEMO_1A_CERTIFICATION.json`, never typing either blob:

      PREDICTED WINDOW ASSERTION LINE = E       AssertionError: assert '6c51f9874218...62792c5c509b0' == 'c04c2bee21ea...f5542fbebf4fd'

  This equals, character for character, the line `27-14 Task 3` recorded in its own ledger section.
  The prediction and the prior observed line agree.
- Recorded the exact orchestrator-launch command and output path (`27-15-full-suite.txt`), and
  returned the launch to the orchestrator without starting the run.

## Task Commits

Each task was committed atomically:

1. **Task 1: Preconditions and the pre-registered prediction** - `4e5478e136` (docs)

**SUMMARY commit:** committed separately, with an explicit path -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and every `gsd-sdk`/`gsd-tools`
state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - one new
  section (`## 27-15 Task 1 -- re-certifying run, preconditions and prediction`)

## Decisions Made

See key-decisions above: `N` was summed from each SUMMARY's own recorded figure rather than
trusted from the plan's placeholder, and the three predicted node ids were read from the
certification JSON and cross-checked against `suite_bar`, rather than retyped from memory.

## Deviations from Plan

None - plan executed exactly as written. All nine precondition items measured directly; no
divergence found; the predicted window assertion line matched the prior observation on the first
computation.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

The re-certifying run can start from a recorded, clean state (HEAD = the SUMMARY commit, a child
of the prediction commit `4e5478e136bf5f4bcd0e60bc6396e894742c86a1` that touches only this
SUMMARY) with its outcome predicted in writing. The orchestrator launches:

    ./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock > "<RUN_OUT>/27-15-full-suite.txt" 2>&1; echo "EXIT=$?" >> "<RUN_OUT>/27-15-full-suite.txt"

27-16 reads the output file and writes the fresh measurement record.

## Known Stubs

None.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern or schema
change at a trust boundary -- it only measures and records, via read-only `git` subprocess calls
and file-existence checks, the state the run will start from. T-27-95..T-27-97 (this plan's own
threat register) are each closed by a named command or comparison in the ledger section above.

## Self-Check: PASSED

- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-15 Task 1 -- re-certifying run, preconditions and prediction` present)
- FOUND commit `4e5478e136` (Task 1, the prediction commit)
