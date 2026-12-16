---
phase: 86-end-suite-disposition-closure
plan: 19
subsystem: planning-records
tags: [CDEND-02, D86-04, D86-05, D86-06, D86-07, D79-01, D79-02, D79-03, end-suite, round-2]
requires: [86-17, 86-18]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-RUN-RECORD.md: the governed end-suite run (pass 1 at FROZEN1, D86-05 pass 2 at FROZEN_R), last classification FINDINGS 0"
  - ".planning/phases/86-end-suite-disposition-closure/86-RUN-RULINGS.md (04049dba76): R86-E01..E03"
  - "tests/suite_shards.json measured at C86-M 1f9bb9e0db (R86-P2-Q2A), confirmed under R86-P2-03"
affects: [86-20 node record and disposition table, 86-21]
tech-stack:
  added: []
  patterns: [one precheck per launch, background shard runs with KP reads, effective copies and CHECK86 classification, record written by code]
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-PASS2.json
    - .planning/phases/86-end-suite-disposition-closure/86-ASSIGNMENT-WEIGHTS-PASS2.json
    - .planning/phases/86-end-suite-disposition-closure/86-RUN-RULINGS.md
    - .planning/phases/86-end-suite-disposition-closure/86-RUN-RECORD.md
    - .planning/phases/86-end-suite-disposition-closure/86-18-SUMMARY.md
    - .planning/phases/86-end-suite-disposition-closure/86-19-SUMMARY.md
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
key-decisions:
  - "D86-05 pass 2 ran (pass-1 shard-3 3686.40 s, NO_STALL); ruled already, nothing asked"
  - "R86-E01 \"Relaunch shard-1 (Recommended)\"; R86-E02 and R86-E03 \"Accept\" (developer, AskUserQuestion)"
  - "manifest_at_freeze taken from the new manifest as written (measured false, six nulls) (agent pick (not a ruling))"
requirements-completed: []
requirements-contributed: [CDEND-02, CDEND-01]
duration: 14h
completed: 2026-12-16T00:20:15Z
---

# Phase 86 Plan 19: governed end-suite run Summary

The end suite ran twice in the real tree. Pass 1 ran at FROZEN1 `732965c3af` and classified `FINDINGS 0`. Its
shard-3 took 3686.40 s with no stall, so D86-05 applied. Pass 2 ran all six shards at FROZEN_R `3186ef00ca` after
the re-assignment, every shard under 3600 s (max 2681.43 s). Its two predicted reds were each ruled Accept, and the
last classification ends `FINDINGS 0`. Under R86-P2-Q2A (A1), C86-M `1f9bb9e0db` wrote the measured manifest and
restored the FROZEN1 estimates. The R86-P2-03 confirmation at C86-M passed all four steps.

## Commits

| Commit | Content | Audit |
|---|---|---|
| FROZEN_R `3186ef00ca5850b5860209b93cc062669b599447` | `docs(86-19): pass-2 freeze, re-shard and pass-2 pre-registration (D86-05)` | name-status A 86-ASSIGNMENT-WEIGHTS-PASS2.json, A 86-PREREG-PASS2.json, M tests/suite_estimates.json, M tests/suite_shards.json; `--freeze --pass 2` FREEZE_OK; porcelain 266 |
| `04049dba764917da0203304279daf53a15ab65e8` | `docs(86-19): record the run-time rulings R86-E01..E03 (D86-04)` | A 86-RUN-RULINGS.md alone; cmp equal to the scratch copy; porcelain 266 |
| C86-M `1f9bb9e0db9a42e376ac6201a4e0e438fe20deb9` | `docs(86-19): measured shard manifest from the pass-2 seconds, FROZEN1 estimates restored (R86-P2-Q2A)` | M tests/suite_estimates.json, M tests/suite_shards.json; porcelain 266 |
| `68e4f8c289fa681232c57651be4d14cd68ca739e` | `docs(86-18): summary` | A 86-18-SUMMARY.md alone; porcelain 266 |
| `f871561c05` | `docs(86): ruling R86-P2-13 (CDEND-01 listed as contributed in the 86-18/19/20 SUMMARY frontmatter)` | A 86-REQCOV-RULING.md alone |
| `6d753738ad` | `docs(86-18): list CDEND-01 as contributed in the summary frontmatter (R86-P2-13)` | M 86-18-SUMMARY.md alone |
| this commit | `docs(86-19): end-suite run record (CDEND-02, D86-04..07)` | 86-RUN-RECORD.md and this file |

No commit landed between FROZEN1 and pass 1's `LASTEND`, or between FROZEN_R and pass 2's `LASTEND`
(`NOCOMMIT pass-1 0`, `NOCOMMIT pass-2 0`).

## Counted summary lines

| Pass | Shard | Exit | Summary line |
|---|---|---|---|
| 1 | shard-1 | 0 | 415 passed in 596.63s (0:09:56) |
| 1 | shard-2 | 1 | 2 failed, 1532 passed in 989.42s (0:16:29) |
| 1 | shard-3 | 1 | 5 failed, 1662 passed in 3686.40s (1:01:26) |
| 1 | shard-4 | 0 | 1498 passed in 1645.43s (0:27:25) |
| 1 | shard-5 | 1 | 1 failed, 1311 passed in 976.94s (0:16:16) |
| 1 | shard-6 | 1 | 3 failed, 3687 passed, 1 skipped in 2983.18s (0:49:43) |
| 2 | shard-1 | 0 | 1194 passed in 2062.52s (0:34:22) |
| 2 | shard-2 | 1 | 4 failed, 1268 passed in 2681.43s (0:44:41) |
| 2 | shard-3 | 1 | 4 failed, 2286 passed in 2129.42s (0:35:29) |
| 2 | shard-4 | 1 | 2 failed, 2399 passed in 1803.02s (0:30:03) |
| 2 | shard-5 | 0 | 1247 passed in 1803.57s (0:30:03) |
| 2 | shard-6 | 1 | 3 failed, 1709 passed, 1 skipped in 1747.43s (0:29:07) |

