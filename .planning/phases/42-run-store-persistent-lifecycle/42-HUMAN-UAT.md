---
status: complete
phase: 42-run-store-persistent-lifecycle
source: [42-VERIFICATION.md, 42-REVIEW-2.md]
started: 2026-10-19T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

## Current Test

[testing complete — items 1-4 ruled by the developer (42-RULINGS-REVIEW-2.md, f743bd1fe5); item 5 run per the developer's Q5 selection]

## Tests

### 1. R2-WR42-02 — the AST no-delete gate misses plain forms (decides SC3)
expected: developer rules fix (test-only gap plan; SC3 FAILED until it lands) or accept. Failing input
reproduced by the reviewer and the verifier: `from os import unlink as kill` then `kill(p)`, and
`os.renames(p, q)`, appended to `_CLEAN_STORE`, give `record_mutation_problems == []`
(tests/test_run_service_store_gates.py:64-78, :188-247).
result: pass -- ruled by the developer 2026-10-19, Q1 "Fix now, test-only (Recommended)" (42-RULINGS-REVIEW-2.md, f743bd1fe5); applied 27958f8ea6 (42-04), then the R3-R5 rulings closed the further forms test-only (42-05 01a5249078/874185cc18/0902739d30, 42-06 eac963013e, 42-07 2121faf558)

### 2. R2-WR42-01 — link check runs before the write (TOCTOU)
expected: developer rules a post-write identity check, or an `accept` threat row (cf. T-42-07
concurrency accept). Failing input: a junction swapped in after the check and before mkstemp let
`append_event` return OK with `0004-CONSUMED.json` landing in `evidence/swapped`
(run_service_store.py:587-588, :544-550, :676-677).
result: pass -- ruled by the developer 2026-10-19, Q2 "Accept, like T-42-07 (Recommended)" (f743bd1fe5); accept row and docstrings at da5c1cb18e (42-04)

### 3. R2-WR42-03 — public write_manifest can squat a real run id
expected: developer rules on changing the public `write_manifest` (e.g. bind it to the request and
authorization) or accept; the docstring at run_service_store.py:531-532 overstates the check either
way. Failing input: a shape-valid manifest with altered `commit_sha` and target written at the real
run id makes the legitimate `submit_request` fail `STORE_RECORD_EXISTS`.
result: pass -- ruled by the developer 2026-10-19, Q3 rename to _write_manifest (f743bd1fe5); applied da5c1cb18e (42-04); R3 Q3 test 0902739d30 holds submit_request as its only caller

### 4. R2-WR42-04 — manifest schema looser than the hand check
expected: developer confirms whether to pin `authority_blob` (the WR42-04 ruling named only
`ems_commit`) and how to treat `run_id` vs request digest (not expressible in JSON Schema — declare
as hand-stricter, or accept). Failing input: `authority_blob = "1"*40` and a `run_id` not equal to its
request digest are schema-valid but refused by `manifest_is_well_formed`.
result: pass -- ruled by the developer 2026-10-19, Q4 "Pin blob; declare run_id code-only (Recommended)" (f743bd1fe5); applied ffc3e4c6e9 (42-04)

### 5. Full six-shard suite
expected: developer decides whether the governed six-shard suite (~5.5 h) runs before Phase 42 is
marked Complete (42-VALIDATION.md:33 places it before verify-work). The 42-03 phase-gate sweep at
9335ec9598 read `4 failed, 1726 passed`, UNEXPECTED [], ERRORS [].
result: pass -- the developer chose Q5 "Run it after the fixes (Recommended)" (f743bd1fe5); 42-FULL-SUITE.md: 7508 passed, 13 failed (exactly EXPECTED_FAILED_IDS), 1 skipped (known), union check PROBLEMS 0 at 6aba3568b4

## Summary

total: 5
passed: 5
issues: 0
pending: 0
skipped: 0
blocked: 0

## Gaps
