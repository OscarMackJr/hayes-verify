---
phase: 33-governed-suite-runtime-sharded-full-suite
verified: 2026-10-04T00:00:00Z
status: passed
score: 3/3 must-haves verified
overrides_applied: 0
---

# Phase 33: Governed Suite Runtime (Sharded Full Suite) Verification Report

**Phase Goal:** The governed full suite fits the 2-hour in-session limit with measured headroom by running as serial shards from one committed manifest, with no pytest configuration change, and the sharded run is proven to be the same suite as the unsharded one.
**Status:** passed. **Re-verification:** No.

## Observable Truths

| # | Truth (ROADMAP SC) | Status | Evidence |
|---|---|---|---|
| 1 | One committed manifest, explicit files per shard, recorded shard wall-clock inside 2 h with headroom, pyproject unchanged, no conftest.py | VERIFIED | `tests/suite_shards.json`: 3 shards (59/60/60 files), `measured: true`, seconds 2375.44 / 2321.62 / 2423.84 (all under 3600; headroom at least 1176 s vs the 60-minute ceiling, over 75 min vs 2 h). I re-read the final line of each raw shard output: identical to the manifest and record. `git diff --quiet -- pyproject.toml` exit 0; `git diff --quiet 92f3cde3df HEAD -- pyproject.toml src schemas contracts .gitignore` exit 0; no `conftest.py` or `tests/conftest.py`. Procedure command form uses `-p tests.aa4_suite_netblock` (bound interpreter; checked by `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags`). |
| 2 | Named partition test: disjoint, union = every `tests/test_*.py`, nothing unassigned, counts sum; planted negative | VERIFIED | I ran `pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py`: 11 passed (0.81 s; zero other pytest processes beforehand). My independent check: 179 files listed, 179 unique, 179 on disk, set equal. Collected 1985 + 1443 + 1567 = 4995 = `unsharded_collected`. Planted negatives: `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file`, `test_the_collection_partition_check_reports_an_overlap_and_a_gap`. RED observations are in 33-RED-OBSERVATIONS.md. |
| 3 | Sharded run reproduces the unsharded baseline once, measured both ways | VERIFIED | Raw outputs: baseline `9 failed, 4985 passed, 1 skipped`; shards 5/1980/0 + 2/1440/1 + 2/1565/0 sum to 9/4985/1. I re-ran `suite_shard_tools.py compare` on the raw files: `PROBLEMS 0`. The record also holds an independent node-id comparison (equal, no duplicates). Commits A b026b118d2, B a810ee0753, S 1cae823e56 and R 37cc34abe1 all exist. `git diff --name-only A B` shows only `tests/suite_shards.json`. The nine failures are the pre-registered known ones, placed by balance only. |

**Score:** 3/3

## Requirements Coverage

| Requirement | Plans | Status | Evidence |
|---|---|---|---|
| SUITE-01 | 33-01..03 | SATISFIED | Truth 1 |
| SUITE-02 | 33-01..03 | SATISFIED | Truth 2 |
| SUITE-03 | 33-02, 33-03 | SATISFIED | Truth 3 |

All three IDs are in REQUIREMENTS.md (ticked `[x]`, traceability "Complete"). No orphaned requirements for Phase 33.

## Threat-Model Mitigation Audit (CLAUDE.md rule)

Every `mitigate` row in plans 01, 02 and 03 names an enforcing check. Each named test exists in the tree: the partition-file tests above, plus `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`, `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob`, `test_no_real_credential_or_key_material_in_the_repository`, `test_no_tracked_python_file_carries_an_over_length_line`, `test_the_gate_surface_and_the_ruff_config_reach_agree`, `test_suite_wide_network_capable_imports_are_confined` (one definition each). Named commands were run and recorded in the run record. The D33-02 checkpoint (T-33-19) is recorded as NOT TRIGGERED (the baseline finished under the limit); the exact line is in notes-33-02.md and the run record. No agent-authored ruling is recorded. I found no mitigation without an enforcing check. I did not audit plan 01 rows past T-33-14 beyond the printed block; none fell outside the pattern.

## Disclosed Deviations (none undermines a criterion)

1. **After-shard check split.** `git diff --quiet -- src tests scripts` returns 1 because of pre-existing Wave 2D edits under `scripts/`. It was split into `src tests` (EXIT=0 after each shard) plus a pinned sha256 of the `scripts/` diff, unchanged across shards. The porcelain count was 265 throughout and is 265 now. This still shows that no shard mutated a file. The check is weaker for `scripts/` than the plan wrote, but it is still enforced by the hash.
2. **Credential-marker grep hit.** One hit on the filename `test_aa4_suite_credential_sweep.py`, a required table row. My grep for `ghp_|BEGIN` over the four records returned 0 hits. No credential material.
3. **Durations tie order.** Equal-seconds rows are sorted by path in the record, but `assign` printed them in another order. This is cosmetic. Predicted loads are `assign`'s own.

## Carried Review Warnings (CR-33-01..06, IN-01/02; 0 Critical)

The `compare` and `collect-check` tools have gaps: they accept a wrong shard count, empty input, and a bracketed-message split. I reproduced some of these via the orchestrator disposition. The phase evidence does not depend on them, because it was cross-checked independently: `collect-check` against the manifest, an independent comparison script, 0 collection errors, and my own re-run of `compare` plus the file-set check. The warnings matter for future re-sharding, not for this goal. CR-33-06 (the tests do not force `measured: true`) is covered at phase close by the recorded command with EXIT=0, and the manifest is `measured: true` now. This is debt, not a gap.

## Limits (stated in the record)

- Each timing was measured once. Wall seconds vary, so the headroom is the margin.
- The 60-minute ceiling is judged on the last measurement, not live.
- Shards ran at commit B with `measured` false. S changed only the manifest's numbers. The 179-file set is identical at A, B and S.
- The unsharded baseline took 1:56:22, only 3m38s under the 2-hour limit. That is the motivation for sharding, and it did not trigger the D33-02 checkpoint.

## Human Verification

None. Every criterion is checkable from fixture tests, committed records and raw outputs.

## Gaps

None.

_Verifier: Claude (gsd-verifier)_
