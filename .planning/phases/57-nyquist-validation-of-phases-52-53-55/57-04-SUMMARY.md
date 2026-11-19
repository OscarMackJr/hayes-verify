---
phase: 57-nyquist-validation-of-phases-52-53-55
plan: 04
requirements: [LNYQ-01]
completed: 2026-11-19
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

# Phase 57 Plan 04: Nyquist map written by code Summary

57-NYQUIST-MAP.md was written by `57-NYQUIST-CHECK.py.txt --map` against EV 462e94c2b4 and committed alone as C_map.

- PLAN_BASE: fb9d35177a9feeb1c17bf744770557f0027caa7c
- C_map: 040a136beb356f287dc3f36e878822899a700885 (one `A` line, the map)
- N0: porcelain 268, tracked-modified 9; after: porcelain 268, SNAPSHOT=0

## Totals (map)

ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16

## Checks at C_map (verbatim)

Default check (`--base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end C_map`), CHECK_EXIT=0, no PENDING line:

```
ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16
PROBLEMS 0
```

Self-test: SELF_EXIT=0, last line `SELF-TEST 16/16`.

Other figures: CR 0; totals line count 1; 37 Rows lines; `## Gaps (16)` count 1; gap keys in order
`53:48 53:50 53:51 53:52 53:54 53:55 53:80 55:66 55:67 55:68 55:69 55:70 55:72 55:93 55:94 55:95`; 7 repaired-file notes;
carry phrase 0; worktree line 1; rows-resting line 1; DIRTY_COUNT=0; demo3 counts 1 and 1; UPSTREAM_UNCHANGED=0; PATHS=0;
SCOPE=0; SNAPSHOT=0.

## Gaps (16)

