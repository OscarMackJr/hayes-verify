---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 08
status: COMPLETE
requirements: [DESIGN-02, DESIGN-04]
---

# Phase 34 Plan 08: Pre-registered expected counts Summary

The expected counts are built by `derive` from the frozen design record, the ruling record and the
real applicability records at the pin, bound to ruling commit R, and proven by 14 tests.

## Commits

- 6b50204ff37b0c47c40f3851b61ef6ca123b00e1 feat(34-08): pre-register the expected counts by derive
  from the ruling (builder, JSON, schema, view)
- fbb62d04d0f1b41c344e4563a1cadeefa94d6f34 test(34-08): bind the expected counts to the ruling and
  prove they are computed (test module and shard row)
- b4e70d516029a5207cb02f43576a57656ad018fb docs(34-08): ledger (50 added, 0 removed lines)

## Counts as built (equal the orchestrator's pre-registration)

control_total 21; fixture_evaluable_count 0, complement 21; live_reachable_count 0, complement 21;
fixture reasons CRITERION_NOT_DEVELOPER_RULED 17, EMS_ISSUED_RECORD_ONLY 1,
OWNER_ISSUED_RECORD_ONLY 2, SHAPE_UNKNOWN 1; live reasons EMS_NOT_APPLICABLE_RULE_ABSENT 21.
Open forks: none (all seven ruled). Ruled forks that move a count: SEAM, CRITERIA_SOURCE,
VOCABULARY, PRESENCE_ONLY, CTRL_033; NO_CRITERION_OUTCOME and EMS_ACQUISITION move none.

## Regression summary lines

- tests/test_demo3_expected_counts.py: `14 passed in 265.50s (0:04:25)`
- all eight tests/test_demo3_*.py: `100 passed in 395.74s (0:06:35)`
- governance sample: `107 passed in 153.57s (0:02:33)`
- tests/test_demo0_*.py: `2 failed, 1117 passed in 3571.51s (0:59:31)`; failed ids
  test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
  and ::test_a_non_volatile_or_sibling_difference_between_builds_is_detected; both
  `subprocess.TimeoutExpired ... timed out after 180 seconds`. Neither is in the known nine.

## Deviations, stop and ruling

- Rule-14 stop: the two ids above are outside the known nine. Work halted and reported.
- Developer ruling at the orchestrator's AskUserQuestion, verbatim: "Record and continue
  (Recommended)" (record, carry the 180 s margin as disclosed debt, finish Phase 34, edit no test).
- Orchestrator's isolated re-run of the file alone: every test PASSED; call durations 346.85s and
  174.80s. Each summary build is about 170-175 s against `_SUMMARY_BUILD_TIMEOUT = 180`.
- RED 3 disarmed the builder's blocked_work emission, because the committed record has no open
  forks to disarm in JSON.
- Test module and shard row were committed together; the ledger separately.
- No test was edited after the stop.

## Disclosed debt

The 180 s determinism timeout in tests/test_demo0_terminal_determinism.py has about 3% headroom per
summary build when run alone and fails under full-run load. Carried to a later phase.

## Threat Flags

None.

Phase 36 must not start without this record (ROADMAP criterion 4); work depending on an open fork
stays blocked (no fork is open now).
