# Phase 86 end-suite run record (86-19)

Written by code (`$SR/86-19-record.py`, `$SR` = `C:/temp/v72-p86/run`) from the scratch run files. The run was in
the real working tree; disk-walking tests saw the developer's untracked Wave 2D paths, which were never touched.

**Run commit FROZEN1:** 732965c3afdf7ef5d08f6a3df83a494459c9d03c

**Run commit FROZEN_R:** 3186ef00ca5850b5860209b93cc062669b599447

**Q-R2-A ruling:** R86-P2-Q2A bfff04dd66 1f9bb9e0db9a42e376ac6201a4e0e438fe20deb9

**SHARD3-CEILING evidence (R86-P2-03):** confirm run at C86-M 1f9bb9e0db9a42e376ac6201a4e0e438fe20deb9: MANIFEST_CONFIRM_OK; partition EXIT=0; six-tools EXIT=0; six-measurement EXIT=0

- N0: 266 (porcelain count before and after every commit)
- Run order (86-PREREG.json `run_order`, and 86-PREREG-PASS2.json): shard-1, shard-2, shard-3, shard-4, shard-5,
  shard-6, both passes
- KP script `86-kp-strict.ps1` sha256 44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5

## Rulings gate (Step 0)

```
TRACKED .planning/phases/86-end-suite-disposition-closure/86-QR2A-RULING.md 1
CLEAN .planning/phases/86-end-suite-disposition-closure/86-QR2A-RULING.md 0
ADD .planning/phases/86-end-suite-disposition-closure/86-QR2A-RULING.md bfff04dd66
TRACKED .planning/phases/86-end-suite-disposition-closure/86-R2P-RULINGS.md 1
CLEAN .planning/phases/86-end-suite-disposition-closure/86-R2P-RULINGS.md 0
ADD .planning/phases/86-end-suite-disposition-closure/86-R2P-RULINGS.md 18f5c4bb1f
SEL 1 QR2A A1: measured manifest (Recommended)
SEL 1 QR2A Confirm both (Recommended)
SEL 1 R2P A1 confirm run (Recommended)
SEL 1 R2P Accept or escalate (Recommended)
SEL 1 R2P Carry, disclose (Recommended)
RULINGS_GATE OK
```

## Keep-awake disclosure (D79-01)

- Script `86-keepawake.ps1` sha256 7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87, a byte copy of the Phase 79 script; it calls
  SetThreadExecutionState with flag 0x80000003 (2147483651) every 50 s, process-scoped; each log line is the time and
  the call's return value (the previous state).
- Started as background task bbcyr6u4j; first log line `2026-12-15T10:26:50.3507458-05:00 2147483648`.
- Stopped with TaskStop (that task id only) after the last test process: `KEEPAWAKE_STOP_TASK bbcyr6u4j epoch 1797380145 lines 635 last 2026-12-15T19:15:30.1642723-05:00 2147483651`.
- Log line count at stop: 635; last line `2026-12-15T19:15:30.1642723-05:00 2147483651`.
- `KEEPAWAKE_STOPPED epoch 1797380278 lines 635 last 2026-12-15T19:15:30.1642723-05:00 2147483651` (at the first commit, at least two minutes after the stop; last
  timestamp unchanged).
- No power setting was changed (`powercfg` count 0 in the script).

## Pass 1

Pass 1 ran at FROZEN1 732965c3afdf7ef5d08f6a3df83a494459c9d03c. Its classification over the pass-1 effective outputs ended `FINDINGS 0`;
shard-3 ran 3686.40 s (NO_STALL), so D86-05 applied (Part R, ruled already, nothing asked).

- `PASSSTART pass-1 1797348440`
- `NOCOMMIT pass-1 0`
- `LASTEND pass-1 1797359455`
- collect-whole: `EXIT=0` `10117 tests collected in 8.70s`
- collect-shard-1: `EXIT=0` `415 tests collected in 2.07s`
- collect-shard-2: `EXIT=0` `1534 tests collected in 8.89s`
- collect-shard-3: `EXIT=0` `1667 tests collected in 6.42s`
- collect-shard-4: `EXIT=0` `1498 tests collected in 4.42s`
- collect-shard-5: `EXIT=0` `1312 tests collected in 4.68s`
- collect-shard-6: `EXIT=0` `3691 tests collected in 10.11s`
- collect-check: `EXIT=0`
- collect-check: `whole 10117 shards [415, 1534, 1667, 1498, 1312, 3691]`
- collect-check: `PROBLEMS 0`

