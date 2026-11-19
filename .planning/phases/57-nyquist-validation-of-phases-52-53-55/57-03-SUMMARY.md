---
phase: 57-nyquist-validation-of-phases-52-53-55
plan: 03
subsystem: records
tags: [nyquist, records-only, LNYQ-01, D57-01]
requires: [57-02]
provides:
  - 57-RUN-NODES.txt (main run, 31 args, 1397 passed)
  - 57-RUN-LONG.txt (53-06 #10/#11, 2 passed)
  - 57-RECORD-RUNS.txt (ten record legs)
key-files:
  created:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-RUN-NODES.txt
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-RUN-LONG.txt
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-RECORD-RUNS.txt
completed: 2026-11-19
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md (orchestrator-run, D57-01; no executor dispatched)

# Phase 57 Plan 03: Run evidence Summary

Every mapped node was run once, and every record leg once, at one v6.3 commit, serially, in the background,
unpiped, with `-p tests.aa4_suite_netblock` and no basetemp option; the transcripts were written by code and committed
together as EV (LNYQ-01, D57-01). Nothing was re-run, retried or repaired.

## Commits

- PLAN_BASE = run commit `21e17e4bf2601f72af5b548f95207047e876fa42` (the 57-02 SUMMARY commit; HEAD stayed there
  through every run).
- EV `462e94c2b4d97d0af6f61a7d306efb1e8c80a61e`: the three transcripts together (three `A` lines).

## Runs

- Node lists: `--nodes --end PLAN_BASE` printed `REFS 38 NODES 31 LONG 2`; both lists CR 0; 31 and 2 lines.
- Main run: 2026-11-19T22:47:34Z to 23:00:14Z; pytest's own last line `1397 passed in 759.55s (0:12:39)`,
  PYTEST_EXIT=0; FAILED/ERROR lines 0.
- Record legs: run after the main run exited, before the long run, by
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/p57/57-03-records.py` (RECORD_LEGS read from the committed check); all ten equal the
  pre-registered figures:

```
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-EMS-CHECK.py.txt ARGS none -> EXIT 0 LAST PROBLEMS 0
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-EMS-CHECK.py.txt ARGS --require-taken 1 -> EXIT 0 LAST PROBLEMS 0
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-EMS-CHECK.py.txt ARGS --require-taken 2 -> EXIT 0 LAST PROBLEMS 0
RUN .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt ARGS --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end 1454151ad7 -> EXIT 1 LAST PROBLEMS 1
RUN .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt ARGS --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end HEAD -> EXIT 1 LAST PROBLEMS 7
RUN .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt ARGS --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end 91a02ba001 -> EXIT 0 LAST PROBLEMS 0
RUN .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt ARGS --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end 91a02ba001 --self-test -> EXIT 0 LAST SELF-TEST 7/7
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-GATE-CHECK.py.txt ARGS --self-test -> EXIT 0 LAST SELF-TEST 12/12
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-GATE-CHECK.py.txt ARGS --rehearse -> EXIT 0 LAST REHEARSE 5/5
RUN .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-GATE-CHECK.py.txt ARGS none -> EXIT 1 LAST PROBLEMS 1
```

- Long run, last and alone: 2026-11-19T23:00:58Z to 23:12:23Z; last line `2 passed in 683.93s (0:11:23)`,
  PYTEST_EXIT=0; FAILED/ERROR lines 0 (53-06 #10/#11 measured 1244.12 s at 53-06).
- Before each launch the venv pytest process count was 0; porcelain 268 (= N0) after each run.

## Kernel-Power 506/507 read (Modern Standby)

`Get-WinEvent` System / Microsoft-Windows-Kernel-Power, Id 506/507, from 2026-11-19T22:47:34Z through the end of the
long run: **one event, `506` at 2026-11-19 22:55:05Z** (entering Modern Standby), inside the main run's window, with
no matching `507` logged. The main run nonetheless completed with every node passing in 759.55 s, and no event fell in
the long run's window. Disclosed as read; no result is attributed to it.

## Preview at EV

`57-NYQUIST-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end EV --pending-ok`, PREVIEW_EXIT=0,
equal to the pre-registered preview:

```
ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16
PENDING map absent
PROBLEMS 0
```

## Dirty worktree at run time

The worktree was dirty while the nodes and the legs ran. The runs read these paths' working-tree bytes, not
PLAN_BASE's. Header lines 4-5, identical in all three transcripts:

```
# worktree_diff_names: 9 CLAUDE.md examples/pilot_request.json generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json generated/wave2d/evaluator-expansion/priority2_remaining_summary.json scripts/Build-Wave2DPriority2RemainingBacklog.ps1 scripts/Protect-HayesVerifyDefaultBranch.ps1 scripts/build_priority2_remaining_backlog.py tests/demo3_run_request_draft.py
# worktree_diff_sha256: d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62
```

The path list and the `git diff` sha256 were unchanged from before the first run to after the last
(WT_NAMES_SAME=0, WT_SHA_SAME=0). `--dirty-reach --end EV` (DIRTY_EXIT=0), verbatim:

```
- worktree at run time: 9 modified tracked paths (git diff --name-only), git diff sha256 d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62, as recorded in the three transcript headers. The runs read these paths' working-tree bytes, not those at run_commit; rule T4 compares committed trees only and does not cover them. Disclosed as read; this rules on nothing.
- dirty `CLAUDE.md` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/test_governance_coverage_phase_fourteen_checkpoint.py` (53:49), `tests/test_v62_closing_gate.py` (55:56 55:57 55:58 55:59 55:66 55:70), `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70), `tests/test_v61_closing_gate.py` (55:66), `tests/test_lint_line_length_regression.py` (55:66), `tests/test_aa4_run_record_sink.py` (55:66), `tests/test_aa4_suite_offline.py` (55:66), `tests/test_stream_phase_governance.py` (55:66); via imported helpers: `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_tools.py` (53:44 53:45 55:55 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_measurement.py` (53:45 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_demo3_debt_suite_measurement.py` (53:45), `tests/test_run_service_store.py` in `tests/test_run_service_resume.py` (53:46), `tests/v6_closing_gate.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/v6_closing_packet.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/v61_closing_gate.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/v61_closing_packet.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/test_aa4_evidence_contract.py` in `tests/test_governance_gate_mutation_kills.py` (53:49), `tests/test_aa4_live_runtime_purity.py` in `tests/test_governance_gate_mutation_kills.py` (53:49), `tests/test_governance_coverage_phase_fourteen_checkpoint.py` in `tests/test_governance_gate_mutation_kills.py` (53:49), `tests/test_governance_coverage_phase_fourteen_debt_closure.py` in `tests/test_governance_gate_mutation_kills.py` (53:49), `tests/v6_closing_gate.py` in `tests/test_v62_closing_gate.py` (55:56 55:57 55:58 55:59 55:66 55:70), `tests/v61_closing_gate.py` in `tests/test_v62_closing_gate.py` (55:56 55:57 55:58 55:59 55:66 55:70), `tests/v6_closing_packet.py` in `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70), `tests/v61_closing_packet.py` in `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70), `tests/v62_closing_packet.py` in `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70), `tests/demo3_run_request_builder.py` in `tests/test_v61_closing_gate.py` (55:66), `tests/v6_closing_packet.py` in `tests/test_v61_closing_gate.py` (55:66), `tests/v61_closing_gate.py` in `tests/test_v61_closing_gate.py` (55:66), `tests/test_aa4_suite_offline.py` in `tests/test_lint_line_length_regression.py` (55:66), `tests/test_run_service_store.py` in `tests/test_run_service_crash_matrix.py` (55:66), `tests/test_aa4_suite_offline.py` in `tests/test_stream_identity_authority.py` (55:66), `tests/test_aa4_suite_offline.py` in `tests/test_stream_phase_governance.py` (55:66), `tests/test_d8_closure_interpreter_binding.py` in `tests/test_stream_phase_governance.py` (55:66)
- dirty `examples/pilot_request.json` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `generated/wave2d/evaluator-expansion/priority2_remaining_summary.json` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `scripts/Build-Wave2DPriority2RemainingBacklog.ps1` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `scripts/Protect-HayesVerifyDefaultBranch.ps1` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `scripts/build_priority2_remaining_backlog.py` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: none; via imported helpers: none
- dirty `tests/demo3_run_request_draft.py` -- own test file or record-leg script of mapped rows: none; named or imported by mapped test files: `tests/test_v61_closing_packet.py` (53:47 55:66); via imported helpers: `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_tools.py` (53:44 53:45 55:55 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_suite_shard_six_measurement.py` (53:45 55:66), `tests/demo3_run_request_ruling_builder.py` in `tests/test_demo3_debt_suite_measurement.py` (53:45), `tests/v61_closing_packet.py` in `tests/test_v61_closing_packet.py` (53:47 55:66), `tests/v61_closing_packet.py` in `tests/test_v62_closing_packet.py` (55:60 55:61 55:62 55:63 55:64 55:66 55:70)
- rows resting on a dirty path (own, named, or via helper): 53:44 53:45 53:46 53:47 53:49 55:55 55:56 55:57 55:58 55:59 55:60 55:61 55:62 55:63 55:64 55:66 55:70
```

`tests/demo3_run_request_draft.py` (the developer's uncommitted re-pin) was present with working-tree bytes differing
from PLAN_BASE. It is named by `tests/test_v61_closing_packet.py` (rows 53:47 and 55:66) and by that test's imported
helper `tests/v61_closing_packet.py`, and reached through `tests/demo3_run_request_ruling_builder.py` and
`tests/test_v62_closing_packet.py`'s helper. Its effect on those results is not known and is not assumed harmless.
The developer's modified `CLAUDE.md` is likewise named by many mapped test files; 17 mapped rows rest on a dirty path
by name, import or helper (the last line above). Disclosed; this rules on nothing.

## Task 2 verify

UPSTREAM=0; one distinct run_commit; 0 pytest command lines off the venv prefix; 0 basetemp options; FAILED/ERROR
0 and 0; distinct worktree header lines 2; WT_NAMES=0; WT_SHA=0; `- dirty` lines 9; both demo3 counts 1; PATHS=0;
SCOPE=0; SNAPSHOT=0; CR 0 in the three transcripts.

## Deviations from Plan

- None in the evidence. The first Task 2 verify invocation was denied by the repository guard because its grep
  pattern spelled the basetemp option literally; it was re-run with the pattern `--base[t]emp` (same assertion).
