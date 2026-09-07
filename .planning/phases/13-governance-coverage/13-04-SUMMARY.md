---
phase: 13-governance-coverage
plan: 04
subsystem: docs
tags: [governance-record, gov-02, collection-count-sweep, digit-correction, disclosure]

# Dependency graph
requires:
  - phase: 13-01
  - phase: 13-02
  - phase: 13-03
provides:
  - "`.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md` -- the dated 26-criterion sweep table, population derivation, before/after disclosure for all four corrections, and the explicit 'no gate enforces these counts' statement (D13-05, D13-07, D13-08)"
  - "Four corrected `collects exactly N` acceptance criteria across four Phase 9 plan files, digit-only, `-k` expressions and test names byte-identical to before"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Independent population derivation via two convergent grep methods (whole-file raw scan minus one disclosed Phase 13 prose exclusion; acceptance_criteria-tag-scoped scan), both landing on 26, rather than trusting 13-RESEARCH.md's prior count"
    - "Delta-arithmetic evaluation extended, by discovery, from the plan's two anticipated relative-delta rows (10-07) to a third, previously-unnoticed shape: whole-file intra-plan growth-checkpoint criteria (11-02, 11-03) that were true at their own task's moment and are legitimately superseded by later plans' additions to the same shared file -- corroborated against each originating plan's own SUMMARY, not corrected"
    - "Raw-byte, Python-side line-ending verification against `git show HEAD:<path>`, text-content compared with trailing `\\r` stripped, catching a real Edit-tool-introduced whole-file LF-to-CRLF conversion that `git diff` (autocrlf-normalized) could not show"

key-files:
  created:
    - .planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md
  modified:
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-01-PLAN.md
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-PLAN.md

key-decisions:
  - "Population derived independently, not read from 13-RESEARCH.md: two grep methods (raw whole-file text scan for both words 'collects'/'exactly' on one line; a second pass scoped strictly to <acceptance_criteria> tags) each returned 26 after excluding one disclosed Phase 13 prose mention (13-04-PLAN.md:112, describing the sweep instruction itself). This equals, but was not copied from, 13-RESEARCH.md's table -- confirming D13-07's population independently."
  - "Found two additional wrong criteria beyond the two W-3 named ones: 09-01-PLAN.md:244 (stated 2, measured 5 -- 'detector_fires or detector_can_actually_fire' matches five distinct detector-control tests) and 09-02-PLAN.md:392 (stated 2, measured 3 -- 'exactly_the_two_allowed_modules' matches both purity-closure tests). Corrected both per D13-07's explicit instruction to sweep and correct all 26, not just the two named; both files added to this plan's file list though absent from the plan's own files_modified frontmatter."
  - "Discovered and evaluated a third criterion shape beyond the plan's anticipated relative-delta rows (10-07): three whole-file criteria in 11-02-PLAN.md/11-03-PLAN.md (stated 3, 6, 12) that were each true at their own task's completion (confirmed against 11-02-SUMMARY.md and 11-03-SUMMARY.md) but are now superseded by 14 total tests, because plan 11-07 later added two more tests to the same shared file. Not corrected -- rewriting an earlier closed plan's criterion to the present figure would misattribute a later plan's work to it, the same falsification the plan's own delta-shape exception for rows 16-17 exists to prevent."
  - "Self-caught and fixed a Rule 1 bug mid-task: the Edit tool's write to 09-01-PLAN.md and 09-02-PLAN.md initially converted both files from LF to CRLF throughout (every line, not just the edited one), while 09-05-PLAN.md and 09-07-PLAN.md were unaffected (already LF and already CRLF respectively, pre-existing and confirmed unrelated to this plan). Caught by the raw-byte line-ending check this task's acceptance criteria require -- `git diff`'s autocrlf-normalized text rendering could not show it -- and repaired by rewriting both files with CRLF replaced by LF, restoring the convention their own git blob and untouched sibling files (09-03, 09-04, 09-06) already carry. Content, including the intended digit change, was otherwise untouched."

requirements-completed: [GOV-02]
---

# Phase 13 Plan 04: GOV-02 Collection-Count Sweep and Correction Summary

**One-liner:** Independently re-derived the project's 26-criterion `collects exactly N` population,
measured every one under `./.venv/Scripts/python.exe ... --collect-only`, corrected four wrong
criteria (the two W-3-named plus two newly discovered) digit-only with full before/after disclosure,
and recorded plainly that no gate enforces any of the 26 counts.

## What Was Built

`.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md` — the closed sweep record for GOV-02:

- **Population derivation.** Two independent grep methods (a raw whole-file scan for both words
  `collects` and `exactly` on one line, and a second pass scoped strictly to
  `<acceptance_criteria>` tags) each converged on **26** criteria across 13 files (7 in Phase 9, 1 in
  Phase 10, 5 in Phase 11), after disclosing and excluding the one raw hit that was Phase 13's own
  prose describing the sweep instruction (`13-04-PLAN.md:112`), not a criterion. This count was
  derived, not taken from `13-RESEARCH.md`; it happens to agree with that document's own table.
- **The dated sweep table.** All 26 `--collect-only` invocations were run sequentially, one at a
  time, in the foreground, under `./.venv/Scripts/python.exe`, with `-x` removed. Every row names its
  own command, the stated N, and the measured N.
- **Four wrong criteria, found and corrected:**
  - `09-05-PLAN.md:228` (W-3 named): `-k "disjoint or another_streams_authority"`, stated 2, measured
    **3**. Root cause (confirmed): `T-9-p` cites only 2 of the 3 tests the selector matches.
  - `09-07-PLAN.md:183` (W-3 named): the four-needle selector, stated 4, measured **5**. Root cause:
    `needles_each_fire` alone matches two distinct needle tests, not one.
  - `09-01-PLAN.md:244` (newly discovered this sweep): `-k "detector_fires or
    detector_can_actually_fire"`, stated 2, measured **5** — the two keywords match five distinct
    detector-control tests across the file.
  - `09-02-PLAN.md:392` (newly discovered this sweep): `-k "exactly_the_two_allowed_modules or
    rejects_an_impure_module"`, stated 2, measured **3** — `exactly_the_two_allowed_modules` matches
    both purity-closure tests (coverage-matrix and certification-gate), not one.

  Every correction changes only the stated digit. The `exactly` form, every `-k` expression, and
  every test name cited inside them (including `T-9-p`'s two verbatim citations) are byte-identical
  to before — proven by a digit-only `git diff -U0` pairing check across all four files
  (`pairs 4`, every removed/added line pair identical once ASCII digits are stripped).

- **Two shapes evaluated and *not* corrected**, per the plan's explicit delta-arithmetic instruction
  and one deliberate extension of it:
  - **`10-07-PLAN.md`'s two relative-delta rows** (rows 16–17): both delta calculations (11+1=12;
    70+2=72) are confirmed true for plan 10-07's own close (per `10-07-SUMMARY.md`). The file's
    present count (75) reflects legitimate, disclosed growth by three *later* plans (10-08, 10-09,
    10-10), not an error in 10-07's own text.
  - **A third shape, discovered during this sweep, not anticipated by the plan or by
    `13-RESEARCH.md`'s table:** three whole-file criteria in `11-02-PLAN.md` (stated 3, 6) and
    `11-03-PLAN.md` (stated 12), all targeting `tests/test_portfolio_enforced_claim_gate.py`, which
    collects 14 today. Each stated count is confirmed true at its own task's completion against that
    plan's own SUMMARY (`11-02-SUMMARY.md:129`, `11-03-SUMMARY.md:131`); the gap to 14 is legitimate,
    disclosed growth from plan `11-07` adding two more tests to the same shared file
    (`11-07-SUMMARY.md:406`). Applying the same principle the plan's action text states for rows
    16–17 (do not correct a criterion whose "wrongness" is really later, unrelated growth of a shared
    file), these three are recorded as correct-for-their-own-moment and left untouched. This is a
    disclosed extension of the plan's own reasoning to a fact pattern its authors had not examined,
    not an independent judgement call outside the plan's stated principle.

- **`## No gate enforces these counts`**, its own top-level section, stating plainly both of D13-08's
  reasons (nested-pytest `--basetemp` collision hazard; closed-plan criteria that nothing re-runs),
  and naming the sweep table itself as the only record and re-running it by hand as the only
  re-establishment mechanism.

## Population vs. `13-RESEARCH.md`'s 26

**Equal — 26, independently derived, not copied.** Both of this plan's own grep methods (raw
whole-file scan minus the one disclosed Phase 13 exclusion; and a second pass scoped strictly to
`<acceptance_criteria>` tags) converged on 26 without reference to `13-RESEARCH.md`'s table. No
difference to reconcile.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 — Bug] Edit tool converted 09-01-PLAN.md and 09-02-PLAN.md from LF to CRLF throughout**

- **Found during:** Task 2's mandatory raw-byte line-ending check (comparing `git show HEAD:<path>`
  against the working file, per-line, trailing `\r` stripped before text comparison).