| Output | Window | Exit | Summary line | Seconds | KP line | TimeoutExpired | sha256 |
|---|---|---|---|---|---|---|---|
| pass-1/shard-1.txt | 12/15/2026 10:28:39 .. 12/15/2026 10:38:36 | EXIT=0 | 415 passed in 596.63s (0:09:56) | 596.63 | read ok events 0 | 0 | 7ccf3717ce7404ef7b45e072a58a8c5aef06e224af3bb3121ff909837cf7998b |
| pass-1/shard-2.txt | 12/15/2026 10:38:46 .. 12/15/2026 10:55:16 | EXIT=1 | 2 failed, 1532 passed in 989.42s (0:16:29) | 989.42 | read ok events 0 | 0 | 7c24a278b7c8091028531f0b19379c3b5869b699c51a8d6c94cd0cb061688db4 |
| pass-1/shard-3.txt | 12/15/2026 10:55:27 .. 12/15/2026 11:56:54 | EXIT=1 | 5 failed, 1662 passed in 3686.40s (1:01:26) | 3686.40 | read ok events 0 | 0 | 97eb090844812526c962378ef3ad0237ea1f352821b22f97d73d15abbaf7167c |
| pass-1/shard-4.txt | 12/15/2026 11:57:04 .. 12/15/2026 12:24:31 | EXIT=0 | 1498 passed in 1645.43s (0:27:25) | 1645.43 | read ok events 0 | 0 | e10b5e31f5582dd792712eb99ce63a6ce57ae4dbb6f91017d4ec3975007705ec |
| pass-1/shard-5.txt | 12/15/2026 12:24:43 .. 12/15/2026 12:41:01 | EXIT=1 | 1 failed, 1311 passed in 976.94s (0:16:16) | 976.94 | read ok events 0 | 0 | 97b6e1babbdd445b0334fad0477a27efe776a15c47f4da1b2cac44f1eb6adfea |
| pass-1/shard-6.txt | 12/15/2026 12:41:10 .. 12/15/2026 13:30:55 | EXIT=1 | 3 failed, 3687 passed, 1 skipped in 2983.18s (0:49:43) | 2983.18 | read ok events 0 | 0 | 8e061fa462a6024381b989a84b4da6b351ce4967c014541d5801b43e5b80ad81 |

Counted lines:

```
NO_STALL shard-3
COUNTED pass-1 shard-1 shard-1.txt
COUNTED pass-1 shard-2 shard-2.txt
COUNTED pass-1 shard-3 shard-3.txt
COUNTED pass-1 shard-4 shard-4.txt
COUNTED pass-1 shard-5 shard-5.txt
COUNTED pass-1 shard-6 shard-6.txt
```

Union check (verbatim):

```
EXIT=1
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 10117 runs [415, 1534, 1667, 1498, 1312, 3691] failed 11
PROBLEMS 1
```

Effective lines and effective check (verbatim):

```
EFFECTIVE shard-1 pass-1 7ccf3717ce7404ef7b45e072a58a8c5aef06e224af3bb3121ff909837cf7998b
EFFECTIVE shard-2 pass-1 7c24a278b7c8091028531f0b19379c3b5869b699c51a8d6c94cd0cb061688db4
EFFECTIVE shard-3 pass-1 97eb090844812526c962378ef3ad0237ea1f352821b22f97d73d15abbaf7167c
EFFECTIVE shard-4 pass-1 e10b5e31f5582dd792712eb99ce63a6ce57ae4dbb6f91017d4ec3975007705ec
EFFECTIVE shard-5 pass-1 97b6e1babbdd445b0334fad0477a27efe776a15c47f4da1b2cac44f1eb6adfea
EFFECTIVE shard-6 pass-1 8e061fa462a6024381b989a84b4da6b351ce4967c014541d5801b43e5b80ad81
EXIT=0
EFFECTIVE_OK
```

