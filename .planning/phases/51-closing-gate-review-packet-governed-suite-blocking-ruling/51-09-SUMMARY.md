---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 09
subsystem: closing-gate-governed-suite
tags: [freeze, governed-suite, six-shards, ems-record-1, union-check]
requires: [51-30]
provides: [F (EMS record 1 alone), the governed six-shard suite at F, union-check equal path]
affects: [51-10, 51-11]
key-files:
  created: []
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
requirements-completed: []
duration: about 2 h 30 min of suite wall time (orchestrator only)
completed: 2026-11-15
---

# Phase 51 Plan 09: F frozen with EMS record 1, the governed six-shard suite at F, union-check equal (D51-04, D51-05, HGATE-02) Summary

Written after R (`6eb598361a99fb0c8f09444fdf56facdf5b0d6cd`), as the plan's output section requires.

## Preconditions

- HEAD before F: `2f9d3fc2b0b9d4b66b10292ac3bb0f2e666a0f31` (51-30 SUMMARY and tracking); no test process
  running; `git status --porcelain | wc -l` 268 (N0).
- Packet equal to `render_packet()`; `freeze_fact_problems()` `[]`.

## F -- EMS record 1 (D51-05)

- The developer ran the prepared command with `!` in the main session; no agent ran it. Printed lines,
  verbatim:

  ```
  663abf7551b39966c62a11178f064d4e1156760e
  feature/ems-aa3-archive-applicability-authority
  118
  ```

- Written in place of `Not performed.` under `## Record 1` only (date 2026-11-15, this repository's HEAD
  `2f9d3fc2b0`), LF, committed alone: **F = `efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf`**, one parent
  `2f9d3fc2b0`.

## Collect at F

- Whole: 8929 collected (equal to the count re-registered in 51-30 Task 3).
- Shards: 57 / 1527 / 1192 / 1497 / 1305 / 3351; `collect-check` `PROBLEMS 0`.

## The six shards at F (one process at a time, `-p tests.aa4_suite_netblock`, no `--basetemp`)

| Shard | Final line | Wall clock |
|---|---|---|
| 1 | `57 passed in 271.98s` | 21:45-21:50 |
| 2 | `2 failed, 1525 passed in 739.67s` | between shards 1 and 3 (exact times not kept) |
| 3 | `6 failed, 1186 passed in 1358.29s (0:22:38)` | 22:02:43-22:25:22 |
| 4 | `2 failed, 1495 passed in 1336.76s (0:22:16)` | 22:25:32-22:47:50 |
| 5 | `1 failed, 1304 passed in 1061.29s (0:17:41)` | 22:50:23-23:08:06 |
| 6 | `2 failed, 3348 passed, 1 skipped in 2088.71s (0:34:48)` | 23:14:11-23:49:00 |

- No shard reached the 3600 s ceiling; no CEILING note.
- Task 2 verify: `SHARD RUN CHECK PASS True` with six `True`.

### Disclosed, as measured: another session's test processes

Another local session ran pytest in the EMS repository (`C:\temp\standars\ems\.venv`) during this pass,
at about 21:35, 22:42:33-22:50:13 and 23:06:59-23:14:10. The orchestrator's pre-check refused to launch
shards 5 and 6 while that process ran (`PRE FAIL`, nothing started) and launched each only after an
until-loop saw no interpreter. Overlap therefore occurred only where the other session started while a
shard was already running: the last ~5 minutes of shard 4 and the last ~1 minute of shard 5. Neither shard's
failed set left the 13. Recorded as measured; nothing was re-run.

## union-check

```
whole 8929 runs [57, 1527, 1192, 1497, 1305, 3351] failed 13
PROBLEMS 0
```

The equal path: the failed ids are exactly the 13 `V61_EXPECTED_FAILED_IDS`. Task 3 verify printed
`MISMATCH RECORD CHECK PASS no mismatch record`; `git diff --quiet F HEAD -- scripts tests` `EXIT=0`;
porcelain 268.

## Threat Flags

None. No live run, push, merge or dispatch; no `powercfg /change` by any agent; no agent ran the EMS
command.
