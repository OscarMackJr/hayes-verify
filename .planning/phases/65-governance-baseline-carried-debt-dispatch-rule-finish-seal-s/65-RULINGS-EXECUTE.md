# Phase 65 -- execute-phase rulings

The orchestrator asked each question through its own AskUserQuestion in the main session. A ruling covers only what
its question named.

## R65-E1 -- tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration

**Asked:** 2026-11-26, on the 65-04 Task 3 STOP (header "Regen pin"). The t2 TARGETED compare after C65-M
(edc3132a4cf3f72e786fcfb09cc9fa42fb83ed9e) printed `CHANGED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration PASSED -> FAILED`
and `COMPARE_DIFFERS`; the failure text is `tests/test_run_service_crash_matrix.py: 420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b`.

**Question as asked (verbatim):** "Plan 65-04 stopped on one test outside the 35 the plan named: tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration. It passed in the 65-03 baseline and after the src stop (C65-S1). It failed after the ruled R65-01 crash-matrix edit (C65-M, edc3132a4c). The test pins tests/test_run_service_crash_matrix.py to its exact bytes (E63 plus the Phase 64 admitted edits, = 5d681a0817), so any edit to that file turns it red. R65-01 does not cover it. Options are agent-prepared; my recommendation is the first. How should this test be handled?"

**Options offered, in order:**
- `Gap plan: admit R65-01 (Recommended)` -- "Continue with 65-05. Then plan and run a gap-closure plan that teaches this pin test to accept the R65-01 crash-matrix bytes, an edit to tests/test_ems_v2_output_regen.py only, with a load-bearing leg. Phase 64 records stay untouched. Phase 65 closes green."
- `Accept red, Phase 66 list` -- "Record the test as a known red caused by R65-01, finish 65-04 and 65-05 as written, and add it to Phase 66's diagnosis list. Phase 65 closes with one disclosed red."
- `Revert the C65-M edit` -- "Hand-revert the crash-matrix edit in a new commit (bytes of 5d681a0817). This test goes green again, but the 35 R65-01 nodes return to red."
- `Stop the phase` -- "Pause Phase 65 here with 65-04 incomplete (no SUMMARY) and wait for further instruction."

**Option selected (verbatim):** "Gap plan: admit R65-01 (Recommended)"
**Free-text notes (verbatim):** none

**Ruling for tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration:** "Gap plan: admit R65-01 (Recommended)"

Effect: C65-M stays. 65-04 is closed with this node disclosed as CHANGED and ruled here; 65-05 runs as written; a
gap-closure plan then edits `tests/test_ems_v2_output_regen.py` only, so the pin admits the R65-01 crash-matrix bytes,
with a load-bearing leg. No Phase 64 record is edited.

## R65-E2 -- the seam for the R65-E1 gap plan

**Asked:** 2026-11-26, after 65-05 (379812a7cc), when the orchestrator found that `tests/test_ems_v2_output_regen.py` is outside the byte-pinned `## Seam -- Phase 65` section and CHECK66 refuses a second Phase 65 seam heading (header "Gap seam").

**Question as asked (verbatim):** "R65-E1 needs a gap plan that edits tests/test_ems_v2_output_regen.py, so the pin accepts the R65-01 crash-matrix bytes. That file is not in the Phase 65 seam. The rule's `## Seam -- Phase 65` section is byte-pinned, and CHECK66 refuses a second Phase 65 seam heading. So a 65-06 plan listing the file would fail the dispatch gate. Seams change only by your ruling (D65-07). Options are agent-prepared; I recommend the first. How should the seam be widened?"

**Options offered, in order:**
- `Phase 65.1 + new seam (Recommended)` -- "Close Phase 65 with the one R65-E1 red disclosed, then insert gap Phase 65.1 (like 64.1). Before its plan, append to .planning/v6.6-DISPATCH-RULE.md exactly: `## Seam -- Phase 65.1` / `- existing: `tests/test_ems_v2_output_regen.py`` / `- new: none`. The check is unchanged (its regex already accepts 65.1)."
- `Amend the check, plan 65-06` -- "Edit .planning/v6.6-DISPATCH-CHECK.py.txt and its self-test to read an appended Phase 65 seam amendment, append that amendment for tests/test_ems_v2_output_regen.py, then run a 65-06 gap plan inside Phase 65. This changes the check of record."
- `Carry red to Phase 66` -- "Supersede the gap-plan part of R65-E1. Close Phase 65 with the red disclosed, and add the node to Phase 66's diagnosis list, where Phase 66's own seam ruling can cover the test file."
- `Stop the phase` -- "Pause here with 65-01..65-05 committed and wait for further instruction."

**Option selected (verbatim):** "Phase 65.1 + new seam (Recommended)"
**Free-text notes (verbatim):** none

Effect: Phase 65 closes with the one R65-E1 red disclosed. Gap Phase 65.1 is inserted. Before its first plan, the three seam lines named in the selected option are appended to `.planning/v6.6-DISPATCH-RULE.md`; CHECK66 is not changed. The R65-E1 gap plan runs in Phase 65.1, not as 65-06.
