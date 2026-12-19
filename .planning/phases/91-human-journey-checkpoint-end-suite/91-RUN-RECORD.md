# Phase 91 end-suite run record (91-06)

Written by code (`$SR/91-06-record.py`, `$SR` = `C:/temp/v80-p91/run`) from the scratch run files. The run was in
the real working tree; disk-walking tests saw the developer's untracked Wave 2D paths, which were never touched.

**Run commit FROZEN1:** 641da05b57f6fc36da60c5c73034fabc717e0fa2

**Walked commit:** d3507359ea97dc1441c6746238a17a4e227398c3

**D91-16:** git diff --quiet d3507359ea97dc1441c6746238a17a4e227398c3..641da05b57f6fc36da60c5c73034fabc717e0fa2 -- 'src/hayes_verify/demo6_console*.py' exit 0

**R91-P01 ruling:** "Same route as R86-P2-Q2A" no manifest write

**Shard-6 seconds (D91-12):** pass-1 1954.26 (closes CR89-IN-13 / CR90-IN-08)

- N0: 266 (porcelain count before and after every commit)
- Run order (91-PREREG.json `run_order`): shard-1, shard-2, shard-3, shard-4, shard-5, shard-6; one pass
- KP script `91-kp-strict.ps1` sha256 44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5
- No pass 2: every counted shard ran under 3600 s and the last classification ends `FINDINGS 0`. No manifest or
  estimates file was edited (R91-P01 "Same route as R86-P2-Q2A", with no pass 2).

## Keep-awake disclosure (D79-01)

- Script `91-keepawake.ps1` sha256 7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87; it calls SetThreadExecutionState with
  flag 0x80000003 (2147483651) every 50 s, process-scoped; each log line is the time and the call's return value.
- Started as background task blmqm3axc; first log line `2026-12-18T17:04:54.6638591-05:00 2147483648`.
- Stopped by that task id only after the last test process: `KEEPAWAKE_STOP 1797652096 lines 412 last 2026-12-18T22:47:37.4710592-05:00`.
- `KEEPAWAKE_STOPPED epoch 1797653046 lines 412 last 2026-12-18T22:47:37.4710592-05:00 2147483651` (taken for this record's commit. The first
  commit after the stop is 031df43031, epoch 1797652564, 468 s after it; line count and last timestamp unchanged).
- No power setting was changed (`powercfg` count 0 in the script).

## Pass 1

Pass 1 ran at FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2.

- `PASSSTART pass-1 1797631525`
- `NOCOMMIT pass-1 0`
- `LASTEND pass-1 1797644168`
- collect-whole: `EXIT=0` `10408 tests collected in 11.10s`
- collect-shard-1: `EXIT=0` `1194 tests collected in 5.77s`
- collect-shard-2: `EXIT=0` `1272 tests collected in 5.62s`
- collect-shard-3: `EXIT=0` `2290 tests collected in 6.83s`
- collect-shard-4: `EXIT=0` `2401 tests collected in 12.70s`
- collect-shard-5: `EXIT=0` `1247 tests collected in 7.60s`
- collect-shard-6: `EXIT=0` `2004 tests collected in 7.92s`
- collect-check: `EXIT=0`
- collect-check: `whole 10408 shards [1194, 1272, 2290, 2401, 1247, 2004]`
- collect-check: `PROBLEMS 0`
- prechecks: `PRECHECK_OK 13 LAUNCHES 13 PRECHECK_FAIL 0`; hand precheck `PRECHECK_OK`

| Output | Window | Exit | Summary line | Seconds | KP line | TimeoutExpired | sha256 |
|---|---|---|---|---|---|---|---|
| pass-1/shard-1.txt | 12/18/2026 17:07:30 .. 12/18/2026 17:41:54 | EXIT=0 | 1194 passed in 2063.20s (0:34:23) | 2063.20 | read ok events 0 | 0 | 045199ed45d61a829c42736321f70610af79a3874144398f360ae15cc28994f8 |
| pass-1/shard-2.txt | 12/18/2026 17:42:29 .. 12/18/2026 18:17:54 | EXIT=1 | 4 failed, 1268 passed in 2123.83s (0:35:23) | 2123.83 | read ok events 0 | 0 | 2e5ce07e91d5eb3af4d4a807c9c3b05e5433718f389c06f927a2107f921a8c3b |
| pass-1/shard-3.txt | 12/18/2026 18:18:19 .. 12/18/2026 18:51:10 | EXIT=1 | 4 failed, 2286 passed in 1969.10s (0:32:49) | 1969.10 | read ok events 0 | 0 | 4eaf9afa9844d504a6dfc4d778764a27dd376ec510dec87fe94588f27ecdc370 |
| pass-1/shard-4.txt | 12/18/2026 18:51:31 .. 12/18/2026 19:32:15 | EXIT=1 | 2 failed, 2399 passed in 2443.32s (0:40:43) | 2443.32 | read ok events 0 | 0 | 5a5d669f3ca1e50ee2ad25e2d539a4099dac07ec6623a9d7442a8a0ac2c95307 |
| pass-1/shard-5.txt | 12/18/2026 19:32:39 .. 12/18/2026 20:03:13 | EXIT=0 | 1247 passed in 1833.81s (0:30:33) | 1833.81 | read ok events 0 | 0 | ef7c39ba9e327ee4de08da2e606f69094811f919a4993c94fa591996bc94e62c |
| pass-1/shard-6.txt | 12/18/2026 20:03:33 .. 12/18/2026 20:36:08 | EXIT=1 | 2 failed, 2001 passed, 1 skipped in 1954.26s (0:32:34) | 1954.26 | read ok events 0 | 0 | 89457928baa190fc834747ad467df02aedc4212617d13eba7c0579819799a45d |

