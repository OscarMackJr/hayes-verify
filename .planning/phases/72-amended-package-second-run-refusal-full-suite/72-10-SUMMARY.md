---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 10
subsystem: full governed suite (RREG-01, SC3), shard manifest
tags: [RREG-01, SC3, D72-11, D72-12, R71-E1, R72-E22, R72-E23]
requires: [72-09 C72-COUNTS/C72-X/C72-K]
provides: [C72-FR 72-WREG-FINAL.txt, C72-S6 shard-6 seconds, C72-C 72-COMPARE.md]
affects: [Phase 73, the post-demo cleanup milestone (shard-3 reshard carried, R72-E23)]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-WREG-FINAL.txt
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-COMPARE.md
  modified:
    - tests/suite_shards.json
requirements: [RREG-01]
completed: 2026-12-06
---

# Phase 72 Plan 10: full governed six-shard suite Summary

The full governed suite ran once at FROZEN `2e1403d439`. Shard 3 also had the one re-run that D64-13 allows, because
its first output held a `TimeoutExpired`. Every Kernel-Power read shows 0 events. CLASS72 exits 1 with `FINDINGS 3`, and
the three findings are exactly the three pre-registered GONE nodes. Shard 3 took over 3600 s in both runs. That was a
STOP, and the developer ruled it under R72-E23: the run is accepted and the reshard is carried. Shard-6 `seconds` was
re-measured from 2180.23 to 3347.65.

## Fixed values

- FROZEN = `2e1403d439af5d4dc82812352297ebc5315ef429` (the 72-09 SUMMARY commit). HEAD was at FROZEN before and after
  every shard, which is the Task 1 condition.
- After the run, HEAD moved to `9600c8805ae601b7b4f69ab3a04f10ee8067ca45` (`docs(72): record R72-E23 verbatim ...`).
  That is the orchestrator's ruling-record commit, and it touches only `72-PLAN-RULINGS.md` (`M`). The C72 commits
  below follow it.
- PLANS_COMMIT `105107e604`. 72-10-PLAN.md sha256 `2888e62a24f197cb936b6274e50f4e661ae8751793109ca815139cb4006b378a`,
  verified at the start and not edited.
- C72-COUNTS `edf00be971`, C72-X `353cda07c8` and C72-K `1a8c13c1fa` each appear once in `git rev-list FROZEN`, at
  positions 4, 3 and 2, so they are in order. `git log --format=%H C72-COUNTS..FROZEN -- src tests docs schemas
  contracts` printed nothing.
- PORC0 266 (agent pick, not a ruling). Porcelain was 266 before every shard and after every commit.

## Shards

| Shard | Start .. end (local) | Exit | Summary line | KP line | TimeoutExpired |
|---|---|---|---|---|---|
| 1 | 17:59:53 .. 18:09:23 | 0 | `57 passed in 569.59s (0:09:29)` | `read ok events 0` | 0 |
| 2 | 18:09:34 .. 18:31:39 | 1 | `2 failed, 1532 passed in 1324.08s (0:22:04)` | `read ok events 0` | 0 |
| 3 (first, uncounted) | 18:32:20 .. 19:45:20 | 1 | `6 failed, 1661 passed in 4379.85s (1:12:59)` | `read ok events 0` | 3 |
| 3 (re-run, counted) | 19:46:05 .. 20:56:48 | 1 | `5 failed, 1662 passed in 4242.12s (1:10:42)` | `read ok events 0` | 0 |
| 4 | 20:57:11 .. 21:36:00 | 0 | `1498 passed in 2327.89s (0:38:47)` | `read ok events 0` | 0 |
| 5 | 21:36:43 .. 22:04:26 | 1 | `1 failed, 1310 passed in 1662.01s (0:27:42)` | `read ok events 0` | 0 |
| 6 | 22:04:43 .. 23:00:32 | 1 | `3 failed, 3642 passed, 1 skipped in 3347.65s (0:55:47)` | `read ok events 0` | 0 |

- All times are 2026-12-05, EST.
- Every pre-check printed `PRECHECK_OK`, and every `.err` file is empty.
- The KP script `72-10-kp-strict.ps1` is the 64-14 text, sha256 `44a09966...f0f5`, equal to 64-14's recorded digest.
  Each KP file holds exactly one `read ok events` line.
- The re-run: shard 3's first output holds a `TimeoutExpired` from
  `tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test`. That
  node's `git cat-file tree` call exceeded its 30 s timeout, and the test call took 404.71 s. The node PASSED in the
  re-run.
- The counted reds are exactly the 11 PRIOR nodes: R66-C01..C06, R66-C09..C12, and R71-E1.

## CLASS72 (Task 2)

