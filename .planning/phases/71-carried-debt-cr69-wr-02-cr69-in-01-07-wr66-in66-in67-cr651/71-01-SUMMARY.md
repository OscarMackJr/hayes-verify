---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 01
subsystem: run-service-entry
tags: [overlap-refusal, path_key, exact-type, applicability-pin, load-bearing]
requires: []
provides:
  - "run_service_entry.main refuses an overlapping store root and retained set (SVC_STORE_RETAINED_OVERLAP, exit 35)"
  - "run_service_entry._applicability_bound exact-types the manifest and its control ids"
affects: [71-02, 71-09]
key-files:
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_v67_run_package.py
    - tests/test_run_service_applicability_pin.py
requirements-completed: []
duration: not recorded
completed: 2026-12-04
---

# Phase 71 Plan 01: Run-service entry (overlap refusal, exact-typed manifest) Summary

`main` now refuses, before reading any file, a store root and retained set that overlap either
way, on one shared lexical normaliser (`path_key`, Win32 dots, spaces, `\\?\` and `\\.\` prefixes,
case, `..`); `_applicability_bound` now exact-types the manifest and its control ids; the AST pin
names the two `dict.get` keys and the widened subjects.

## Commits

| Id | Hash | Message |
|----|------|---------|
| C71-OVL | 56c5ded5ee | fix(71-01): run service refuses an overlapping store root and retained set (CR70-WR-01/02, D71-02) |
| (lint follow-up) | 77aaee3362 | style(71-01): wrap the main docstring to the 100-column limit |
| C71-I1 | 496da4c1fb | fix(71-01): exact-type the applicability manifest and name the pinned keys (CR651-I1, CR651R2-I1/I2, CR651R3-I1, CR651-I2) |

`git show --name-status --format=` audits: 56c5ded5ee = `M run_service_entry.py`, `M test_v67_run_package.py`;
77aaee3362 = `M run_service_entry.py`; 496da4c1fb = `M run_service_entry.py`,
`M test_run_service_applicability_pin.py`. Porcelain count was 266 (= PORC0) after every commit.

## RED evidence (assertion failures only; ImportError/NameError/AttributeError count 0)

Task 1 (`71-01-red.txt`): `4 failed, 15 deselected in 0.39s` -- the overlap normaliser table test,
the Win32 spelling leg, the named refusal test and its load-bearing leg, each an AssertionError
(`entry._store_retained_overlap is missing` / wrong reason code), via the `getattr` + `callable` assertion.

Task 2 (`71-01-pin-red.txt`): `3 failed, 1 passed, 46 deselected in 0.77s` -- the AST test (missing
subjects), the manifest refusal test (subclass was bound), the manifest load-bearing leg. The
fresh-run `TEST_ONLY_SEAM` liar test passed in RED by design: the stamp's exact-type check already
existed (CR651-C1); it is a committed regression plant, and its loosened leg did seal (no STOP).

## Load-bearing legs (armed green, disarmed AssertionError, restored green, in memory)

`RED test_overlap_refusal_is_load_bearing AssertionError`;
`RED test_the_win32_spelling_normalisation_is_load_bearing AssertionError`;
`RED manifest_type AssertionError`; `RED ids_type AssertionError`;
`RED test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run AssertionError`.

## Entry globals added (exactly six)

`PureWindowsPath`, `SVC_STORE_RETAINED_OVERLAP`, `_EXTENDED_PREFIXES`, `_store_retained_overlap`,
`path_key`, `paths_overlap`.

## Task 3 verify set: summary lines verbatim (SCRATCH `71-01-v<k>.txt`)

| k | file | summary |
|---|------|---------|
| 1 | test_run_service_command.py | 21 passed in 6.94s |
| 2 | test_run_service_retained_entry.py | 9 passed in 4.07s |
| 3 | test_run_service_retained_gaps.py | 20 passed in 7.35s |
| 4 | test_run_service_single_use.py | 10 passed in 2.75s |
| 5 | test_run_service_entry.py | 45 passed in 17.90s |
| 6 | test_run_service_entry_gates.py | 19 passed in 2.82s |
| 7 | test_run_service_applicability_pin.py | 50 passed in 10.75s |
| 8 | test_run_service_crash_matrix.py | 696 passed in 238.25s (0:03:58) |
| 9 | test_v67_run_package.py | 19 passed in 6.45s |
| 10 | test_ems_v2_output_regen.py | 46 passed in 187.39s (0:03:07) |
| 11 | test_ems_v2_decision_reader_purity.py | 16 passed in 2.47s |
| 12 | test_v6_closing_packet.py | 50 passed in 223.53s (0:03:43) |
| 13 | test_demo1a_profile_boundaries.py | 23 passed in 3.25s |
| 14 | test_v66_run_package.py | 9 passed in 0.29s |
| 15 | test_lint_line_length_regression.py | 8 passed in 2.79s |
| 16 | test_run_service_duplicate.py | 13 passed in 4.28s |
| 17 | test_run_service_entry_sources.py | 12 passed in 2.14s |
| 18 | test_run_service_identity.py | 6 passed in 1.82s |
| 19 | test_run_service_ledger.py | 21 passed in 2.26s |
| 20 | test_run_service_replay.py | 14 passed in 10.10s |
| 21 | test_run_service_resume.py | 53 passed in 15.69s |
| 22 | test_run_service_retained.py | 13 passed in 29.15s |
| 23 | test_run_service_retained_closure.py | 5 passed in 0.99s |
| 24 | test_run_service_retained_gaps_two.py | 20 passed in 4.04s |
| 25 | test_run_service_retained_gates.py | 14 passed in 7.98s |
| 26 | test_run_service_retained_recovery.py | 8 passed in 3.84s |
| 27 | test_run_service_retained_seal.py | 9 passed in 3.62s |
| 28 | test_riskmvp_fetch.py | 44 passed in 3.50s |
| 29 | test_v62_closing_packet.py | **1 failed, 23 passed in 125.68s (0:02:05)** |

The `grep -ln run_service_entry tests/test_run_service_*.py` re-run at dispatch lists 20 files, all
within runs 1-29. Dispatch check: `PROBLEMS 0`; `SELF-TEST 70/70`.

### Run 29 failure (reported, not repaired)

`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
fails at byte 1068: the committed packet carries `FIG sc5_claude_md_diff_exit = 0 | source:
CLAUDE.md@9626182ab3`, the render from HEAD carries `= 1 | source: CLAUDE.md@308938b7f3`. This is
the CLAUDE.md-versus-v6.1-opening diff figure, which depends on CLAUDE.md and the git history, not
on any file this plan touched (CLAUDE.md is unmodified in the working tree). It matches the
project-memory record that the v6.1/v6.2 closing-gate HEAD pins turned red after the CLAUDE.md
swap commit e1d67fed21 (Phase 70 ruled them). It was not measured at PLAN_BASE (no checkout verb is
allowed), so the "pre-existing" reading rests on that diagnosis (`71-01-diag.py`), not on a
before/after run. The orchestrator should confirm it against the expected-red list.

## Collect-only counts (for 71-09's shard manifest; `tests/suite_shards.json` not edited here)

| file | before | after | delta |
|------|--------|-------|-------|
| tests/test_v67_run_package.py | 15 | 19 | +4 |
| tests/test_run_service_applicability_pin.py | 47 | 50 | +3 |
| tests/test_run_service_entry_gates.py | 19 | 19 | 0 |

Plan-named outcome changes: none (additions only). Total new nodes: 7.

## Agent picks (not rulings)

- Code name `SVC_STORE_RETAINED_OVERLAP` mapped to exit 35 (agent pick, not a ruling).
- The check sits in `main`, not `run()` (agent pick, not a ruling).
- The mismatch clause stays a package template check, delegating to `entry.path_key` (agent pick, not a ruling).
- PORC0 handling per W8 (agent pick, not a ruling).
- CR651R2-I1: the committed fresh-run plant `_liar_seam_stamp_records`, not added to EXACT_PLANTS (plan's agent pick).

## Deviations from Plan

1. **[Process] Lint follow-up commit 77aaee3362.** A `;` instead of `&&` after the ruff step let
   C71-OVL (56c5ded5ee) be committed with two over-length docstring lines in `main` (E501, and the
   line-length regression gate test failed). I fixed it with a separate follow-up commit (no amend,
   per the rules); ruff and `tests/test_lint_line_length_regression.py` are clean from 77aaee3362.
   Plan said two commits; there are three.
2. **[Pre-registered fact] Line numbers off by 1 to 2.** The plan's `if not isinstance(manifest,
   dict):` is at :586 (plan :584) and the `main` `_paths_absolute` `if` at :2090 (plan :2091). Content,
   structure and every other figure matched; judged cosmetic and proceeded.
3. **[Acceptance criterion wrong] `grep -c "isinstance(manifest"` prints 1, not 0.** The remaining
   hit is `_corpus_matches` (:638, outside this plan's edit and outside CR651-I1); left alone.
   `type(manifest) is not dict` prints 1 as required.
4. Run 29 failure above (pre-existing, unrelated to this plan's files).

No Known Stubs. No new threat surface beyond the plan's threat model.

## Self-Check: PASSED

Files and commits (56c5ded5ee, 77aaee3362, 496da4c1fb) exist; porcelain 266 before this SUMMARY.
