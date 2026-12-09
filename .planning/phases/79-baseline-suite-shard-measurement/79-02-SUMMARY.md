---
phase: 79-baseline-suite-shard-measurement
plan: 02
subsystem: suite-runtime / baseline run
tags: [CLBASE-01, CLBASE-02, D79-01, D79-02, D79-03, R79-02]
requirements: [CLBASE-01, CLBASE-02]
key-files:
  created:
    - .planning/phases/79-baseline-suite-shard-measurement/79-RUN-RECORD.md
    - .planning/phases/79-baseline-suite-shard-measurement/79-01-SUMMARY.md
metrics:
  completed: 2026-12-09
  tasks: "Task 1 done; Task 2 not triggered; Task 3 Part B done (Part A not applicable)"
  passes: 1
---

# Phase 79 Plan 02: Baseline suite run Summary

The orchestrator ran the full governed six-shard suite once, in the main session, at FROZEN1 =
4d73c2a404876dcf0973127a10f29fe8ac8df0c3. It ran under the D79-01 keep-awake loop, with a strict Kernel-Power read per
shard window. No commit landed during the pass (`NOCOMMIT pass-1 0`). All six counted shards finished under 3600 s, so
the Re-sharding rule did not fire and there was no pass 2. The real-render store legs read 3 PASSED (D79-03). No STOP
condition fired. The full record is in 79-RUN-RECORD.md.

## Fixed points

- FROZEN1: 4d73c2a404876dcf0973127a10f29fe8ac8df0c3. `FREEZE_OK` at `"measured": true`, per R79-02.
- FROZEN2: none.
- N0: 266. It was unchanged before every launch and after every commit.
- Wall clock: 11:53:43 (keep-awake start) to 14:47:44 (shard-6 end), on 2026-12-09.

## Counted summary lines (pass 1)

| Shard | .exit | Summary line |
|-------|-------|--------------|
| 1 | EXIT=0 | 303 passed in 545.67s (0:09:05) |
| 2 | EXIT=1 | 2 failed, 1532 passed in 1037.48s (0:17:17) |
| 3 | EXIT=1 | 5 failed, 1662 passed in 3584.91s (0:59:44) |
| 4 | EXIT=0 | 1498 passed in 1472.22s (0:24:32) |
| 5 | EXIT=1 | 3 failed, 1308 passed in 923.44s (0:15:23) |
| 6 | EXIT=1 | 5 failed, 3678 passed, 1 skipped in 2663.63s (0:44:23) |

- Collected: 9997. collect-check gave `PROBLEMS 0`.
- union-check gave `PROBLEMS 1`, a single `failed set differs:` line (6 unexpected, 4 absent). The prediction
  expected that line. `UNION_OTHER 0`.
- The 15 reds and 1 skip go to 79-03 for classification against 79-PREREG.json. 79-02 does not judge them.

## Pass decision

There was no pass 2, because the largest counted shard is shard-3 at 3584.91 s, which is under 3600 s.

## Checkpoints

Task 2 (blocking checkpoint:human-verify): not triggered; not performed. No ruling was asked, none is recorded, and
there is no 79-RULINGS.md.

## Commits

- 0f3c05ca69: `docs(79-01): summary`. It adds 79-01-SUMMARY.md alone.
- The commit that carries this file: `docs(79-02): run record and summary`. It adds 79-RUN-RECORD.md and this SUMMARY.
- No commit lies between PASSSTART pass-1 and LASTEND pass-1. Both commits above come after LASTEND (1796845664).

## Agent picks (not rulings)

- **Pre-launch and post-shard helpers.** The fixed per-shard steps were run through SCRATCH helper scripts:
  - `79-prelaunch.sh` runs the STATE guard and the pre-shard check, then logs the command;
  - `79-postshard.sh` reads .exit, the summary line and the window, runs the KP read, appends the windows line, and
    runs the store-leg check.
  The shard launch itself remained one Bash call in the plan's exact form. Agent pick (not a ruling).
- **Per-shard collect-only.** The six per-shard collect-onlys ran serially inside one background runner. Before each
  one it ran the STATE guard, set to abort on a diff, and logged that collect-only's exact command. They still ran one
  at a time. Agent pick (not a ruling).
- **Command log form.** `79-commands.txt` lines record the command with the pass path expanded. The `$(cat
  files-<n>.txt)` substitution is kept literal. Agent pick (not a ruling).
- **Pass-end line order.** The pass-end lines (NOCOMMIT, LASTEND, COUNTED) were written right after shard-6 and before
  the union check, per § Command forms "before anything else". Agent pick (not a ruling).
- **Headroom note.** Shard-3's 15 s headroom below 3600 s is passed to 79-03 as an observation, not a finding. Agent
  pick (not a ruling).

## Next

79-03: classification and the measured manifest. It is an executor dispatch, with these values:

- N0 = 266;
- $SP = C:/temp/v71-p79;
- FROZEN1 = 4d73c2a404;
- no FROZEN2;
- FL = FROZEN1.
