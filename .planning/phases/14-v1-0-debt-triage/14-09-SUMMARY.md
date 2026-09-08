---
phase: 14-v1-0-debt-triage
plan: 09
subsystem: testing
tags: [governance-gate, fence-parsing, pytest, ruff]

# Dependency graph
requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-08's V1-12 discharge plan and the four-state checkpoint classifier this plan repairs"
provides:
  - "Fence-aware `_checkpoint_sections` in `tests/test_governance_coverage_phase_fourteen_checkpoint.py`, closing `14-REVIEW.md`'s CR-01"
  - "The seven-leg negative control the gate never had, committed RED then GREEN"
  - "WR-02 converted from an untested accident into a documented, tested, fail-closed residual"
affects: [14-11, 14-DEBT-CLOSURE]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Fence-state line-scan (open/close by matching run length and character) to exclude fenced content from Markdown heading derivation, rather than treating every `#`-prefixed line as a heading candidate"

key-files:
  created: []
  modified:
    - tests/test_governance_coverage_phase_fourteen_checkpoint.py

key-decisions:
  - "WR-02 kept as first-occurrence-only (fail-closed), not widened to scan every occurrence -- widening would reproduce CR-01's fail-open shape in a different function"
  - "Two pre-existing E501 findings introduced by Task 1's own new test were fixed as part of Task 2's commit rather than deferred, since ruff-clean is an acceptance criterion on Task 2"

requirements-completed: [DEBT-02]

# Metrics
duration: ~30min
completed: 2026-09-08
---

# Phase 14 Plan 09: CR-01 Fence-Awareness and WR-02 Residual Summary

**`_checkpoint_sections` is now fence-aware (backtick, tilde, nested, unterminated), closing the CR-01 hole that let a fenced block quoting `RULED` fabricate a second ruling section; WR-02's first-occurrence-only scan is now documented and pinned as a deliberate fail-closed residual.**

## Performance

- **Duration:** ~30 min
- **Tasks:** 3 completed
- **Files modified:** 1

## Accomplishments

