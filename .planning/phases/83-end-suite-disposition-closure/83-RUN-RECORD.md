# Phase 83 end-suite run record (83-07)

Written by code (`$SP/83-07-record.py`) from the scratch run files under `C:/temp/v71-p83`. The run was in the real
working tree; disk-walking tests saw the developer's untracked Wave 2D paths, which were never touched.

**Run commit FROZEN1:** aa49d2aa72acf3846bbe88cf14b7ae6961eff0d9

**Run commit FROZEN_R:** 7268bfbe23fde3a4b625937489a7b30a460f15e3 (pass 2 only; Part R re-assignment by R83-E01)

**Restore commit (R83-E04):** ee7942e60daf8ed28703fcb8b334e20f6018628f -- tests/suite_shards.json and tests/suite_estimates.json restored byte for
byte to FROZEN1; src, scripts and tests at HEAD equal FROZEN1 (`git diff --quiet aa49d2aa72 HEAD -- src scripts tests`
exit 0).

- N0: 266 (porcelain count before and after every commit)
- Run order (83-PREREG.json `run_order`): shard-1, shard-2, shard-3, shard-4, shard-5, shard-6, both passes
- KP script `83-kp-strict.ps1` sha256 44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5
- Precheck `83-precheck.sh` sha256 b3475eb4b10a313b7a0dc63936625ed7ef9dc3dbe368850238994b69e8e3cfe4

## Keep-awake disclosure (D79-01)

- Script `83-keepawake.ps1` sha256 7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87, a byte copy of the Phase 79 script; it calls
  SetThreadExecutionState with flag 0x80000003 (2147483651) every 50 s, process-scoped; each log line is the time and
  the call's return value (the previous state).
- Started as background task bvkc4ypt2; first log line `2026-12-11T09:58:58.8344740-05:00 2147483648`.
- Stopped with TaskStop after the last test process: `KEEPAWAKE_STOP lines 668 last "2026-12-11T19:15:12.1579726-05:00 2147483651" at 1797034558`.
- Log line count at stop: 668; last line `2026-12-11T19:15:12.1579726-05:00 2147483651`.
- KEEPAWAKE_STOPPED at 1797034694 last "2026-12-11T19:15:12.1579726-05:00 2147483651" unchanged lines 668
- No power setting was changed (`powercfg` count 0 in the script). Precedent: 64.1-04.

## Pass 1

- `PASSSTART pass-1 1797001147`
- `NOCOMMIT pass-1 0`
- `LASTEND pass-1 1797011980`
- collect-whole: `EXIT=0` `10050 tests collected in 9.91s`
- collect-check: `whole 10050 shards [349, 1534, 1667, 1498, 1312, 3690]`
- collect-check: `PROBLEMS 0`

| Output | Window | Exit | Summary line | Seconds | KP line | TimeoutExpired | sha256 | Counted |
|---|---|---|---|---|---|---|---|---|
| pass-1/shard-1.txt | 12/11/2026 10:01:26 .. 12/11/2026 10:11:38 | EXIT=0 | 349 passed in 610.81s (0:10:10) | 610.81 | read ok events 0 | 0 | 43e863951ef4baa86d32d543b82f5b12f7435dd58e7ff4d9aed2369ae9e76fba | yes |
| pass-1/shard-2.txt | 12/11/2026 10:12:18 .. 12/11/2026 10:32:27 | EXIT=1 | 2 failed, 1532 passed in 1205.07s (0:20:05) | 1205.07 | read ok events 0 | 0 | 5c16350891a13dd3d791ae93b5aa22ec2ac77e6054edffb4da086b512757319c | yes |
| pass-1/shard-3.txt | 12/11/2026 10:32:41 .. 12/11/2026 11:37:40 | EXIT=1 | 5 failed, 1662 passed in 3897.89s (1:04:57) | 3897.89 | read ok events 0 | 0 | feb633427d5249c620322ae2799d05efe78d8b63fa006fa4a87ccb9294321226 | yes |
| pass-1/shard-4.txt | 12/11/2026 11:38:01 .. 12/11/2026 12:03:44 | EXIT=0 | 1498 passed in 1541.78s (0:25:41) | 1541.78 | read ok events 0 | 0 | 570b784f0070fc8d47a95a79496b29a9bd25a26ca95ad8da3090607cab25ec2e | yes |
| pass-1/shard-5.txt | 12/11/2026 12:03:57 .. 12/11/2026 12:19:11 | EXIT=1 | 1 failed, 1311 passed in 913.03s (0:15:13) | 913.03 | read ok events 0 | 0 | 25ab39053343be94ce4ef2f05eb98a1209c7ceab162fcf0b46e5e2f1bca906f7 | yes |
| pass-1/shard-6.txt | 12/11/2026 12:19:23 .. 12/11/2026 12:59:40 | EXIT=1 | 3 failed, 3686 passed, 1 skipped in 2415.97s (0:40:15) | 2415.97 | read ok events 0 | 0 | f7759ab58b0d220fc86e2182d97d7c38dcee519d0e13316d6b31e5c98d77cfe0 | yes |

