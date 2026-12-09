# Phase 79 run record -- v7.1 baseline suite (79-02)

**Run commit FROZEN1:** 4d73c2a404876dcf0973127a10f29fe8ac8df0c3

- FROZEN2: none. The Re-sharding rule did not fire, so pass 2 did not run.
- N0 (porcelain count at Task 1 start): 266. It was unchanged before every launch and after every commit.
- Freeze: `79-PREREG-CHECK.py.txt --freeze 4d73c2a404` printed `FREEZE_OK`. The freeze ran with `tests/suite_shards.json`
  reading `"measured": true`, per the developer's planning ruling R79-02 ("Accept, record it (Recommended)",
  79-PLANNING-RULINGS.md). No tests/ edit preceded pass 1.
- Run order: shard-1, shard-2, shard-3, shard-4, shard-5, shard-6 (79-PREREG.json `run_order`).
- Run by: the orchestrator in the main session (Q5, D40-16, D79-04). Every collect-only and every shard ran through
  `run_in_background`, one at a time.
- Working tree: the real one. Disk-walking tests saw the developer's untracked Wave 2D paths. Those paths were not
  touched.

## Keep-awake disclosure (D79-01)

- Script: `C:/temp/v71-p79/79-keepawake.ps1`, sha256
  `7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87`.
