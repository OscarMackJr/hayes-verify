---
phase: 32-demo-1-acceptance-certification
plan: 09
subsystem: acceptance-record
tags: [demo1b, acceptance, record, governance]
requires: [32-07, 32-08]
provides:
  - docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json
affects: [32-phase-close]
key-files:
  created:
    - docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json
  modified:
    - tests/test_demo1b_acceptance_gate_record.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
requirements: [ACCEPT-03]
completed: 2026-10-03
---

# Phase 32 Plan 09: Acceptance record Summary

The closed JSON acceptance record, built by `build_acceptance_record` from the checkpoint blob at the ruling commit R, committed together with the test that binds it to R, the packet, its view and the replay record.

## Values (copied from command output)

- R: `fc2ac0c8889a691b575644f48e557d4777b4b6fe`
- Record sha256: `3cc8419da8a24f683d30351374b2b624f23911d0fabd23c8ee73e39aed67ec29`
- `acceptance_state`: `ACCEPTED`; `phase_may_close`: `True` (command output `ACCEPTED True`)
- Item states as built: ACCOUNTED `MEETS`, TRACEABLE `MEETS`, ACCEPTANCE `MEETS`
- Acceptance one-liner: `True True []`

## Commits

- `18c30ffb26` feat(32-09): the record, the binding test and the Task 1 ledger section
- `a5f0d85e6c` docs(32-09): the Task 2 ledger section
- The checkpoint record is byte-unchanged since R: `git diff --quiet fc2ac0c888 HEAD -- <record>` printed `EXIT=0`.

## Pytest

| Run | Result | Pre-registered |
|-----|--------|----------------|
| gate file with the record | `40 passed in 10.93s` | 40 |
| Task 1 verify (4 files) | `82 passed in 37.72s` | 0 failed |
| Run 1 (replay, packet, gate) | `105 passed in 92.73s` | 105 |
| P32-S2 (1) | `92 passed in 8.98s` | 0 failed |
| P32-S2 (2) DEMO-0 | `1119 passed in 3412.72s` | 0 failed |

RED: four per-check disarms of the committed record, each a failing assertion of the binding test, each restored to its backup sha256 (ledger section `## 32-09 Task 1 -- acceptance record`).

## Deviations from Plan

- The record is written as `_canonical_text(record) + "\n"`, so it ends in one LF like its sibling JSON files; the plan said "canonical text" without stating the trailing newline. The binding test pins the same bytes.
- A first DEMO-0 launch was stopped by the harness's default background limit; it was relaunched once with the 7200000 ms timeout.
- The test file's one added import (`blob_at_commit`) extends an existing import from `hayes_verify.demo1a_profile_consumption_gate`; no new sibling import.

## Threat Flags

None.

## Self-Check: PASSED

Record, test, ledger and both commits exist; final `git status --porcelain | wc -l` is 265.

The orchestrator's own steps remain: the close-condition command over the committed record, the full suite once, the verifier, the security audit, ACCEPT-01..03 ticked by hand, and the phase closed by hand.
