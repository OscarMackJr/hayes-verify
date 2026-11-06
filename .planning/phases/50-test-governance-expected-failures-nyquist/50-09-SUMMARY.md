---
phase: 50-test-governance-expected-failures-nyquist
plan: 09
subsystem: test-governance
tags: [gate, D50-15, HXF-02, HTST-01, HTST-02, HTST-03, HTST-04, HTST-05]
requires: [50-08]
provides: [the D50-15 gate evidence, 50-09-RUN-NODES.txt for 50-11]
affects: [50-10, 50-11]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-GATE-CHECK.py.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-GATE-RECORD.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-09-RUN-NODES.txt
  modified: []
decisions: []
metrics:
  duration: "about 1 h 15 min (gate run 3572.43 s)"
  completed: 2026-11-06
---

# Phase 50 Plan 09: the D50-15 gate Summary

The D50-15 gate ran once in the background and was not cut off. It ended `13 failed, 1970 passed in 3572.43s (0:59:32)` with 1983 collected. The failures are exactly the 13 kept ids, and the S13 pair failed by `subprocess.TimeoutExpired`. The gate was judged `GATE PASS`, `PROBLEMS 0` by a check with 10 negative and positive controls.

Written by an agent. It rules on nothing.

## Figures

| Figure | Value |
|---|---|
| `N0` | `268` |
| `P0` | `8c40e32f1b` |
| `G` (HEAD at the run) | `8c40e32f1b` (last code commit `eeb2c5a295`) |
| Run start / end (UTC) | `2026-11-06T22:18:14Z` / `2026-11-06T23:17:48Z` |
| Final line | `13 failed, 1970 passed in 3572.43s (0:59:32)` |
| Collected | `1983` (registered `1983`) |
| Seconds | `3572.43` |
| Processes before launch / after notice | `0` / `0` |
| Porcelain during run / before commit / after commit | `269` / `271` / `268` |
| Commit | `6cba95c0d3` |

## The 13 FAILED lines (verbatim)

```
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
```

## Check outputs

- `--self-test` before the launch: g1-g8 OK, `SELF-TEST 8/8`, `EXIT=0`.
- `--gate "$SP/g50.txt"`: the 13 `FAILED NODE` lines, `COLLECTED 1983`, `GATE PASS`,
  `PROBLEMS 0`, `EXIT=0`. This was run unpiped, and run again after the record mode was added,
  with the same result.
- Record mode (no argument): `PROBLEMS 0`, `EXIT=0`.
- `--self-test` after Task 2: g1-g8, m1 and m2 all OK, `SELF-TEST 10/10`, `EXIT=0`.
- S15: check `0 319 True`, record `0 165 True`, node list `0 1983 True`. The check's widest line is
  97 columns, with no tab and only ASCII.
- The Grep tool counts 13 `FAILED ` lines in `50-09-RUN-NODES.txt`.

## Acceptance

- (a)-(f) all hold. No kept id is PASSED. There is no `ERROR` line anywhere in the output.
- The four named nodes are each PASSED once: pins opening blob, crash-matrix enumeration label
  set, v61 expected ids, and the clock-suffix estimate line.
- Both S13 failure blocks end in `subprocess.TimeoutExpired: ... timed out after 180 seconds`,
  at 180.04 s and 180.11 s.
- Every group's PASSED + FAILED count equals the collected figure in addendum § D: 1416, 89, 42,
  50, 63, and 64/11/33/134/19/4/14/44.
- `git show --name-status --format= HEAD` shows exactly the three `A` lines.
  `git diff --quiet 8c40e32f1b HEAD -- src schemas tests scripts` gives `EXIT=0`. Porcelain is
  `268`. The baseline checks give `EXIT=0` and `0`. S7 holds: CLAUDE.md is `0555b210...3ee2` and
  both files show ` M`, unstaged.

## Figures that differed

- **Wall time.** 3572.43 s (0:59:32) is just under the "1 to 2.5 hours" quoted in addendum § D.
  That range was a scheduling quote, not a pass criterion or a registered result, so it is
  disclosed here and not treated as a stop. Agent reading, not a ruling.
- **FAILED line format.** The summary-section `FAILED` lines carry no ` - <reason>` suffix in
  this `-q -rA` output. The plan's "Both S13 FAILED lines show `TimeoutExpired`" is therefore
  confirmed from the FAILURES-section blocks (run-file lines 291 and 347), not from the summary
  lines. The registered cause, `subprocess.TimeoutExpired`, holds.

## Deviations from Plan

None in substance. The output file is named `g50.txt`, as the plan's registered command names it,
not with S2's `r50-09-` prefix. The command was used verbatim.

## Known Stubs

None.

## Self-Check: PASSED

- All three created files exist and were committed in `6cba95c0d3`.
- This SUMMARY is left uncommitted for the orchestrator.

Next: plan 50-10, EMS record #2.
