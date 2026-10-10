# Phase 37 — orchestrator pre-registration of the expected observed rows

Measured by the execute-phase orchestrator on 2026-10-09 at HEAD `8eda3d8478`, after plan 37-01
returned and before any Phase 37 file existed (no fixture directory, no entry module, no schema).
It is an expectation, stated before the run and never a target (CONTEXT § Specific Ideas, D37-14).
It is not a developer ruling and it rules on nothing. A later observed figure that differs from it
is a D37-14 / P14 stop for the developer; nothing is adjusted to make figures agree.

## How it was measured

A read-only scratch script outside the repository, run once with `./.venv/Scripts/python.exe`
(package path printed: this repository's `src/hayes_verify`). It used only Phase 36 code:
`demo3_fixture_content.build_case`, `demo3_control_collectors.collect_every_control`,
`demo3_control_evaluators.evaluate_every_control`, the ruled criteria through
`demo3_criteria_builder.load_ruled_criteria`, and real applicability through
`demo3_design_gate.real_applicability_records` stamped by
`demo3_applicability_seam.ems_authority_records`. The clean content was the Phase 36 clean content
with two overrides, as R37-P4 selects: slot `S013_RULESETS` tag include `refs/tags/*`, and slot
`S042_WORKFLOW_BLOB` with a step running `checkov`. No Phase 37 code took part, so an executor's
later figure is checked against an independent one.

Inputs (sha256): `EXPECTED_COUNTS.json` `ae2c49c0...f46e`, `EXPECTED_COUNTS_POST_CRITERIA.json`
`8c42d504...3229`, `CRITERIA_RULING_RECORD.json` `91659fae...22b6` (the full values are the six
digests quoted in `37-01-SUMMARY.md`).

## Expected package rows (real EMS authority)

Real applicability: 21 records, code set `['EMS_NOT_APPLICABLE_RULE_ABSENT']`.
All 21 results: outcome `UNSUPPORTED`, condition codes
`EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT`, source `EMS_AUTHORITY`, 0 evidence
citations. `live_reachable` 0 of 21.

## Expected seam rows (clean content at the ruled values)

Outcomes: 10 `PASS`, 6 `HUMAN_REVIEW_REQUIRED`, 0 `FAIL`, 5 `UNSUPPORTED`. `fixture_evaluable` 16.
Every row's source is `TEST_ONLY_SEAM`.

| Control | Outcome | Condition code | Evidence citations |
|---------|---------|----------------|--------------------|
| EMS-CTRL-009 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-010 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-011 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 2 |
| EMS-CTRL-012 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-013 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-014 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-015 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-017 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 1 |
| EMS-CTRL-018 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-019 | PASS | CRITERION_MATCHED | 1 |
| EMS-CTRL-020 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 1 |
| EMS-CTRL-021 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 1 |
| EMS-CTRL-022 | PASS | CRITERION_MATCHED | 2 |
| EMS-CTRL-030 | UNSUPPORTED | OWNER_ISSUED_RECORD_ONLY | 1 |
| EMS-CTRL-033 | UNSUPPORTED | CTRL_033_UNSUPPORTED_BY_DESIGN_RULED | 1 |
| EMS-CTRL-039 | PASS | CRITERION_MATCHED | 2 |
| EMS-CTRL-042 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 1 |
| EMS-CTRL-052 | UNSUPPORTED | OWNER_ISSUED_RECORD_ONLY | 1 |
| EMS-CTRL-062 | UNSUPPORTED | SHAPE_UNKNOWN | 1 |
| EMS-CTRL-075 | UNSUPPORTED | EMS_ISSUED_RECORD_ONLY | 1 |
| EMS-CTRL-079 | HUMAN_REVIEW_REQUIRED | PRESENCE_OBSERVED_HUMAN_REVIEW | 1 |

## Against the post-criteria pre-registration

Per control, observed `fixture_evaluable` (outcome in PASS, FAIL, HUMAN_REVIEW_REQUIRED) and
observed `live_reachable` (past applicability under EMS authority) against
`EXPECTED_COUNTS_POST_CRITERIA.json`: 21 of 21 agree on both values, 0 differ. Counts: 16 against
16, and 0 against 0. The five UNSUPPORTED seam codes equal the record's five complement reasons
(033, 030, 052, 062, 075).

## For reference, not an expectation of the new fixture

The unmodified Phase 36 clean content under the ruled criteria reads 9 `PASS`, 5
`HUMAN_REVIEW_REQUIRED`, 2 `FAIL` (013 `FIELD_VALUE_MISMATCH`, 042 `ARTIFACT_NOT_OBSERVED`),
5 `UNSUPPORTED`. This reproduces the researcher's figure behind R37-P4.

## Limits of this measurement

- The evidence-citation counts come from the Phase 36 in-memory case builder. The new on-disk
  fixture may give different record ids; the counts per control are expected to hold, the ids are
  not pre-registered.
- The mismatch fixture is not pre-registered here; its content is the planner's choice in 37-02.
- The reason code a comparison record assigns to an evaluable control is that record's own
  mapping (37-08); what is pre-registered here is the outcome and condition code of each result.

## Addendum before 37-08: the comparison record's expected marks

Measured by the orchestrator on 2026-10-09 at HEAD dc689981a4, after the goldens were committed
(37-07) and before any 37-08 file existed. Read from the two committed goldens and the two
pre-registration records with a one-off script; no 37-08 code took part.

Goldens as committed: package 33734 bytes sha256 `94826fc0...fe2a3`, 21 `UNSUPPORTED`, 0 citations
in total; test-only artifact 29012 bytes sha256 `a11b01b2...63bf`, 10 `PASS`, 6
`HUMAN_REVIEW_REQUIRED`, 5 `UNSUPPORTED`, 24 citations in total.

Observed counts expected in the record: `live_reachable` 0 of 21, `fixture_evaluable` 16 of 21.

Against `EXPECTED_COUNTS_POST_CRITERIA.json` (0 and 16): both count pairs agree, and all 21
controls agree on both states. The five not-evaluable reasons are 033
`CTRL_033_UNSUPPORTED_BY_DESIGN_RULED`, 030 and 052 `OWNER_ISSUED_RECORD_ONLY`, 062
`SHAPE_UNKNOWN`, 075 `EMS_ISSUED_RECORD_ONLY`; the 21 not-reachable reasons are
`EMS_NOT_APPLICABLE_RULE_ABSENT`. Any `DIFFER` against this record is a D37-14 stop.

Against `EXPECTED_COUNTS.json` (Phase 34: 0 and 0): `live_reachable` agrees for all 21.
`fixture_evaluable` is 0 expected against 16 observed, the known difference, reported and not a
stop. By state, 16 controls differ and 5 agree. By state and reason together, 17 differ: control
033 is not evaluable in both, but the Phase 34 record gives `CRITERION_NOT_DEVELOPER_RULED` (its
reason for 17 controls) and the observed result gives `CTRL_033_UNSUPPORTED_BY_DESIGN_RULED`. Which
of the two readings a mark uses is the record's own rule; the figure it prints should be one of
these two and the record should say which.
