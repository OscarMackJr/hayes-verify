---
phase: 12-lint-enforcement
plan: 06
subsystem: linting
tags: [ruff, e501, portfolio, hand-reflow, q12-a, d12-20, full-suite-boundary]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 05
    provides: "AA4 lint surface (26 files, 130 violations) fully discharged; repository running total 104; D12-09 run 1 of 5 (1283 passed, 359.78s)"
provides:
  - "37 of the Phase 9 portfolio group's 43 E501 violations corrected by hand"
  - "The three Q12-A enforced-by marker lines in this group (portfolio_certification_gate.py:82,:109; portfolio_coverage_matrix.py:112) left exactly as-is per the recorded accept-nine ruling"
  - "The three D12-20 irreducible lines in test_portfolio_envelope_boundary_agreement.py (post-reflow :343, :795, :1354) left exactly as-is, unrenamed and unsuppressed"
  - "Repository-wide running total dropped from 104 to exactly 67"
  - "D12-09 full-suite run 2 of 5: 1283 passed, 0 failed, 0 errors, 221.92s wall clock"
affects: [12-07, 12-08, 12-10]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Python backslash-newline string continuation inside a docstring markdown-table row (two rows in test_portfolio_envelope_boundary_agreement.py's degradation table), splitting a physical source line without changing the parsed string's value -- the continuation line starts at column 0 so no extra whitespace is injected into the table cell text, verified by exact-string reconstruction before editing"
    - "def-signature split at the empty parameter list (`def name(\\n) -> None:`) rather than the `-> (\\n    None\\n)` return-type-continuation trick, used for two long test names that were still over 100 columns even with the return-type trick applied"
    - "Decorative `# ====...` section-header dashes trimmed by exactly one character (identical string across all 6 occurrences in the two files that used it), applied with a single replace-all edit per file"

key-files:
  modified:
    - src/hayes_verify/portfolio_certification_gate.py
    - src/hayes_verify/portfolio_coverage_matrix.py
    - tests/test_portfolio_certification_gate.py
    - tests/test_portfolio_envelope_boundary_agreement.py
    - tests/test_portfolio_phase_governance.py
    - tests/test_portfolio_certification_record.py
    - tests/test_portfolio_purity.py
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "Q12-A ruling acted on: accept-nine, verbatim from 12-LINT-MEASUREMENT.md section Q12-A ('accept-nine', developer ruling recorded 2026-09-05, genuinely performed before this execution session per CLAUDE.md's checkpoint-reopening prohibition -- not re-opened, re-presented, or re-ruled here). This group's three lines (portfolio_certification_gate.py:82 and :109, portfolio_coverage_matrix.py:112) were left exactly as they were: unreflowed, unsuppressed, unrenamed, no comment added beside them."
  - "This group corrects 37 of 43 (not 40), leaving 6 residual (3 Q12-A + 3 D12-20), per the accept-nine branch of the plan's own precomputed arithmetic. Running total: 104 -> 67, confirmed by direct re-measurement, not accepted on the plan's word."
  - "tests/test_portfolio_certification_gate.py's <read_first> claim that the file 'carries the literal marker # boundary-fixture: intentionally-malformed' does not hold against the live tree -- confirmed absent both before and after this plan's edits (git show HEAD:tests/test_portfolio_certification_gate.py at session start already carried zero occurrences). The marker exists only in test_portfolio_envelope_boundary_agreement.py, which defines _BOUNDARY_FIXTURE_EXEMPTION_MARKER and _PORTFOLIO_FIXTURE_TEST_FILES (both portfolio test files as the scanned surface); nothing in test_portfolio_certification_gate.py's own fixtures currently needs the exemption, so its absence there is not a defect. This is a plan-time documentation inaccuracy, not something this plan's edits broke -- documented rather than silently rounded past, per this phase's own investigate-and-explain discipline. The substantive fixture-coverage gate ran green in both targeted pytest passes (149 and 142 passed respectively)."

requirements-completed: []

# Metrics
duration: ~55min
completed: 2026-09-06
---

# Phase 12 Plan 06: Portfolio Group Reflow (Q12-A branch, D12-09 run 2 of 5) Summary

**37 of the Phase 9 portfolio group's 43 E501 violations reflowed by hand across all 8 files, honouring the developer's genuinely-performed accept-nine ruling on this group's three Q12-A marker lines and leaving the three D12-20 irreducible lines untouched; repository-wide running total confirmed at exactly 67; D12-09's run 2 of 5 full-suite verification is green at 1283 passed, 0 failed, 0 errors in 221.92s.**

## Performance

- **Duration:** ~55 min
- **Tasks:** 2 completed
- **Files modified:** 8 (3 in Task 1: two `src/` portfolio modules plus their certification-gate
  test; 5 in Task 2: the remaining portfolio test files)

## Q12-A Ruling Acted On

Quoted verbatim from `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` section
Q12-A:

> accept-nine

Recorded there as genuinely performed by the developer on 2026-09-05, before this execution
session began, per `12-CONTEXT.md` § "Q12-A — RULING PERFORMED, 2026-09-05". This plan did not
re-open, re-present, or re-rule that checkpoint — CLAUDE.md § "Never re-open a
genuinely-performed checkpoint" governs, and the ruling was read, not re-obtained.

**Consequence for this group's three lines** — all three were left exactly as they were, with no
edit of any kind, no `# noqa`, and no explanatory comment added beside them:

- `src/hayes_verify/portfolio_certification_gate.py:82`
- `src/hayes_verify/portfolio_certification_gate.py:109`
- `src/hayes_verify/portfolio_coverage_matrix.py:112` (shifted from the plan's stated `:111` by
  one earlier reflow edit landing above it in the same file — confirmed by content, not line
  number: `./.venv/Scripts/python.exe -m ruff check --select E501` on this file reports exactly
  the one marker line, and its text matches the plan's named marker verbatim)

## Accomplishments

- **Task 1** — Reflowed 19 of 22 violations across `portfolio_certification_gate.py` (6 of 8: five
  prose-comment rewraps at what were originally lines 112, 247, 270, 283, 295, one docstring
  rewrap at 184), `portfolio_coverage_matrix.py` (4 of 5: prose-comment rewraps at originally
  104, 174, 177, 197), and `test_portfolio_certification_gate.py` (9 of 9: two decorative
  `# ====` header-dash trims applied to all six occurrences across the file in one edit each,
  one `def`-signature parameter-list split, two docstring/comment rewraps). The two Q12-A marker
  lines in `portfolio_certification_gate.py` and the one in `portfolio_coverage_matrix.py` were
  left untouched. 149 of 149 targeted tests passed
  (`test_portfolio_certification_gate.py`, `test_portfolio_envelope_boundary_agreement.py`,
  `test_portfolio_purity.py`, `test_portfolio_enforced_claim_gate.py`).
- **Task 2** — Reflowed 18 of 21 violations: 6 of 9 in
  `test_portfolio_envelope_boundary_agreement.py` (two docstring markdown-table rows split via
  Python backslash-newline continuation preserving the exact table-row string value, one
  generator-expression `return` bracket-split, one `def`-signature parameter-list split, one
  assert-message parenthesization plus adjacent-string-literal split, one call-chain
  bracket-split), all 6 in `test_portfolio_phase_governance.py` (one list-comprehension
  bracket-split, four decorative `# ====` header-dash trims via one replace-all edit, one
  assert-message adjacent-string-literal split), all 4 in
  `test_portfolio_certification_record.py` (one assignment bracket-split, one f-string
  adjacent-literal split, one slice bracket-split, one ternary-return parenthesization), the 1 in
  `test_portfolio_purity.py` (an assert-message parenthesization), and the 1 in
  `test_portfolio_enforced_claim_gate.py` (a `def`-signature parameter-list split). The three
  D12-20 lines in `test_portfolio_envelope_boundary_agreement.py` were left untouched throughout,
  confirmed by function name after every batch of edits, not merely by line number (line numbers
  shifted repeatedly as fixable lines above them were reflowed). 142 of 142 targeted tests
  passed.
- **Portfolio group closure gate (Q12-A branch).** `./.venv/Scripts/python.exe -m ruff check
  --select E501 --no-cache --output-format concise` over all 8 portfolio files reports exactly
  **6 errors**: the three Q12-A marker lines and the three D12-20 lines, verified by reading each
  reported line's text against the two named exception lists, not by trusting the count alone.
- **Running total gate.** `git ls-files -- 'src/*.py' 'tests/*.py' | xargs
  ./.venv/Scripts/python.exe -m ruff check --no-cache` ends in `Found 67 errors.` — exactly the
  accept-nine branch's predicted value (104 minus this group's 37).
- **Full suite, D12-09 run 2 of 5.** `./.venv/Scripts/python.exe -m pytest -q` launched in the
  background (measured range 8.5–30 minutes; this run took **221.92s / 3:41**): **1283 passed, 0
  failed, 0 errors, 0 skipped.** No other pytest process was running before launch (`tasklist`
  checked clean). Passed count matches plan `12-05`'s own measured 1283 exactly — no drift since
  the AA4-group boundary run, consistent with this plan touching no test collection surface.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Reflow the two portfolio src modules and test_portfolio_certification_gate.py** -
   `17e78b66fd` (fix)
2. **Task 2: Reflow the remaining five portfolio test files; D12-09 run 2 of 5** - `3f5f4eb246`
   (fix)

The full-suite run itself produced no code change and is recorded here, not in a separate
commit.

## Files Modified

- `src/hayes_verify/portfolio_certification_gate.py` — 6 of 8 E501 violations reflowed; the two
  Q12-A marker lines at `:82` and `:109` untouched; `_REQUIRED_ENVELOPE_KEYS`,
  `BLOCKING_RECORDED_STATUS`, `CERTIFICATION_REASON_CODES`, and the check-1..check-5 branch
  structure (including every `return` statement's position inside its `if` branch) untouched
- `src/hayes_verify/portfolio_coverage_matrix.py` — 4 of 5 E501 violations reflowed; the one
  Q12-A marker line (post-reflow `:112`) untouched
- `tests/test_portfolio_certification_gate.py` — 9 of 9 E501 violations reflowed; no verbatim
  developer-statement string touched
- `tests/test_portfolio_envelope_boundary_agreement.py` — 6 of 9 E501 violations reflowed; the
  three D12-20 lines (post-reflow `:343`, `:795`, `:1354`, confirmed by function name) untouched;
  `_ENVELOPE_BOUNDARY_REPO_ROOT`, `_CITATION_SCANNED_FILES`, and the two markdown-table rows'
  string values preserved byte-identical (verified by direct concatenation-equality check before
  editing)
- `tests/test_portfolio_phase_governance.py` — 6 of 6 E501 violations reflowed
- `tests/test_portfolio_certification_record.py` — 4 of 4 E501 violations reflowed
- `tests/test_portfolio_purity.py` — 1 of 1 E501 violation reflowed
- `tests/test_portfolio_enforced_claim_gate.py` — 1 of 1 E501 violation reflowed;
  `_HISTORICAL_CLAIM_TEXTS` (lines 240-345, frozen literal copies) untouched

## Decisions Made

See `key-decisions` in the frontmatter above for the full text of both decisions: the Q12-A
`accept-nine` disposition applied verbatim to this group's three lines, and the plan-time
inaccuracy in `test_portfolio_certification_gate.py`'s `<read_first>` claim about the
`# boundary-fixture: intentionally-malformed` marker's presence (it is absent from that file both
before and after this plan, and was never introduced or removed by this plan's edits — confirmed
against `git show HEAD` at session start).

## Deviations from Plan

**1. [Investigated, not a code defect] `<read_first>`'s claim that
`tests/test_portfolio_certification_gate.py` carries the literal `# boundary-fixture:
intentionally-malformed` marker does not hold.** Found while checking Task 1's acceptance
criterion "the literal marker still appears... with unchanged spelling and spacing." Grepped the
file both after this plan's edits and against `git show HEAD` (the pre-plan committed blob): zero
occurrences either way. The marker exists only in `test_portfolio_envelope_boundary_agreement.py`,
which declares `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` and scans both portfolio test files via
`_PORTFOLIO_FIXTURE_TEST_FILES` for any dict literal needing the exemption — `
test_portfolio_certification_gate.py` currently has nothing requiring it. Not fixed (there was
nothing to fix: nothing was removed, and adding an unnecessary exemption marker to a file with no
malformed literal needing it would be a fabricated control, the opposite of what CLAUDE.md's
threat-model rule asks for). The substantive gate — the AST fixture-coverage test itself — passed
in both targeted pytest runs (149 and 142 tests). Documented per this phase's practice of
investigating and explaining a discrepancy rather than rounding past it.

No other deviations. No `# noqa` of any form was added (D12-08 respected); no formatter or
`--fix` was invoked at any point (D12-10 respected); every ruff invocation named explicit tracked
paths; the full-suite run was launched exactly once, matching D12-09's run 2-of-5 budget.

## Issues Encountered

None beyond the investigated discrepancy above. The suite is green: 1283 passed, 0 failed, 0
errors, 0 skipped.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Repository-wide E501 running total is **67**, confirmed by direct re-measurement — the correct
  starting point for plan `12-07`'s Phases 7–8 streams reflow batch (36 violations, six of which
  are this milestone's remaining Q12-A `accept-nine` marker lines, per
  `12-LINT-MEASUREMENT.md` section Q12-A).