- `72-10-class.exit` is `1`. The last line is `FINDINGS 3`. `CLASS.baselined` appears 3 times, each `baseline PASSED ->
  run ABSENT` for one of the three GONE nodes.
- `COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=181 NAMED=8 PRIOR=11 ASK_IF_RED=0 BASELINED=9513 NO_BASELINE_PASS=0
  NO_BASELINE_RED=0 NO_BASELINE_OTHER=0`.
- `INFO RERUN shard-3 clean`. One `CLASS RERUN` line: the pin_copy node above, FAILED in the first run, PASSED in the
  counted re-run.
- The output (sha256 `a749872f...beb8`) was reproduced byte for byte after the node record was written. The classifier
  reads the shard outputs, not the node record.

## Commits

| Id | Hash | Subject | Porcelain after |
|---|---|---|---|
| C72-FR | `e05bf4c6d198c579f09e765aad4c0aa59b4d72c0` | `docs(72-10): Phase 72 suite node record (RREG-01)` | 266 |
| C72-S6 | `d9e196cd0609dd191b487adecd16af2a68ee1c70` | `test(72-10): re-measure shard-6 seconds after the Phase 72 suite (RREG-01)` | 266 |

The SUMMARY commit and C72-C (72-COMPARE.md, last) follow this file. Their hashes are in the orchestrator's report.

- 72-WREG-FINAL.txt (sha256 `04d72503...0d56`, 0 CR) holds 9713 counted nodes and 11396 lines.
  - It has 7 `# command:` lines, all carrying `-p tests.aa4_suite_netblock`.
  - Under R72-E23, the uncounted first shard-3 run is recorded as its own block, `# run: shard-3-first-uncounted`.
  - Name-status: `A`.

## Shard-6 seconds and the 3600 check

- Old 2180.23, new 3347.65, taken from shard 6's own counted summary line.
- The FROZEN bytes were saved to `72-10-suite_shards.json.before.bytes`. The edit was made by `72-10-seconds.py`, a
  bytes script. The diff since FROZEN shows 2 lines, one `-` and one `+`.
- The manifest sha256 went from `f5618338...1ea4` to `346b07bc...d211`.
- `tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py` ran in the background: `15 passed in
  41.47s`, exit 0.
- The 3600 check is ruled under **R72-E23** (72-PLAN-RULINGS.md, 9600c8805a). Selection (verbatim): "Accept run, carry
  reshard (Recommended)". Shard 3's 4242.12 s (counted) and 4379.85 s (first run) are accepted. The reshard is carried
  to the post-demo cleanup milestone. Shard 3's stored value (3074.73) is not edited.

## Deviations and disclosures

- **STOP and R72-E23.** Shard 3 went over 3600 s, which Task 3 treats as a STOP. I saw it during Task 1, before any
  commit. I finished the run read-only, then stopped without committing. The developer ruled R72-E23, and the plan
  resumed from Task 2 with no further shard run.
- **Precheck false positive.** Before shard 3, the first form of the "no conftest.py added" check was `git status
  --porcelain --untracked-files=all --ignored -- '*conftest.py'`. It reported 10 entries. They were ignored nested-repo
  directories under `.pytest-temp`, and none held a `conftest.py`. `find` showed no `conftest.py` outside `.venv`, and
  FROZEN tracks none. I replaced the check with `git ls-files` plus `find` before shard 3 started. No shard ran on a
  failed pre-check.
- **Seven command blocks.** The node record lists both shard-3 runs, as R72-E23's option text requires.
- **Shard-test command.** It carried `-p tests.aa4_suite_netblock` in addition to the plan's two files.

## Agent picks (not rulings)

- The shard-6 seconds re-measure follows the D69-04 precedent: data-only, after the run, before the comparison record.
  Agent pick (not a ruling).
- The `.exit` file per shard is written unpiped. Agent pick (not a ruling).
- The comparison's section layout follows 69-COMPARE.md. Agent pick (not a ruling).
- PORC0 = 266. Agent pick (not a ruling).
- Waiting on each shard with repeated bounded `timeout 170 tail --pid=<pytest pid> -f /dev/null` calls
  (`72-10-wait.sh`), each under 180 s and none a sleep. The orchestrator accepted this. Agent pick (not a ruling).
- The node record's uncounted block sits immediately before the counted shard-3 block. Agent pick (not a ruling).

## Known Stubs

None.

## Self-Check: PASSED

- 72-WREG-FINAL.txt and tests/suite_shards.json are at the digests above.
- C72-FR `e05bf4c6d1` and C72-S6 `d9e196cd06` are in `git rev-list HEAD`, after `9600c8805a`.
- `git diff --name-only 2e1403d439 HEAD -- . ':!.planning'` lists only `tests/suite_shards.json`.