Classification `86-19-class-1` (`--prereg 86-PREREG.json`; pass 1, before any run ruling), last lines (verbatim):

```
EXIT=0
INFO RUN-RULINGS none (file absent)
INFO NEW79 67
INFO GONE79 0
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 0 nodes 10117
FINDINGS 0
```

## Pass 2

Pass 2 (D86-05, all six) ran at FROZEN_R 3186ef00ca5850b5860209b93cc062669b599447, after the re-assignment of Part R step 2; it is the
effective pass for every shard (D86-07: the latest pass per node decides).

- `PASSSTART pass-2 1797359633`
- `NOCOMMIT pass-2 0`
- `LASTEND pass-2 1797372850`
- collect-whole: `EXIT=0` `10117 tests collected in 13.06s`
- collect-shard-1: `EXIT=0` `1194 tests collected in 10.07s`
- collect-shard-2: `EXIT=0` `1272 tests collected in 9.98s`
- collect-shard-3: `EXIT=0` `2290 tests collected in 10.36s`
- collect-shard-4: `EXIT=0` `2401 tests collected in 17.17s`
- collect-shard-5: `EXIT=0` `1247 tests collected in 11.10s`
- collect-shard-6: `EXIT=0` `1713 tests collected in 10.04s`
- collect-check: `EXIT=0`
- collect-check: `whole 10117 shards [1194, 1272, 2290, 2401, 1247, 1713]`
- collect-check: `PROBLEMS 0`

| Output | Window | Exit | Summary line | Seconds | KP line | TimeoutExpired | sha256 |
|---|---|---|---|---|---|---|---|
| pass-2/shard-1.txt | 12/15/2026 13:49:05 .. 12/15/2026 14:23:29 | EXIT=0 | 1194 passed in 2062.52s (0:34:22) | 2062.52 | read ok events 0 | 0 | 6f91fd4f1aa139fa90bd092a9a6a01026e0719446f7d845df6a87d691dc66fbd |
| pass-2/shard-2.txt | 12/15/2026 14:23:45 .. 12/15/2026 15:08:28 | EXIT=1 | 4 failed, 1268 passed in 2681.43s (0:44:41) | 2681.43 | read ok events 0 | 0 | b8adc1ba22ed0850c9337afe583516dfbea763ce259b312a4099c44191bffbed |
| pass-2/shard-3.txt | 12/15/2026 15:08:41 .. 12/15/2026 15:44:12 | EXIT=1 | 4 failed, 2286 passed in 2129.42s (0:35:29) | 2129.42 | read ok events 0 | 0 | 5d32eb2a6def1c0859365bf4d7eb698e27a5c97f1980e68df12b9dae58fdbba7 |
| pass-2/shard-4.txt | 12/15/2026 15:44:26 .. 12/15/2026 16:14:30 | EXIT=1 | 2 failed, 2399 passed in 1803.02s (0:30:03) | 1803.02 | read ok events 0 | 0 | b45621029499b5c08a1323987d277acb6c34edc951488a507404db7480d279ec |
| pass-2/shard-5.txt | 12/15/2026 16:14:45 .. 12/15/2026 16:44:49 | EXIT=0 | 1247 passed in 1803.57s (0:30:03) | 1803.57 | read ok events 0 | 0 | c6b08ae0965ef10a61841939175a208f1a53913b1611ae459746e4b3b0c3da0c |
| pass-2/shard-6.txt | 12/15/2026 16:45:01 .. 12/15/2026 17:14:10 | EXIT=1 | 3 failed, 1709 passed, 1 skipped in 1747.43s (0:29:07) | 1747.43 | read ok events 0 | 0 | 9b4a1a97cc6995aa368e1b1955fdc7b2e0e02f65996828e2854b7f1489382214 |

Counted lines:

