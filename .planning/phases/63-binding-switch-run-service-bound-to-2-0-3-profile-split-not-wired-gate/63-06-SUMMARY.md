---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 06
subsystem: phase-end regression evidence
tags: [WREG-01, D63-03, R63-02, R63-04, SC4, SC5]
requires: [63-05]
provides:
  - 63-WREG-EXPECTED.txt and 63-WREG-CLASSIFY.py.txt, pre-registered before the runs (EV63-K)
  - 63-WREG-PHASE-END-RUN.txt and 63-WREG-RESULT.md (EV63-E)
  - 63-WREG-RULINGS.md, the developer's rulings verbatim (EV63-Q)
affects: [64]
requirements-completed: []
---

# Plan 63-06 summary -- WREG-01 phase end

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

`requirements-completed: []`: WREG-01 is verified in Phase 64 (start ruling Q12). This plan is evidence plus rulings.

## Commits

| Id | Hash | Content |
|----|------|---------|
| PLAN_BASE | `dd2e3403c46a74cce788ab2ef3b31d36e89f1704` | HEAD at the start of Task 1 |
| EV63-K | `7250e6b12691ee953a61259be0e48c18ab1289c1` | expected set (98 carried, 1 packet, 1 ruled P1, 18 named) and the classifier, alone, before any run |
| EV63-E | `1b67a17ea333a56ccd99ff257b8e13359e9d0964` | phase-end record and result, parent EV63-K |
| EV63-Q | `634c58d781` | 63-WREG-RULINGS.md alone |

## Runs (one at a time, background, unpiped, all at run_commit EV63-K)

| Run | Window (UTC) | Exit | Final | Kernel-Power 506/507 |
|-----|--------------|------|-------|----------------------|
| A | 2026-11-23T23:46:23Z .. 23:55:51Z | 1 | 98 failed, 1717 passed in 566.70s | 23:47:49Z Id=506 |
| B | 2026-11-23T23:56:01Z .. 2026-11-24T00:05:09Z | 1 | 3 failed, 422 passed in 546.64s | 23:56:54Z Id=507 |
| C | 2026-11-24T00:05:17Z .. 00:46:07Z | 1 | 5 failed, 1146 passed in 2449.04s | 00:12:02 506; 00:20:11 507; 00:20:11 506; 00:20:28 507; 00:45:51 506 |
| N | 2026-11-24T00:46:28Z .. 00:46:35Z | 0 | 54 passed in 6.07s | none |

The process count was 0 before each launch. The A/B/C command lines are copied byte for byte from 62-WREG-BASELINE-RUN.txt (Task 3 verify, `COMMANDS_DIFFER` not raised).

## Classification (62-WREG-COMPARE pinned 4-argument form -> 63-WREG-CLASSIFY)

- The comparison has `CHANGES 126` and no FORMAT line. Classes: CARRIED 98, PACKET 1, RULED 1 (P1), NAMED 18, DERIVED 2
  (EXIT A, FINAL A), INFO 3, and **FINDINGS 6**.
- Task 1 verify printed `TASK1_OK` (classifier `SELF-TEST 8/8`, `COVERAGE OK sub-rules=8 mutated=8`). Task 2 printed
  `TASK2_OK`. Task 3 passed every leg and stopped at `STOP_FINDINGS_TO_DEVELOPER` as designed. Task 4 printed `TASK4_OK`.
- WREG-01 git-level: WREG_PINNED is diff-quiet at HEAD (exit 0) and in the worktree (exit 0). All 9
  `tests/test_run_service_pins.py` nodes are PASSED in run A. The R63-02/D63-01/SC4 untouched set is diff-quiet (exit 0).
- Dispatch: `63-DISPATCH-CHECK.py.txt --end EV63-E` prints `PROBLEMS 0`, and `--self-test` prints `SELF-TEST 93/93`.
  The surface since BASE outside `.planning/` is exactly the 15 pre-registered lines.

## Deviations (agent picks, disclosed)

1. **CRLF input.** The comparison output is CRLF on Windows (129/129 lines). The committed classifier splits on LF
   only, so on raw input it flagged every line. Nothing committed was edited. The classification is the committed
   classifier on the same output with the CRs removed, and Task 3's verify was run with the same `tr -d '\r'`. The
   developer accepted this (63-WREG-RULINGS.md § N1: "Accept CR-stripped (Recommended)"). The CR handling is debt
   carried to Phase 64.
2. Task 3's verify `test ... = "PROBLEMS 0"` / `"SELF-TEST 93/93"` legs were also CR-stripped (`tr -d '\r'`); the check's
   output is CRLF for the same reason.
3. `d62_03_untouched_quiet_head` in the record is now `1`: Phase 63 edits those files by design (D62-03 stage-then-swap).
   The key is kept as measured; the comparison does not compare preamble keys.

## Findings and the developer's rulings (63-WREG-RULINGS.md, verbatim)

| F | Line | Ruling |
|---|------|--------|
| F1 | EXIT B 0 -> 1 | "Follows F2's ruling (Recommended)" |
| F2 | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` PASSED -> FAILED ("shard-6 records 1735 below floor 1747") | "Carry red to Ph 64 (Recommended)" |
| F3 | `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` PASSED -> FAILED (TimeoutExpired; standby events in window) | "Carry, re-measure Ph 64 (Recommended)" |
| F4 | `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` PASSED -> FAILED (same cause) | "Carry, re-measure Ph 64 (Recommended)" |
| F5 | FINAL B | "Follows F2's ruling (Recommended)" |
| F6 | FINAL C | "Follows F3/F4 rulings (Recommended)" |

## Handed to Phase 64

- The 98 R63-02 carried reds (63-04-PLAN.md § R63-02, sha256 `69647bf1...dfdf4`), all red in run A as expected.
- The R63-04 packet node `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` and the
  ruled P1 node `...::test_the_committed_packet_is_the_render_of_the_committed_inputs` (63-PACKET-RULINGS.md).
- F2 (the shard-6 recorded count in `tests/suite_shards.json`), and F3/F4 (to be re-measured in the governed full suite).
- Debt: the classifier's CRLF handling. Re-run `63-DISPATCH-CHECK.py.txt --self-test` at Phase 64's close: s56 and
  s36 both depended on the tree before they were fixed (63-01, 86f35301dd).

## Self-Check: PASSED
