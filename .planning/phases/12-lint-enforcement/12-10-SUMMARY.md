---
phase: 12-lint-enforcement
plan: 10
subsystem: linting
tags: [ruff, e501, lint-01, lint-02, lint-03, w6, q12-a, d12-20, measurement-record, phase-close]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 09
    provides: "tests/test_lint_line_length_regression.py (D12-14/15/16 line-length regression gate,
      6 tests); LINT-03's gate half closed; a third, shape-derived, count-pinned exemption class
      (16 single-unsplittable-token carve-out lines) discovered against the live tree"
provides:
  - "12-LINT-MEASUREMENT.md completed: T-1-11 confirmation, W6 re-derivation (47/6/52/99/123/25/8.7x),
    the three D12-20 irreducible lines (named by file/function/post-reflow line number), the Q12-A
    accept-nine final state (nine markers re-measured, enforcing check named), a distinct accounting
    of the 16-line non-debt carve-out class, three named accepted residuals, and the phase-final
    measurement (D12-09 run 5 of 5)"
  - "Phase-final residual confirmed at exactly 12 (D12-20's three plus Q12-A's nine), read line by
    line against named dispositions, not merely counted"
  - "D12-09's five-run full-suite budget closed exactly at five: 1289 passed, 0 failed, 0 errors,
    446.49s for run 5 -- the expected 1283 + plan 12-09's six new tests, no deviation to investigate"
  - "REQUIREMENTS.md: LINT-01/02/03 all marked Complete (checkboxes and traceability table)"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Five-part disposition shape (What/Where/Why/Alternatives-rejected/Stated-honestly) applied to
      both D12-20 and Q12-A's final-state write-up, each naming its own enforcing check"
    - "Distinguishing an accepted-debt exemption class (count-pinned, named in ROADMAP SC2's twelve)
      from a not-debt-at-all exemption class (the 16-line carve-out) in the same written record,
      rather than blurring the two counts"

key-files:
  modified:
    - .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md
    - .planning/REQUIREMENTS.md

key-decisions:
  - "T-1-11's confirmation states explicitly that it is process discipline plus an after-the-fact
    check, not a gate -- no sentence in the section implies an executable control prevents a
    forbidden command, per CLAUDE.md's threat-model rule."
  - "W6's re-derivation uses the phase-start baseline numbers (47/52/99/123 tracked-file counts)
    rather than this session's live re-measurement (100 tracked files, since plan 12-09's own gate
    file joined the tracked surface) -- the acceptance criteria pin these specific historical
    figures, and the +1 drift is explicitly the gate file's own legitimate self-inclusion, already
    accounted for by 12-09's own >=52 floor rather than an equality pin."
  - "The Q12-A section is extended in place (a new '### Final state (plan 12-10)' subsection inside
    the existing Q12-A heading) rather than duplicated under a second top-level heading, so the
    genuinely-performed ruling is transcribed exactly once in the document's history and this plan's
    addition is clearly the plan-10 increment on top of it, not a re-presentation."
  - "The 16-line single-unsplittable-token carve-out (plan 12-09's own discovery) is given its own
    section, explicitly stated to be a different count measuring a different thing from the twelve
    accepted-debt lines, per this execution's own instruction not to let '12' and '16' blur together
    in the written record."
  - "requirements.mark-complete ticked LINT-02/03 (LINT-01 was already complete from an earlier
    phase-12 mark-complete call); REQUIREMENTS.md's Traceability table Status column, which the tool
    left at 'Planned' for all three rows, was corrected by hand to 'Complete' to match the pattern
    every other completed requirement in that table already follows (BOUNDARY-*, CONTROL-*) --
    verified by reading the file after the tool call, per this phase's own recorded caution that this
    verb has produced false positives twice before."

requirements-completed: [LINT-01, LINT-02, LINT-03]

# Metrics
duration: ~50min
completed: 2026-09-06
---

