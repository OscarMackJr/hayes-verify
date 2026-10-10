---
phase: 37-fixture-end-to-end-package
plan: 08
subsystem: demo3-fixture-run-comparison
tags: [comparison, pre-registration, two-counts, closed-schema]
requires: [37-07]
provides: [docs/demo3/FIXTURE_RUN_COMPARISON.json, docs/demo3/FIXTURE_RUN_COMPARISON.schema.json, docs/demo3/FIXTURE_RUN_COMPARISON.md]
affects: [38]
key-files:
  created:
    - tests/demo3_fixture_run_comparison_builder.py
    - docs/demo3/FIXTURE_RUN_COMPARISON.json
    - docs/demo3/FIXTURE_RUN_COMPARISON.schema.json
    - docs/demo3/FIXTURE_RUN_COMPARISON.md
    - tests/test_demo3_fixture_run_comparison.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 08: Fixture-Run Comparison Summary

The observed two-count matrix, read from the two sealed goldens only, set beside both
pre-registrations in a committed, builder-written, closed-schema record with a rendered view.
No halt: the observed rows equal the orchestrator's registered table and nothing differs from the
post-criteria record.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | fde2c19051 | tests/demo3_fixture_run_comparison_builder.py; docs/demo3/FIXTURE_RUN_COMPARISON.json, .schema.json, .md; 37-RED-OBSERVATIONS.md |
| 2 | 31548a9414 | tests/test_demo3_fixture_run_comparison.py (new); tests/demo3_fixture_run_comparison_builder.py (one line); tests/suite_shards.json (+1 line); 37-RED-OBSERVATIONS.md |

## Frozen files (rule P4), sha256 and bytes

| File | sha256 | bytes |
|------|--------|-------|
| docs/demo3/FIXTURE_RUN_COMPARISON.json | 63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf | 25490 |
| docs/demo3/FIXTURE_RUN_COMPARISON.schema.json | 040a0318f4028880e14575d6a6a6136ec4af00e5b7b1089ddfb7e211a6e2db62 | 38100 |
| docs/demo3/FIXTURE_RUN_COMPARISON.md | 20a3ba11ec5c617ad115a7599e2b9162689ccf7fd70104328113bddb0ad4080a | 10702 |

## The four count pairs as recorded

| count | expected from | expected | observed | mark |
|-------|---------------|----------|----------|------|
| fixture_evaluable | phase_34_counts | 0 | 16 | DIFFER |
| fixture_evaluable | post_criteria_counts | 16 | 16 | AGREE |
| live_reachable | phase_34_counts | 0 | 0 | AGREE |
| live_reachable | post_criteria_counts | 0 | 0 | AGREE |

`differ_marks`: `against_phase_34` 18 (17 control cells plus the one count pair),
`against_post_criteria` 0.

## Comparison with the registered figures (printed before the record was written)

- Observed counts 0 of 21 (live_reachable) and 16 of 21 (fixture_evaluable): as registered.
- Post-criteria record: 0 DIFFER; both count pairs agree; 21 of 21 controls agree on both states;
  the five not-evaluable reasons are 033 CTRL_033_UNSUPPORTED_BY_DESIGN_RULED, 030 and 052
  OWNER_ISSUED_RECORD_ONLY, 062 SHAPE_UNKNOWN, 075 EMS_ISSUED_RECORD_ONLY; the 21 not-reachable
  reasons are EMS_NOT_APPLICABLE_RULE_ABSENT: as registered.
- Phase 34 record: live_reachable agrees for all 21; fixture_evaluable is 0 expected against 16
  observed. By the plan's mark rule (a cell is `AGREE` exactly when value and reason are both
  equal) the cell total is 17 DIFFER, the second of the two readings: 16 controls differ on state,
  and control 033 differs on reason (Phase 34 gives CRITERION_NOT_DEVELOPER_RULED, the observed
  result CTRL_033_UNSUPPORTED_BY_DESIGN_RULED), while 030, 052, 062 and 075 agree on state and
  reason. The rule was followed as defined; it was not chosen to reach the figure.

## Mismatch run (D37-04)

Reported beside the comparison, not in either count. Corpus sha256
e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f, document sha256
28d2da503428f01c7ca4b521e632983f4a907d55c4448321faf8ece79be43038; failing controls EMS-CTRL-009
FIELD_VALUE_MISMATCH, EMS-CTRL-013 FIELD_VALUE_MISMATCH, EMS-CTRL-042 ARTIFACT_NOT_OBSERVED.

