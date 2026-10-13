# Phase 39 -- Debt Acceptance Checkpoint Record

**Status:** PERFORMED

**What this record is.** This is the committed record for Phase 39's blocking checkpoint: the developer's answers on whether seven groups of carried debt items are accepted as they stand at the v5.0 close. It holds seven blocks, G1 to G7, one question each. Each question names every row id of its group, and the rows are in `39-DISPOSITION.md`. An acceptance covers only the rows its question names. It starts no run and edits no other record.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote this skeleton. Nothing here is a developer ruling, an approval, an inference or a default. This checkpoint has not been performed until a ruling is recorded, and an unruled block is the correct, honest state of this record until then.

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator, never a subagent, asks the questions through its own `AskUserQuestion` calls in the main session. After each answer, the orchestrator alone writes that block's four ruling fields exactly as `AskUserQuestion` returned them, with no paraphrase, normalisation or translation. No agent may author, infer, pre-fill, relay or record a ruling on this record's behalf.

**A ruling covers only what its question named.** The seven groups are independent: a ruling on one never implies a ruling on another, and a group left `NOT YET ASKED` stays unruled. A follow-up question about part of a group is a new block headed `## G<n>-F<k> -- follow-up`, and it covers only ids of its parent.

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before anything downstream consumes it.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` says. An executor that reaches the checkpoint task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**If a checkpoint has not been performed, the correct record is that it has not been performed.**

## G1 -- Suite

**Covers rows:** TD33-04b, TD33-05, TD33-06

**Question:** G1 Suite. Do you accept these three carried items as they stand at the v5.0 close? TD33-04b: a clean checkout fails the partition test, because the manifest assigns 13 untracked Wave 2D test files; the set is pinned by test and the files are not committed. TD33-05: the unsharded baseline of 4995 is a Phase 33 snapshot with no executable link to today's suite; later closes compare shard runs with the known-failure ids only. TD33-06: review findings CR-33-01 to CR-33-06 (Warnings) and IN-01, IN-02 (Info) of 33-REVIEW.md stay carried.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G2 -- Bookkeeping

**Covers rows:** TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03

**Question:** G2 Bookkeeping. Do you accept these five stale or missing statements, each superseded in 39-DISPOSITION.md and none edited in place? TD34-01: the quick-latency box of 34-VALIDATION.md is unticked. TD36-04: 36-VERIFICATION.md carries no fingerprint. TD38-10: 38-VERIFICATION.md disclosure 8 is out of date. TDMS-02: the audit records STATE.md as stale about Phase 38; no check in this phase reads STATE.md. TDMS-03: SUMMARY frontmatter keys are inconsistent across Phases 33 to 38.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Not ruling now"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G3 -- Fixture-only

**Covers rows:** TD35-01b, TD35-03, TD36-02

**Question:** G3 Not closable on fixtures. Do you accept these three items, which no fixture test can close? TD35-01b: the Phase 35 UAT was not performed; 35-UAT.md is committed unchanged with 6 of 6 tests pending. TD35-03: the four supplied artifacts for controls 030, 052, 062 and 075 are synthetic placeholders. TD36-02: the real reply shapes for 079 and 013 are unverified.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G4 -- Residual

**Covers rows:** TD35-02, TD35-05, TD35-06c, TD36-03, TD37-04, TD37-06, TD37-07b, TD38-06b

**Question:** G4 Residual findings. Do you accept these eight carried items, none re-triaged? TD35-02: the CTRL-052 authority disagreement is proven only by planted facts. TD35-05: F10, the supplied classes' provenance and disclosure fields never reach the Phase 37 document. TD35-06c: CR35-13 to CR35-17 and CR35V-I1, CR35V-I2. CONTEXT D39-19 lists the Phase 35 findings as already ruled; no developer quote naming these ids was found in 35-GAP-RULINGS.md; that is why they are asked. TD36-03: the T-36-182 residual and Info PG-IN-01 to 06, PG2-IN-01 to 08, PG3-IN-01 to 03, CR36-I1 to I4. TD37-04: F12, a fail code the evaluator never emits. TD37-06: CR37G-W2, a test with no observed failing run. TD37-07b: Info CR37-I1 to I10 and CR37G-I1 to I4. TD38-06b: the Info items of 38-REVIEW.md, 38-REVIEW-R2.md and 38-REVIEW-R3.md.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G5 -- Test checks

**Covers rows:** TD34-02b, TD37-10, TD38-01b, TD38-05b, TD38-06a, TD38-07b, TD38-08, TD38-09

**Question:** G5 Test adequacy. Do you accept these eight carried items? TD34-02b: G6, the evaluator side of the fork vocabulary was not re-read. TD37-10: seven 37-04 refusal codes are shown load-bearing only by in-memory legs. TD38-01b: three existing assertions of the ruling-record test still read working-tree bytes, so a line-ending-converting checkout fails them. TD38-05b: four error-path limbs of the binding check have no negative control. TD38-06a: CR38-W2, CR38-W6. TD38-07b: CR38-W6, several in-memory tests blind a whole predicate. TD38-08: the 38-10 step order ran a binding test before the ruling commit existed. TD38-09: RED-evidence gaps in 38-05 Task 1 and two fix-round tests.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G6 -- Decisions

**Covers rows:** TDMS-04b

**Question:** G6 Phase 38 orchestrator decisions (TDMS-04b). Do these seven decisions, made without a developer instruction and listed in 38-VERIFICATION.md disclosure 4, stand? (1) The 38-01 writer-halt test was corrected to plant the stop alone (d132440435). (2) The OWNER option description was reworded off an authorizing term (f6c99fef04). (3) The packet lists the carried Warnings by id only. (4) CR38-W8 was left unfixed because a fix would force a change to an existing assertion. (5) Free-text choices (adopt with edits, another target or SHA, overrule) were given under Other rather than as labels. (6) List B is shown in three labelled groups as an interpretation of D38-10. (7) The CARRIED_WARNINGS question names seven Warnings because 38-01 closes CR37-W7. This asks only whether the decisions stand; it re-opens no GATE-02 answer. Accept means all seven stand. To overrule any one, name it under Other.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## G7 -- Known nine

**Covers rows:** TDMS-01b

**Question:** G7 Nine long-known failures (TDMS-01b). Do you accept carrying the nine long-known full-suite failures at the v5.0 close? CONTEXT D39-19 lists the 11 known failures as already ruled; no developer quote naming these nine was found in 34-SUITE-RUN.md or 34-REVIEW-DISPOSITION.md, whose quote covers the two S13 timeouts; that is why they are asked. They are: tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest; tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces; tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify; tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch; tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim; tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record; tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build; tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries; tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module.

**Options offered, in order:** `Accept`; `Not ruling now`

### Developer Ruling

**Asked:** 2026-10-12
**Option selected (verbatim):** "Accept"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.
