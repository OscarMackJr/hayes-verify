# Phase 71 Plan 04: v6.6 gate records required and byte-pinned; RGATE-01..03 helpers Summary

The v6.6 owner and go/no-go records are now required, byte-pinned to their ruling-commit blobs, ordered by an O3 rule and checked by G10. `tests/test_v67_gate_records.py` holds RGATE-01..03 helpers rehearsed over in-memory forms.

## Commit (C71-GATE)

- `17a0b90e94` test(71-04): M tests/suite_shards.json, M tests/test_v66_gate_records.py, A tests/test_v67_gate_records.py (one commit, as the plan specifies for both tasks).
- Shard manifest: exactly one added line (the new path, shard-6, before test_v67_repin.py); no number changed.

## Results

- Both gate files: 55 passed. Partition 11 passed, completeness 4 passed, line-length gate 8 passed, credential sweep 29 passed, consumption record 25 passed.
- Dispatch check PROBLEMS 0, SELF-TEST 70/70. Porcelain 266 after the commit (267 with this SUMMARY).
- v6.6 records: `git diff --quiet 2f486f6493 -- <both records>` exits 0 (untouched).

## RED lines (13, all AssertionError)

missing_record, O3 (Task 1); P0, V1, A1, A2, A3, R1, R2, R3, R4, R5, R6 (Task 2: 11). Evidence: `71-04-both.txt` (scratchpad p71).
Task 1 RED (`71-04-red.txt`): 3 failed (O3 load-bearing, separate-and-in-order, mutation check), 0 ImportError/NameError.
Task 2 note: the new file has no pre-implementation RED run, because it is a new helper plus test file. Its RED is the in-memory disarm legs, each AssertionError.

## Rename table (for Phase 72)

| Old node | New node |
|----------|----------|
| test_the_owner_approval_record_is_absent_or_verbatim | test_the_owner_approval_record_is_present_and_verbatim |
| test_the_go_no_go_record_is_absent_or_verbatim | test_the_go_no_go_record_is_present_and_verbatim |

## Collect-only counts (for 71-09)

| File | Before | After | Delta |
|------|--------|-------|-------|
| tests/test_v66_gate_records.py | 6 | 10 | +4 (missing-record, ruling-blobs, O3 load-bearing, declared-surface) |
| tests/test_v67_gate_records.py | 0 | 45 | +45 (1 well-formed, 33 refusal cases, 1 presence, 10 rule) |

## Corrections and picks

- VALIDATION correction: `bc00f8ef1a` and `24dbfe1c27` are ruling commits, not blob ids. The blobs are b4fec691fc... and 22b260eb2b..., pinned as literals.
- Agent picks (not rulings): G10 and O3 codes and wording; P0/V1/A1-A3/R1-R6 codes; the RGATE question and option constants (placeholders, "rehearsal text, bound in Phase 73"); test names; bare-name import `from test_v66_gate_records import ...` (resolved at collection); G10 treats a non-label selection as free text when the notes line is not `none`; PORC0 handling.

## Deviations

- Docstring in test_v66_gate_records.py reworded to drop the phrase "not performed" (acceptance grep = 0); line-wrapped for E501.
- Added `import pytest`, `subprocess`, `sys` to test_v66_gate_records.py (needed by the new legs).
- Nothing else. No STOP. R71-E1 node (`test_v62_closing_packet`) not run in this plan.

## Known Stubs

None.

## Self-Check: PASSED