```
COUNTED pass-2 shard-1 shard-1.txt
COUNTED pass-2 shard-2 shard-2.txt
COUNTED pass-2 shard-3 shard-3.txt
COUNTED pass-2 shard-4 shard-4.txt
COUNTED pass-2 shard-5 shard-5.txt
COUNTED pass-2 shard-6 shard-6.txt
```

Union check (verbatim):

```
EXIT=1
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them', 'tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 10117 runs [1194, 1272, 2290, 2401, 1247, 1713] failed 13
PROBLEMS 1
```

Effective lines and effective check (verbatim):

```
EFFECTIVE shard-1 pass-2 6f91fd4f1aa139fa90bd092a9a6a01026e0719446f7d845df6a87d691dc66fbd
EFFECTIVE shard-2 pass-2 b8adc1ba22ed0850c9337afe583516dfbea763ce259b312a4099c44191bffbed
EFFECTIVE shard-3 pass-2 5d32eb2a6def1c0859365bf4d7eb698e27a5c97f1980e68df12b9dae58fdbba7
EFFECTIVE shard-4 pass-2 b45621029499b5c08a1323987d277acb6c34edc951488a507404db7480d279ec
EFFECTIVE shard-5 pass-2 c6b08ae0965ef10a61841939175a208f1a53913b1611ae459746e4b3b0c3da0c
EFFECTIVE shard-6 pass-2 9b4a1a97cc6995aa368e1b1955fdc7b2e0e02f65996828e2854b7f1489382214
EXIT=0
EFFECTIVE_OK
```

Classification `86-19-class-2` (`--prereg 86-PREREG-PASS2.json`; pass 2, before the run-rulings commit), last lines (verbatim):

```
EXIT=1
INFO RUN-RULINGS none (file absent)
INFO NEW79 67
INFO GONE79 0
FINDING tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED, red in no list [P86.red_unregistered]
FINDING tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED, red in no list [P86.red_unregistered]
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 0 nodes 10117
FINDINGS 2
```

Classification `86-19-class-2b` (`--prereg 86-PREREG-PASS2.json`; pass 2, after the run-rulings commit 04049dba76 (the last classification)), last lines (verbatim):

```
EXIT=0
CLASS83 RULED tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED ## R86-E03
CLASS83 RULED tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED ## R86-E02
INFO NEW79 67
INFO GONE79 0
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 2 nodes 10117
FINDINGS 0
```

## Store legs (D79-03)

- Pass 1: store-leg shard read from `git show FROZEN1:tests/suite_shards.json` is shard-1; `STORELEG shard-1 3 BAD 0`.
- Pass 2: store-leg shard read from FROZEN_R's manifest is shard-1; `STORELEG shard-1 3 BAD 0`.

## Kernel-Power reads (D79-02)

Every one of the 12 shard windows read `read ok events 0`, with TimeoutExpired 0. KP_EVENTS: none. KP_UNREAD: none.
`NO_STALL shard-3` (pass 1, 3686.40 s, 0 events, 0 TimeoutExpired).

## Re-sharding rule, manifest and estimates (D86-05, R86-P2-Q2A)

Re-sharding rule: fired. Pass-1 shard-3 ran 3686.40 s against the 3600 s line. Part R: the estimates cut of
SUITE-SHARD-PROCEDURE § Assignment over the six pass-1 junit files (`EXIT=0`), then `assign` (`EXIT=0`, predicted
1804.64 s per shard, largest file 1578.60 s), and the pass-2 pre-registration, committed as FROZEN_R
3186ef00ca5850b5860209b93cc062669b599447. `--freeze 3186ef00ca --pass 2` (verbatim):

```
EXIT=0
DIFF_EXIT 0
CPR 3186ef00ca5850b5860209b93cc062669b599447
ANC 1
NAMESTATUS
A	.planning/phases/86-end-suite-disposition-closure/86-ASSIGNMENT-WEIGHTS-PASS2.json
A	.planning/phases/86-end-suite-disposition-closure/86-PREREG-PASS2.json
M	tests/suite_estimates.json
M	tests/suite_shards.json
BLOB_EQUAL True
FREEZE_OK
```