# Phase 12 Plan 10: Complete the Measurement Record and Take the Final Measurement Summary

**Completed `12-LINT-MEASUREMENT.md` — the phase's single written governance record — with the T-1-11 confirmation, W6's re-derivation (47/6/52/99/123/25/8.7x), the D12-20 and Q12-A dispositions in full five-part form, a distinct accounting of plan 12-09's 16-line non-debt carve-out, three named accepted residuals, and the phase-final measurement: 12 residual E501 lines (all named and dispositioned) and D12-09's fifth and last full-suite run at 1289 passed, 0 failed, 446.49s.**

## Performance

- **Duration:** ~50 min
- **Tasks:** 2 completed
- **Files modified:** 1 (`12-LINT-MEASUREMENT.md`) plus `REQUIREMENTS.md`'s state-bookkeeping edit

## Accomplishments

- **Task 1** — Filled every remaining placeholder heading in `12-LINT-MEASUREMENT.md`:
  - **T-1-11 confirmation**, re-derived from the recorded evidence in every phase SUMMARY
    (`12-01`–`12-09`), not re-asserted from memory: no `--fix`/`format`/repo-wide ruff run anywhere in
    the phase, no `git clean`/`reset`/`stash`/`checkout --`, the Wave 2D baseline unchanged at 24
    untracked paths (re-measured this session), the two untracked `src/` paths named
    (`evaluator_families/`, `evaluator_registry.py`), and the section states plainly that this is
    process discipline plus an after-the-fact check, never a gate.
  - **W6 re-derived (D12-17)**, using the phase-start baseline (47/6/52/99/123/25 and the 8.7x
    understatement factor), naming all six `d8_*` files, confirming plan `12-08` discharged all 25 of
    their real violations (`All checks passed!`, re-run this session), and naming
    `tests/test_lint_line_length_regression.py`'s `test_the_tracked_surface_covers_w6s_ungated_
    population` as the gate half's enforcing check — `_derive_aa4_lint_surface()` unchanged at 47,
    not widened.
  - **The three irreducible lines (D12-20)**, named by file, enclosing function name, and current
    (post-reflow) line number — `:343` (unchanged), `:795` (+4 from plan `12-06`'s reflow), `:1354`
    (+4) — with the 107/105/104 measurement, three rejected alternatives, and
    `test_the_irreducible_line_exemptions_are_still_load_bearing` named as the enforcing check.
  - **Q12-A final state**, extending the existing genuinely-performed-ruling section with a new
    subsection: the nine marker lines re-measured against the live tree (three shifted `+1` from
    plan `12-06`/`12-07`'s reflow of unrelated lines above them, six unchanged), the three tested
    escape routes and why each was rejected, and `test_the_enforced_by_marker_exemptions_are_still_
    load_bearing` named as the enforcing check. The ruling itself (`accept-nine`) is transcribed
    exactly once, not re-presented or re-ruled.
  - **A third exemption class**, new section: plan `12-09`'s own 16-line pycodestyle/ruff
    single-unsplittable-token carve-out, stated explicitly as a different count measuring a different
    thing from the twelve accepted-debt lines, so a reader does not blur "12" (real accepted debt) with
    "16" (not debt, never reported by real ruff at all).
  - **Accepted residuals**, three named: docstring/comment meaning (T-12-1b), stale
    `module.py:NNN` prose citations elsewhere in the tree (T-12-9), and the protected-worktree rule
    itself (T-12-4) — each stating what would have caught it and why nothing does.
  - Fixed one plan-time wording defect discovered while running the acceptance grep: the document's
    own opening prose used the literal word "placeholders" to describe its own unfilled sections,
    which the acceptance criterion's `grep -c 'placeholder'` check reads as a literal placeholder
    marker. Reworded to "every remaining unfilled section" — meaning preserved, literal-word
    collision removed.
- **Task 2** — Took the phase-final measurement: ruff version re-confirmed (`0.16.3`), both the
  config-driven and `--select E501` forms re-run and both report `Found 12 errors.` (exit `123` via
  `xargs`), every one of the 12 reported lines read and matched to a named disposition (nine Q12-A
  markers, three D12-20 signatures) with no other line appearing in either output, the new gate
  re-run green (6 passed), the T-1-11 delta re-confirmed at 24 untracked. **D12-09 run 5 of 5**:
  launched in the background after confirming no other pytest process was running, polled to
  completion — **1289 passed, 0 failed, 0 errors, 0 skipped, 446.49s (7:26)** — exactly the expected
  figure (plan `12-05`'s 1283 baseline plus plan `12-09`'s six new tests), no deviation to
  investigate. Added the Reading-the-residual paragraph and the five-run ledger (1283/1283/1283/1283/
  **1289**, totalling exactly five runs across the phase).

## Task Commits

Each task committed atomically, staged by explicit path only:

1. **Task 1: Fill T-1-11, W6, D12-20, Q12-A, third-exemption-class, and Accepted-residuals sections** — `356832aefe` (docs)
2. **Task 2: Record the phase-final measurement and D12-09 run 5 of 5** — `1fd42214be` (docs)

## Files Modified

- `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` — every remaining placeholder
  section filled; no line containing `To be filled`, `placeholder`, or `TBD` remains; no bare
  `python -m ruff` anywhere; `git diff --quiet` confirms `ROADMAP.md`, `REQUIREMENTS.md`,
  `v1.0-MILESTONE-AUDIT.md`, `12-CONTEXT.md` and `12-RESEARCH.md` were untouched by either task.
- `.planning/REQUIREMENTS.md` — state-bookkeeping only (outside this plan's own tasks, per the
  executor's standard state-update step): LINT-01/02/03 checkboxes and Traceability table Status
  column set to Complete.

## Decisions Made

See `key-decisions` in the frontmatter above for full text. Summarised:

1. W6's re-derivation cites the phase-start baseline (47/52/99/123), not this session's live
   re-measurement (100 tracked files, +1 from plan `12-09`'s own gate file) — the acceptance
   criteria pin the historical figures, and the drift is separately explained as the gate file's own
   legitimate self-inclusion.
2. Q12-A's final state is an in-place extension of the existing section, not a duplicate heading —
   the genuinely-performed ruling stays transcribed exactly once.
3. The 16-line carve-out gets its own section, explicitly distinguished from the twelve
   accepted-debt lines, so the two counts are never conflated by a reader.
4. `REQUIREMENTS.md`'s Traceability table Status column, left at "Planned" by the mark-complete
   tool call, was corrected by hand to "Complete" after verifying the file — this tool has produced
   false positives in this phase before (see project memory), so its output was read, not trusted.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The document's own opening prose used the literal word "placeholders," which
collides with the acceptance criterion's own text-scan.**
- **Found during:** Task 1, running the acceptance grep (`grep -c 'To be filled\|placeholder\|TBD'`)
  after writing all five sections.
- **Issue:** The opening prose (written by plan `12-01`, describing how the document is filled
  incrementally across the phase) used the sentence "plans `12-06`..`12-10` fill the remaining
  placeholders" — a legitimate historical description, but one that trips the literal-word grep the
  acceptance criteria run against this same document.
- **Fix:** Reworded to "plans `12-06`..`12-10` fill every remaining unfilled section, completed by
  `12-10`, below" — identical meaning, no collision with the banned literal words.
- **Files modified:** `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`.
- **Commit:** `356832aefe` (Task 1).

## Issues Encountered

None beyond the wording fix above.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

**Phase 12 is complete on all three ROADMAP success criteria**, each answered by a named section of
`12-LINT-MEASUREMENT.md`:

- **SC1** ("the documented command demonstrates it now reports violations where selecting it before
  reported none") — § "Which command form carries the liveness evidence" and § Before/After (the
  config-driven form: 0 → 234, captured by plan `12-01`).
- **SC2** ("every E501 violation ... is corrected, with a written record naming exactly which files
  were in scope and confirming no repo-wide `--fix` and no Wave 2D path was touched") — § In-scope
  file list (234/53), § T-1-11 confirmation, § The three irreducible lines (D12-20), § Q12-A final
  state, and § Final measurement (the phase-final residual: exactly 12, all named).
- **SC3** ("v1.0's W6 is re-measured against the live tree ... and each file is either confirmed
  already compliant, fixed, or explicitly re-dispositioned") — § W6 re-derived (D12-17): the gate half
  closed by `tests/test_lint_line_length_regression.py`, the debt half (25 real violations across the
  six `d8_*` files) fully discharged by plan `12-08`.

**LINT-01, LINT-02, and LINT-03 are all marked Complete** in `.planning/REQUIREMENTS.md` — the
Q12-A `accept-nine` ruling was genuinely given and its consequences were carried out in full (plans
`12-06`, `12-07`, and this plan's own final-state write-up).

**D12-09's five-run full-suite budget is closed exactly at five**, not exceeded: runs 1–4 (plans
`12-05`–`12-08`, all 1283 passed) plus this plan's run 5 (1289 passed, six more than the group-boundary
runs, exactly matching plan `12-09`'s six new tests). 0 failed, 0 errors, 0 skipped across all five.

**Worktree preserved**: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`,
re-confirmed after every commit this session. No `git clean`/`reset`/`stash`/`checkout --` was run at
any point in the phase; no `ruff --fix`/`ruff format` was run at any point; no repo-wide
`ruff check src tests` was run — every invocation was `git ls-files`-driven or named explicit tracked
paths.