- The Phase 9 portfolio group (8 files, 43 violations across this plan alone — the group has only
  one plan) is now discharged to its ruled residual of 6: the three Q12-A marker lines
  (`portfolio_certification_gate.py:82`, `:109`, `portfolio_coverage_matrix.py:112`) and the
  three D12-20 lines (`test_portfolio_envelope_boundary_agreement.py:343`, `:795`, `:1354`),
  confirmed by `--select E501` reporting exactly 6 and by reading each line's text.
- D12-09's full-suite budget: **2 of 5 runs consumed** (this plan's the second). Runs 3, 4 belong
  to plans `12-07`, `12-08`; run 5 to plan `12-10`.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`
  (reconfirmed after both task commits and after the full-suite run); no `git clean`/`reset`/
  `stash`/`checkout --` was run at any point; no repo-wide `ruff check src tests` was run (only
  the `git ls-files`-piped form named in `12-LINT-MEASUREMENT.md`).

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/portfolio_certification_gate.py` (E501: exactly 2 remaining, both Q12-A markers, confirmed by ruff)
- FOUND: `src/hayes_verify/portfolio_coverage_matrix.py` (E501: exactly 1 remaining, the Q12-A marker, confirmed by ruff)
- FOUND: `tests/test_portfolio_certification_gate.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_portfolio_envelope_boundary_agreement.py` (E501: exactly 3 remaining, all D12-20 def lines, confirmed by ruff and by function-name grep)
- FOUND: `tests/test_portfolio_phase_governance.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_portfolio_certification_record.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_portfolio_purity.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_portfolio_enforced_claim_gate.py` (E501-clean, confirmed by ruff)
- FOUND commit `17e78b66fd` (Task 1)
- FOUND commit `3f5f4eb246` (Task 2)
- CONFIRMED: portfolio group `--select E501` reports exactly 6 errors (3 Q12-A + 3 D12-20)
- CONFIRMED: repository-wide running total `Found 67 errors.`
- CONFIRMED: full suite `1283 passed, 0 failed, 0 errors` in `221.92s`
- CONFIRMED: Wave 2D baseline unchanged (24 untracked `.py` paths)
- CONFIRMED: `grep -rn 'noqa: E501'` across all 8 files returns nothing
