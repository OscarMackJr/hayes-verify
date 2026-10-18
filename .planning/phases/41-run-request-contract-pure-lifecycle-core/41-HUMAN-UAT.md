---
status: partial
phase: 41-run-request-contract-pure-lifecycle-core
source: [41-VERIFICATION.md]
started: 2026-10-18T00:00:00Z
updated: 2026-10-18T00:00:00Z
---

## Current Test

[awaiting human testing]

## Tests

### 1. Rule on the four open code-review warnings WR41-01..04 (41-REVIEW-DISPOSITION.md)
expected: The developer records a disposition for each warning (accept, defer to a named phase, or fix): WR41-01 stage-2 function does not itself check authority_path; WR41-02 repository URL case / .git variants give distinct identities; WR41-03 HAND_STRICTER_THAN_SCHEMA declares only Feb 30 while six more window values are hand-stricter; WR41-04 an inverted or zero-length window reads EXPIRED, not MALFORMED.
result: [pending]

### 2. Decide whether to run the governed six-serial-shard full suite before closing Phase 41
expected: Either a recorded full-suite result or a recorded decision not to run it (41-VALIDATION.md:24 reserves this for the developer).
result: [pending]

## Summary

total: 2
passed: 0
issues: 0
pending: 2
skipped: 0
blocked: 0

## Gaps
