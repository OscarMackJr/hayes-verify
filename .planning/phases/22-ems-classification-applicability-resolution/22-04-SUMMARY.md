---
phase: 22-ems-classification-applicability-resolution
plan: 04
subsystem: governance
tags: [interpreter-binding, t-1-28, origin-main, d22-05, d22-08, non-vacuity, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-03's resolve_every_control, uncited_resolutions and the D22-08 synthetic fixture helpers in tests/test_demo1a_applicability_resolution.py"
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "20-06-SUMMARY.md's committed J11 tables, the source the D22-05 record is asserted equal to"
  - phase: 21-contracts-the-contracts-review-gate
    provides: "tests/test_demo1a_phase21_governance.py as the shape copied; 21-DECISION-RECORD.md per-row dispositions quoted verbatim"
provides:
  - "tests/test_demo1a_phase22_governance.py: the T-1-28 sweep over every 22-*.md, empty exclusion set asserted empty, superseding Repository override 20"
  - "22-ORIGIN-MAIN-ROWS.md: the D22-05 record of all six classification-and-applicability rows, with technical and final states and a reason each"
  - "Five tests: the record equals Phase 20's parsed family, an omitted-row and technical-for-final leg, non-empty reasons, no demo1a module draws on any row, and the D22-08 phase-close re-exercise"
affects: [23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 7200
  tasks: 2
  commits: 2
  plan_head_before: 3986512c32bbd0123c9dc1845713017d2f862215

tech-stack:
  added: []
  patterns:
    - "A record asserted equal to a family parsed from another phase's committed table, not to a literal list typed into the test"
    - "Disposition equality checked on the (technical, final) pair, so a technical state written where the final state belongs is caught"

key-files:
  created:
    - tests/test_demo1a_phase22_governance.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-ORIGIN-MAIN-ROWS.md
    - .planning/phases/22-ems-classification-applicability-resolution/22-04-SUMMARY.md
  modified:
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The record's path column copies Phase 20's own path spelling (module rows are bare basenames under src/hayes_verify/), so set equality needs no path rewriting"
  - "The equality helper compares (technical, final) per path as well as the path set, which makes T-22-42's technical-for-final substitution testable rather than documentary"
  - "The injected-line leg uses an in-memory copy of 22-CONTEXT.md, so the sweep is shown firing on a real phase document's text"
  - "The Task 1 RED record elides the injected line's text, because quoting it contiguously would make the RED file trip the sweep it documents"

patterns-established:
  - "A phase's governance sweep ships with an empty exclusion set and a test asserting it is empty; an offending document is fixed, not exempted"

requirements-completed: []
---

# Phase 22 Plan 04: Phase 22 Governance Sweep and the D22-05 Origin/Main Record Summary

**Every `22-*.md` document is now swept for an unbound interpreter by a named test. The test uses the detectors imported from `test_demo0_phase_governance`, and its exclusion set is empty and asserted to be empty. This supersedes Repository override 20's hand-run one-liner. All six classification-and-applicability rows of Phase 20's table are recorded with their measured technical and final states and a reason each. A test asserts that the record equals the family parsed from `20-06-SUMMARY.md`, and another asserts that no `demo1a_*.py` module names any of those rows. At phase close, the resolver still reaches `NOT_APPLICABLE` and `APPLICABLE`.**

## Performance

- **Started:** 2026-09-18 (about 21:50 UTC)
- **Completed:** 2026-09-18 (about 22:50 UTC; most of the time was the two backgrounded plan-end runs)
- **Tasks:** 2 of 2
- **Files:** 2 created and 2 modified, plus this SUMMARY

## Task Commits

| Task | Commit | Files |
|------|--------|-------|
| 1: Phase 22 interpreter sweep | `96edb06798` (`test(22-04)`) | `A tests/test_demo1a_phase22_governance.py` |
| 2: D22-05 record, equality test, phase-close re-exercise | `0a7f2f63e2` (`feat(22-04)`) | `A .planning/phases/22-ems-classification-applicability-resolution/22-ORIGIN-MAIN-ROWS.md`, `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

Each commit's `git show --name-status --format= HEAD` listed exactly the files above.

## Ground truth check (before any edit)

The orchestrator's pre-registered figures were reproduced before work began:

- Applicability file: 90 tests collected. The `tests/test_demo1a_*.py` glob: `757 tests collected in 1.26s`, across 21 files.
- `src/hayes_verify/demo1a_*.py` names none of the six paths or basenames (the grep printed nothing, exit 1).
- Phase 20's table carries six rows in the family, with the states the orchestrator listed.

No figure differed, so nothing was re-measured under override 13.

## Test and verification results (verbatim summary lines)

| Run | Result |
|-----|--------|
| Task 1 RED (in-memory injection into `22-CONTEXT.md`) | `1 failed, 5 deselected in 0.13s` |
| Task 1 verify 1, `tests/test_demo1a_phase22_governance.py` | `6 passed in 0.12s` |
| Task 1 verify 2, the plan's bound one-liner | printed `10 [] 0`, then `EXIT=0`. Rerun after Task 2: `11 [] 0`, then `EXIT=0` |
| Task 2 RED (the record missing `tests/test_onboarding_classification.py`) | `4 failed, 1 passed, 90 deselected in 3.53s` |
| Task 2 verify 1, applicability file plus phase22 governance (backgrounded) | `101 passed in 81.36s (0:01:21)` (95 + 6; 22-03 recorded 90) |
| **Plan-end glob, `tests/test_demo1a_*.py` (22 files, backgrounded)** | **`768 passed in 632.53s (0:10:32)`** = 757 + 11 new (6 governance + 5 applicability) |
| **DEMO-0 regression (`tests/test_demo0_*.py`, 31 files, plus `tests/test_portfolio_enforced_claim_gate.py`, backgrounded)** | **`1133 passed in 1346.97s (0:22:26)`** |
| ruff on each edited `.py` file | `All checks passed!` for both files |
| `tests/test_lint_line_length_regression.py`, after each task commit | `1 failed, 7 passed`. This is the carried-debt baseline and is unchanged: the one failure is the pinned `demo1a_reconciliation.py` debt, and neither new file introduced a line over 100 columns |
| `git grep -n -e "def _line_has_offending" -- tests/test_demo1a_phase22_governance.py` (run after staging) | printed nothing, exit 1 |
| CR bytes in every `22-*.md` | `CR 0` for all 11 documents |
| `22-RED-OBSERVATIONS.md` section count / removed lines | 10 sections; `git show --numstat` gives `74	0`; `grep -c "^-[^-]"` gives `0` |
| `git diff --quiet -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` | `EXIT=0` after each task |
| `git -C ../ems status --porcelain`, redirected | `EXIT=0`, 116 lines (unchanged) |
| Porcelain count | 265 after each commit (266 before Task 1's commit, the new untracked file included) |

`tests/test_demo1a_phase22_governance.py` passed as part of the plan-end glob. It replaces override 20's retired one-liner.

## What was built

**Task 1.** `tests/test_demo1a_phase22_governance.py` copies `tests/test_demo1a_phase21_governance.py` in shape. Its differences:

- `_EXCLUDED_DOCUMENTS` is `frozenset()`. `test_the_phase_twenty_two_sweep_carries_no_exclusion` asserts that its length is 0 and that the scanned set equals the globbed set.
- There is no pinned-offending-line test, because nothing is excluded.
- `_EXPECTED_PLAN_FILES` names 22-01..22-04 explicitly. The withheld-plan leg withholds `22-03-PLAN.md`.
- The injected-line leg injects both detector routes into an in-memory copy of `22-CONTEXT.md` and asserts the exact `(line_number, line)` reported.

**Task 2.** `22-ORIGIN-MAIN-ROWS.md` contains a header, a six-row table (path, technical, final, reason) and the "Correction, measured 2026-09-18" paragraph. The Phase 21 dispositions are quoted verbatim from `21-DECISION-RECORD.md`: for `effective_applicability_snapshot.schema.json`, `onboarding_classification.py`, and both onboarding test files. `onboarding_applicability.py`'s blocked-pending-authority final state is recorded as corroboration of D22-07, and labelled corroboration rather than authority. `classification_snapshot.schema.json` has no Phase 21 row to quote, because D6's table carries only final-state adapt rows, and the record says so. Five tests were appended to `tests/test_demo1a_applicability_resolution.py`, as named in the plan. The equality helper reports three kinds of problem: omitted rows, invented rows, and per-path `(technical, final)` mismatches.

## Threat model: every `mitigate` row's named check exists

| Threat | Named check | Exists |
|--------|-------------|--------|
| T-22-37 | `::test_no_phase_twenty_two_document_invokes_a_bare_python`, `::test_the_bare_python_sweep_fires_on_an_injected_line`, `::test_the_bound_interpreter_is_not_flagged` | yes, `tests/test_demo1a_phase22_governance.py` |
| T-22-38 | Task 1 acceptance `git grep` for a local detector definition; docstring rule | yes, printed nothing |
| T-22-39 | `::test_the_phase_twenty_two_sweep_carries_no_exclusion` | yes |
| T-22-40 | `::test_every_phase_twenty_two_plan_is_reached_by_the_scanner`, `::test_the_scanner_reach_check_fires_on_a_withheld_plan` | yes |
| T-22-41 | `::test_the_origin_main_record_names_every_classification_and_applicability_row`, `::test_the_origin_main_record_equality_check_fires_on_an_omitted_row`, `::test_every_recorded_origin_main_row_carries_a_non_empty_reason` | yes, `tests/test_demo1a_applicability_resolution.py` |
| T-22-42 | Record header plus both state columns | yes. The equality helper also compares the `(technical, final)` pair, and the omitted-row leg relabels `onboarding_applicability.py`'s final state as adapt and observes the mismatch reported |
| T-22-43 | `::test_no_shipped_demo1a_module_draws_on_an_origin_main_row` | yes, with an in-test injected-import leg |
| T-22-44 | `::test_the_phase_closes_with_both_resolving_branches_still_reachable` and the glob run | yes, 768 passed |
| T-22-45 | `git diff --quiet` on the three tracking files; name-status per commit | yes, `EXIT=0` |
| T-22-46 | CR count over every `22-*.md` | yes, all `CR 0` |
| T-22-47 | Removed-line count and ten sections | yes, 0 removed, 10 sections |
| T-22-48 | `../ems` porcelain redirected and counted | yes, 116 before and after. See deviation 3 for the `git diff` half |

## Deviations from Plan

1. **[Disclosure] Removed-line count substitution (hard rule 10).** The plan's literal `grep -c "^-"` over the `git show` output prints `1`, because it counts the `--- a/` header line. The substituted `grep -c "^-[^-]"` prints `0`, and `git show --numstat` prints `74	0`. Both show zero removed lines.
2. **[Disclosure] The Task 1 RED quote is verbatim except for one elision.** The injected line's text in the failing assertion is replaced by `<injected line>` in `22-RED-OBSERVATIONS.md`. Quoted contiguously, it would be an unbound invocation inside a `22-*.md` document, and the new sweep would fail on its own RED record. The RED section says this where the elision occurs. The truncated `assert [...] == []` line pytest printed is quoted unaltered.
3. **[Disclosure] `git diff --quiet -- ../ems` cannot run from this repository.** Git answers `fatal: ../ems: '../ems' is outside repository` with exit 128, so it can never print `EXIT=0`. The plan's other half of that criterion was run instead: `git -C ../ems status --porcelain` redirected to a scratchpad file, git's own `EXIT=0`, and 116 lines. This is unchanged from the task-start count, so `../ems` is unmodified. The part of T-22-48's mitigation that uses `git diff` is therefore not executable as written, and the orchestrator may want to reword it for later phases.
4. **[Rule 1 - own edit] One scratch edit to the new test file was corrected before any run.** A shell here-document rewrite of the injected-line test turned an escaped newline into a literal line break. It was fixed by hand with the Edit tool. The file was untracked at the time, and no committed file was affected. The later append of Task 2's tests was written with the Write tool into the scratchpad and appended through the bound interpreter.
5. **[Note] `ruff format --check` would reflow one `if` in `_offenders`.** This is the same layout `tests/test_demo1a_phase21_governance.py` carries. Override 8's contract is `ruff check` plus the line-length gate, and both hold, so the layout was kept identical to the file it copies.

No threat-model check named by the plan is missing. No human checkpoint arose, and no ruling was authored. No tracking file was edited, and no tracking helper was called.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_demo1a_phase22_governance.py`, `22-ORIGIN-MAIN-ROWS.md`: FOUND
- Commits `96edb06798`, `0a7f2f63e2`: FOUND in `git log`
