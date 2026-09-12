---
status: testing
phase: 17-execution-path-external-target-reconciliation
source: [17-VERIFICATION.md]
started: "2026-09-12"
updated: "2026-09-12"
---

## Current Test

number: 1
name: Adequacy of the D17-01 substitution for SC2's "byte-identical to their pre-milestone state" clause
expected: |
  A developer ruling that either (a) accepts the Phase-17-snapshot substitution as the best
  achievable evidence given the untracked files' history, recorded as an override, or
  (b) determines SC2 requires further work (e.g. locating/reconstructing a genuine pre-milestone
  reference some other way) before Phase 17 can be considered to fully close SC2.
awaiting: user response

## Tests

### 1. Adequacy of the D17-01 substitution for SC2's "byte-identical to their pre-milestone state" clause

Confirm whether the D17-01 substitution for SC2's "byte-identical to their pre-milestone state"
clause -- a Phase-17-start SHA-256 snapshot plus `pre_milestone_identity: UNRESOLVED` plus the
named `--manifest-check` command, in place of an actual pre-milestone comparison -- is an
acceptable satisfaction of that roadmap success criterion for the untracked evaluator registry and
family modules, given that no committed pre-milestone state for those files exists anywhere in this
branch's history.

expected: A developer ruling that either (a) accepts the Phase-17-snapshot substitution as the best achievable evidence given the untracked files' history, recorded as an override, or (b) determines SC2 requires further work (e.g. locating/reconstructing a genuine pre-milestone reference some other way) before Phase 17 can be considered to fully close SC2.

why_human: This is an adequacy judgement on a disclosed, structural limitation (no git history
exists to check against), not a fact a test can resolve -- and the phase's own closing decision
record (`17-RECONCILIATION-DECISIONS.md` sections 1 and 5) explicitly defers exactly this judgement
to `/gsd-verify-work` rather than ruling on it itself.

result: [pending]

### 2. Scope of the third full-suite failure, and whether `nyquist_compliant: false` is an acceptable closing state

Confirm that the third full-suite failure
(`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`)
is correctly scoped as an out-of-phase, pre-existing-directory (`.pytest-temp-verifier/`) artifact
rather than a Phase 17 defect, and decide whether `nyquist_compliant: false` is an acceptable
closing state for this phase.

expected: A developer ruling on the disposition `17-RECONCILIATION-DECISIONS.md` section 12 already investigated and recorded (root cause: `.pytest-temp-verifier/` predates this plan, confirmed independently by the verification's own directory-timestamp check, Sep 11 16:09-16:10, against Phase 17 execution starting 2026-09-12 01:53).

why_human: `17-06-SUMMARY.md`'s own coverage table marks this item `human_judgment: true` with the
identical rationale -- no automated check settles whether this scope determination is adequate;
that is deliberately left to `/gsd-verify-work`.

result: [pending]

## Summary

total: 2
passed: 0
issues: 0
pending: 2
skipped: 0
blocked: 0

## Gaps
