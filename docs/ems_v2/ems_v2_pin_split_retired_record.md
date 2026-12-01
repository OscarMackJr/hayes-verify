# WSPLIT-01 retirement record (Phase 67)

Written by script by an executor (plan 67-07 Task 1). It rules on nothing; the rulings it
cites were made by the developer and are recorded where cited.

## Retirement

WSPLIT-01 (v6.5, start ruling Q4 and decision D63-01) split the run service's EMS pin in two:
the request's profile pin at 62a8955 governed control selection, and the 2.0.3 applicability
authority governed applicability. v6.6 start ruling Q7 ("Request and profile (full)",
.planning/v6.6-MILESTONE-START-RULINGS.md) removes the split, and Phase 67 carries it out:

- D67-04 [Selected: "One set + refused old set (Recommended)"]: one 2.0.3 constant set, used
  by the request check and by applicability, plus a named superseded set the stop refuses.
- D67-05 [Selected: "New named stop (Recommended)"]: `SVC_EMS_PIN_SUPERSEDED` refuses a
  request citing the superseded commit or blob, before the generic comparison.
- D67-06 [Selected: "Yes, manifest too (Recommended)"]: the manifest re-pins too.
- R67-03 ("Keep names, one source (Recommended)", 67-PLAN-RULINGS.md): the existing names are
  kept and derived from the one source in src/hayes_verify/run_service_request.py.
- R67-09 ("docs/ems_v2/ + test_v67_repin (Recommended)", 67-PLAN-RULINGS.md): this record,
  and its tests in tests/test_v67_repin.py.

The profile digest was approved by the developer at checkpoint 2, recorded at commit
e02f8faa8d1616d067b4b0473095ef56eed930fc (C67-R2). The re-pin landed in commit
321e9d0a4f41c13f6c511d1816d547e8911dfdf1 (C67-P).

The facts below are checked by
tests/test_v67_repin.py::test_the_wsplit_retirement_record_states_the_retirement; that one pin
governs both uses is proved by
tests/test_v67_repin.py::test_one_2_0_3_pin_governs_control_selection_and_applicability and
tests/test_v67_repin.py::test_the_one_pin_derivation_is_load_bearing.

## Facts

retired: WSPLIT-01
retired_by: v6.6 start ruling Q7; Phase 67
pin_commit: 1544dc19ba235d732c832d1651895550ed5a265d
pin_path: registry/archive_assessment_applicability_authority_v2.json
pin_blob: e8637ed0aa94f616be1edcb96edb65a4d5a6843e
pin_source: src/hayes_verify/run_service_request.py EMS_PIN_2_0_3
governs: control selection (CONFIRMED_*, stage 2) and applicability (APPLICABILITY_*)
profile: docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json
profile_digest: 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c
superseded_commit: 62a8955dc28d9458cd1167fad314926e057c31fc
superseded_path: registry/archive_assessment_applicability_authority.json
superseded_blob: 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b
superseded_stop: SVC_EMS_PIN_SUPERSEDED
demo1a_constants: unchanged at 62a8955 (DEMO-1A history, D67-04)
history_record: docs/ems_v2/ems_v2_pin_split_record.md (unedited, D67-08)

## Verify-first condition

The re-pin rests on EVER-01: the developer's three EMS verify steps at pin 1544dc19, recorded
in .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EVER01-RECORD.md
with three PASS (step_a_validate_at_pin, step_b_validate_at_87a46d1, step_c_notice_check).

Standing disclosure, restated and not hidden: that paste came from the developer's own
terminal, not through `!`; it reached the record through the conversation, so it was
transcribed through model text, and nothing outside the paste can confirm its bytes (D59-01).
The clone in the paste is not the clone the tests read (D59-02).

## Superseded prose

docs/ems_v2/EMS_2_0_3_PIN_RECORD.md is not edited. Its sentence on the v1 chain (that
PINNED_APPLICABILITY_RECORDS.json resolves at 62a8955) is stale for the run service and is
superseded by this record. docs/ems_v2/ems_v2_pin_split_record.md is dated history and is not
edited either (D67-08); D67-08 is an agent pick, not a developer ruling.

Dangling enforcer (WR67-03, gap-closed under X67-23). The history record keeps the line
`enforced_by: tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place`,
but plan 67-07 deleted that test, so the line names no existing check: it is dated history only.
tests/test_run_service_entry_sources.py::test_the_pin_split_record_states_the_ruled_split still
requires the line as written, because the history record is not edited (D67-08); that requirement
checks the record's text, not that the named test exists. That test file is a candidate path the
regen harness byte-pins, so changing the requirement would need its own ruling. The split the line
enforced is superseded by
tests/test_v67_repin.py::test_one_2_0_3_pin_governs_control_selection_and_applicability. That the
named test is absent everywhere under tests/ and that this disclosure stands is checked by
tests/test_v67_repin.py::test_the_dangling_enforced_by_line_is_disclosed.
