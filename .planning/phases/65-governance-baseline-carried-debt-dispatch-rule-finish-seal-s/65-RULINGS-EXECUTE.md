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

## R65-E3 -- the CR65 code-review warnings

**Asked:** 2026-11-26, after 65-REVIEW.md (66c27471ef) reported 0 critical, 2 warnings (CR65-W1, CR65-W2) and 5 info items (CR65-IN-01..05) (header "CR65 warns").

**Question as asked (verbatim):** "Phase 65 code review (65-REVIEW.md, 66c27471ef): 0 critical, 2 warnings, 5 info. CR65-W1: `_applicability_bound` claims it never raises, but a key whose `__lt__` raises, or a citation whose `__eq__` raises, makes the new FINISH_SEAL stop propagate an exception instead of returning exit 34. Nothing is written, so it fails closed, and it is reachable only through in-process run(). CR65-W2: the exact-type load-bearing leg loosens all five clauses at once, while three clauses are each the only guard against a plant no test drives. The info items include the OQ6 str-subclass residual (now measured reachable), and are recorded only. Options are agent-prepared; I recommend the first. How should W1 and W2 be handled?"

**Options offered, in order:**
- `Fold into Phase 65.1 (Recommended)` -- "Widen the Phase 65.1 seam you ruled (R65-E2) so its existing line also names src/hayes_verify/run_service_entry.py and tests/test_run_service_applicability_pin.py. Then fix W1 (refusal, not exception) and W2 (per-clause legs with driven plants) in 65.1 beside the regen-pin plan. Info items carried."
- `Carry as debt, verify now` -- "Record W1, W2 and the info items as carried debt, change no code for them, and run the verifier on Phase 65 as it stands. Phase 65.1 keeps only the regen-pin fix."
- `Carry to Phase 66` -- "Carry W1/W2 into Phase 66's diagnosis list and seam ruling; Phase 65.1 keeps only the regen-pin fix."
- `Stop here` -- "Change nothing more and leave Phase 65 unverified for you to look at."

**Option selected (verbatim):** "Fold into Phase 65.1 (Recommended)"
**Free-text notes (verbatim):** none

Effect: the Phase 65.1 seam appended to `.planning/v6.6-DISPATCH-RULE.md` (R65-E2) reads, as its existing line, `tests/test_ems_v2_output_regen.py`, `src/hayes_verify/run_service_entry.py` and `tests/test_run_service_applicability_pin.py`, with `- new: none`. Phase 65.1 fixes CR65-W1 and CR65-W2 beside the R65-E1 regen-pin fix. CR65-IN-01..05 are carried, recorded only.

## R65-E4 -- the SC1 "all 14 requirements" reading (OQ4)

**Asked:** 2026-11-26, after 65-VERIFICATION.md (f850340c14) marked SC1 and DGOV-01 NEEDS HUMAN (header "SC1 reading").

**Question as asked (verbatim):** "Phase 65 verification (65-VERIFICATION.md, f850340c14) needs your confirmation on SC1. ROADMAP 65 SC1 says the v6.6 dispatch rule covers \"all 14 requirements\". The rule gives explicit seams only for Phase 65's requirements plus the fixed never-edited set; for the other nine requirements it says their seams will be appended by ruling before each phase's first plan (D65-07). That reading was an agent pick (OQ4), not a ruling. Do you accept that SC1 and DGOV-01 are met under this reading?"

**Options offered, in order:**
- `Accept the OQ4 reading (Recommended)` -- "SC1 and DGOV-01 are met: Phase 65 seam + never-edited set now, Phases 66-69 seams appended by ruling before their first plan."
- `Not met: needs per-req seams` -- "SC1 requires seams for all 14 requirements now; add that as a Phase 65.1 gap (seam text would need your ruling)."
- `Defer the judgement` -- "Leave SC1 / DGOV-01 as NEEDS HUMAN in the record and decide at the milestone audit."

**Option selected (verbatim):** "Accept the OQ4 reading (Recommended)"
**Free-text notes (verbatim):** none

Effect: OQ4 is now ruled, no longer only an agent pick. SC1 and DGOV-01 are met under that reading. 65-VERIFICATION.md (f850340c14) is not edited; this record is the confirmation it asked for.

**Transcription note (R65-E4, orchestrator, appended):** in the `**Question as asked (verbatim):**` line of R65-E4 above, each `\"` is a writing-script escape slip and stands for a plain `"`; the question as asked read `covers "all 14 requirements". The rule`. Nothing else in R65-E4 differs from what was asked.

## R65-E5 -- the dispatch-check self-test case that refuses any appended seam

**Asked:** 2026-11-26, at the Phase 65 close, after the orchestrator appended the R65-E2/R65-E3 seam to `.planning/v6.6-DISPATCH-RULE.md` (uncommitted) and the check's `--self-test` fell from 56/56 to 55/56; the rule's committed bytes were written back (sha256 cf37c177..., self-test 56/56) before asking (header "Check case").

**Question as asked (verbatim):** "When I put R65-E2 to you I said "the check is unchanged". That was wrong. I appended the ruled `## Seam -- Phase 65.1` section and ran the check: its normal run stayed clean (PLANS 5, PROBLEMS 0), but its self-test fell to 55/56. The failing case, `rule Phase 65 seam parses as pinned` (.planning/v6.6-DISPATCH-CHECK.py.txt:416), requires the real rule file to contain only the Phase 65 seam. So any appended seam turns it red, Phase 66's included. I wrote back the rule's committed bytes (self-test 56/56 again); nothing was committed. Options are agent-prepared; I recommend the first. How should this be handled?"

**Options offered, in order:**
- `Narrow case 416 in 65.1 (Recommended)` -- "Phase 65.1's first plan narrows that one self-test case to compare only the Phase 65 entry of parse_seams (other seams allowed), adds a negative control, and appends the 65.1 seam in the same commit as the check edit. Seam text as ruled in R65-E2/R65-E3."
- `Fix the check now in Phase 65` -- "Before closing Phase 65, make the same one-case narrowing of the check and append the 65.1 seam now, as an orchestrator commit with the self-test re-run."
- `Keep the check, re-plan 65.1` -- "Leave the check and the rule untouched; Phase 65.1 must find another way to carry its seam. Re-ask once a design exists."
- `Stop the phase` -- "Pause here; leave Phase 65 tracking unwritten and wait for further instruction."

**Option selected (verbatim):** "Narrow case 416 in 65.1 (Recommended)"
**Free-text notes (verbatim):** none

Effect: the R65-E2 option text's "The check is unchanged" is superseded for this one self-test case only. Phase 65 closes with the rule and the check unchanged (rule sha256 cf37c177..., self-test 56/56). Phase 65.1's first plan narrows case `rule Phase 65 seam parses as pinned` to the Phase 65 entry of `parse_seams`, adds a negative control, and appends the `## Seam -- Phase 65.1` section as ruled in R65-E2/R65-E3 in the same commit as the check edit.
