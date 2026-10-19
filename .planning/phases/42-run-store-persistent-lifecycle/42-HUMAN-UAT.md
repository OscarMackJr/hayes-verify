---
status: partial
phase: 42-run-store-persistent-lifecycle
source: [42-VERIFICATION.md, 42-REVIEW-2.md]
started: 2026-10-19T00:00:00Z
updated: 2026-10-19T00:00:00Z
---

## Current Test

[awaiting developer rulings — none of the items below has been ruled; no agent has ruled or approved any of them]

## Tests

### 1. R2-WR42-02 — the AST no-delete gate misses plain forms (decides SC3)
expected: developer rules fix (test-only gap plan; SC3 FAILED until it lands) or accept. Failing input
reproduced by the reviewer and the verifier: `from os import unlink as kill` then `kill(p)`, and
`os.renames(p, q)`, appended to `_CLEAN_STORE`, give `record_mutation_problems == []`
(tests/test_run_service_store_gates.py:64-78, :188-247).
result: [pending]

### 2. R2-WR42-01 — link check runs before the write (TOCTOU)
expected: developer rules a post-write identity check, or an `accept` threat row (cf. T-42-07
concurrency accept). Failing input: a junction swapped in after the check and before mkstemp let
`append_event` return OK with `0004-CONSUMED.json` landing in `evidence/swapped`
(run_service_store.py:587-588, :544-550, :676-677).
result: [pending]

### 3. R2-WR42-03 — public write_manifest can squat a real run id
expected: developer rules on changing the public `write_manifest` (e.g. bind it to the request and
authorization) or accept; the docstring at run_service_store.py:531-532 overstates the check either
way. Failing input: a shape-valid manifest with altered `commit_sha` and target written at the real
run id makes the legitimate `submit_request` fail `STORE_RECORD_EXISTS`.
result: [pending]

### 4. R2-WR42-04 — manifest schema looser than the hand check
expected: developer confirms whether to pin `authority_blob` (the WR42-04 ruling named only
`ems_commit`) and how to treat `run_id` vs request digest (not expressible in JSON Schema — declare
as hand-stricter, or accept). Failing input: `authority_blob = "1"*40` and a `run_id` not equal to its
request digest are schema-valid but refused by `manifest_is_well_formed`.
result: [pending]

### 5. Full six-shard suite
expected: developer decides whether the governed six-shard suite (~5.5 h) runs before Phase 42 is
marked Complete (42-VALIDATION.md:33 places it before verify-work). The 42-03 phase-gate sweep at
9335ec9598 read `4 failed, 1726 passed`, UNEXPECTED [], ERRORS [].
result: [pending]

## Summary

total: 5
passed: 0
issues: 0
pending: 5
skipped: 0
blocked: 0

## Gaps
