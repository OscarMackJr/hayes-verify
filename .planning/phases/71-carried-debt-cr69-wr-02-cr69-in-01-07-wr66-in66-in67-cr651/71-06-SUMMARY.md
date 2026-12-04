---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 06
requirements: [RDEBT-03, RDEBT-04]
commits: [2b41fad84a, 17677caf77]
---

# Phase 71 Plan 06: Repin record checks, schema comments, handler gate name, scope clone Summary

P6/P7 of the repin record check are now real checks with planted variants, both run-service schemas cite the 2.0.3 pin, the handler gate is named for its assertion, and the pre-swap scope clone is proven to redirect exactly two names.

## Commits

- C71-REPIN `2b41fad84a` (three `M`: tests/test_v67_repin.py, both schemas)
- C71-NAMES `17677caf77` (two `M`: tests/test_run_service_entry_gates.py, tests/test_v61_closing_packet.py)

## Results

- Task 1 selections: test_v67_repin 14 passed; test_run_service_request 44; store_records 22; store_sealed 12; terminal 17; test_v66_run_package 9. None failed.
- Task 2: entry gates 19 passed; test_v61_closing_packet 42 passed (about 6 min); line-length regression 8 passed.
- RED (SCRATCH/71-06-red1.txt): the new tests against the old P6/P7 body and old schema comments gave 2 failed (the load-bearing test, whose `unapproved_digest` variant passes the planted packet's digest as the argument, and the schema-comment test), both AssertionError; 0 ImportError or NameError.
- Dispatch check: PROBLEMS 0; self-test 70/70. Porcelain 266 after each commit (PORC0).
- Frozen `tests/v61_closing_packet.py` and `tests/v61_closing_gate.py`: `git diff --quiet d0fb959789 HEAD` exits 0.
- No test pins the two schemas' bytes or sha (grep of tests/); the five readers keep their outcomes.

## Rename table

| Old | New | File |
|-----|-----|------|
| test_the_entry_catches_exception_once_and_never_base_exception | test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler | tests/test_run_service_entry_gates.py |

Same body. The ledger sibling (regen byte-pin candidate) was not touched. Collect-only lists the new name once and the old name zero times.

## Collect-only deltas (for 71-09)

| File | Before | After |
|------|--------|-------|
| tests/test_v67_repin.py | 13 | 14 (+ test_the_request_and_manifest_schemas_cite_the_2_0_3_pin) |
| tests/test_run_service_entry_gates.py | 19 | 19 (one rename) |
| tests/test_v61_closing_packet.py | 41 | 42 (+ test_the_scope_section_clone_redirects_the_names_the_real_function_reads) |

`test_the_checkpoint_record_check_is_load_bearing` kept its node; its counts dict gained CP1:second_source, CP2:second_source, CP2:unapproved_digest (each 1); the seven existing entries are unchanged.

## Agent picks (not rulings)

- `$comment` wording and message strings, as in the plan text.
- Test names as in the plan.
- `_variants` now takes the packet and returns (record, packet) pairs so `unapproved_digest` can plant the packet.

## Deviations

- The `$comment` the plan locates under `applicability_basis` actually sits under `properties.ems_authority_pin` in both schemas (the text names applicability_basis). The edit and the test read `ems_authority_pin.$comment`. No outcome change.
- A line-length fix to a new comment in tests/test_v61_closing_packet.py was made while the 6-minute run was already executing (module loaded); comment-only change, ruff and the line-length test re-run clean afterward, but that file's 42-pass run was against the pre-wrap comment bytes.
- Real RED was produced by splicing the old P6/P7 body into a temporary copy of the new test file (removed; porcelain verified), not by running before the edit.

## Self-Check: PASSED
