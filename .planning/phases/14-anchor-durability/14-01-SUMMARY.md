---
phase: 14-anchor-durability
plan: 01
subsystem: infra
tags: [git, anchoring, evidence-durability, portfolio-certification, governance]

# Dependency graph
requires:
  - phase: 13-governance-coverage
    provides: CERT-03 recommendation and ruling context this plan explicitly does not re-open
provides:
  - Two durable, local, annotated git tags anchoring the ruby and cpp3 evidence commits
  - schemas/stream_manifest.json migrated (ruby, cpp3) from WORKTREE_DETACHED_HEAD to TAG anchoring
  - A dated before/after disclosure record superseding three 13-CERTIFICATION-RECOMMENDATION.md
    Section 1 rows by citation, without editing that document
  - A complete, measured enumeration of the 7-test blast radius this migration exposes, explicitly
    left unresolved pending a developer decision
affects: [15-anchor-durability-test-reconciliation (not yet planned), any future 13-* or 09-*
  certification-recommendation re-measurement]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Manifest-recorded anchor kind migrated to match measured git reality in the same commit as
       the ref creation that makes it true, per the existing guard's own drift note"
    - "Byte-exact LF-preserving edit verified against git show HEAD:<path> split on raw b'\\n', not
       diff/cmp, given core.autocrlf=true silently CRLF-izes this file's working-tree checkout"

key-files:
  created:
    - .planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md
  modified:
    - schemas/stream_manifest.json

key-decisions:
  - "Created two annotated tags (evidence/ruby-rb6g18-final-closure, evidence/cpp3-roadmap-closeout), local-only, unpushed, per the developer's 2026-09-07 authorisation"
  - "Did not edit tests/test_stream_anchor_reachability_guard.py, tests/test_stream_portfolio_reader.py, or tests/test_portfolio_certification_gate.py despite 7 tests going red — all seven hardcode the pre-migration state this plan was authorised to end, and one carries its own embedded 'STOP and report' instruction; fixing them is a developer decision this record declines to make"
  - "Did not touch STATE.md's numeric progress counters or ROADMAP.md's Phase 14 entry ('v1.0 Debt Triage') because this plan's directory number collides with, but is not, the roadmap-tracked Phase 14 — conflating them would corrupt phase-sequence bookkeeping"

patterns-established:
  - "A migration that makes a hardcoded pre-migration test assumption false is disclosed via a
     dated record naming every affected test, rather than silently updated, when doing so would
     require editing a file the plan explicitly protects or overriding a test's own embedded
     STOP instruction"

requirements-completed: []  # ANCH-01 does not exist in REQUIREMENTS.md -- see Next Phase Readiness

# Metrics
duration: 55min
completed: 2026-09-07
---

# Phase 14 Plan 01: Anchor Durability Summary

**Ruby and cpp3 evidence commits made durable via two local annotated tags and a matching manifest migration, exposing 7 tests across 3 files that hardcoded the pre-migration state — measured, enumerated, and deliberately left unresolved for a developer decision.**

## Performance

