---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 03
subsystem: design
tags: [DESIGN-02, derivation, fixture-evaluable, live-reachable]
requires: [34-02]
provides: [src/hayes_verify/demo3_support_derivation.py]
key-files:
  created:
    - src/hayes_verify/demo3_support_derivation.py
    - tests/test_demo3_support_derivation.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-RED-OBSERVATIONS.md
requirements: [DESIGN-02]
---

# Phase 34 Plan 03: Pure support derivation Summary

One pure module (typing-only imports) defines fixture-evaluable and live-reachable and derives both
states, with a reason code each, for all 21 rows under any closed ruling; NOT_RULED never moves a
control toward evaluable (proven over all 2187 rulings).

## Commits
- e40dd7f0fd585ed13883df8515992fdc8f574e55 feat: module plus SEC-23-01 bump 44 to 45
- 84df44a68270630c1d5b15db159d1261361e0390 docs: DEMO-0 token check recorded in the ledger
- d6d8ab11a6f1b7023a320a48b7b90116a1ec7d11 test: 12 DESIGN-02 tests, shard row, ledger

## Results
- `tests/test_demo3_support_derivation.py`: 12 passed (first run 2.20s).
- Boundaries file: 23 passed; with the new test and shard partition: 46 passed in 5.90s.
- DEMO-0 (`tests/test_demo0_*.py`): `1119 passed in 3591.27s (0:59:51)`, 0 failed. A first run was
  cut off at 77 percent by the 30 minute default background limit and was not a result.
- Governance run (`tests/test_governance_*.py` plus the credential sweep, 85 tests): `2 failed, 83
  passed in 7.08s`. Failed ids, both in STATE.md's known nine by id:
  `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`,
  `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`.
- Line-length gate after commit: `8 passed in 2.31s`.
- Porcelain count 265 (N0) after every commit; pinned-file and `src schemas contracts` diffs EXIT=0;
  conftest/`tests/__init__.py` ls check 0.

## REDs (details in 34-RED-OBSERVATIONS.md)
SEC-23-01 tripwire (45 vs 44); NOT_RULED mutant and module disarm; constant-False live disarm;
import-allowlist disarm plus planted reaches; fork_consequences off-by-one disarm. Module sha256
identical after each restore. The fork_consequences RED capture lacks the pytest summary line
(filtered); the node failed with the figures mismatch.

## Deviations from Plan
1. [Rule 3 - blocker, orchestrator ruled] The write-time sweep hook bans the whole tokens for the
   state and file-name discovery checks in any `.py` file. The test holds them as split literals
   (`"applicability" + "_state"`, `"live_" + "evaluat"`), per the orchestrator's ruling and the
   precedent at `tests/test_demo1b_contracts.py:75`. A positive control proves the joined strings
   would be detected. No planted-temp-module RED of that one check was run.
2. The module's typing import carries `# noqa: UP035` so the import closure stays `typing` only.
3. The governance run was scoped by me to `tests/test_governance_*.py` plus the credential sweep
   (the plan names no exact list).
4. Ledger shows 3 commits instead of 2 because the DEMO-0 record is its own commit, as planned.

## Threat Flags
None. No network, file or process access in the new module (T-34-09 enforced by the import and
reach tests).

## Self-Check: PASSED
Files and the three commits exist; no background python process is alive.
