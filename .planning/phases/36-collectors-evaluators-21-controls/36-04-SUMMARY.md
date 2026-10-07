---
phase: 36-collectors-evaluators-21-controls
plan: 04
subsystem: testing
tags: [evaluators, presence-only, applicability-first, real-authority, red-ledger]
requires:
  - phase: 36-03
    provides: comparison-kind, sweep and collector tests
provides:
  - tests/test_demo3_control_evaluators.py (15 test functions, 59 cases)
affects: [36-05, 36-06, 36-07, 36-09, 36-10, 36-11]
key-files:
  created:
    - tests/test_demo3_control_evaluators.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
key-decisions:
  - "R36-E2 (478fb7cfc8): the 033 leg spies the comparison (forced MATCH then MISMATCH)"
metrics:
  commits: 3
  completed: 2026-10-07
---

# Phase 36 Plan 04: Per-control evaluator tests Summary

One test module proves the 21 evaluators per control: each compares (the spy records the control's own
kind and observed fact) or emits its recorded reason; presence alone never passes; a clean FIELD
mismatch is FAIL naming the read, the expected and the observed value; every unruled value has its own
reason; and under real EMS authority all 21 stop at applicability. No src edit.

## Commits

- `af34d7e1d3` test(36-04): `A` tests/test_demo3_control_evaluators.py (the first eight tests), `M`
  tests/suite_shards.json (one line, shard-3).
- `4a7cbf69be` test(36-04): `M` tests/test_demo3_control_evaluators.py (the seven Task 2 tests).
- `8b730a0b82` docs(36-04): the ledger alone, 93 added, 0 removed.

## The stop and R36-E2

The first executor stopped before writing anything. The plan expects control 033, driven with a
hypothetical criterion, to land in {HUMAN_REVIEW_REQUIRED, FAIL}; a read-only probe measured UNSUPPORTED
with `COMPARISON_NOT_COMPARABLE` on the clean and the mismatch case, because the 033 collector returns
`observed` None and the criteria contract gives 033 no required value ids. The probe also measured the
clean table, the 16 mismatch cases and the presence-only set exactly as the plan states them.

The developer ruled R36-E2, committed alone at `478fb7cfc8`; selected verbatim "Spy the comparison
(Recommended)". Its scope: only the 033 leg of `test_no_presence_only_control_emits_pass`. The leg as
committed: `_recorded_reason` rebound to never apply; the unforced result asserted UNSUPPORTED /
`COMPARISON_NOT_COMPARABLE`; `kinds.compare` rebound in memory to MATCH (asserted HUMAN_REVIEW_REQUIRED /
`PRESENCE_OBSERVED_HUMAN_REVIEW`), then to MISMATCH (asserted FAIL / `ARTIFACT_NOT_OBSERVED`); the
plan's subset assertion `<= {HUMAN_REVIEW_REQUIRED, FAIL}` and the absence of PASS are taken over the
six asked controls and those forced results. No other test spies the comparison for a forced verdict.

## Test runs (final summary lines)

- Task 1 slice with `tests/test_suite_shard_partition.py`: `63 passed in 1.60s`.
- `tests/test_demo3_control_evaluators.py`: `59 passed in 79.92s (0:01:19)`; 78.87s of it is the
  real-authority fixture reading the EMS pin through the git reader. `test_each_control_compares_or_emits_its_recorded_reason`
  collects 21 items.
- Six Phase 36 files, `tests/test_demo3_w1_reach.py`, `tests/test_suite_shard_partition.py`:
  `154 passed in 235.19s (0:03:55)`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 3.02s`.

AST count of the new file: 15 test functions (the plan's figure), named exactly as the plan lists them.

## Real-authority leg, as observed

Over the 21 real resolver records at the pin, stamped EMS_AUTHORITY: all 21 wrappers are UNSUPPORTED with
condition codes exactly `[EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]` (21 of 21, no other
code, no PASS, FAIL or HUMAN_REVIEW_REQUIRED), `applicability_source` EMS_AUTHORITY, zero calls to any
`evaluator_ems_ctrl_NNN`. The same records unstamped: 21 of 21 `APPLICABILITY_SOURCE_UNSTAMPED`.

## REDs (node ids; full text in the ledger)

1. `test_no_presence_only_control_emits_pass`: `_is_presence_only` disarmed for the six; PASS in the
   outcome set.
2. Same node, R36-E2: disarmed for 033 only with the comparison forced to MATCH; 033 emits PASS.
3. `test_an_unruled_value_emits_its_distinct_reason`: `_threshold_not_ruled` never applies; 010 reaches
   the comparison.
4. `test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed[EMS-CTRL-009]`:
   `_outcome_for_verdict` maps MISMATCH to PASS.
5. `test_an_unstamped_or_unknown_stamped_record_is_refused`: `_applicability_unstamped` never applies.
6. `test_real_ems_authority_refuses_every_control_at_applicability`: `_applicability_not_resolved`
   never applies; evaluators are called.
7. `test_every_evaluator_is_resolved_through_module_globals`: `_evaluator_answer` rebound to a frozen
   resolution; the marker is not observed.

All are in-memory rebinds through a scratchpad plugin. No repository file was disarmed, so nothing needed
a backup or restore; `git diff --quiet HEAD -- src` printed `EXIT=0` afterwards.

## Deviations from Plan

- The plan names the predicate `_not_resolved_applicable`; the module's is `_applicability_not_resolved`.
  That predicate was disarmed (RED 6). No behavioural difference.
- The plan's precedence "threshold > pattern > reading" cannot be driven end to end on real controls: no
  control requires a pattern together with a threshold or a reading, and an extra value id is
  `CRITERIA_MALFORMED`. The test drives threshold over reading on 013, 014 and 039, and asserts the
  chain order threshold < pattern < reading from `CRITERION_CODES`.
- Two assertions of mine in `test_evaluators_never_raise_on_hostile_input` were wrong for the 36-02
  contract and were corrected in the new file before its commit (a mislabelled bundle is refused by
  `evaluate_every_control`; a non-dict mapping entry is `CRITERIA_MALFORMED`). No expectation the plan
  states was changed.
- Commits follow the plan's order by writing the whole file once, committing the Task 1 slice of it
  (first eight tests), then restoring the full file from a scratchpad backup (sha256 equal) and
  committing it. The Task 1 REDs ran against the full file; their code is identical.
- Process slip: the two background waits used a polling loop in the foreground because the monitor tool
  was unavailable; each loop ended when pytest's summary line appeared.

## Threat Flags

None. The new file imports no `subprocess`, `socket` or `urllib`, writes nothing under `evidence/` or
`generated/`, and reaches the EMS repository only through `demo1a_git_reader` via the existing
`demo3_design_gate.real_applicability_records`. `git diff --quiet 660412b249 HEAD -- src` exits 0.

## Known Stubs

None.

## Self-Check: PASSED

Three commits exist; each name-status listed exactly its files; S5 printed `EXIT=0` and the conftest
check `0` after each commit; the porcelain count was 266 (N0) after each commit; no test process alive
at the end. This file is written last and left untracked.
