---
phase: 12-lint-enforcement
plan: 14
subsystem: testing
tags: [ruff, lint, e501, governance-record, disposition-table, cr-02]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "CR-01 closed (12-11), WR-01..WR-05 identity-pinned (12-12), CR-02's executable half
      and WR-06..WR-09 closed (12-13) — this plan writes the record those three plans left open"
provides:
  - "12-LINT-MEASUREMENT.md § CR-02 — the config's repository-wide reach: the fourth accepted
    residual (345 E501 violations across 94 of 137 ungated scripts/*.py files), the verbatim
    2026-09-06 developer ruling, and the five-part What/Where/Why/Alternatives/Stated-honestly
    disposition"
  - "12-LINT-MEASUREMENT.md § Gap closure: a 19-row disposition table covering every
    12-REVIEW.md finding (CR-01, CR-02, WR-01..WR-10, IN-01..IN-07), 11 closed with a named test,
    8 accepted with a stated reason"
  - "Full-suite run 6 of 6 (1291 passed, 0 failed, 0 errors, 425.71s) under a stated one-run
    D12-09 budget extension"
  - "Append-only amendments to 12-01-SUMMARY.md (CR-01) and 12-09-SUMMARY.md (WR-01..WR-09,
    CR-02's gate half)"
  - "ROADMAP.md's Wave 11-14 block and Phase 12 checklist entry updated to reflect gap-closure
    execution, with the ruff-check-still-fails honesty clause preserved verbatim"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A governance record's own disposition table is itself subject to CLAUDE.md's naming rule:
      every 'closed' row must name the test function that enforces it, or it is not a closed row"
    - "A developer's exact ruling text is transcribed verbatim in a blockquote, immediately
      followed by a sentence stating it is the entire ruling as given, with every consequence
      below it explicitly labelled as the plan's own arithmetic"

key-files:
  created: []
  modified:
    - .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md
    - .planning/phases/12-lint-enforcement/12-01-SUMMARY.md
    - .planning/phases/12-lint-enforcement/12-09-SUMMARY.md
    - .planning/ROADMAP.md

key-decisions:
  - "The Gap closure section is placed after § Accepted residuals (not immediately after § CR-02)
    so the four named residuals read together before the full 19-row disposition table follows —
    the plan's own instruction ('after the new CR-02 section') is satisfied without breaking the
    residual list's internal flow"
  - "WR-07's enforcing check is named as test_no_tracked_python_file_carries_an_over_length_line,
    since the >= 100 floor and the hardened _git_ls_files it exercises live inside
    _tracked_python_surface, a helper every gate test calls but none is named 'WR-07' itself"
  - "12-01-SUMMARY.md's and 12-09-SUMMARY.md's amendments deliberately avoid the literal string
    'accept-nine', so the append-only, ruling-untouched requirement is trivially satisfied rather
    than merely verified after the fact"

requirements-completed: [LINT-01, LINT-02, LINT-03]

# Metrics
duration: ~20min
completed: 2026-09-06
---

# Phase 12 Plan 14: Close CR-02's written half and disposition every remaining review finding Summary

**`12-LINT-MEASUREMENT.md` now names a fourth accepted residual — 345 E501 violations across 94 of
137 ungated `scripts/*.py` files — under the developer's verbatim 2026-09-06 ruling
("Disposition in writing (Recommended)"), carries a 19-row disposition table closing every
remaining `12-REVIEW.md` finding, and records a sixth full-suite run (1291 passed) taken under a
stated one-run budget extension; `ruff check .` still fails, and the record says so plainly.**

## Performance

- **Duration:** ~20 min (includes a ~7-minute full-suite run taken mid-plan)
- **Started:** 2026-09-06T14:38:41Z (STATE.md's prior session timestamp)
- **Completed:** 2026-09-06T15:03:07Z
- **Tasks:** 3 completed
- **Files modified:** 4

## Accomplishments

- **Task 1.** Added `12-LINT-MEASUREMENT.md § CR-02 — the config's repository-wide reach (ruled
  2026-09-06)`, placed immediately before § Accepted residuals. It carries the developer's ruling
  verbatim — `> Disposition in writing (Recommended)` — followed by the sentence stating it is the
  entire ruling as given, then the measured table (237 tracked / 100 gated / 137 ungated / 345
  violations / 94 offending files / 12 in-scope residual / 16 carve-out, all re-measured this
  session), the scoped command and its `Found 345 errors.` tail, both alternatives rejected with
  reasons, and a plain statement that `ruff check .` and `ruff check scripts/` fail today. Changed
  § Accepted residuals' opening from "Three residuals" to "Four residuals" and added the fourth
  entry, naming `test_the_gate_surface_and_the_ruff_config_reach_agree` as the enforcing check.
  Added a disambiguating sentence to § Reading the residual so the twelve, the sixteen, and the new
  345 are never conflated as one population.
- **Task 2.** Added `12-LINT-MEASUREMENT.md § Gap closure (plans 12-11..12-14)`: a 19-row table —
  CR-01, CR-02, WR-01 through WR-10, IN-01 through IN-07 — with every `closed` row naming a
  `test_` identifier (11 closed rows) and every `accept` row stating a reason (8 accept rows,
  including IN-07's "investigated and dismissed" with its three cited reasons). Added two stated
  bounds (the display-width assumption, the narrowed-not-closed dynamic-import check) and the
  observed-failing-leg evidence for CR-01, CR-02 and WR-01..WR-05, each citing the SUMMARY that
  captured it. Corrected T-12-9's wording per IN-02 — plan `12-02` "repaired the two citations it
  identified," not "the subset whose targets its own edits moved." Appended (never rewrote)
  amendment sections to `12-01-SUMMARY.md` (CR-01's fail-open and what plan `12-11` now enforces)
  and `12-09-SUMMARY.md` (WR-01..WR-09 and CR-02's gate half, including where `12-REVIEW.md`'s own
  suggested fixes were measured wrong for this tree).
- **Task 3.** Confirmed no other Python process was running, launched the full suite in the
  background, and polled to completion: **1291 passed, 0 failed, 0 errors, 0 skipped, in 425.71s
  (7:05)** — exactly the expected figure (1289 from run 5 of 5, plus plan `12-13`'s two new test
  functions). Added `### Command 7` and the `6 of 6` ledger row to `12-LINT-MEASUREMENT.md`,
  correcting the ledger's closing sentence from "exactly five" to five-plus-one-stated-extension.
  Ticked the four Wave 11-14 gap-closure boxes in `ROADMAP.md` and replaced the Phase 12
  checklist's "Not yet executed" clause with the execution date and closing figure, preserving the
  `ruff check .` still-fails honesty clause verbatim and leaving the Phase 12 checkbox itself
  unticked.

## Task Commits

Each task was committed atomically:

1. **Task 1: The fourth accepted residual, and the ruling that put it there** - `9e3bc04b9e` (docs)
2. **Task 2: Disposition every remaining finding, and amend the two SUMMARYs the gap work changed** - `5e03fa8328` (docs)
3. **Task 3: Full-suite run 6 of 6, the ledger, and the ROADMAP entry** - `ca043e7122` (docs)

**Plan metadata:** committed alongside STATE.md/ROADMAP.md updates (see final commit below)

## Files Created/Modified

- `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` - § CR-02 section added; §
  Accepted residuals widened from three to four; T-12-9's wording corrected; § Gap closure
  (19-row disposition table, stated bounds, gap-closure evidence) added; § Reading the residual
  disambiguated; § Final measurement gained Command 7 and the `6 of 6` ledger row
- `.planning/phases/12-lint-enforcement/12-01-SUMMARY.md` - append-only `## Amendment — CR-01
  closed by plan 12-11 (2026-09-06)` section
- `.planning/phases/12-lint-enforcement/12-09-SUMMARY.md` - append-only `## Amendment —
  WR-01..WR-09 and CR-02's gate half closed by plans 12-12 and 12-13 (2026-09-06)` section
- `.planning/ROADMAP.md` - Wave 11-14's four gap-closure checkboxes ticked; Phase 12 checklist
  parenthetical's "Not yet executed" clause replaced

## Decisions Made

- Placed § Gap closure after § Accepted residuals (not immediately after § CR-02), so the four
  named residuals read together as a complete list before the 19-row disposition table follows —
  satisfies the plan's "after the new CR-02 section" instruction without breaking the residual
  list's internal flow.
- Named `test_no_tracked_python_file_carries_an_over_length_line` as WR-07's enforcing check: the
  `>= 100` floor and the hardened `_git_ls_files` (timeout=30, `GIT_`-prefixed env strip) it
  exercises live inside `_tracked_python_surface`, a helper every gate test calls, and this is the
  primary sweep test that would go red first if the floor or the hardening regressed.
- Kept the two SUMMARY amendments free of the literal string `accept-nine`, so the "same count
  before and after" append-only requirement holds trivially rather than merely being checked after
  the fact.

## Verbatim Captures

### Task 1 — the 345/94/137 measurement, re-confirmed this session

```
$ git ls-files -- 'scripts/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache
[... 345 diagnostics ...]
Found 345 errors.
```
Exit status: `123` (via `xargs`; ruff itself exits `1`). `ruff --version`: `ruff 0.16.3`. Distinct
offending files (counted from the same run, `cut -d: -f1 | sort -u | wc -l`): `94`. Tracked file
count under `scripts/` (`git ls-files -- 'scripts/*.py' | wc -l`): `137`.

### Task 1 — acceptance-criteria greps

```
grep -c "345" 12-LINT-MEASUREMENT.md          -> 11
grep -c "137" 12-LINT-MEASUREMENT.md          -> 9
grep -c "scripts/" 12-LINT-MEASUREMENT.md     -> 11
grep -n "Three residuals" 12-LINT-MEASUREMENT.md  -> (no match)
grep -n "Four residuals" 12-LINT-MEASUREMENT.md   -> 1 match
grep -c "Disposition in writing (Recommended)" 12-LINT-MEASUREMENT.md -> 1
grep -c "ruff check \." 12-LINT-MEASUREMENT.md    -> 3
grep -c "_PINNED_UNGATED_E501_LINE_COUNT\|test_the_gate_surface_and_the_ruff_config_reach_agree" -> 2
git status --porcelain -- 'src/*.py' 'tests/*.py' 'scripts/*.py' pyproject.toml
  -> only the pre-existing Wave 2D baseline (1 pre-existing M, ~90 pre-existing ??); no new M entry
```

### Task 2 — disposition table row count and closed-row check

```
grep -E "^\| (CR-01|CR-02|WR-0[1-9]|WR-10|IN-0[1-7]) \|" 12-LINT-MEASUREMENT.md | wc -l  -> 19
Closed rows (each names a test_ identifier): CR-01, CR-02, WR-01..WR-09  -> 11
Accept rows (each states a reason): WR-10, IN-01..IN-07                  -> 8
grep -c "repaired the subset whose targets its own edits moved" 12-LINT-MEASUREMENT.md -> 0
grep -c "^## Amendment" 12-01-SUMMARY.md  -> 1
grep -c "^## Amendment" 12-09-SUMMARY.md  -> 1
git diff --stat 38fcaf80fc HEAD -- 12-01-SUMMARY.md 12-09-SUMMARY.md
  -> 2 files changed, 69 insertions(+)   [zero deletions in either file]
accept-nine count in 12-01-SUMMARY.md: 5 before this plan's edits, 5 after (unchanged)
```

### Task 3 — the sixth full-suite run

```
$ tasklist | grep -i python   ->  (no python processes; clean before launch)
$ ./.venv/Scripts/python.exe -m pytest -q
........................................................................ [  5%]
...
...................................................................      [100%]
1291 passed in 425.71s (0:07:05)
```
**1291 passed, 0 failed, 0 errors, 0 skipped.** Reconciled: 1289 (run 5 of 5) + 2 (plan `12-13`'s
`test_the_gate_surface_and_the_ruff_config_reach_agree`,
`test_the_swept_surfaces_contain_no_tab_or_wide_character`) = 1291. No deviation to investigate.

### Task 3 — targeted verification (plan's own `<verification>` command)

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py -q
..................                                                       [100%]
18 passed
```

### Task 3 — ROADMAP checks, re-read after writing (not inferred from the write succeeding)

```
grep -c "^- \[x\] 12-1[1-4]-PLAN.md" ROADMAP.md   -> 4
grep -c "Not yet executed" ROADMAP.md             -> 0
grep -c "still fails" ROADMAP.md                  -> 1
Phase 12 top checklist line (first 6 chars)        -> "- [ ] "  (unticked, as required)
```

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] `Edit` tool's exact-string match failed on the Phase 12 ROADMAP line due to an embedded bare carriage return**
- **Found during:** Task 3, editing `ROADMAP.md`'s Phase 12 checklist parenthetical
- **Issue:** The target line contains a pre-existing bare `\r` (carriage return, not `\r\n`)
  between "...fixed within scope" and "(plans 12-01..." — invisible to `Read`/`grep -n` (both
  display it as one line) but present in the raw bytes, so the `Edit` tool's literal-string match
  against text copied from `Read`'s display failed.
- **Fix:** Performed the targeted replacement via a Python script operating on the file in binary
  mode (`open(..., 'rb')`/`'wb'`), matching and replacing only the exact byte sequence
  `` Not yet executed; see `12-VERIFICATION.md`.) `` — no other bytes touched.
- **Files modified:** `.planning/ROADMAP.md`
- **Verification:** Content-only diff (line endings normalized to `\n` before comparison) against
  the pre-plan baseline shows exactly two real changes — the Phase 12 clause and the Wave 14
  checkbox — with the same line count (383) before and after. `git diff --diff-filter=D` reports no
  deleted files.
- **Committed in:** `ca043e7122` (Task 3 commit)

**2. [Observation, not a defect] `git diff --stat` for `ROADMAP.md` shows more line-churn than the two intended edits**
- **Found during:** Post-commit review of Task 3's commit
- **Issue:** `git diff --stat 38fcaf80fc.. -- ROADMAP.md` reports 32 lines changed, though only two
  lines were intentionally edited. Investigated: the earlier `Edit` tool call that ticked the Wave
  14 checkbox rewrote several nearby lines' line-ending representation (mixing this file's
  pre-existing CRLF/bare-CR convention with LF in a handful of places it passed through), which
  git's line-based diff reports as content changes even though the decoded text is byte-identical
  once line endings are normalized.
- **Fix:** None applied — normalizing line endings file-wide is out of this task's scope and risks
  a much larger diff against a protected worktree. Verified via a normalized-text diff (see
  Verbatim Captures, Task 3) that no actual content was added, removed, or reordered anywhere in
  the file.
- **Files modified:** none beyond what Task 3 already modified.
- **Verification:** `difflib` unified diff over line-ending-normalized content shows exactly the
  two intended changes and nothing else; line count unchanged (383 before, 383 after).

**3. [Rule 1 - Bug] `gsd-sdk query roadmap.update-plan-progress 12` ticked the Phase 12 checkbox and appended a completion date, contradicting this plan's own binding constraint**
- **Found during:** State-updates step, immediately after calling `roadmap update-plan-progress 12`
- **Issue:** The verb's own documented purpose is "Updates ROADMAP.md progress table row with PLAN
  vs SUMMARY counts." Its actual effect also changed the top-level Phase 12 checklist line from
  `- [ ]` to `- [x]` and appended `(completed 2026-09-06)` to the end of the parenthetical this
  plan had just finished writing — both direct violations of this plan's Task 3 instruction ("Do
  **not** tick the Phase 12 checkbox itself. Re-verification decides phase completion, not this
  plan.") and of the acceptance criterion requiring the checkbox to stay `- [ ]`. Re-read
  immediately after the call, per this plan's own re-read-after-every-write discipline, rather than
  trusted from the tool's `{"updated": true, ..., "complete": true}` return value.
- **Fix:** Reverted both changes via a targeted binary-mode byte replacement (the same technique
  Deviation 1 used, since the same bare-`\r` line is involved): the checkbox restored to `- [ ]`,
  and the `(completed 2026-09-06)` suffix removed, leaving the rest of the parenthetical — the
  execution date, the 1291-passed figure, and the `ruff check .` still-fails honesty clause — intact
  exactly as Task 3 wrote it.
- **Files modified:** `.planning/ROADMAP.md`
- **Verification:** `grep -c "^- \[x\] \*\*Phase 12" ROADMAP.md` → `0`;
  `grep -c "^- \[ \] \*\*Phase 12" ROADMAP.md` → `1`; `grep -c "(completed 2026-09-06)"` in the
  Phase 12 line → `0`; `grep -c "still fails"` → `1` (unaffected). The Wave 11-14 block's own four
  ticked boxes and the `**Plans**:`/`**Wave N**` per-plan checkmarks that `roadmap
  update-plan-progress` is actually meant to maintain were confirmed unaffected by both the
  original call and the revert.
- **Committed in:** part of the final metadata commit below (not a separate task commit, since this
  was corrected during the state-updates step, after Task 3's own commit had already landed).

---

**Total deviations:** 3 (1 Rule 3 blocking-tooling workaround, 1 observation with no code/content
impact, 1 Rule 1 bug in a `gsd-sdk` verb caught and reverted before the final commit). **Impact on
plan:** No scope creep. All three are confined to the mechanics of editing `ROADMAP.md` and to a
tooling overreach this plan's own re-read discipline caught immediately; the resulting content
matches Task 3's own acceptance criteria exactly.

## Issues Encountered

None beyond the three items recorded under Deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Phase 12's own scope (LINT-01, LINT-02, LINT-03) is fully executed across 14 plans. Every finding
  `12-REVIEW.md` opened is dispositioned in `12-LINT-MEASUREMENT.md` § Gap closure — 11 closed with
  a named test, 8 accepted with a stated reason. `ruff check .` and `ruff check scripts/` still
  fail today (approximately 345 E501 findings across 94 of 137 `scripts/*.py` files); this is
  disclosed, not hidden, and the debt is referred to Phase 14 per the developer's 2026-09-06
  "Disposition in writing" ruling.
- **This plan does not close Phase 12.** Per its own binding constraint, the Phase 12 checkbox in
  `ROADMAP.md`'s top checklist is left unticked — re-verification decides phase completion, not
  this plan. `/gsd:verify-work` (or equivalent re-verification) is the next step to confirm the
  two gaps `12-VERIFICATION.md` found (CR-01, CR-02) are genuinely closed against the live tree,
  not merely against this record's own word.
- **The milestone (v2.1) is not complete.** Phases 13 (Governance Coverage) and 14 (v1.0 Debt
  Triage) remain unplanned. See § STATE.md frontmatter note below — the `state.*` SDK calls this
  plan ran did not set milestone-level `status` to `completed`, and this was explicitly re-checked
  after every call per this plan's hard constraint 5.
- All commits in this plan touch only `.planning/` documentation paths — no `.py`, `pyproject.toml`,
  or `scripts/` file was modified, satisfying this plan's own threat-model constraint (T-12G-27
  through T-12G-38, all mitigated or accepted as recorded in `12-14-PLAN.md`'s threat model).

## STATE.md frontmatter — before and after this plan's state.* calls

**Before** (captured prior to any `gsd-sdk query state.*` call this session):
```yaml
status: executing
stopped_at: Completed 12-13-PLAN.md (CR-02 executable half, WR-06..09 closed)
progress:
  total_phases: 12
  completed_phases: 11
  total_plans: 109
  completed_plans: 108
  percent: 99
```
Body: `Plan: 13 of 14 (13 SUMMARY.md files on disk: 12-01..12-13)`

**After `state.advance-plan`** (`{"advanced": true, "previous_plan": 13, "current_plan": 14,
"total_plans": 14}`): frontmatter `progress:` block unchanged; body's `Plan:` line updated to
`14 of 14`.

**After the first `state.update-progress` call** (made before `12-14-SUMMARY.md` existed on disk):
`{"updated": false, "reason": "Progress field not found in STATE.md"}` — genuinely a no-op,
confirmed by re-reading the frontmatter (still `completed_plans: 108`, `percent: 99`).

**After the second `state.update-progress` call** (made after `12-14-SUMMARY.md` was written and
committed): the same `{"updated": false, "reason": "Progress field not found in STATE.md"}` return
value, but the frontmatter had in fact changed:
```yaml
progress:
  total_phases: 12
  completed_phases: 12
  total_plans: 109
  completed_plans: 109
  percent: 100
```
The verb's return value and its actual file effect disagree — a second, milder instance of the
same class of unreliability `roadmap.update-plan-progress` showed later (see Deviation 3). Verified
this is an accurate reflection, not a false completeness claim: `total_phases: 12` counts phase
*directories* (`.planning/phases/01-...` through `12-...`), and all 12 now have every plan's
SUMMARY on disk — phases 13-14 are roadmapped but have no phase directory yet, so they are
correctly excluded from this count rather than silently marked done.

**After `state.record-metric`, `state.add-decision`, `state.record-session`:** all three reported
`recorded`/`added: true` and were re-confirmed by reading the relevant STATE.md section afterward
(Performance Metrics table gained a `Phase 12 P14` row; Decisions section gained the
`[Phase 12-14]` entry; `stopped_at` updated to name this plan).

**Final frontmatter state, re-read after every call in this section:**
```yaml
status: executing
stopped_at: Completed 12-14-PLAN.md (CR-02 written half closed; every 12-REVIEW.md finding
  dispositioned; full-suite run 6 of 6, 1291 passed)
progress:
  total_phases: 12
  completed_phases: 12
  total_plans: 109
  completed_plans: 109
  percent: 100
```
`status:` is `executing` at every checkpoint in this plan, never `completed` — the milestone-level
flip this plan's hard constraint 5 warns against did **not** occur. `percent: 100` reflects that
all currently-planned phases (01-12) are fully executed, which is true; it does not claim the
milestone (v2.1, which also needs unplanned phases 13-14) is complete, and nothing in this file's
body asserts that either.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

- FOUND: `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-01-SUMMARY.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-09-SUMMARY.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-14-SUMMARY.md`
- FOUND: `.planning/ROADMAP.md`
- FOUND commit `9e3bc04b9e` (Task 1)
- FOUND commit `5e03fa8328` (Task 2)
- FOUND commit `ca043e7122` (Task 3)
- FOUND commit `34df59c2cd` (this SUMMARY)

## Amendment — a second gap-closure wave was required (2026-09-06)

This plan's own § Gap closure (plans 12-11..12-14) table, in `12-LINT-MEASUREMENT.md`, recorded
nineteen `12-REVIEW.md` findings all dispositioned — eleven of them `closed`, each naming a
`test_` identifier claimed to enforce it.

A code review completed the same session (`12-REVIEW-GAPS.md`) found five new blocker-class
fail-opens inside the very machinery those eleven closures created — four of them independently
reproduced live against ruff 0.16.3, the fifth confirmed by direct code read — all five leaving
the shipped eighteen-test suite (`tests/test_aa4_suite_lint.py` +
`tests/test_lint_line_length_regression.py`) green throughout. A competing `.ruff.toml` overrides
`[tool.ruff]` entirely and neither config gate reads for its absence (GR-01); a
`[tool.ruff.lint.pycodestyle] max-line-length` override raises E501's own threshold while every
pinned key stays exactly as expected (GR-02); ruff's whitespace-separated `noqa` codes were
invisible to a scanner that only split on commas (GR-03); the suppression pin was a set of pairs
that could not see 12 of 22 live directive occurrences (GR-04); and `str.splitlines()` breaks on
eight code points ruff does not treat as line terminators, hiding an over-length line from the
sweep (GR-05).

Plans `12-15` through `12-18` close them. `12-LINT-MEASUREMENT.md`'s
`## Section: Gap closure round two (plans 12-15..12-18)` carries the full eighteen-row disposition
table for `12-REVIEW-GAPS.md`'s findings — seven closed in code by plans `12-15`/`12-16`/`12-17`,
each naming a check confirmed present in the tree, and eleven dispositioned in writing by plan
`12-18`.

This amendment adds text only. No line above this section was rewritten, and neither the
2026-09-06 "Disposition in writing" ruling recorded above nor the run-6 full-suite figure
(1291 passed, 0 failed, 0 errors, commit `ca043e7122`) is touched by it.