- Wrote the seven-leg negative control `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` CR-01's own gate never had, committed RED, then made GREEN by a fence-aware rewrite of `_checkpoint_sections`.
- `_checkpoint_sections` now excludes fenced lines (backtick and tilde, nested fences of mismatched lengths, fences left unterminated at end of document) from heading derivation, so a fenced quotation of a checkpoint heading plus `RULED` plus `DEVELOPER RESPONSE (VERBATIM):` can no longer be parsed as a genuine second section. CR-03's raise is preserved for genuinely unfenced malformed sections and no longer fires for the same shape inside a fence.
- WR-02 (`_has_nonempty_response_after`'s first-occurrence-only semantics) is now pinned in both directions by `test_the_verbatim_response_scan_is_first_occurrence_only_and_fails_closed`, plus a positive anchor and the absence case, and documented as an accepted, fail-closed residual in the module docstring.
- The eight real phase-14 SUMMARYs classify identically before and after the fix; `14-02-SUMMARY.md` still shows exactly one section classifying `RULED`.

## Task Commits

Each task was committed atomically:

1. **Task 1: Write the negative control CR-01's own gate never had, and observe it RED** - `f63b3f3a68` (test)
2. **Task 2: Make `_checkpoint_sections` fence-aware, and turn the control GREEN** - `e98d1a6177` (feat)
3. **Task 3: Convert WR-02 from an untested accident into a documented, tested residual** - `bc32968549` (test)

**Plan metadata:** (this commit) `docs(14-09): complete CR-01/WR-02 gap closure plan`

_Note: Task 1 is TDD (RED); Task 2 is the GREEN half of that same RED/GREEN pair; Task 3 is TDD in a plan-defined variant where RED is captured via a scratchpad mutation twin rather than a failing pytest run, because its legs pin existing, already-correct behaviour._

## Files Created/Modified

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py` - added `_fenced_line_mask` and made `_checkpoint_sections` fence-aware (closes CR-01); added the seven-leg fence control; added the four-leg WR-02 residual control; two module-docstring paragraphs naming both repairs and the tests that prove them.

## Decisions Made

- WR-02 stays first-occurrence-only. Its own review text offers scanning every occurrence as an alternative; that direction was declined because it reproduces CR-01's fail-open shape (an empty first block followed by later non-empty text would classify `RULED`). The accepted residual — a genuinely duplicated, malformed record reported as `DEFECT` rather than `RULED` — is fail-closed and is what Task 3's leg 1 pins.
- Task 1's two E501 findings (both in newly-added lines, not pre-existing) were fixed inside Task 2's commit rather than left for a separate pass, since `ruff check` clean is one of Task 2's own acceptance criteria and both this plan and CLAUDE.md's project-wide lint discipline (Phase 12) treat that as correctness, not style.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Two E501 (line-too-long) violations in Task 1's own new test, fixed in Task 2**
- **Found during:** Task 2, running `ruff check` per its acceptance criteria
- **Issue:** `leg1_doc = f"..."` (originally line 397) and `leg7_unfenced_doc = f"..."` (originally line 460) each exceeded the 100-character line limit by 11 and 2 characters respectively. Both were introduced by Task 1 in this same plan, not pre-existing.
- **Fix:** Split each single-line f-string assignment into a parenthesised, two-part f-string concatenation with identical runtime value. No behaviour change; both lines produce byte-identical strings to before.
- **Files modified:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py`
- **Verification:** `./.venv/Scripts/ruff.exe check tests/test_governance_coverage_phase_fourteen_checkpoint.py` reports `All checks passed!`; the full targeted suite still reports 4 passed after the split.
- **Committed in:** `e98d1a6177` (Task 2 commit)

---

**Total deviations:** 1 auto-fixed (1 bug/lint)
**Impact on plan:** In-scope cleanup of lines this same plan introduced. No scope creep — no other file's lint state was touched, per CLAUDE.md's T-1-11 (lint only the files the current task edits).

## Issues Encountered

**Pre-existing worktree deviation from the plan's stated baseline (T-1-11 / T-14-47), not caused by this plan's tasks.** `<verification>` step 5 expects `wave2d_modified_tracked == 7`. At the start of this plan's execution (verified before any file was touched) the tracked-modified count was already **8**, because `.planning/STATE.md` carried an uncommitted change — `status: verifying` → `executing`, `stopped_at`/`last_updated`/`last_activity` refreshed, and the narrative `Current Position` block updated to reflect plan 14-08's completion (`Plan: 7 of 7` → `Plan: 9 of 11`). This diff does not touch the `progress:` frontmatter block (still byte-identical to before this plan started) and does not touch any Wave 2D path. It appears to be a carry-over from plan 14-08's own `state_updates` step that was never folded into a commit. This plan's own `state_updates` step (below) builds on top of that same diff and commits it together with this plan's own STATE.md updates, so the discrepancy is resolved going forward; it is recorded here rather than silently absorbed, per this plan's own thesis that a claim needs a named, checkable fact behind it.

## User Setup Required

None - no external service configuration required.

## Verification

All six `<verification>` steps run from the repository root after all three tasks:

**Step 1 — full targeted suite for the modified file:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpoint.py --basetemp=.pytest-temp
.....                                                                    [100%]
5 passed in 0.06s
```

**Step 2 — production code and frozen surfaces untouched:**

```
src-unchanged-exit 0
frozen-unchanged-exit 0
```

**Step 3 — destructive-command scan over this plan file (T-14-47):**

```
destructive-git-lines 0
[]
```

**Step 4 — interpreter-binding scan over this plan file (T-14-46):**

```
unbound-interpreter-lines 0
[]
```

**Step 5 — worktree baseline (T-1-11):**

```
untracked 251 >=245: True
wave2d_modified_tracked 8 ==7: False
```

`untracked >= 245` holds (`True`). `wave2d_modified_tracked == 7` reads `False` — measured 8, not 7 — for the pre-existing, this-plan-independent reason recorded under **Issues Encountered** above: an uncommitted `.planning/STATE.md` update from before this plan began, not a Wave 2D path, and not a destructive operation performed by this plan. No file this plan's tasks touch is implicated; `git status --porcelain` at the moment of measurement showed only `.planning/STATE.md` plus the seven genuine Wave 2D paths as tracked-modified.

**Step 6 — T-14-45's named check, this plan's own SUMMARY carries no checkpoint-headed section, and the end-to-end proof of CR-01's closure:**

Per the SUMMARY authoring note, the RED captures above are recorded inside fenced blocks quoting the real marker text verbatim — exactly the shape that used to fabricate a second checkpoint section before Task 2's fix (see the fenced quote inside Task 1's RED capture above, and the fenced quotes inside the per-leg tables below). Running the fixed, fence-aware `_checkpoint_sections` against this very file is therefore a live, end-to-end proof that the closure holds, not merely a claim about it:

```
$ ./.venv/Scripts/python.exe -c "import pathlib,sys; sys.path.insert(0,'tests'); from test_governance_coverage_phase_fourteen_checkpoint import _checkpoint_sections; p=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-09-SUMMARY.md'); print('checkpoint-sections', len(_checkpoint_sections(p.read_text(encoding='utf-8'))))"
checkpoint-sections 0
```

**Result: `checkpoint-sections 0`, as required.** No heading in this SUMMARY is titled with the word this gate matches on; the fenced quotations of marker text below are correctly ignored by the fenced-aware scanner this plan wrote — the same defect class `14-02-SUMMARY.md` deviations 1 and 2 hit twice, closed rather than reworded around.

## Task 1: RED capture (pytest, verbatim)

Captured against the tracked parser before Task 2's fix, running only the new test:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpoint.py -k "ignores_headings_inside_a_fenced_block" --basetemp=.pytest-temp
F                                                                        [100%]
================================== FAILURES ===================================
_ test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block __
    ...
    leg1_sections = _checkpoint_sections(leg1_doc)
>       assert len(leg1_sections) == 1, (
            "leg 1 (CR-01 fabrication direction): a fenced quote of the checkpoint heading was "
            "counted as a genuine second section"
        )
E       AssertionError: leg 1 (CR-01 fabrication direction): a fenced quote of the checkpoint heading was counted as a genuine second section
E       assert 2 == 1
E        +  where 2 = len(('## Task 3 -- Checkpoint Status\n\nRULING NOT PERFORMED\n\nno response was given this session.\n', '## Task 3 -- Checkpoint Status\n\nRULED\n\nDEVELOPER RESPONSE (VERBATIM):\napproved, ship it\n```'))

tests\test_governance_coverage_phase_fourteen_checkpoint.py:329: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block
1 failed, 3 deselected in 0.12s
```

The second returned "section" in that failure is fabricated from a fenced illustrative quote — exactly the CR-01 shape.

## Task 1: seven-leg per-leg table, BEFORE the fix (scratchpad harness, driving the tracked module directly)

A scratchpad-only harness (never modifying the tracked module) imported `tests/test_governance_coverage_phase_fourteen_checkpoint.py` via `sys.path` insertion and drove all seven legs against the parser as committed at Task 1's own commit (`f63b3f3a68`):

```
leg                                                     | outcome                   | detail
--------------------------------------------------------------------------------------------------------------
leg1 (CR-01 fabrication direction)                      | assertion-failed          | got 2 sections
leg2 (setup non-vacuity)                                | passed                    |
leg3 (tilde fences)                                     | assertion-failed          | got 2 sections
leg4 (nested fences)                                    | assertion-failed          | got 2 sections
leg5 (no over-suppression)                              | passed                    |
leg6 (unterminated fence)                               | assertion-failed          | got 2 sections
leg7-unfenced (CR-03 still raises)                      | EXPECTED-RAISE (CR-03 correctly firing) |
leg7-fenced (fenced malformed no longer raises)         | assertion-failed          | malformed checkpoint section, no recognisable field marker: '## Checkpoint -- nothing recorded here at all'
```

Legs 1, 3, 4 and 6 report the wrong section count; leg 7's fenced half raises where it must not — matching this plan's `<measured_facts>` exactly. Legs 2 and 5 pass under the unfixed parser too, as expected (leg 2 is a fixture-sanity check; leg 5 is the no-over-suppression control, which the old parser also happens to pass because its fixture contains no heading text inside the fence). Leg 7-unfenced's `EXPECTED-RAISE` outcome is the pre-existing, correct CR-03 behaviour — not a defect.

## Task 2: seven-leg per-leg table, AFTER the fix

Re-running the same scratchpad harness against the working tree once Task 2's fence-aware `_checkpoint_sections` landed:

```
leg                                                     | outcome                   | detail
--------------------------------------------------------------------------------------------------------------
leg1 (CR-01 fabrication direction)                      | passed                    |
leg2 (setup non-vacuity)                                | passed                    |
leg3 (tilde fences)                                     | passed                    |
leg4 (nested fences)                                    | passed                    |
leg5 (no over-suppression)                              | passed                    |
leg6 (unterminated fence)                               | passed                    |
leg7-unfenced (CR-03 still raises)                      | EXPECTED-RAISE (CR-03 correctly firing) |
leg7-fenced (fenced malformed no longer raises)         | passed                    |
```

All seven legs now pass; the pytest run for the whole modified file reports `4 passed` at this point (three pre-existing tests plus the new control).

## Task 2: live phase-directory section sweep, before and after

`(filename, heading, state)` for every checkpoint-headed section in every `.planning/phases/14-v1-0-debt-triage/*-SUMMARY.md`, computed with the parser as committed at Task 1 (`f63b3f3a68`, BEFORE) and with the working-tree parser after Task 2's fix (AFTER):

```
=== BEFORE (Task 1 committed state, old parser) ===
14-01-SUMMARY.md :: <no checkpoint sections>
14-02-SUMMARY.md :: '## Task 3 -- Checkpoint Status' -> RULED
14-03-SUMMARY.md :: <no checkpoint sections>
14-04-SUMMARY.md :: <no checkpoint sections>
14-05-SUMMARY.md :: <no checkpoint sections>
14-06-SUMMARY.md :: <no checkpoint sections>
14-07-SUMMARY.md :: <no checkpoint sections>
14-08-SUMMARY.md :: <no checkpoint sections>

=== AFTER (working tree, Task 2 fix) ===
14-01-SUMMARY.md :: <no checkpoint sections>
14-02-SUMMARY.md :: '## Task 3 -- Checkpoint Status' -> RULED
14-03-SUMMARY.md :: <no checkpoint sections>
14-04-SUMMARY.md :: <no checkpoint sections>
14-05-SUMMARY.md :: <no checkpoint sections>
14-06-SUMMARY.md :: <no checkpoint sections>
14-07-SUMMARY.md :: <no checkpoint sections>
14-08-SUMMARY.md :: <no checkpoint sections>

=== DIFF (files where BEFORE != AFTER) ===
no changes -- every real SUMMARY classifies identically before and after
```

**Nothing changed.** `14-02-SUMMARY.md` shows exactly one section, classifying `RULED`, both before and after — the fix removes a fabrication vector without disturbing any genuine record. (No other phase-14 SUMMARY happened to exercise the fabrication shape, so the fix's effect is visible only in the synthetic legs above, not in a change to the live sweep.)

## Task 3: RED capture (scratchpad mutation twin, mutation direction named)

Per this plan's own design, Task 3's four legs pin *existing* behaviour and pass against the tracked implementation unmodified — the RED comes from driving the real test's own leg-1 assertions through a scratchpad-only twin that mutates `_has_nonempty_response_after` to **scan every occurrence instead of the first** (never touching the tracked module):

```
leg                                                | outcome    | detail
----------------------------------------------------------------------------------------------------
leg1 (residual shape, driven through the mutation) | FAILED     | leg 1, real assertion against the scan-every-occurrence twin: expected False (first-occurrence-only, fail-closed), got True -- the mutation flips this leg
leg2 (reverse direction)                           | passed     |
leg3 (positive anchor)                             | passed     |
leg4 (absence)                                     | passed     |
```

**Mutation direction: scan every occurrence instead of the first.** Under that mutation, leg 1's shape — an empty first `DEVELOPER RESPONSE (VERBATIM):` occurrence terminated by a line opening a different field marker, followed by a genuinely non-empty second occurrence — flips from `False`/`"DEFECT"` to `True`/`"RULED"`. This is the exact fail-open direction WR-02's review text names as the alternative fix, and the one this plan deliberately declines. Legs 2-4 are unaffected by the mutation (their shapes never reach a second occurrence before the first one's own paragraph search resolves), confirming the real test discriminates specifically on leg 1's shape rather than trivially failing under any change.

After adding the real test (pinning the accepted, first-occurrence-only semantics) to the tracked module:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpoint.py --basetemp=.pytest-temp
.....                                                                    [100%]
5 passed in 0.12s
```

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_phase_fourteen_checkpoint.py`
- FOUND: `.planning/phases/14-v1-0-debt-triage/14-09-SUMMARY.md`
- FOUND commit `f63b3f3a68` — test(14-09): add CR-01 negative control, observe RED against unfixed parser
- FOUND commit `e98d1a6177` — feat(14-09): make _checkpoint_sections fence-aware, close CR-01
- FOUND commit `bc32968549` — test(14-09): document and pin WR-02 as an accepted, fail-closed residual
- Step 6's `checkpoint-sections 0` check re-verified against this file after the Self-Check section was appended (see command below), to confirm this addition did not introduce a heading the gate matches on.
