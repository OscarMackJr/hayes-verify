---
status: complete
phase: 16-control-support-matrix
source: [16-01-SUMMARY.md, 16-02-SUMMARY.md, 16-03-SUMMARY.md, 16-04-SUMMARY.md, 16-05-SUMMARY.md, 16-06-SUMMARY.md]
started: 2026-09-11T18:51:38.077Z
updated: 2026-09-11T18:54:19.510Z
---

## Current Test
<!-- OVERWRITE each test - shows where we are -->

[testing complete]

## Tests

### 1. CTRL-04 adequacy of the smaller-defensible-profile position
expected: Read 16-MATRIX-DECISIONS.md section 5 (CTRL-04 position). The position -- "A smaller defensible control profile is preferred over nominal 80-control coverage; the demo-eligible count is an output of this reconciliation, not a target" -- together with its stated justification (measured demo_eligible_count = 0 and machine_ready_count = 0 at the EMS pin; no predicate tuned, loosened or special-cased; no literal 15/20/25/80 governs eligibility, enforced by test_no_literal_governs_eligibility) is an ADEQUATE CTRL-04 position, not merely present. Context: the untracked v1_8 candidate set would also yield 0 eligible (section 9, re-measured after the CR16-01 code-review fix).
result: pass
reported: "pass"
ruled_by: developer (verbatim response in /gsd-verify-work 16, 2026-09-11)
coverage_id: 16-06-D5

### 2. 16-01 D1 (automated)
expected: demo0_control_support_matrix.py builds, validates, and atomically writes an
result: pass
source: automated
coverage_id: 16-01-D1

### 3. 16-01 D2 (automated)
expected: Every row carries the nineteen spec section 5 fields, the ten-key
result: pass
source: automated
coverage_id: 16-01-D2

### 4. 16-01 D3 (automated)
expected: demo_eligible is derived from the ten conditions (all DEMONSTRATED); the
result: pass
source: automated
coverage_id: 16-01-D3

### 5. 16-01 D4 (automated)
expected: EMS-side conditions 1-3 and 6 implement D16-05/D16-06/D16-07/D16-09/D16-10
result: pass
source: automated
coverage_id: 16-01-D4

### 6. 16-01 D5 (automated)
expected: Published-mode source admission agrees with classification across the whole
result: pass
source: automated
coverage_id: 16-01-D5

### 7. 16-01 D6 (automated)
expected: The enforced-claim gate's swept-module surface widens from 13 to 14 modules
result: pass
source: automated
coverage_id: 16-01-D6

