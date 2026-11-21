---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 04
subsystem: ems-v2-target-classification
tags: [efact-01, efact-02, sc1, sc2, record-coupling, rehearsal]
requires: [60-03]
provides: [render_record, write_record, RECORD_RULES R8-R9, record_problems]
key-files:
  modified:
    - tests/test_ems_v2_target_classification.py
requirements: [EFACT-01, EFACT-02]
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (cited in the dispatch prompt).

# Phase 60 Plan 04: Record-ruling coupling Summary

`render_record` is the only writer of the RiskMVP record bytes and refuses any ruling that is not COMPLETE.
Rules R8 (record facts equal `fact_states`, schema-valid, present exactly when COMPLETE) and R9 (bytes equal
`render_record(ruling)`) each have an in-memory load-bearing leg. An 11-case coupling rehearsal passes in the
current UNASKED tree. No record was written and none exists.

## Commits

- EV60-D `9d89a4894c3fd958e181a4e7bc5ed293283bbe2d`: test(60-04): EFACT-01/02 record-ruling coupling R8-R9,
  render_record refuses a non-complete ruling, 11-case rehearsal. Name-status: M
  `tests/test_ems_v2_target_classification.py` only. No deletions. PLAN_BASE `8abd6f1236e8838f5473f1592e92c658104b43b9`.
- This SUMMARY is committed alone afterwards.

## RED evidence

In memory (scratch script, no file touched): both `RECORD_RULES` bodies replaced by `lambda *a: []`, then each leg
called with a `pytest.MonkeyPatch()`. Both failed on the armed assertion
`assert _has_tag(record_problems(ruling, mutant), tag)` inside `_assert_record_rule_load_bearing`
(`test_the_record_coupling_rule_is_load_bearing` for R8, `test_the_record_bytes_rule_is_load_bearing` for R9);
neither was an ImportError or collection error. With the real bodies both PASSED.

## Tests

- TC PASSED nodes: 72 (TQ: 18). Run of TC + TQ: `90 passed`, `PYTEST_EXIT=0`, no FAILED/ERROR/SKIPPED.
- Nine `_rule_is_load_bearing` legs PASSED (R1-R9); `test_the_record_rules_table_is_exactly_r8_r9` PASSED.
- 11 coupling rehearsal nodes PASSED: unasked_no_record, unasked_with_record, partial_no_record,
  partial_with_record, complete_no_record, complete_rendered_record, complete_record_one_value_changed,
  complete_record_crlf, complete_record_keys_reordered, complete_record_wrong_ruling_path,
  complete_record_extra_key. The 20 ruling-rehearsal nodes still PASSED.
- Also PASSED on the UNASKED real tree: render-refuses-non-complete, every-rendered-record-validates,
  record-names-target-and-ruling, committed-record-matches-ruling (record absent), record-presence-matches-head.
- `COUPLING_OK` one-liner equivalent printed.

## Runs and checks

- Dispatch check `--end 9d89a4894c`: `PLANS 16`, `PROBLEMS 0`.
- SWEEP run (SWEEP_FILES then TQ and TC, background, unpiped): `PYTEST_EXIT=0`, `217 passed in 54.47s`, no FAILED
  or ERROR line, so STOP_NEW_RED_FINDING does not arise. Process count before each launch: 0.
- Porcelain count 268 before and after; `git diff --name-only` 9; `git diff | sha256sum` after equals
  `d84eeab9...e62`. The `-uall` snapshots are equal. (The before diff-hash file was captured after the TC edit, so it
  differs by exactly that edit; the after figure equals the pre-registered one.)
- `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` does not exist.

## Deviations from Plan

None - plan executed as written.

## Known Stubs

None.

## Self-Check: PASSED

EV60-D exists and lists exactly the one path; the committed ruling stays the UNASKED skeleton; no record file on disk.