- What it did: called kernel32 `SetThreadExecutionState` with flag `0x80000003` (ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
  every 50 s. The request is process-scoped. The script contains no `powercfg` (count 0). No power setting was changed.
  64.1-04 is the precedent.
- Process: background task `bysfplt0k`.
  - Started 2026-12-09T11:53:43-05:00 (first log line).
  - Stopped with TaskStop at 2026-12-09T14:48:26-05:00 (epoch 1796845706), after LASTEND pass-1.
- Log: 210 lines.
  - The first call returned 2147483648 (the prior state, ES_CONTINUOUS).
  - The 209 later calls returned 2147483651 (0x80000003).
  - The last timestamp was 2026-12-09T14:47:58.9004328-05:00.
- `KEEPAWAKE_STOPPED`: at epoch 1796845838, 132 s after the stop and just before the first commit (0f3c05ca69), the
  log still held 210 lines and the same last timestamp.

## Kernel-Power read (D79-02)

- Script: `C:/temp/v71-p79/79-kp-strict.ps1`. It was re-created byte for byte from the fenced block in 64-14-SUMMARY.md.
- sha256: `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5` (matched).
- Every shard window has exactly one `read ok events 0` line. No re-read was needed.

## Pass 1

- PASSSTART pass-1 1796835226
- NOCOMMIT pass-1 0
- LASTEND pass-1 1796845664
- Collect-only, whole tree: `EXIT=0`, `9997 tests collected in 16.50s`.
- Collect-only, per shard: 303, 1534, 1667, 1498, 1311, 3684. Each exit file reads `EXIT=0`.
- collect-check (`EXIT=0`):
  - `whole 9997 shards [303, 1534, 1667, 1498, 1311, 3684]`
  - `PROBLEMS 0`
- STATE.md guard: `STATE_EXIT=0` before every launch. No restore was needed.
- Pre-shard check: `PRECHECK_OK` before every shard.

### Outputs

All six outputs are counted. None is uncounted, and there were no re-runs.

| Output | Window (local) | .exit | Summary line | Seconds | KP | TimeoutExpired | sha256 |
|--------|----------------|-------|--------------|---------|----|----------------|--------|
| shard-1.txt | 12/09/2026 11:55:38 .. 12:04:44 | EXIT=0 | 303 passed in 545.67s (0:09:05) | 545.67 | read ok events 0 | 0 | 17dc7f111b3584391047b086bd905c84850fbca7089728e92464d00c0e2906f7 |
| shard-2.txt | 12/09/2026 12:05:18 .. 12:22:36 | EXIT=1 | 2 failed, 1532 passed in 1037.48s (0:17:17) | 1037.48 | read ok events 0 | 0 | be153dc94d5b608601a9b0ccc49ff86e37eb1857924b192df843fa489fd4c825 |
| shard-3.txt | 12/09/2026 12:22:50 .. 13:22:35 | EXIT=1 | 5 failed, 1662 passed in 3584.91s (0:59:44) | 3584.91 | read ok events 0 | 0 | 38c3a6a3db025c0e298880c2a58a61031a0844f9108a3609faf2453a5c2dde69 |
| shard-4.txt | 12/09/2026 13:22:51 .. 13:47:24 | EXIT=0 | 1498 passed in 1472.22s (0:24:32) | 1472.22 | read ok events 0 | 0 | 13a249b886526cf164d13cce1638f0449a07a1fbfef890405a159bffa0ecee87 |
| shard-5.txt | 12/09/2026 13:47:40 .. 14:03:04 | EXIT=1 | 3 failed, 1308 passed in 923.44s (0:15:23) | 923.44 | read ok events 0 | 0 | 79469cf0ddb8c1a76d4cd94d7043683a9054e42bff7ba59635c136958702aedf |
| shard-6.txt | 12/09/2026 14:03:18 .. 14:47:44 | EXIT=1 | 5 failed, 3678 passed, 1 skipped in 2663.63s (0:44:23) | 2663.63 | read ok events 0 | 0 | 5e96ba9d640ae646b02b4bd9c3f71c0305e990085e535eac9167207a861a8b12 |

JUnit sha256:

| Shard | sha256 |
|-------|--------|
| shard-1.xml | c1a1d652bc2629aec564ccac70c6176e2c6c1f7e6c46297eaddb135335a994da |
| shard-2.xml | 731f55039f89753d171783525a9e7b3453022ba862c34b834544e87dd4cd313f |
| shard-3.xml | 11e56067b4ff23a1607a0bf246fb745bae7abee88523c0a31349b14b2248c47c |
| shard-4.xml | 5590858087d1e035ffced62fa59de1496a8297a69096c6ad6fcfbab2c5667610 |
| shard-5.xml | e00e002b1ab48684a7b016168b724f2bff70b73c06af6716b6127c3249d31eba |
| shard-6.xml | 2a3c416a5a05aa2d45cb9d6b892ed44231789fd2396f91d8c526e7aef68adfe8 |

### Store legs (D79-03)

- The store-leg shard is shard-1. It is read from `git show FROZEN1:tests/suite_shards.json`.
- `STORELEG shard-1 3`. These three each read `PASSED` in shard-1.txt:
  - `test_the_real_render_matches_the_pinned_sha256`
  - `test_two_real_renders_are_byte_identical_and_every_check_is_clean`
  - `test_the_inputs_are_unchanged_by_the_render`

### Union check

The command was `suite_shard_tools.py union-check` over the six counted outputs. It returned `EXIT=1`. Its output
lines, verbatim:

```
failed set differs: unexpected ['tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible', 'tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set', 'tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set', 'tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path', 'tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing', 'tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs'] absent ['tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries', 'tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module']
whole 9997 runs [303, 1534, 1667, 1498, 1311, 3684] failed 15
PROBLEMS 1
```

- 79-PREREG.json `predictions` expected the `failed set differs:` line.
- The partition proof holds. `UNION_OTHER 0`: no overlap, gap, refused run, cut-off run or duplicate.
- The 15 reds and 1 skip are not judged here. 79-03 classifies them against the pre-registration.

sha256 of the check outputs:

| File | sha256 |
|------|--------|
| collect-whole.txt | 2054c46bcdf21065a0ed10ca40aab8a1086e982e0d6500e8135cf34787430744 |
| collect-check.txt | 2ba537717b65628534ceaac81b2f34cdc4021839a6be2a76949b7ec05a398270 |
| union-check.txt | fd394543f81079df2720a9cdec20a5a2d6a2f8b665ba27c8e4a4c2307163f368 |

## Pass decision

Every counted shard is under 3600 s. The largest is shard-3 at 3584.91 s, 15.09 s under the line. The Re-sharding rule
did not fire. There was no Part A, no FROZEN2 and no pass 2.

## Triggers and rulings

- D79-02: no shard reached 3600 s, and no output holds TimeoutExpired. There was no trigger.
- D79-03: the store legs read 3 PASSED. There was no trigger.
- D40-14: not applicable, because pass 2 did not run.
- Other STOP conditions (cut-off output, a collect or union partition problem, HEAD moving, an unrestorable STATE.md):
  none fired.
- Task 2: not triggered; not performed. No 79-RULINGS.md was created, and no approval is recorded.

## Observations

- `KP_EVENTS`: none.
- `KP_UNREAD`: none.
- `STATE_RESTORED`: none.
- Git Bash relaunches: none.
- Shard-3, at 3584.91 s, sits within 16 s of the 3600 s re-sharding line. 79-03's measured manifest should note how
  little headroom it has.

## Commands

`C:/temp/v71-p79/79-commands.txt` holds 13 lines: seven collect-only and six shards.

- 13 of 13 carry `-p tests.aa4_suite_netblock`.
- 0 carry a base-temp override.
- 0 do not run `./.venv/Scripts/python.exe -m pytest`.
