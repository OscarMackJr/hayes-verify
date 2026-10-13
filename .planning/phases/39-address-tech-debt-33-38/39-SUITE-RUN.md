# Phase 39 phase-close suite run

Run by the orchestrator as three serial shards per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, each launched as a harness background run with
output redirected to the session scratchpad and judged from the run's own final summary line. One
test process at a time. Tree: `d0667e2278268d5721d66490372c3da5a63e0a42` for the collection check
and all three shards. No repository file was edited and no commit was made between the launch of
shard 1 and the end of shard 3.

Shard 1 was launched at 2026-10-13T02:36Z (2026-10-12 22:37 local); shard 3 ended at
2026-10-13T07:15Z (03:15 local). The measurement date used is 2026-10-13.

## Pre-flight

- Process count 0; porcelain count 265 (N0); `git diff --quiet -- pyproject.toml src schemas
  contracts .gitignore` exit 0; no `conftest.py` or `tests/__init__.py`; nothing staged.
- `.pytest-temp` walked before shard 1 and after each shard: 0 dangling links.
- Collection check at `d0667e2278`: whole tree 7141, shards 2138, 2214 and 2789, `PROBLEMS 0`.
  An earlier collection check at `79852a201d`, before the round-4 fix commits, read 7136 and
  2138, 2214, 2784; it is superseded.

## Results

| Shard | Files | Final summary line |
|---|---|---|
| 1 | 69 | `5 failed, 2133 passed in 5959.28s (1:39:19)` |
| 2 | 86 | `2 failed, 2211 passed, 1 skipped in 5070.82s (1:24:30)` |
| 3 | 85 | `4 failed, 2785 passed in 5269.63s (1:27:49)` |

Totals: 11 failed, 7129 passed, 1 skipped = 7141, equal to the collected count.

sha256 of the three output files, in order:
`2e6fa8f38c46c6b23336b22bd7e485b4750a8a16aab2346cc2f677d23057dab1`,
`8f0ca260903377682d23f9a643ec0c98f83fd27f9ab1d4d3ae75f6a72297dc00`,
`22bd40b570e53989e570c370747f126d1d90e78c5156c646528a7236ae438ed1`.

Against Phase 38's phase-close run (`38-SUITE-RUN.md`: 5/2133/0, 2/2208/1, 4/2539/0): shard 1 has
the same counts; shard 2 has the same two failures and 3 more passed tests; shard 3 has the same
four failures and 246 more passed tests, which is the Phase 39 test set (eight new test files, all
assigned to shard 3).

Phase 39 test files, PASSED lines read from the shard 3 output: `test_demo3_debt_seam_and_schema`
10, `test_demo3_debt_closure_allowlist` 28, `test_demo3_debt_reader_callers` 15,
`test_demo3_debt_security_rows` 18, `test_demo3_debt_checkout_independence` 18,
`test_demo3_debt_pins` 15, `test_demo3_debt_records` 39, `test_demo3_debt_checkpoint` 103.
Sum 246. No `tests/test_demo3_*` id failed in any shard.

## Seconds against the two limits

Every shard is under the 7200 second in-session limit. Every shard is over the 3600 second
re-sharding threshold: shard 1 by 2359.28 s, shard 2 by 1470.82 s, shard 3 by 1669.63 s.
Re-sharding is a developer decision and is not settled here (CARRIED_RESHARD, "Let stand", at
GATE-02). The manifest's recorded seconds stay the Phase 33 figures (2375.44, 2321.62, 2423.84).

Each shard is slower than at the Phase 38 close (5186.14, 4663.40, 4710.80): by 773.14 s,
407.42 s and 558.83 s. Shard 1 gained no test and shard 2 gained three, so the slowdown of those
two is not explained by added tests. No cause was measured.

## The DEMO-0 pass

A standalone `tests/test_demo0_*.py` pass was NOT repeated for this close. The same 31 files ran
inside the three shards: 1117 PASSED lines and 2 FAILED lines, the same figures as Phase 38's
standalone pass (`2 failed, 1117 passed`). This is an orchestrator decision, not a developer
ruling: Phase 39 changed no file under `src/` and no `tests/test_demo0_*` file.

## Failed ids, by id

Compared by script against the nine `KNOWN_FAILED_IDS` of `scripts/suite_shard_tools.py`: all nine
failed, and two further ids failed, which are the two S13 timeouts. The eleven equal the eleven of
`38-SUITE-RUN.md`. Nothing failed that is not listed; nothing listed passed.

The nine long-known failures, all present, none new:

- `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
- `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
- `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`

The two S13 DEMO-0 timeouts, both `subprocess.TimeoutExpired` in the shard 3 output:

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

## Disclosures

- The first launch of shard 2 did not start: the shell itself exited with a start-up error before
  any test process existed, and no output file was created. The same command was launched again
  and is the shard 2 result above. It was not a cut-off run.
- After each shard: process count 0, porcelain count 265, HEAD unchanged, STATE.md unchanged
  against HEAD, and the same seven pre-existing modified tracked paths. The mutation-harness test
  failed in shard 2 as it has at every close; no tracked module was left changed.
- The collection check and the shards were run at the same commit.
- This file is written by hand after shard 3. Plan 39-12 builds the committed measurement record
  from the three output files by code and does not take its figures from this file.