- 53-VALIDATION.md:48 -- red-observation (D57-02 names the RED observation in 53-05-01): the FAILED_LINES / NEW_TEST_RED_MESSAGE step over the #8 node and the new pin node was observed once against the pre-fix tests and no test at HEAD can re-observe it; the GREEN side is settled by row 53-VALIDATION.md:49, whose file-level runs of tests/test_governance_coverage_phase_fourteen_checkpoint.py and tests/test_governance_gate_mutation_kills.py hold test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries and test_the_fenced_example_pin_is_exact_and_a_hidden_heading_is_still_caught
- 53-VALIDATION.md:50 -- one-time-state (agent reading of D57-02, research A3): the cell's grep -c of the NOT PERFORMED -- awaiting line in 53-EMS-RECORD.md was to print 2 before the EMS Records were taken; both records have since been performed, so the stated state cannot recur and no test or record check at HEAD settles it
- 53-VALIDATION.md:51 -- ems-record (D57-02 names the EMS Records): EMS Record 1 is the developer's own ! output on the sibling EMS tree, which no agent may run; the cell's grep count is a shape check of that record and the run itself cannot be repeated
- 53-VALIDATION.md:52 -- timed-build (D57-02 names the timed build sample): 53-BUILD-TIMING.py.txt timed one build (BUILD seconds=517.50) that reads the sibling EMS identity; it is not re-run in v6.3 and its sample cannot be repeated
- 53-VALIDATION.md:54 -- shard-run (D57-02 names the shard-3 run): the orchestrator's shard-3 run over shards[2] (4 failed, 1188 passed in 2000.29s, recorded for 53-XF-CHECK X6) is a governed procedure run, excluded in v6.3 by Q2 and Q4, and cannot be repeated here
- 53-VALIDATION.md:55 -- ems-record (D57-02 names the EMS Records): EMS Record 2 is the developer's own ! output; the two records differ and were ruled (Disclose and continue at 37d86385cf; EMS53 Accept the outcome as recorded at R 1ec1ad6674); the comparison of a developer-run record cannot be repeated by an agent
- 53-VALIDATION.md:80 -- manual-only (R57-02): EMS Record 1 and Record 2 (SC4) are the developer's own ! runs on the sibling EMS tree; the same events as rows 53-VALIDATION.md:51 and 53-VALIDATION.md:55, asked separately because a ruling covers only the row its question names
- 55-VALIDATION.md:66 -- mixed remainder (R57-03; agent reading of D57-02, research A5): the pre-registration before F and the collect-check PROBLEMS 0 over the scratch collects taken at that commit cannot be repeated, because the ordering before F cannot recur; the B1-B6 battery files are settled by their file-level runs in 57-RUN-NODES.txt (the 26 files named in this row of the map; tests/test_v62_closing_packet.py as repaired by 7475a20f81)
- 55-VALIDATION.md:67 -- ems-record (D57-02 names the EMS Records): Phase 55 EMS Record 1 is the developer's own ! output; 55-EMS-CHECK.py.txt --require-taken 1 exits 0 with last line PROBLEMS 0 in 57-RECORD-RUNS.txt, but that checks the record, not the run, which cannot be repeated
- 55-VALIDATION.md:68 -- governed-run (D57-02 names the governed six-shard run): the inline SHARD RUN CHECK reads the governed six-shard run at the frozen commit F 1d72f59bc3, which is not re-run in v6.3 (Q2, Q4) and is not per-node evidence (D57-01)
- 55-VALIDATION.md:69 -- ems-record (D57-02 names the EMS Records): Phase 55 EMS Record 2 is the developer's own ! output; 55-EMS-CHECK.py.txt --require-taken 2 exits 0 with last line PROBLEMS 0 in 57-RECORD-RUNS.txt, but the run cannot be repeated
- 55-VALIDATION.md:70 -- mixed remainder (R57-03): the union-check --expected v62 leg reads the six governed-run outputs at F, which are not repeatable (D57-02 names the governed six-shard run); the 47 passed leg is settled by the file-level runs of tests/test_v62_closing_gate.py and tests/test_v62_closing_packet.py in 57-RUN-NODES.txt, the latter as repaired by 7475a20f81 after this row's REC run printed 1 failed, 46 passed; the gate check PROBLEMS 40 was the state at REC and the default now prints PROBLEMS 1 under the post-REC ruling (55-POSTREC-RULING.md), recorded as measured (R57-01)
- 55-VALIDATION.md:72 -- mixed remainder (R57-03): the gate ruling at R 1ec1ad6674 (55-CHECKPOINT-CLOSING-GATE.md) is the developer's ruling and cannot be repeated (D57-02 names the gate ruling at R); the git leg git diff --quiet 1e84ed5e89 EV -- CLAUDE.md is settled at EV
- 55-VALIDATION.md:93 -- manual-only (R57-02): Phase 55 EMS Records 1 and 2 (KGATE-02, D55-06) are the developer's own ! runs; the same events as rows 55-VALIDATION.md:67 and 55-VALIDATION.md:69, asked separately because a ruling covers only the row its question names
- 55-VALIDATION.md:94 -- manual-only (R57-02): the closing-gate ruling (KGATE-03, KROUTE-01, SC5) is the developer's ruling at R 1ec1ad6674; the same event as the remainder of row 55-VALIDATION.md:72, asked separately because a ruling covers only the row its question names
- 55-VALIDATION.md:95 -- manual-only (R57-02): the governed six-shard run (KGATE-02, SC4) at F 1d72f59bc3 is not re-run in v6.3 (Q2, Q4); the same event as row 55-VALIDATION.md:68, asked separately because a ruling covers only the row its question names

## Disclosures (worktree lines)

- worktree at run time: 9 modified tracked paths (git diff --name-only), git diff sha256 d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62, as recorded in the three transcript headers. The runs read these paths' working-tree bytes, not those at run_commit; rule T4 compares committed trees only and does not cover them. Disclosed as read; this rules on nothing.

The nine dirty paths: `CLAUDE.md`, `examples/pilot_request.json`,
`generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json`,
`generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json`,
`generated/wave2d/evaluator-expansion/priority2_remaining_summary.json`,
`scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1`,
`scripts/build_priority2_remaining_backlog.py`, `tests/demo3_run_request_draft.py`. Only `CLAUDE.md` and
`tests/demo3_run_request_draft.py` are reached by mapped rows; the other seven report none for every leg.

- dirty `tests/demo3_run_request_draft.py` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: `tests/test_v61_closing_packet.py` (53:47 55:66); via imported helpers: `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_tools.py` (53:44 53:45 55:55 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_measurement.py` (53:45 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_demo3_debt_suite_measurement.py` (53:45), `tests/v61_closing_packet.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/v61_closing_packet.py` in `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70)
- rows resting on a dirty path (own, named, or via helper): 53:44 53:45 53:46 53:47 53:49 55:55 55:56 55:57 55:58 55:59 55:60 55:61 55:62 55:63 55:64 55:66 55:70

## Deviations from Plan

None. Every pre-registered figure matched; nothing was edited, repaired or amended. No pytest was run.

## Self-Check: PASSED

C_map 040a136beb exists; the map file exists at the plan path.
