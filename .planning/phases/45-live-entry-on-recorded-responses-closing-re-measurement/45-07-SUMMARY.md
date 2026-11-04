---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 07
subsystem: suite-measurement
tags: [SHARD-05, six-shard, measurement, D45-11, D45-12]
requires: [45-06]
provides:
  - ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json (six shards at FROZEN_COMMIT)"
  - "tests/test_suite_shard_phase45_measurement.py (the judge)"
key-files:
  created:
    - .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json
    - tests/test_suite_shard_phase45_measurement.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
metrics:
  completed: 2026-11-01
requirements-completed: [SHARD-05]
---

# Phase 45 Plan 07: SHARD-05 six-shard record and its judge Summary

One pass of six shards at one frozen commit, recorded by code with no shard at or over 3600 s and only the thirteen known failures, judged by a new test file committed after the measured commit.

Tasks 1 and 2 were run by the orchestrator in the main session (D40-16, watchdog). Task 3 was run by an executor. Commit (one, with the record): `7de4ee0494` `test(45-07): SHARD-05 record of six shards at FROZEN_COMMIT and its judge (D45-11, D45-12)`.

## Tasks 1-2 results (orchestrator's own, verbatim)

- FROZEN_COMMIT = 34b8330f96a5df1080113cbf3c800be84a617787. The 45-06 code-final commit is b9a02e0eb11cab02be3bd7fbd4e39cc8b165757d, and `git diff --quiet` between them over src, tests, scripts, schemas and docs gave EXIT=0. HEAD after the sixth shard equalled FROZEN_COMMIT, and porcelain was 268.
- Registered run order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6.
- collect-check: `whole 8586 shards [46, 1494, 1151, 1497, 1305, 3093]`, `PROBLEMS 0`.
- Shard summary lines:
  - shard-1 `46 passed in 1653.48s (0:27:33)`
  - shard-2 `2 failed, 1492 passed in 1405.08s (0:23:25)`
  - shard-3 `6 failed, 1145 passed in 1648.17s (0:27:28)`
  - shard-4 `2 failed, 1495 passed in 1412.84s (0:23:32)`
  - shard-5 `1 failed, 1304 passed in 1276.69s (0:21:16)`
  - shard-6 `2 failed, 3090 passed, 1 skipped in 1901.88s (0:31:41)`
- Every failed id is in EXPECTED_FAILED_IDS (13 in total).
- union-check: `whole 8586 runs [46, 1494, 1151, 1497, 1305, 3093] failed 13`, `PROBLEMS 0`.
- measure-record: `RECORD pass 1 collected 8586`, exit 0, ceiling list `[]`. No shard was at or over 3600 s, so no CEILING line was printed.
- The record `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` was written by code. SUITE-MEASURE-PHASE-40.json and tests/suite_shards.json were unchanged by Task 2 (EXIT=0).

Ceiling list flagged for Phase 46: empty. Developer ruling: none was needed (no D45-12 stop was reached).

## Disclosure

The working tree carried pre-session uncommitted edits during the run, as at the Phase 44 full suite. They are in scripts/Build-Wave2DPriority2RemainingBacklog.ps1, scripts/Protect-HayesVerifyDefaultBranch.ps1, scripts/build_priority2_remaining_backlog.py and tests/demo3_run_request_draft.py (the developer's uncommitted re-pin). The registration is at C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/3d396b87-18f0-4c95-a4b4-f7f5187e47ac/scratchpad/45-07/registered.txt. All run outputs are in that same 45-07 directory, which is the plan's $SP/45-07.

## Task 3: the judge

`tests/test_suite_shard_phase45_measurement.py` imports the Phase 40 judge's helpers and constants (`import test_suite_shard_six_measurement as six`), copying none. Nine test items: canonical record with six shards; truthful ceiling list (D45-12, not required empty, with a planted hit); failed ids exactly the thirteen; record names `FROZEN_COMMIT`, which is an ancestor of HEAD whose tree holds neither the record nor the judge, with the frozen manifest's shard file lists equal to the record's and no file in two shards; Phase 40 record byte-equal to its blob at `FROZEN_COMMIT`; four parametrized planted defects (phase "40", seconds changed, failed id added, ceiling name dropped) each reported with its own message.

Shard placement: manifest shard-6 (recorded 2923.06 s, the lowest recorded seconds; the manifest keeps its Phase 40 figures) in `tests/suite_shards.json`; `tests/suite_estimates.json` entry `9 passed in 10.55s` from the file's own single-file run.

Verification: `38 passed in 42.65s` over the judge, the Phase 40 judge and `test_suite_shard_partition.py`; `14 passed in 29.53s` over the completeness, signed-list and completeness-bound files. After the commit: `git diff --quiet FROZEN_COMMIT HEAD -- src scripts schemas docs` printed EXIT=0; `git diff --name-only FROZEN_COMMIT HEAD -- tests` lists only the judge, `tests/suite_shards.json` and `tests/suite_estimates.json`; `git show --name-status HEAD` lists exactly the four paths; porcelain is 268.

## Deviations from Plan

**1. [Rule 3 - Blocking] The Phase 40 binding check partly waived.** `binding_problems` demands that the Phase 40 record and judge be absent from the frozen tree, and that the manifest read `measured: false`. They are present and the manifest reads `true` (plan objective). The judge waives exactly those three messages and asserts nothing else remains; the plan's `measured` waiver was extended to the two path messages for that reason.

**2. [Process] Commit amended before any other commit.** The judge's frozen-commit test requires HEAD to differ from `FROZEN_COMMIT`, so the single-file estimate run could only be clean after a first commit (judge plus record, `79dcbc58ff`). The shard and estimate files were then added to that commit by `git commit --amend`, giving the plan's single four-path commit `7de4ee0494`. Nothing was pushed.

**3. [Note] Ruff format applied to the new file only.**

No auth gates. No stubs. No threat flags. STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, as instructed.

## Self-Check: PASSED