- **Issue:** editing the single target line in `09-01-PLAN.md` and `09-02-PLAN.md` caused the Edit
  tool to rewrite every line ending in each file from `\n` to `\r\n` — confirmed by comparing against
  the untouched sibling files in the same directory (`09-03`, `09-04`, `09-06`, all LF) and against
  each file's own git blob (also LF). `git diff` alone did not surface this (it normalizes CRLF/LF
  under this repository's `core.autocrlf=true` before rendering the text diff), exactly the hazard
  CLAUDE.md's line-ending-drift note warns against — here in the opposite direction (LF→CRLF rather
  than the previously-known CRLF→LF ROADMAP.md incident) but the same class of defect.
- **Fix:** rewrote both files with every `\r\n` replaced by `\n`, restoring the LF-only convention
  their own git blob and every untouched sibling file in the directory already carry. Content,
  including the intended digit change, was otherwise untouched. Re-verified clean via the same
  raw-byte comparison after the fix (0 unrelated differences in either file).
- **Files modified:** `09-01-PLAN.md`, `09-02-PLAN.md` (both already listed above as GOV-02 edit
  targets; no additional file was touched by this fix).
- **Commit:** `4ef5cad225` (same commit as the criterion corrections; the line-ending fix and the
  digit correction landed together since both touched the same two files in the same task).

**2. [Rule 2 — extended requirement discipline] Corrected two additional wrong criteria outside the
plan's named files_modified**

- **Found during:** Task 1's sweep.
- **Issue:** `09-01-PLAN.md:244` and `09-02-PLAN.md:392` are both wrong in the same way as the two
  W-3-named criteria (keyword-collision over-collection), but neither file is named in this plan's
  `files_modified` frontmatter, which lists only `09-05-PLAN.md` and `09-07-PLAN.md`.
- **Fix:** corrected both per Task 2's explicit instruction ("If Task 1 found wrong rows outside
  `09-05-PLAN.md` and `09-07-PLAN.md`, correct those too — D13-07 sweeps all of them"). Both files
  added to this SUMMARY's `key-files.modified` list.
- **Files modified:** `09-01-PLAN.md`, `09-02-PLAN.md`.
- **Commit:** `4ef5cad225`.

None of the fixes above required a `checkpoint:human-verify` or architectural decision; both were
within Task 2's own explicit instructions or the deviation rules' Rule 1/Rule 2 class.

## Verification

- All 26 `--collect-only` invocations ran green, one at a time, in the foreground, under
  `./.venv/Scripts/python.exe`. Total wall time well under a minute.
- `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "disjoint or another_streams_authority"` → 3 collected, matching the corrected criterion.
- `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` → 5 collected, matching the corrected criterion.
- `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "detector_fires or detector_can_actually_fire"` → 5 collected, matching the corrected criterion.
- `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q --collect-only -k "exactly_the_two_allowed_modules or rejects_an_impure_module"` → 3 collected, matching the corrected criterion.
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_portfolio_phase_governance.py -k "bare_python or interpreter_scanner"` → `2 passed, 23 deselected` — no bare-python token introduced into any of the four edited `09-*-PLAN.md` files (this gate scans full text of every `09-*-PLAN.md`, covering all four).
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_portfolio_certification_record.py` → `18 passed` — the checkpoint-plan detector and its prose-mention-ignoring companion both green, unaffected by the Task 1 criterion edit (which touches Task 1's block, not Task 2's checkpoint-opening tag).
- Digit-only diff proof, four files: `pairs 4`, every removed/added line pair byte-identical once ASCII digits are stripped.
- Raw-byte line-ending comparison (`git show HEAD:<path>` vs. working file, text compared with trailing `\r` stripped): all four edited files show exactly one line with text changed (the intended correction) and zero unrelated ending-only differences.
- `git diff --quiet -- tests/ src/ pyproject.toml schemas/` → exits 0 (no test, source, or schema file changed).
- `git diff --quiet -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-SUMMARY.md` → exits 0 (T-9-p's citing register and the genuine 2026-09-03 checkpoint record both untouched).
- `grep -c "^## No gate enforces these counts"` and `grep -c "^## Corrections, disclosed"` on `13-K-COUNT-SWEEP.md` both return 1.

## Self-Check

- FOUND: `.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-01-PLAN.md` (modified)
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md` (modified)
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md` (modified)
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-PLAN.md` (modified)
- FOUND commit `aa11c599e8` (Task 1)
- FOUND commit `4ef5cad225` (Task 2)

## Self-Check: PASSED