Collection: whole 10117 in both passes; collect-check `PROBLEMS 0` in both. Union check: one `failed set differs`
line, `PROBLEMS 1` and `UNION_OTHER 0` in both (failed 11 in pass 1, 13 in pass 2). Every KP read was `read ok
events 0`, with TimeoutExpired 0. `STORELEG shard-1 3 BAD 0` in both passes.

## Pass decision

Pass 1 ended `FINDINGS 0`. Its shard-3 ran at or over 3600 s with `NO_STALL`, so Part R (the D86-05 pass 2) ran. It
was already ruled, so nothing was asked. Pass 2 is the effective pass for every shard (D86-07). There is no third
pass, and no shard reached 3600 s in pass 2.

Last classification (`86-19-class-2b`, `--prereg PH/86-PREREG-PASS2.json`, after the rulings commit):

```
CLASS83 RULED tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED ## R86-E03
CLASS83 RULED tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED ## R86-E02
INFO NEW79 67
INFO GONE79 0
FINDINGS 0
```

## Rulings

All three were the developer's selections through the orchestrator's own AskUserQuestion, recorded verbatim in
86-RUN-RULINGS.md:

- R86-E01, precheck failure before pass-2 shard-1 (`CHECK venv 1`; nothing launched): "Relaunch shard-1
  (Recommended)". The fresh precheck printed PRECHECK_OK and the shard ran.
- R86-E02, D86-04 pass-2 red `test_no_estimate_summary_line_carries_a_clock_suffix`: "Accept".
- R86-E03, D86-04 pass-2 red `test_the_record_names_the_measured_commits_and_is_absent_from_them`: "Accept".

- R86-P2-13 (`86-REQCOV-RULING.md`, f871561c05), asked after the 86-18 SUMMARY commit turned the CDREC-01
  frontmatter gate red (`uncovered: CDEND-01`): "Add CDEND-01 to contributed (Recommended)". This SUMMARY and the
  86-18 SUMMARY therefore read `requirements-contributed: [CDEND-02, CDEND-01]`, not the plan's pinned `[CDEND-02]`.
  Nothing is ticked.

Recorded rulings applied without a question: R86-P2-Q2A (A1, C86-M), R86-P2-03 (the confirmation run), R86-P2-04
(the two-option form of E02/E03), and D86-05 (pass 2).

A1 confirmation at C86-M: `MANIFEST_CONFIRM_OK`; partition `EXIT=0` `11 passed`; six-tools `EXIT=0` `45 passed`;
six-measurement `EXIT=0` `18 passed`. The ceiling test PASSED once. Both accepted reds pass on the committed
manifest.

## Agent picks (not rulings)

- Diagnosis of the R86-E01 precheck failure: the guard hook (`~/.claude/settings.json` runs the venv python for
  `scripts/claude_hooks/guard.py` on every Bash call) was counted by `CHECK venv`. It fired on a status-check Bash
  call made in parallel with the launch. It was offered to the developer as a recommendation. After the ruling,
  the orchestrator made no other tool call while a launch's precheck ran. Agent pick (not a ruling).
- `manifest_at_freeze` in 86-PREREG-PASS2.json was taken from the re-assigned manifest as written: `measured:
  false` and six nulls for `collected` and `seconds`. CHECK86 does not judge the field. Agent pick (not a ruling).
- The expected_pass, expected_red, timeout-only and watch `shard` fields of the pass-2 record were re-read from the
  new manifest by file: 46 moves. `lastfix` re-read is unchanged (`25839e429f`). Agent pick (not a ruling).
- The six pass-2 per-shard collect-onlys were launched by one background loop over the launch script. Each one ran
  its own precheck and stopped the loop on anything but PRE_GO. Agent pick (not a ruling).

## Disclosures

- Carried, not ruled (`PH/86-R2C-RULINGS.md` § Not ruled, checker info I-b): Task 1's interpreter and base-temp
  greps read `$SR/86-commands.txt` only. They do not cover the A1 confirmation launches
  (`$SR/86-confirm-commands.txt`, 4 lines) or the credential-sweep launch.
- `86-prechecks.txt` holds one `PRECHECK_FAIL venv` block (R86-E01). PRECHECK_OK 26 matches LAUNCHES 26.
- The pass-2 `SHARD shard-n task <id>` lines were appended when each shard ended, not when it started.
- The fixed Part B commit order (iv) 86-18 SUMMARY, then (v) run record has two commits between them: the
  R86-P2-13 ruling and the 86-18 SUMMARY frontmatter fix. Both came after the last `LASTEND` and after C86-M's
  confirmation, so no pass and no confirmation step is affected.
- `86-18-SUMMARY.md` carries the stale `predictions.measure_record` text disclosure (I-d, carried) from 86-18.

## Self-Check: PASSED