## Effective outputs

```
EFFECTIVE shard-1 pass-1 045199ed45d61a829c42736321f70610af79a3874144398f360ae15cc28994f8
EFFECTIVE shard-2 pass-1 2e5ce07e91d5eb3af4d4a807c9c3b05e5433718f389c06f927a2107f921a8c3b
EFFECTIVE shard-3 pass-1 4eaf9afa9844d504a6dfc4d778764a27dd376ec510dec87fe94588f27ecdc370
EFFECTIVE shard-4 pass-1 5a5d669f3ca1e50ee2ad25e2d539a4099dac07ec6623a9d7442a8a0ac2c95307
EFFECTIVE shard-5 pass-1 ef7c39ba9e327ee4de08da2e606f69094811f919a4993c94fa591996bc94e62c
EFFECTIVE shard-6 pass-1 89457928baa190fc834747ad467df02aedc4212617d13eba7c0579819799a45d
EFFECTIVE_OK
```

## Union check (verbatim)

```
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 10408 runs [1194, 1272, 2290, 2401, 1247, 2004] failed 12
PROBLEMS 1
EXIT=1
```

`UNION_OTHER 0`: the union check's only problem is the failed-set difference, which the classification judges
node by node.

## Store legs (D79-03)

- Pass 1: store-leg shard read from `git show FROZEN1:tests/suite_shards.json` is shard-1; `STORELEG shard-1 3`.

## Kernel-Power reads (D79-02)

- Every shard's KP read: `read ok events 0` (six of six).

## Classifications

### class-1: CHECK91 at e1689213c8, before the run rulings

```
INFO NEW79 291
INFO GONE79 0
COUNTS PRE 9 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 0 nodes 10408
FINDINGS 3
EXIT=1
```

### class-1-2: CHECK91 at e1689213c8, after R91-E01..E03 (605bc5027c)

```
INFO NEW79 291
INFO GONE79 0
COUNTS PRE 9 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 1 nodes 10408
FINDINGS 2
EXIT=1
```

### class-1-3: CHECK91 at c8816794d7 (plan 91-09, R91-E04), the same rulings and effective outputs

```
INFO NEW79 291
INFO GONE79 0
COUNTS PRE 9 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 3 nodes 10408
FINDINGS 0
EXIT=0
```

Re-sharding rule: did not fire. Every counted shard ran under 3600 s: shard-1 2063.2, shard-2 2123.83, shard-3 1969.1, shard-4 2443.32, shard-5 1833.81, shard-6 1954.26.

## Accepted reds (D86-04)

- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` (registered R66-C02, reason changed),
  accepted by ruling R91-E01.
- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` (registered R66-C03,
  reason changed), accepted by ruling R91-E02.
- `tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`
  (unregistered), accepted by ruling R91-E03.

## Triggers and rulings (Task 2)

Task 2 was triggered once, by class-1's `FINDINGS 3`. R91-E01..E03 are in 91-RUN-RULINGS.md, committed alone at
605bc5027c, asked by the orchestrator's AskUserQuestion in the main session. class-1-2 still gave `FINDINGS 2`
because CHECK91's reason_changed branch never consulted the run rulings; the developer ruled R91-E04 "Extend
CHECK91, RED first" (91-CHECKPOINT-REASON-RULING.md, a24340c2ad). Gap plan 91-09 (031df43031) changed only that
branch: CHECK91 committed alone at c8816794d7 (the new C91C, sha256
f5e73f45915133a44c0be818775f8dac5b01e74cc3773b499188480f9a36ff50, `SELF-TEST 163/163`), reviewed once at 0b7dd3130e
(91-REVIEW-CHECK91-R2.md: Critical 0). class-1-3 over the same effective outputs ends `FINDINGS 0`.

## Disclosures

- CHECK91 changed after FROZEN1, under R91-E04; FROZEN1's bytes of CHECK91 are e1689213c8's. 91-07's
  CHECK91_SAME and CHECK91_GATE compare against c8816794d7 and `SELF-TEST 163/163`.
- COUNTS `RULED 3` now includes two registered reds (R66-C02/C03), so PRE plus RULED no longer splits registered
  from unregistered (CR91R-IN-02).
- CR91R-WR-01 (a pass-2 red's own binding Accept would also clear a reason change) does not apply: there is no
  pass 2. CR91R-WR-02 (an Accept clears any later reason on its node): the reason in these outputs is the one
  R91-E01/E02 quote (sha256 41f4c64b0db4). Both carry to the v8.0 close with CR91R-IN-01..05.
- No src/ or scripts/ path changed between FROZEN1 and this record.

