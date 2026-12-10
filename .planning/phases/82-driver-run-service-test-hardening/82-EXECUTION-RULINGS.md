# Phase 82 execution rulings

These questions were asked by the orchestrator through its own AskUserQuestion on 2026-12-10, after
82-01..03 executed and the code review was committed (82-REVIEW.md, e943400566). Both critical
findings were first reproduced in memory by the orchestrator. The selections below are the
developer's, verbatim. Each ruling closes only what its question named.

## R82-E1: CR82-CR-01 and CR82-CR-02

- **Question:** CR82-CR-01: the driver's output-dir overlap check is bypassed by a `\\?\` or
  `\\localhost\C$` spelling of a path inside an input root, so the render can be written into the
  store with exit 0. CR82-CR-02: 82-02's new `_fold` in `run_service_entry.py` no longer matches 27
  Greek letters with their titlecase forms. NTFS treats them as the same name, and the old `upper()`
  matched them, so `paths_overlap` now misses those overlaps. How should these two be handled?
- **Options, in order:**
  1. Gap plan in Phase 82 (Recommended)
  2. Route to Phase 83 table
  3. Revert the CR-02 fold only
- **Selection:** "Gap plan in Phase 82 (Recommended)"
- **Effect:** `/gsd-plan-phase 82 --gaps` writes a fix plan for CR82-CR-01 and CR82-CR-02. Each fix
  has a named RED test. The gap plan is executed before Phase 82 is verified.

## R82-E2: CR82-WR-01..05 and CR82-IN-01..05

- **Question:** The review also has 5 warnings (CR82-WR-01..05) and 5 info items
  (CR82-IN-01..05). Under v7.1, accepting any of them needs the developer's ruling. Where should
  they go?
- **Options, in order:**
  1. Phase 83 table (Recommended)
  2. Fold the warnings into the gap plan
- **Selection:** "Phase 83 table (Recommended)"
- **Effect:** All 10 go to the Phase 83 disposition table, together with K-1 (`claim_values(text)`
  evaluated outside `_guarded`) and K-2 (the stale `_two_caller_store` docstring). Each is fixed or
  accepted there by developer ruling. The gap plan does not fix them.

## Recorded agent picks (not rulings; v7.1 Q8)

These are warning-level picks the orchestrator took without asking, under v7.1 Q8. They are listed
here so that no one reads them as rulings.

- 82-01: `# noqa: BLE001` on the `except Exception` lines the plan requires. In the overlap test,
  the sibling and upper-case legs pass `[store_root]` alone, because the fixture puts the store
  inside the retained parent.
- 82-03: the Task 3 governance command printed `GOV_DIFF=1`. The cause is a defect in that command:
  it diffs the working tree including `scripts`, which carries three Wave 2D modifications that were
  uncommitted at session start. Their last commit is 706604c3ec, before the phase. The committed-tree
  diff over the same paths, `edb81dd1df..e82b54c917`, gives 0, and the orchestrator checked this
  itself. The acceptance item is taken as met on that evidence.

## R82-E3: CR82G-WR-01 (review of gap plan 82-04, 82-REVIEW-GAPS.md c756ac77df)

- **Asked:** 2026-12-10, through the orchestrator's own AskUserQuestion, after the orchestrator reproduced
  the finding from the committed function at 3585aa8a6e (a `\\?\` or `\\localhost\C$` spelling of a root
  with a plain output dir inside it gives `[]`; the plain spelling gives the root-0 problem).
- **Selection:** "Phase 83 table (Recommended)"
- **Covers:** CR82G-WR-01 only.

## R82-E4: CR82G-IN-01..05 (same review)

- **Asked:** 2026-12-10, in the same AskUserQuestion call.
- **Selection:** "Phase 83 table (Recommended)"
- **Covers:** CR82G-IN-01, CR82G-IN-02, CR82G-IN-03, CR82G-IN-04, CR82G-IN-05 only.

Not covered by any ruling: the plan-checker's W-1 note for 82-04 (a durable driver import-allowlist
assertion) was carried to the Phase 83 table as an agent pick, not a ruling.