### 8. 16-02 D1 (automated)
expected: A real IMPLEMENTED, supported control-support-matrix row (selected in-test from
result: pass
source: automated
coverage_id: 16-02-D1

### 9. 16-02 D2 (automated)
expected: The registry header/row contradiction (D16-02) is a computed finding, not an
result: pass
source: automated
coverage_id: 16-02-D2

### 10. 16-02 D3 (automated)
expected: Condition 5 requires the evaluator code itself to be PUBLISHED (D16-01): while
result: pass
source: automated
coverage_id: 16-02-D3

### 11. 16-02 D4 (automated)
expected: The published rules-file set (D16-03) is derived at run time from git state,
result: pass
source: automated
coverage_id: 16-02-D4

### 12. 16-02 D5 (automated)
expected: Conditions 7-10 (D16-11) require an admitted, named test: no real row reaches
result: pass
source: automated
coverage_id: 16-02-D5

### 13. 16-02 D6 (automated)
expected: MACHINE_SUPPORT_STATE_PRECEDENCE (D16-12) equals its literal declared order
result: pass
source: automated
coverage_id: 16-02-D6

### 14. 16-02 D7 (automated)
expected: MACHINE_READY (D16-13) holds if and only if all six machine-side conditions are
result: pass
source: automated
coverage_id: 16-02-D7

### 15. 16-02 D8 (automated)
expected: demo_eligible and blocking_reason (CTRL-03) are total, ordered, deterministic
result: pass
source: automated
coverage_id: 16-02-D8

### 16. 16-03 D1 (automated)
expected: D16-07's rename and absence arms, which have 0 live mismatches, are proved by
result: pass
source: automated
coverage_id: 16-03-D1

### 17. 16-03 D2 (automated)
expected: CTRL-03 inversion 1 (D16-13): an unsupported evaluator can never reach
result: pass
source: automated
coverage_id: 16-03-D2

### 18. 16-03 D3 (automated)
expected: CTRL-03 inversion 2: a control with no evidence authority can never reach
result: pass
source: automated
coverage_id: 16-03-D3

### 19. 16-03 D4 (automated)
expected: Every condition arm the live 80-row matrix holds uniform (2, 4, 6, 7, 8, 9, 10)
result: pass
source: automated
coverage_id: 16-03-D4

### 20. 16-03 D5 (automated)
expected: 16-MUTATION-LEDGER.md lists exactly the registry's six mutant IDs and killers,
result: pass
source: automated
coverage_id: 16-03-D5

### 21. 16-03 D6 (automated)
expected: The harness restores every swapped module attribute, and every declared mutant
result: pass
source: automated
coverage_id: 16-03-D6

### 22. 16-04 D1 (automated)
expected: The candidate shadow pass runs through the same functions as the published
result: pass
source: automated
coverage_id: 16-04-D1

### 23. 16-04 D2 (automated)
expected: No candidate value can reach demo_eligible, machine_support_state, or any
result: pass
source: automated
coverage_id: 16-04-D2

### 24. 16-04 D3 (automated)
expected: Candidate content is read from the working tree and labelled read_mode
result: pass
source: automated
coverage_id: 16-04-D3

### 25. 16-04 D4 (automated)
expected: Every candidate_source_ledger entry's classification is produced by the same
result: pass
source: automated
coverage_id: 16-04-D4

### 26. 16-04 D5 (automated)
expected: v1_8 governs candidate mode; v1_8_draft is classified and counted in
result: pass
source: automated
coverage_id: 16-04-D5

### 27. 16-04 D6 (automated)
expected: The schema structurally rejects an unprefixed key inside candidate_classification
result: pass
source: automated
coverage_id: 16-04-D6

### 28. 16-05 D1 (automated)
expected: CTRL-06: the seven section 12 concepts are seven distinct fields with
result: pass
source: automated
coverage_id: 16-05-D1

### 29. 16-05 D2 (automated)
expected: CTRL-02: no machine-support state token is ever emitted inside a result-shaped
result: pass
source: automated
coverage_id: 16-05-D2

### 30. 16-05 D3 (automated)
expected: CTRL-04: no literal 15/20/25/80 governs eligibility, no out-of-scope integer
result: pass
source: automated
coverage_id: 16-05-D3

### 31. 16-05 D4 (automated)
expected: Every structural constraint in schemas/demo0_control_support_matrix.schema.json
result: pass
source: automated
coverage_id: 16-05-D4

### 32. 16-06 D1 (automated)
expected: The decision record states CTRL-04's smaller-defensible-profile position
result: pass
source: automated
coverage_id: 16-06-D1

### 33. 16-06 D2 (automated)
expected: Every tests/<file>.py::<name> citation in the decision record resolves to a
result: pass
source: automated
coverage_id: 16-06-D2

### 34. 16-06 D3 (automated)
expected: No Phase 16 *-PLAN.md, the decision record, or 16-RED-OBSERVATIONS.md instructs
result: pass
source: automated
coverage_id: 16-06-D3

### 35. 16-06 D4 (automated)
expected: The phase's single budgeted full-suite run was taken exactly once (2 failed,
result: pass
source: automated
coverage_id: 16-06-D4

## Summary

total: 35
passed: 35
issues: 0
pending: 0
skipped: 0
blocked: 0

## Gaps

[none yet]