## Limitations (R37-P4), codes verbatim

1. REAL_REPLY_SHAPES_UNVERIFIED_079_013
2. SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075
3. FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM
4. CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042

## Deviations from Plan

1. **[Rule 1 - Bug, P4 repair clause] `wording_problems` missed a score-named key joined by
   underscores.** Found while writing `test_the_record_carries_no_score_or_compliance_wording`:
   `\b` treats `_` as a word character, so `overall_score` was not reported. Fix: search each piece
   with underscores replaced by spaces (one line in the tests-side builder, committed in Task 2).
   It changes no byte of the three frozen files (rebuild tests green). Failing node ids with the
   repair hand-reverted: the wording test and its load-bearing leg; recorded in the ledger.
2. **[Rule 2 - added test] a sixteenth test, `test_a_post_criteria_difference_halts_before_any_write`**,
   beyond the plan's fifteen named tests, because the dispatch requires the D37-14 halt to be shown
   to halt and to write nothing. The builder's `write_outputs` carries the halt
   (`PostCriteriaDifferenceError`, predicate `post_criteria_difference`) and validates the record
   against its schema before writing.
3. **[test sensitivity] `test_the_record_names_the_commands_that_produced_the_goldens`** first
   passed under a disarmed builder; it now also compares a fresh build's `commands` to the literal
   texts, and the disarm then failed it (ledger, M10).

## RED/GREEN (actually observed failing runs, 37-RED-OBSERVATIONS.md `## 37-08 Task 2`)

Disarms made on disk in the new builder or new test file (runner restored both, sha256 equal) and
in-memory plants; no frozen artifact touched.
- mark function: M1 -> marking leg, fresh build, planted difference (3 failed).
- fixture rule: M2; live rule: M3 (reason-rule, matrix, fresh build).
- halt: M4 -> `test_a_post_criteria_difference_halts_before_any_write` (DID NOT RAISE).
- wording sweep: R0 (repair reverted) and M5 -> wording test and its leg (2 failed each).
- limitation codes: M6; const statement: M13; commands: M10; bound digests: M11, T1, T5.
- count pairs and marks recomputation: T2, T3; post-criteria target: T4; mismatch not counted: M9,
  M17; derivation reads only the goldens: M12; view equals render and two figures: M8; closed
  schema: M7 plus in-memory plants (all 230 object levels accept an undeclared key when opened;
  name shape, discovery id, unconstrained string, five or reordered limitations, widened mark enum
  each accepted or reported by the planted copy).
- GREEN: 16 passed in 1.88s (file alone); 67 passed in 930.45s (file with layer hygiene, w1 reach,
  both expected-counts files, shard partition); after commit 34 passed in 104.33s (line-length
  regression, goldens, layer hygiene, shard partition).

## Known Stubs

None.

## Threat Flags

None. No new network, auth, file-access or trust-boundary surface; every test write is under
`tmp_path`. Threat rows T-37-71..T-37-80 are enforced by the named tests above; T-37-81 and
T-37-82 are accepted as the plan states (the orchestrator audits the record against its own
figures; real reply shapes are limitation 1).

## For Phase 38

- Record: `docs/demo3/FIXTURE_RUN_COMPARISON.json` (schema and view beside it), carried unchanged.
- Goldens it binds: package `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`;
  test-only artifact `a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf`; plus the
  Phase 34 counts `ae2c49c0...f46e` and post-criteria counts `8c42d504...3229`.
- Limitation codes: REAL_REPLY_SHAPES_UNVERIFIED_079_013,
  SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075,
  FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM, CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042.

## Self-Check: PASSED

- Files exist: builder, test file, the three comparison files, ledger section `## 37-08 Task 2`.
- Commits fde2c19051 and 31548a9414 present on the branch.
- Final porcelain count 266 before this SUMMARY (267 with it); HEAD 31548a9414; no interpreter left
  running; P5 readings `EXIT=0`, `0`, `EVIDENCE_UNCHANGED 28 a87635ac...78ba`, E0 1, G0 3.
- STATE.md, ROADMAP.md, REQUIREMENTS.md untouched; no src file created or edited
  (`git diff --quiet HEAD~1 HEAD -- docs src` EXIT=0 for Task 2).
