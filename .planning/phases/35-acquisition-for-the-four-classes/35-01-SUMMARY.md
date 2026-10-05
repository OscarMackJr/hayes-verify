---
phase: 35-acquisition-for-the-four-classes
plan: 01
subsystem: evidence-acquisition
tags: [demo2, supplied-artifact-seam, six-class-orchestrator, R35-P1]
requires: []
provides:
  - demo2_supplied_artifact_seam (SuppliedArtifactSeam, evidence_authority_disclosure)
  - demo2_evidence_acquisition (acquire_six_class_evidence, observation_binding_problems)
key-files:
  created:
    - src/hayes_verify/demo2_supplied_artifact_seam.py
    - src/hayes_verify/demo2_evidence_acquisition.py
    - tests/test_demo2_supplied_artifact_seam.py
    - tests/test_demo2_evidence_acquisition.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
requirements: [ACQ-01, ACQ-02, ACQ-03, ACQ-04, ACQ-05]
status: INCOMPLETE - Task 3 step 7 (DEMO-0 run) was cut off; see below
---

# Phase 35 Plan 01: Seam and six-class orchestrator Summary

Two pure modules (digest-bound supplied-artifact seam for the four supplied classes; six-class
orchestrator with per-class status) landed in one commit with the R35-P1 SEC-23-01 bump 45 to 47.

## Commits

- `7ce67c2e2e` feat(35-01): the single R35-P1 landing commit (two modules, two test files,
  boundaries edit, two shard rows, RED ledger).
- `69b611ef37` docs(35-01): Task 3 gates and the cut-off DEMO-0 run recorded in the ledger.

## Results (pytest final summary lines)

- `tests/test_demo2_supplied_artifact_seam.py`: 64 passed. `tests/test_demo2_evidence_acquisition.py`:
  49 passed (together `113 passed in 1.06s`).
- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 7.13s`.
- `tests/test_suite_shard_partition.py`: `11 passed in 1.99s`.
- `tests/test_demo3_w1_reach.py`: `5 passed in 84.81s (0:01:24)`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 7.58s`.
- S5 byte-stability command: `EXIT=0`. Porcelain count 265 equals N0 after both commits.
- Boundaries diff: 9 added, 2 removed lines (the `== 45` assertion and the docstring closing line).
- RED/GREEN legs (disclosure always-AGREE disarm; observation-binding `return []` disarm; tripwire
  45 vs 47) are verbatim in `35-RED-OBSERVATIONS.md`, sha256 before and after equal in both disarms.

## OPEN: DEMO-0 run not completed (template rule 14, cut-off run)

Task 3 step 7 (`tests/test_demo0_*.py`, Phase 15 token check, S13 id comparison) did NOT produce a
result. Two background launches were stopped by the harness at its background time limit with no
final summary line (the second, with the maximum timeout argument, reached 90% and showed two `F`
marks at about 83 to 84%). No failed node id is known. T-35-12 is unverified by this plan. This is a
developer stop; no agent has explained it away or ruled on it. A rerun needs a way past the 30-minute
background limit (for example the shard procedure, run by the orchestrator).

## Deviations from Plan

- None in code. Two lint notes: `# noqa: UP035` was added to the two `typing` imports because the
  plan fixes the import allowlist to `typing` (ruff prefers `collections.abc`).
- The orchestrator's record-shape position rejects extra record keys (frozen schema
  `additionalProperties: false`), stricter than demo1a's non-empty-string check.
- A small scratch script was written by heredoc into the scratchpad (S6 prefers the Write tool);
  nothing under the repository was affected.

## Known Stubs

None.

## Threat Flags

None. No network, file or provider capability enters either module (import closures
`{__future__, hashlib, typing}` and `{__future__, typing}`, enforced by named tests).

## Self-Check: PASSED (landing commit and ledger commit exist in git log; files present; DEMO-0
open item disclosed above)
