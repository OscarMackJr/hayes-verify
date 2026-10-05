---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
verified: 2026-10-05T00:00:00Z
status: passed
score: 4/4 roadmap success criteria verified (6/6 requirement IDs accounted for)
overrides_applied: 0
re_verification: false
---

# Phase 34 Verification Report

**Goal:** measured value shapes before caps; 21-control design record (Hayes proposals); one derivation;
W1 request filed untransmitted; developer's verbatim DESIGN-03 ruling before evaluator code; counts
pre-registered after the ruling.
**Status:** passed. Not a re-verification.

## Success criteria

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Measurement record from committed sources; every schema cap pinned by a named test against measured values | VERIFIED | `docs/demo3/FIELD_LENGTH_MEASUREMENT.json`; `test_committed_measurement_equals_rebuild_from_committed_sources`; `test_the_cap_check_fires_on_a_planted_31_character_cap`; per-schema cap tests `test_the_design_schema_caps_are_pinned_by_measured_values`, `test_the_ruling_schema_caps_are_pinned_by_measured_values`. |
| 2 | 21 rows, Hayes-proposal schema constant, one derive function, counts sum to 21, counts pre-registered after ruling | VERIFIED | Design record has 21 `control_id`s; schema `const: "Hayes proposal"`; `demo3_support_derivation.derive`; `test_each_count_and_complement_sum_to_21`; EXPECTED_COUNTS.json cites R `01bd6f17...` and was committed (6b50204ff) after R. 0/21 and 0/21 match the pre-registered expectation. |
| 3 | W1 request filed NOT_TRANSMITTED, states no answer; test proves 21/21 refuse `EMS_NOT_APPLICABLE_RULE_ABSENT`; no Hayes EMS value on live path | VERIFIED | `W1_NOT_APPLICABLE_RULE_REQUEST.json` (21 ids, `no_answer_statement`); `test_every_profiled_control_refuses_rule_absent_under_real_authority`, `test_no_hayes_ems_value_on_the_live_path`, `test_the_live_path_sweep_fires_on_planted_files`. |
| 4 | DESIGN-03 ruling verbatim in its own commit; later records bind to it | VERIFIED | R = 01bd6f1720 is in HEAD ancestry (rev-list count 1) and touches only `34-CHECKPOINT-DESIGN-GATE.md`. Seven items each have question, options and verbatim selection, provenance "orchestrator's own AskUserQuestion". DESIGN_RULING_RECORD.json and EXPECTED_COUNTS.json both cite R; `test_ruling_record_binds_to_the_ruling_commit` and `test_counts_record_binds_to_the_ruling_commit` pass. The ruling was not re-ruled or questioned. |

## Refusal paths: a test exists that fails if the refusal is removed (RED ledger cross-checked to test names)

| Refusal | Test | Disarm in 34-RED-OBSERVATIONS.md |
|---------|------|----------------------------------|
| Unperformed checkpoint: ruling builder refuses | `test_the_ruling_builder_refuses_an_unperformed_checkpoint` | 34-07 RED 3: "DID NOT RAISE CheckpointNotPerformedError" |
| NOT_RULED never admits | `test_not_ruled_resolves_conservatively` | 34-03 RED 1 (planted mutant) and RED 2 (module disarm) |
| Free text / Other never mapped to a value | `test_ruling_input_follows_the_label_map_and_never_maps_free_text` | 34-07 RED 2 |
| Untransmitted marker / no answer | `test_request_is_not_transmitted_and_states_no_answer` | 34-04 Task 1 RED 1 and RED 3 (planted answer terms) |
| Live-path EMS-value sweep | `test_the_live_path_sweep_fires_on_planted_files`, `test_no_hayes_ems_value_on_the_live_path` | 34-04 Task 2 RED 2 (sweep returns early) and RED 3 (globs emptied) |
| Cap gate | `test_the_cap_check_fires_on_a_planted_31_character_cap` | 34-01 RED 3 and 34-02 RED 4 |
| Agent-conclusion/answer-text sweep on packet and checkpoint | `test_review_packet_carries_no_agent_conclusion` | 34-05 RED-3a, RED-3b |
| Asked-question / unoffered-selection checks | `test_asked_item_check_fires_on_...` | 34-05 RED-5a, RED-5b |
| Counts bound to R and to derive | `test_counts_record_binds_to_the_ruling_commit`, `test_the_committed_counts_equal_derive_over_the_frozen_record_and_the_ruling` | 34-08 RED 1-3 |

## Threat model audit (LAST `<threat_model>` block of each plan, row count asserted non-zero)

Rows parsed: 34-01 11, 34-02 12, 34-03 12, 34-04 11, 34-05 12, 34-06 9, 34-07 9, 34-08 11. Every `test_*`
token found in these rows resolves either to a `def` in `tests/` or to an existing test file
(`test_aa4_run_record_sink.py`, `test_aa4_suite_credential_sweep.py`, `test_lint_line_length_regression.py`,
`test_suite_shard_partition.py`, `test_demo1a_profile_boundaries.py`, `test_demo3_design_gate.py`, 31
`test_demo0_*.py`). No named enforcing check is missing. The 34-06 checkpoint rows are human-checkpoint
dispositions and are satisfied by R.

## Behavioral spot-check

All eight `tests/test_demo3_*.py` files, run once by me in the background:
`100 passed in 446.97s`. The full three-shard suite is in 34-SUITE-RUN.md (5083 passed, 11 failed =
the nine known failures plus the two ruled determinism timeouts). I did not re-run it.

## Requirements coverage

DESIGN-01 (34-02, 34-05), DESIGN-02 (34-03, 34-08), DESIGN-03 (34-05, 34-06, 34-07), DESIGN-04 (34-01,
34-02, 34-08), W1-01 and W1-02 (34-04): all six are claimed by PLAN frontmatter, ticked in
REQUIREMENTS.md, and supported above. No orphaned IDs (the table maps exactly these six to Phase 34).

## Anti-patterns

No TBD/FIXME/XXX in the phase's demo3 sources or tests.

## Disclosed debt (not gaps; developer rulings 2026-10-05)

- Two `test_demo0_terminal_determinism.py` 180 s timeouts: "Record and continue (Recommended)".
- CR34-01..07 Warnings and CR34-08..13 Info: "carry them as debt and finish". 0 Criticals. Carried items for
  Phase 35/36 are listed in 34-REVIEW-DISPOSITION.md (notably CR34-01 empty UNSUPPORTED code in `derive`,
  CR34-05 import sweep limited to two modules, CR34-07 `derive` counts have no independent oracle).
- Shard 1 took 5007 s, above the 3600 s re-sharding threshold; the suite run leaves this to the developer.

## Observation (bookkeeping, not a goal gap)

ROADMAP.md still shows the Phase 34 line (194) and plans 34-07 and 34-08 (lines 1759-1760) unchecked, and
phase completion is not yet recorded there. The orchestrator's phase-complete step should tick them; check
both ROADMAP.md and STATE.md afterwards, since `phase.complete` has been unreliable here.

## Gaps Summary

None. All four success criteria and all six requirements are met, with fixture-test, code and
written-record evidence.

_Verifier: Claude (gsd-verifier)_