- **Duration:** 55 min
- **Started:** 2026-09-07T17:53:00Z (approx.)
- **Completed:** 2026-09-07T18:48:00Z (approx.)
- **Tasks:** 4 (all executed; Task 2's own automated verify is not fully green — see Deviations)
- **Files modified:** 2 (`schemas/stream_manifest.json`, `.planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md`)

## Accomplishments

- Created two annotated, local, unpushed git tags — `evidence/ruby-rb6g18-final-closure` at
  `01954bdfa33b9413c1c279dd82eee15bc243d0ef` and `evidence/cpp3-roadmap-closeout` at
  `b51c050f639b1c8dfe9440296021b928f6f8aec6` — closing the worktree-removal/`git gc` exposure that
  made both commits collectible if `C:/temp/hayes-rb0-benchmark` were ever removed.
- Migrated `schemas/stream_manifest.json`'s `ruby` and `cpp3` anchor blocks from
  `WORKTREE_DETACHED_HEAD` to `TAG`, in the same commit as the tags, byte-verified against
  `git show HEAD:schemas/stream_manifest.json` on raw LF bytes (exactly the 8 intended lines
  differ; file remains pure LF, no CR introduced, despite the working tree's `core.autocrlf=true`
  CRLF-izing the checked-out copy).
- Re-measured the portfolio certification outcome before and after: stays `BLOCKED`, exactly as the
  plan's expectation stated (aa4 independently blocks) — measured, not assumed. The refusal list
  shrank from 3 entries to 1 (ruby/cpp3's `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` cleared).
- Confirmed `13-CERTIFICATION-RECOMMENDATION.md`, `13-09-SUMMARY.md`, and `09-07-SUMMARY.md`
  byte-unchanged throughout, via `git diff --quiet`.
- Wrote a complete dated disclosure record identifying which three `13-CERTIFICATION-RECOMMENDATION.md`
  §1 rows this change supersedes by citation, without editing that document; stated the CERT-03
  ruling is not re-opened; named what no gate enforces; stated the tags are local-only and why.
- Ran the full suite once, in the background (foreground would exceed this executor's tool timeout):
  **7 failed, 1298 passed in 439.43s (0:07:19)**, reconciling exactly against the prior recorded
  1304/0/1(skip) figure.
- Discovered, measured, and fully enumerated all 7 failing tests across 3 files, all attributable to
  the single deliberate migration this plan performs — and deliberately did **not** fix any of them.

## Task Commits

Each task was committed atomically:

1. **Task 1: Record the pre-state before anything changes** - `4e47584f86` (docs)
2. **Task 2: Create both tags and migrate both manifest declarations, in one commit** - `68ac865a97` (feat)
3. **Task 3: Re-measure, and disclose against the document that was ruled on** - `ba010fd004` (docs)
4. **Task 4: Full suite, once** - `c148b1cda7` (docs)

_Note: this plan had no plan-metadata commit distinct from Task 4's, since Task 4's own deliverable
is the record file itself; no separate "docs: complete plan" commit was made beyond what is
described in State Updates below._

## Files Created/Modified

- `schemas/stream_manifest.json` - `ruby` and `cpp3` anchor blocks migrated `kind: WORKTREE_DETACHED_HEAD → TAG`, `name` set to each tag, `anchoring_worktree: null`, `measured_utc: 2026-09-07`; 8 lines changed, byte-verified, pure LF preserved
- `.planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md` - before/after measurement record, disclosure, and full 7-test blast-radius enumeration (created across 3 commits: pre-state, after-state+disclosure, full-suite findings)
- Two git refs created (not files, but repository state): `refs/tags/evidence/ruby-rb6g18-final-closure`, `refs/tags/evidence/cpp3-roadmap-closeout` — both annotated, local, unpushed

## Decisions Made

- **Byte-exact manifest edit via raw-byte Python I/O.** The working-tree copy of
  `schemas/stream_manifest.json` was found to be 100% CRLF on disk (182/182 lines) despite the
  committed blob being pure LF (0 CR anywhere) — `core.autocrlf=true`, no `.gitattributes` override.
  Rather than trust git's autocrlf renormalization on `git add`, the edit read raw bytes, normalized
  CRLF→LF, substituted the two anchor blocks, and wrote pure LF back — then verified line-by-line
  against `git show HEAD:...` that only the 8 intended lines differed. This directly satisfies the
  plan's own instruction to verify raw bytes rather than trust `diff`/`cmp`.
- **Did not edit any of the 7 now-failing tests.** See Deviations below — this is the plan's central
  finding and is documented there in full rather than repeated here.
- **Did not touch STATE.md's frontmatter progress counters, ROADMAP.md's Phase 14 entry, or
  REQUIREMENTS.md's ANCH-01.** See Next Phase Readiness.

## Deviations from Plan

### Discovered but not auto-fixed (Rule 4 stop — architectural/governance decision required)

**1. [Rule 4] Task 2's own `<automated>` verify is not fully green, and the blast radius is larger than the plan anticipated (7 tests, 3 files, not the file the plan named)**

- **Found during:** Task 2 (verify), widened during Task 3, and confirmed complete during Task 4's full-suite run
- **Issue:** Running `tests/test_stream_anchor_reachability_guard.py` alone shows 3 passed, 1 failed. The failure is `test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3`, which hardcodes ruby and cpp3 staying `reachable_from_ref is False` forever, as proof the guard distinguishes ref-anchored from worktree-held streams. That premise is now false, by design — the whole point of this plan was to make it false for exactly these two streams. Widening the investigation to `tests/test_stream_portfolio_reader.py` (cited as overlapping in the guard's own docstring) found 3 more failures with the identical cause. Task 4's full-suite run then found 3 more still, in a third file (`tests/test_portfolio_certification_gate.py`) neither the plan nor the manual investigation had named. **Total: 7 failing tests across 3 files.**
- **Why not fixed:** (a) `tests/test_stream_anchor_reachability_guard.py` carries an explicit, doubled prohibition against editing it in this plan's own `<what_you_must_not_do>` — "if it goes red, the manifest or the tags are wrong, not the guard" — a claim this measurement falsifies for one specific test, without that test's premise being fixable except by editing the forbidden file. (b) `tests/test_stream_portfolio_reader.py::test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref` carries its own embedded instruction, written by whoever authored it under D7-02: *"If this ever fails... the correct response is to STOP and report."* That is exactly what happened, and this record honours that instruction literally. (c) The other 5 failures share the identical structural cause and file-adjacency, and one (`test_the_measured_anchor_durability_of_the_three_streams_is_pinned`) carries the same kind of embedded anticipation — its own docstring names "the day D7-02's exposure is repaired" as the day it turns red, and calls for a "considered," disclosed change, which this record is.
- **Fix:** None applied. No tag was deleted or moved, no worktree was removed, and none of the 3 forbidden/protected test files was edited to make any check pass. The tags and manifest migration (the plan's actual authorised deliverable) are correct, verified, and committed. All 7 failing tests are left red, fully enumerated in `.planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md` § 4, pending a developer decision on whether and how to update their pre-migration assumptions.
- **Files modified:** None (discovery only; no test file touched)
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q` (background) — 7 failed, 1298 passed, 439.43s, all 7 failures individually attributed to this cause
- **Committed in:** `ba010fd004` (Task 3, initial 4-test finding), `c148b1cda7` (Task 4, complete 7-test finding)

---

**Total deviations:** 1 discovered-and-disclosed (Rule 4 — architectural/governance, not auto-fixed)
**Impact on plan:** The plan's own deliverable (durable tags + matching manifest) is complete, correct, and committed. The plan's assumption that the migration would leave `tests/test_stream_anchor_reachability_guard.py` green, and that the blast radius was contained to that one file, did not hold — both are now measured and fully disclosed rather than resolved unilaterally.

## Issues Encountered

- **Working-tree line-ending state for `schemas/stream_manifest.json` was 100% CRLF on disk, while the committed blob is 100% LF** (`core.autocrlf=true`, no gitattributes override). Resolved by reading/writing raw bytes directly rather than relying on git's checkout/stage-time renormalization, per the plan's own explicit constraint 3.
- **Full-suite background run took 7m19s**, within the previously measured 6–30 minute range; polled via repeated non-blocking reads of the redirected log file rather than a foreground run, per the plan's constraint 5.
- **No live measurement discrepancy on the portfolio outcome itself** — it moved exactly as expected (stays `BLOCKED`), so constraint 6 ("measure, do not assume") had nothing to disagree with on that specific question. The disagreement that did surface was orthogonal: not "does the outcome move as expected," but "does the rest of the test suite treat the pre-migration state as permanent" — which it did, in 7 places, and that is the disagreement this record surfaces.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- **The plan's own deliverable is complete and correct:** two durable local tags, a byte-verified
  manifest migration matching them, and a full dated disclosure record. Nothing here needs further
  action to be "done."
- **A developer decision is needed on the 7 failing tests** enumerated in
  `.planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md` § 4 / § 4a. This is not a
  blocker on this plan's own completion (the plan's authorised scope was tags + manifest + disclosure,
  all done), but it is a blocker on the full suite being green again. A follow-up plan (not yet
  created) would need to: (a) get an explicit developer ruling analogous to D7-02's, since one of the
  seven tests explicitly demands "STOP and report" rather than a silent update; and (b) update the
  7 tests' hardcoded pre-migration assumptions to the new measured reality, without weakening any of
  them (per Task 4's own instruction) and without re-opening the CERT-03 ruling.
- **`requirements: [ANCH-01]` in this plan's own frontmatter does not resolve to anything in
  `.planning/REQUIREMENTS.md`** — no `ANCH-01` requirement exists there. This was not fabricated to
  close a non-existent requirement; `requirements.mark-complete` was not run for it. Flagged here
  rather than silently skipped.
- **This plan's phase directory number (`14-anchor-durability`) collides with, but is not,**
  `.planning/ROADMAP.md`'s Phase 14 (`v1.0 Debt Triage`, requirements `DEBT-01`/`DEBT-02`, not yet
  started). This plan is the developer-authorised side task described in its own `<authorisation>`
  block, separate from and not a substitute for that roadmap phase. Accordingly: `ROADMAP.md`'s
  Phase 14 entry was **not** touched, `STATE.md`'s frontmatter `progress` counters (`total_phases`,
  `total_plans`, `completed_plans`, `percent`) were **not** advanced via the standard
  `state.advance-plan` verb, and `roadmap.update-plan-progress 14` was **not** run — all three would
  have incorrectly attributed this plan's completion to the unrelated, unstarted roadmap phase. A
  narrative entry was added to `STATE.md`'s Decisions/Blockers sections instead (see below), and this
  is disclosed here as a deliberate deviation from the standard `state_updates` procedure, not an
  oversight.

---
*Phase: 14-anchor-durability*
*Completed: 2026-09-07*

## Self-Check: PASSED

- FOUND: `schemas/stream_manifest.json`
- FOUND: `.planning/phases/14-anchor-durability/14-ANCHOR-DURABILITY-RECORD.md`
- FOUND: `.planning/phases/14-anchor-durability/14-01-SUMMARY.md`
- FOUND commit `4e47584f86` (Task 1)
- FOUND commit `68ac865a97` (Task 2)
- FOUND commit `ba010fd004` (Task 3)
- FOUND commit `c148b1cda7` (Task 4)
- FOUND tag `evidence/ruby-rb6g18-final-closure`
- FOUND tag `evidence/cpp3-roadmap-closeout`