Union check (verbatim):

```
exit 1
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 10050 runs [349, 1534, 1667, 1498, 1312, 3690] failed 11
PROBLEMS 1
```

Effective lines and effective check (verbatim):

```
EFFECTIVE shard-1 pass-1 43e863951ef4baa86d32d543b82f5b12f7435dd58e7ff4d9aed2369ae9e76fba
EFFECTIVE shard-2 pass-1 5c16350891a13dd3d791ae93b5aa22ec2ac77e6054edffb4da086b512757319c
EFFECTIVE shard-3 pass-1 feb633427d5249c620322ae2799d05efe78d8b63fa006fa4a87ccb9294321226
EFFECTIVE shard-4 pass-1 570b784f0070fc8d47a95a79496b29a9bd25a26ca95ad8da3090607cab25ec2e
EFFECTIVE shard-5 pass-1 25ab39053343be94ce4ef2f05eb98a1209c7ceab162fcf0b46e5e2f1bca906f7
EFFECTIVE shard-6 pass-1 f7759ab58b0d220fc86e2182d97d7c38dcee519d0e13316d6b31e5c98d77cfe0
EXIT=0
EFFECTIVE_OK
```

Classification, last lines (verbatim):

```
EXIT=0
INFO NEW79 53
INFO GONE79 0
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 58 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 0 nodes 10050
FINDINGS 0
```

## Pass 2

Pass 2 ran under R83-E01 at FROZEN_R. By R83-E04 it is recorded and **not counted**: pass 1 is the end-suite
result of record.

- `PASSSTART pass-2 1797021428`
- `NOCOMMIT pass-2 0`
- `LASTEND pass-2 1797034367`
- collect-whole: `EXIT=0` `10050 tests collected in 16.35s`
- collect-check: `whole 10050 shards [639, 1761, 2517, 1414, 2011, 1708]`
- collect-check: `PROBLEMS 0`

| Output | Window | Exit | Summary line | Seconds | KP line | TimeoutExpired | sha256 | Counted |
|---|---|---|---|---|---|---|---|---|
| pass-2/shard-1.txt | 12/11/2026 16:17:24 .. 12/11/2026 16:44:11 | EXIT=0 | 639 passed in 1605.52s (0:26:45) | 1605.52 | read ok events 0 | 0 | 6c1b9403b61e2212d9e508829fdefcfc345ab102d5af36053b67e667f970a283 | pass-2 COUNTED line; not counted by R83-E04 |
| pass-2/shard-2.txt | 12/11/2026 16:44:21 .. 12/11/2026 17:13:55 | EXIT=1 | 1 failed, 1760 passed in 1773.71s (0:29:33) | 1773.71 | read ok events 0 | 0 | dc94e945f224fadf06074b7e9626721c249fd24364e176156432c9abbda215ff | pass-2 COUNTED line; not counted by R83-E04 |
| pass-2/shard-3.txt | 12/11/2026 17:14:14 .. 12/11/2026 17:43:08 | EXIT=1 | 3 failed, 2514 passed in 1732.37s (0:28:52) | 1732.37 | read ok events 0 | 0 | 03270dcfc53c36b7ae5e902ab39b388858eb5230261691ff4ebcd376021bc046 | pass-2 COUNTED line; not counted by R83-E04 |
| pass-2/shard-4.txt | 12/11/2026 17:43:30 .. 12/11/2026 18:13:33 | EXIT=1 | 6 failed, 1407 passed, 1 skipped in 1802.46s (0:30:02) | 1802.46 | read ok events 0 | 0 | 6532cdef37b20e6077bfba14bc8a294405be8522d5c5d03a856d415a38cd1315 | pass-2 COUNTED line; not counted by R83-E04 |
| pass-2/shard-5.txt | 12/11/2026 18:13:56 .. 12/11/2026 18:43:45 | EXIT=1 | 2 failed, 2009 passed in 1788.18s (0:29:48) | 1788.18 | read ok events 0 | 0 | 17fbea96b0ef05694c241a689d5cac8d7abdf148ca087d4444bccdae25b36a88 | pass-2 COUNTED line; not counted by R83-E04 |
| pass-2/shard-6.txt | 12/11/2026 18:43:58 .. 12/11/2026 19:12:47 | EXIT=1 | 1 failed, 1707 passed in 1728.20s (0:28:48) | 1728.20 | read ok events 0 | 0 | b5d691d533b1718dd36c393553e88f9ad70b57f899320c7595869ea92573eba3 | pass-2 COUNTED line; not counted by R83-E04 |

Union check (verbatim):

```
exit 1
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them', 'tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 10050 runs [639, 1761, 2517, 1414, 2011, 1708] failed 13
PROBLEMS 1
```

Effective lines and effective check (verbatim):

