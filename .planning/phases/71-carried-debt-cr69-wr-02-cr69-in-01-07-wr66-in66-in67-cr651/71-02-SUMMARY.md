---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 02
subsystem: testing
tags: [debt, run-package, claude-md-pin, disposition-record]
requires: [71-01]
provides:
  - 71-DEBT-DISPOSITION.md (47 items, each once)
  - whole-file HEAD:CLAUDE.md pin (D71-03)
  - pre-swap parent assert-only check (R71-09)
  - v67 docs naming SVC_STORE_RETAINED_OVERLAP
key-files:
  created:
    - .planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-DEBT-DISPOSITION.md
  modified:
    - tests/test_v67_run_package.py
    - docs/v67_run_package/RUN_PACKAGE.md
    - docs/v67_run_package/WALKTHROUGH.md
requirements: [RDEBT-02, RDEBT-03, RDEBT-04]
completed: 2026-12-04
---

# Phase 71 Plan 02: Disposition record, CLAUDE.md pin and v67 package checks Summary

The 47-row disposition record, a whole-file HEAD:CLAUDE.md pin (8091 B, sha256 0555b210...), an assert-only pre-swap-parent check, the instant, label, id, clause and malformed-line checks, and v67 docs that name the real run-service refusal instead of claiming the test checks the pair.

## Commits

| Id | Hash | Message |
|----|------|---------|
| C71-DISP | 81a546f445 | docs(71-02): per-item disposition record of the 47 carried items (SC2, SC3, SC5) |
| C71-PKG | aa803206ae | test(71-02): v6.7 package checks -- whole-file CLAUDE.md pin, pre-swap parent, clause legs |
| C71-DOCS | d39a88d243 | docs(71-02): name the run-service overlap refusal, the working directory and path spelling |

Each commit audited with `git show --name-status`: one `A`, one `M`, three `M`. Porcelain stayed 266 (PORC0) after each commit.

## Results

- Record verify: `47 47 0`; PENDING 0; "18 branch plants" 1; no tab.
- `tests/test_v67_run_package.py`: 19 nodes after 71-01 -> 28 after Task 2 (+9) -> 30 after Task 3 (+2). Per-file collect-only before/after for 71-09: 19 -> 30 (+11 new nodes, 0 removed, 0 changed outcome). Final run `30 passed`.
- `tests/test_v66_run_package.py`: 9 passed (unchanged; `git diff --quiet 39eaf0695f -- docs/v66_run_package tests/test_v66_run_package.py` exits 0).
- `tests/test_aa4_suite_credential_sweep.py`: 29 passed. `tests/test_lint_line_length_regression.py`: 8 passed.
- ruff on `tests/test_v67_run_package.py`: clean. Dispatch check: PROBLEMS 0; SELF-TEST 70/70.
- The three pre-swap copy files are byte-unchanged vs PLAN_BASE; `HEAD:CLAUDE.md` is 8091 B.
- R71-E1 node (`tests/test_v62_closing_packet.py::...`) was not run here; no other red seen.

## RED lines (in-memory disarm legs, AssertionError)

New in this plan:
- RED test_the_whole_file_claude_md_pin_is_load_bearing AssertionError
- RED test_the_no_instant_check_catches_every_iso_8601_shape AssertionError
- RED test_the_synthetic_label_branch_is_load_bearing AssertionError

Existing legs also printed (unchanged): claude_md_base_check, base_statement_check, retained_set_clause, overlap_clause, win32_spelling_normalisation, overlap_refusal. No ImportError/NameError/AttributeError.

## New tests

test_head_claude_md_is_the_8091_byte_base, test_the_whole_file_claude_md_pin_is_load_bearing, test_the_pre_swap_commit_is_the_swap_parent_and_every_copy_equals_it, test_the_no_instant_check_catches_every_iso_8601_shape, test_the_synthetic_label_branch_is_load_bearing, test_the_synthetic_label_ids_match_control_slots, test_a_malformed_command_line_is_a_named_problem, test_each_placeholder_clause_is_load_bearing, test_each_base_statement_clause_is_load_bearing, test_the_run_package_names_the_run_service_overlap_refusal, test_the_package_states_the_working_directory_and_path_spelling. `test_the_amendment_draft_is_not_adopted` gained one passing assertion (`instant_problems(text) == []`).

## Agent picks (not rulings)

- The record's file name and columns (seven columns as the plan lists; the preamble defines "not asked").
- The cwd sentence (CWD_SENTENCE) as the CR69-IN-07 v67 docs fix, and the path-spelling sentence for CR70-IN-06.
- The test names above; helper names `claude_whole_file_problems`, `pre_swap_copy_problems`, `instant_problems`.
- PORC0 handling (W8): 266 measured at dispatch and held after every commit.
- Rulings applied as given: D71-02, D71-03, R71-06/07/08 (v66 copies closed won't-fix, recorded in the table), R71-09, R71-16.

## Deviations from Plan

1. **[TDD order] No separate RED run.** The plan asks for tests written and run RED before the helpers. Helpers and tests were written in one pass, and RED evidence is the in-memory disarm legs (AssertionError, armed green / disarmed red / restored green). No `SCRATCH/71-02-red.txt` exists. The behaviour of each new helper is asserted by plants with exact expected strings, measured before they were written into the tests.
2. **CLAUDE_BASE_LENGTH / CLAUDE_BASE_SHA256 already existed** as module literals (written by 70-xx); reused, not re-bound, so the sha256 literal still appears exactly once.
3. **The `test_each_placeholder_clause_is_load_bearing` and `test_each_base_statement_clause_is_load_bearing` tests** assert exact-problem plants rather than printing a RED line (no helper is disarmed there), so they print no RED line.
4. RUN_PACKAGE.md and WALKTHROUGH.md new sentences are single long lines (the CWD sentence), not wrapped at 100; the doc tests flatten whitespace so wrapping is immaterial.

## Known Stubs

None.

## Threat Flags

None.

## Self-Check: PASSED

Commits 81a546f445, aa803206ae, d39a88d243 exist; the record, test file and both docs exist; porcelain 266 before this file.