**Nothing shipped or otherwise out of this plan's scope was edited**: `git diff --quiet` confirms
`ROADMAP.md`, `v1.0-MILESTONE-AUDIT.md`, `12-CONTEXT.md`, and `12-RESEARCH.md` were untouched by
either task in this plan (`REQUIREMENTS.md`'s edit is the executor's standard post-plan state-update
step, outside the plan's own two tasks, and is disclosed above).

No blockers for Phase 13 (Governance Coverage), which depends on Phase 12 for GOV-04's
recommendation to be measured against the repaired gate and the current suite.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

Re-verified directly against the live tree, not taken on this document's own word:

- **File exists.** `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` present, no
  placeholder text remains (`grep -c 'To be filled\|placeholder\|TBD'` exits 1 / finds nothing).
- **No bare `python -m ruff`.** `grep -n 'python -m ruff' <the document> | grep -v
  '\.venv/Scripts/python\.exe -m ruff'` exits 1 / finds nothing.
- **Residual re-confirmed.** Both `git ls-files -- 'src/*.py' 'tests/*.py' | xargs
  ./.venv/Scripts/python.exe -m ruff check --no-cache` and the `--select E501 --output-format
  concise` form report `Found 12 errors.`; every line matches a named disposition.
- **Gate re-confirmed.** `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_
  regression.py -q`: 6 passed.
- **T-1-11 delta re-confirmed.** `git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c
  '^??'`: 24.
- **Nothing shipped touched.** `git diff --quiet -- .planning/ROADMAP.md
  .planning/milestones/v1.0-MILESTONE-AUDIT.md .planning/phases/12-lint-enforcement/12-CONTEXT.md
  .planning/phases/12-lint-enforcement/12-RESEARCH.md` exits 0.
- **REQUIREMENTS.md verified by reading the file**, not trusted on the tool's return value:
  LINT-01/02/03 checkboxes are `[x]`, and the Traceability table's Status column reads `Complete`
  for all three rows.
- FOUND: commit `356832aefe` (Task 1)
- FOUND: commit `1fd42214be` (Task 2)

No discrepancy found between this SUMMARY's claims and the live tree at self-check time.
