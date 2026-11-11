---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 27
subsystem: closing-gate
tags: [gap-closure, m19-34, diagnosis, checkpoint]
requires: [51-26]
provides: [M19-34 evidence record, keep-awake record, R51-105 ruling]
affects: [51-28, 51-29, 51-30, the fix plan 51-31]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-M19-34-EVIDENCE.md
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md
requirements-completed: []
duration: about 25 min
completed: 2026-11-11
---

# Phase 51 Plan 27: M19-34 evidence and the defect/stall checkpoint (R51-95, R51-97) Summary

Orchestrator-run end to end, as the plan requires.

## Task 1 -- keep-awake (checkpoint:human-action)

- Read-only before the choice (`$SP/r51-27-power-a.txt`, `$SP/r51-27-power-query.txt`): sleep states
  `Standby (S0 Low Power Idle) Network Connected`, Hibernate, Fast Startup; scheme Balanced; Sleep
  after AC `0x00000e10` (60 min), DC `0x000000b4` (3 min); Turn off display after AC `0x00000384`
  (15 min), DC `0x000000b4` (3 min). On AC power (Win32_Battery BatteryStatus 2, 100%).
- Prepared for the developer, not run by any agent: `powercfg /change monitor-timeout-ac 0`,
  `powercfg /change standby-timeout-ac 0` (and `-dc` forms if on battery); restore
  `monitor-timeout-ac 15`, `standby-timeout-ac 60`, `monitor-timeout-dc 3`, `standby-timeout-dc 3`.
- The orchestrator's own AskUserQuestion, header `Keep-awake`: selected (verbatim) "I ran them". No
  `!` output was visible in the main session; a read-only `powercfg /query` afterwards
  (`$SP/r51-27-power-query-after-keepawake.txt`) read Sleep after AC `0x00000000` and Turn off display
  after AC `0x00000000`, DC unchanged `0x000000b4`. No agent tool call ran a `powercfg /change`,
  `/setacvalueindex`, `/setdcvalueindex` or `/requestsoverride`.
- The restore commands are shown again in 51-30.

## Task 2 -- evidence (orchestrator only)

- D `14c1f86c4d965ac48054f725118589ca679eb79e`; porcelain 268; no venv Python running;
  `hayes_verify.__file__` = `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Targeted run, backgrounded: start `2026-11-11 11:47:34`, end `2026-11-11 11:51:26`;
  `1 passed in 231.17s (0:03:51)`; `230.81s call ...[M19-34]`.
- Against the G3 prediction (pass in roughly 350-470 s): a pass, at 230.81 s, below the predicted
  range. Reported as measured, not classified.
- Kernel-Power 506/507 in the run window: `no Kernel-Power 506/507 events between 2026-11-11 11:47:34 and 2026-11-11 11:51:26`.
- `51-M19-34-EVIDENCE.md` committed alone at `562c3a4e76`; `EVIDENCE RECORD CHECK PASS 6`;
  `git diff --quiet D HEAD -- src tests scripts` exit 0.

## Task 3 -- the ruling (checkpoint:decision)

- Asked through the orchestrator's own AskUserQuestion, header `M19-34 ruling`, options `Defect`,
  `Stall`, `Not ruling now`, none marked as preferred.
- Recorded as R51-105 at `8e7388045f` (28 lines added, 0 removed); acceptance printed `True False 1`.
- **Option selected (verbatim): "Defect".**
- Branch followed: the fix-plan branch. Per the plan and R51-105's disposition, a fix gap plan (51-31)
  is planned next, plan-checked, executed and added to 51-29's review list; 51-28 starts only after
  that plan's SUMMARY. Nothing in `src`, `tests` or `scripts` changed before or with the ruling
  (`git diff --quiet D HEAD -- src tests scripts` exit 0).
- The ruling names M19-34 a defect. It does not name what the defect is or how to fix it; that is
  not inferred here.

## Deviations

None.

Ruling citations: later text cites R51-100..R51-104 by their own ids, never R51-99 for F2-F5;
`51-RULINGS-EXECUTE.md` is never rewritten.
