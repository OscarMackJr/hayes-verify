# Phase 65 -- DREG-01 baseline run record (plan 65-03, D65-08 step 3)

Orchestrator-run in the main session, six shards one at a time, each in the background, at the frozen commit below, with no repository edit and no commit between the first launch and the end of the last shard. The run is in the real working tree: the developer's modified and untracked paths were present throughout and were not touched. Outputs are in session scratch only, never in the repository. Git Bash would not start in this session (exit 5, add_item), so each shard was launched from PowerShell through `cmd /c` with raw byte redirection (`65-03-run.ps1`); the pytest command is the procedure's exactly, plus `--junitxml` into scratch. Before each shard a pre-check confirmed HEAD equal to F65, no other venv Python process, the porcelain count equal to the before-snapshot, `git diff --quiet` over pyproject.toml, src, schemas, contracts and .gitignore, no conftest file and no dangling .pytest-temp link. Each window was read for Kernel-Power 506/507 by the re-created `64-14-kp-strict.ps1` (sha256 44a09966...). Written by `65-03-records.py` from the scratch outputs and git.

**Run commit F65:** 8b725e0cc1ec47a6211a2d4605a6393338532cc3

**Run order:** shard-1 shard-2 shard-3 shard-4 shard-5 shard-6

**Collection check** (`65-03-collect-check.txt`):

```
whole 9395 shards [57, 1534, 1627, 1498, 1305, 3374]
PROBLEMS 0
```

## shard-1

- Start (UTC; local): 2026-11-26T18:36:58Z; 11/26/2026 13:36:58
- End (UTC; local): 2026-11-26T18:45:44Z; 11/26/2026 13:45:44
- pytest exit: 0
- Summary line: `57 passed in 526.29s (0:08:46)`
- pytest seconds: 526.29
- Kernel-Power read (65-03-kp-1.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## shard-2

- Start (UTC; local): 2026-11-26T18:47:12Z; 11/26/2026 13:47:12
- End (UTC; local): 2026-11-26T19:07:47Z; 11/26/2026 14:07:47
- pytest exit: 1
- Summary line: `2 failed, 1532 passed in 1234.35s (0:20:34)`
- pytest seconds: 1234.35
- Kernel-Power read (65-03-kp-2.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Red nodes (from the output's short test summary):
  - `FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
  - `FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## shard-3

- Start (UTC; local): 2026-11-26T19:08:39Z; 11/26/2026 14:08:39
- End (UTC; local): 2026-11-26T20:06:50Z; 11/26/2026 15:06:50
- pytest exit: 1
- Summary line: `7 failed, 1620 passed in 3490.48s (0:58:10)`
- pytest seconds: 3490.48
- Kernel-Power read (65-03-kp-3.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Red nodes (from the output's short test summary):
  - `FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
  - `FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
  - `FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
  - `FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
  - `FAILED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`
  - `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
  - `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## shard-4

- Start (UTC; local): 2026-11-26T20:07:14Z; 11/26/2026 15:07:14
- End (UTC; local): 2026-11-26T20:42:24Z; 11/26/2026 15:42:24
- pytest exit: 0
- Summary line: `1498 passed in 2109.19s (0:35:09)`
- pytest seconds: 2109.19
- Kernel-Power read (65-03-kp-4.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## shard-5

- Start (UTC; local): 2026-11-26T20:43:01Z; 11/26/2026 15:43:01
- End (UTC; local): 2026-11-26T21:08:34Z; 11/26/2026 16:08:34
- pytest exit: 1
- Summary line: `3 failed, 1302 passed in 1532.91s (0:25:32)`
- pytest seconds: 1532.91
- Kernel-Power read (65-03-kp-5.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Red nodes (from the output's short test summary):
  - `FAILED tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`
  - `FAILED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  - `FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## shard-6

- Start (UTC; local): 2026-11-26T21:08:49Z; 11/26/2026 16:08:49
- End (UTC; local): 2026-11-26T21:59:18Z; 11/26/2026 16:59:18
- pytest exit: 1
- Summary line: `3 failed, 3370 passed, 1 skipped in 3027.75s (0:50:27)`
- pytest seconds: 3027.75
- Kernel-Power read (65-03-kp-6.txt): `read ok events 0`; events 0
- TimeoutExpired: no
- Red nodes (from the output's short test summary):
  - `FAILED tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
  - `FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)

## Re-run completeness check

`65-03-rerun-check.py` over the scratch directory (exit 0):

```
SHARD3_SECONDS 3490.48
RERUN_OK
```