Pass 2: every shard under 3600 s (max 2681.43 s, shard-2). The re-assignment left `tests/suite_shards.json`
`measured: false` with no per-shard figures, so 86-PREREG-PASS2.json's `manifest_at_freeze` holds
`measured: false` and six nulls (taken from the new manifest as written; CHECK86 does not judge the field).

`measure-record` was not called (its union check refuses on the failed set). A1 was applied after the last pass's end
(R86-P2-Q2A): C86-M 1f9bb9e0db9a42e376ac6201a4e0e438fe20deb9, name-status `M tests/suite_estimates.json` and `M tests/suite_shards.json`.
Measured manifest lines (verbatim, `$SR/86-19-measured-manifest.txt`):

```
EXIT=0
shard-1 1194 2062.52
shard-2 1272 2681.43
shard-3 2290 2129.42
shard-4 2401 1803.02
shard-5 1247 1803.57
shard-6 1713 1747.43
UNSHARDED 10117
ESTIMATES_FROZEN1 True
MANIFEST_WRITTEN
```

A1 confirmation (R86-P2-03), each step alone at C86-M, command texts in `$SR/86-confirm-commands.txt`:

- manifest: `EXIT=0` `MANIFEST_CONFIRM_OK`
- partition: `EXIT=0` `11 passed in 4.89s`
- six-tools: `EXIT=0` `45 passed in 8.92s`
- six-measurement: `EXIT=0` `18 passed in 12.85s`
- ceiling test PASSED lines in the partition output: 1

D86-03 disclosure: the estimates cut removed it at FROZEN_R; C86-M restored the FROZEN1 bytes (R86-P2-Q2A), so the
row again reads 26 passed; the file now holds 36; the end suite does not depend on it.

## Accepted reds (D86-04)

- `tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix` -- accepted by ruling
  R86-E02 ("Accept"); first seen in pass 2 (estimates cut); passes at C86-M in the A1 confirmation.
- `tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them` --
  accepted by ruling R86-E03 ("Accept"); first seen in pass 2 (`measured: false`); passes at C86-M in the A1
  confirmation.
- No table row is added for either; neither is the named test of a FIXED ledger row.

## Triggers and rulings (Task 2)

Task 2 was triggered three times; each ruling is in 86-RUN-RULINGS.md (committed alone at 04049dba76), asked
through the orchestrator's own AskUserQuestion, one trigger per question:

- R86-E01 -- precheck failure before pass-2 shard-1 (`CHECK venv 1`, `PRECHECK_FAIL venv`; nothing launched):
  "Relaunch shard-1 (Recommended)". Agent diagnosis (not a ruling): the guard hook's venv python, fired by a
  status-check Bash call the orchestrator made in parallel with the launch.
- R86-E02 -- D86-04 pass-2 red (six_tools): "Accept".
- R86-E03 -- D86-04 pass-2 red (six_measurement): "Accept".

## Observations

- Launches logged in 86-commands.txt: 26; PRECHECK_OK lines: 26; PRECHECK_FAIL
  lines: 1 (R86-E01; nothing was launched on it). Hand precheck:
  `PRECHECK_OK`.
- Confirmation launches (86-confirm-commands.txt): 4; no precheck (HEAD past FROZEN_R).
- KP_EVENTS: none; KP_UNREAD: none; STATE_RESTORED: none; Git Bash relaunches: none during the run.
- Pass-2 `SHARD shard-n task` lines were written after each shard ended (task ids are recorded; the launch
  order is the run order).

## Correction (R86-R7-V02, 2026-12-15)

Appended after review 86-REVIEW-R7.md R7-WR-02; the text above is not edited. The keep-awake line says the task was
stopped "after the last test process". That is false for the A1 confirmation. Keep-awake was stopped at epoch
1797380145 (2026-12-15T19:15:45-05:00). The four confirmation processes (`86-19-confirm-manifest.py` and three
pytest launches) ran after it; their `.exit` files are stamped 19:18:33, 19:18:38, 19:18:48 and 19:19:01. That is the
order 86-19-PLAN.md Part B step 1 prescribes.