```
EFFECTIVE shard-1 pass-2 6c1b9403b61e2212d9e508829fdefcfc345ab102d5af36053b67e667f970a283
EFFECTIVE shard-2 pass-2 dc94e945f224fadf06074b7e9626721c249fd24364e176156432c9abbda215ff
EFFECTIVE shard-3 pass-2 03270dcfc53c36b7ae5e902ab39b388858eb5230261691ff4ebcd376021bc046
EFFECTIVE shard-4 pass-2 6532cdef37b20e6077bfba14bc8a294405be8522d5c5d03a856d415a38cd1315
EFFECTIVE shard-5 pass-2 17fbea96b0ef05694c241a689d5cac8d7abdf148ca087d4444bccdae25b36a88
EFFECTIVE shard-6 pass-2 b5d691d533b1718dd36c393553e88f9ad70b57f899320c7595869ea92573eba3
EXIT=1
PROBLEM P83.effective_mismatch shard-1 re-ran in pass 2 but is not in its registration
PROBLEM P83.effective_mismatch shard-2 re-ran in pass 2 but is not in its registration
PROBLEM P83.effective_mismatch shard-3 re-ran in pass 2 but is not in its registration
PROBLEM P83.effective_mismatch shard-4 re-ran in pass 2 but is not in its registration
PROBLEM P83.effective_mismatch shard-5 re-ran in pass 2 but is not in its registration
PROBLEM P83.effective_mismatch shard-6 re-ran in pass 2 but is not in its registration
PROBLEMS 6
```

Classification, last lines (verbatim):

```
EXIT=1
INFO NEW79 53
INFO GONE79 0
FINDING source tests/suite_shards.json sha256 02c18f8308d3428ba730d2bf2bd34c7bc38125c3afc440c6bf6a263bbc86bfef != record pin [P83.pin]
FINDING tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED, red in no list [P83.red_unregistered]
FINDING tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED, red in no list [P83.red_unregistered]
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 58 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 0 nodes 10050
FINDINGS 3
```

## Store legs (D79-03)

- Pass 1: store-leg shard read from `git show FROZEN1:tests/suite_shards.json` is shard-1; `STORELEG shard-1 3`.
- Pass 2: store-leg shard read from FROZEN_R's manifest is shard-5; `STORELEG shard-5 3`.

## Kernel-Power reads (D79-02)

Every one of the 12 shard windows read `read ok events 0`. KP_EVENTS: none. KP_UNREAD: none.
`NO_STALL shard-3` (pass 1, 3897.89 s, 0 events, 0 TimeoutExpired).

## Re-sharding rule (D83-05)

Re-sharding rule: fired. Pass-1 shard-3 ran 3897.89 s against the 3600 s line (Phase 79: 3584.91 s). Ruled R83-E01
"Apply the Re-sharding rule as written (Recommended)": one `assign` re-assignment committed alone as FROZEN_R
7268bfbe23 (predicted 1755.41 s per shard), then pass 2 of all six shards, every one under 3600 s (max 1802.46 s).
The re-assignment left the manifest `measured: false` and the cut-down estimates file empty, which turned two suite
tests red, broke CHECK83's source pin (P83.pin) and gave `--check-effective` PROBLEMS 6 (no registration file for a
Part R pass). Ruled R83-E04 "Revert the re-shard; pass 1 is the result (Recommended)": both files restored to FROZEN1
bytes at ee7942e60daf8ed28703fcb8b334e20f6018628f; `tests/suite_shards.json` is unchanged from FROZEN1 (MANIFEST_DIFF=0). The confirmation run of
tests/test_suite_shard_partition.py and the two former reds at that HEAD: `EXIT=0`
`13 passed in 26.60s`.

no measure-record call (D83-05)

## Triggers and rulings (Task 2)

Task 2 was triggered four times; each ruling is in 83-RUN-RULINGS.md, asked through the orchestrator's own
AskUserQuestion, one trigger per question:

- R83-E01 -- Re-sharding rule fired (shard-3 3897.89 s): "Apply the Re-sharding rule as written (Recommended)".
- R83-E02 -- precheck STOP before pass 2, DANGLING 3 (links planted by
  test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links in pass-1
  shard 6): "Unlink the three links, then re-check (Recommended)".
- R83-E03 -- predicted recurrence in pass 2: "Same treatment if identical (Recommended)"; applied once, before
  pass-2 shard 5 (`E03_DONE 3`).
- R83-E04 -- pass-2 re-shard outcome: "Revert the re-shard; pass 1 is the result (Recommended)".

## Observations

- Launches logged: 26; PRECHECK_OK lines: 26; PRECHECK_FAIL lines: 1 (the R83-E02 DANGLING 3 block; nothing was launched on it).
- KP_EVENTS: none; KP_UNREAD: none; STATE_RESTORED: none; Git Bash relaunches: none during the run.
- Unlinked under R83-E02 and R83-E03 (link entries only; logged in 83-windows.txt): 3 + 3.
- The `.pytest-temp` dangling-link planting by test_v67_consumption_record.py recurs on every suite run that is
  followed by a precheck; noted for the disposition.

