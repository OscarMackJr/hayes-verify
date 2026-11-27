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
