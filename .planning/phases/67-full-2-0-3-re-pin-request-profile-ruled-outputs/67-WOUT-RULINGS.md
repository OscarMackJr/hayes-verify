# Phase 67 -- output checkpoint rulings (one per changed file, D67-02)

Written and committed by the orchestrator, one commit per batch, from its own AskUserQuestion, in plan 67-10
Task 2 (dispatch rule `.planning/v6.6-DISPATCH-RULE.md`). The questions, headers and options are byte-copied from
the committed packet `67-WOUT-PACKET.md` (C67-E `31b95fe8cb`, sha256
22c26b81a7cd781a2c876f3c416a4e442505a99e610482d85817150c9a156ea2). An option marked "(Recommended)" was an agent
recommendation recorded in the packet; selecting it is the developer's act. A recorded section is never edited.
The harness's admitted_ids_67 / halt_reasons_67 read this record.

## X02 -- docs/run_service/TERMINAL_RECORD_GOLDEN.json

**Asked:** 2026-11-29, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "X02, docs/run_service/TERMINAL_RECORD_GOLDEN.json (packet section X02; DOUT-01, D67-07): 1 site(s) change (whole file), 7374 B sha256 06fbadbd -> 7374 B sha256 6a9c2aa3; it turns green 2 node(s) listed below, red since C67-P. Coupling: tests/test_run_service_replay.py (X04). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X02 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X03 -- tests/test_run_service_entry.py

**Asked:** 2026-11-29, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "X03, tests/test_run_service_entry.py (packet section X03; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 66080 B sha256 32dbf88d -> 66080 B sha256 dee2d169; it turns green 4 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X03 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 4 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X04 -- tests/test_run_service_replay.py

**Asked:** 2026-11-29, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "X04, tests/test_run_service_replay.py (packet section X04; DOUT-01, D67-07): 3 site(s) change (terminal_sha256 1, manifest_sha 1, run_id 1), 39787 B sha256 c109c6f7 -> 39787 B sha256 c73b5295; it turns green 5 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X04 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 5 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X05 -- tests/test_run_service_resume.py

**Asked:** 2026-11-29, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "X05, tests/test_run_service_resume.py (packet section X05; DOUT-01, D67-07): 2 site(s) change (run_id 1, terminal_sha256 1), 83616 B sha256 63211241 -> 83616 B sha256 f5233ae4; it turns green 65 node(s) listed below, red since C67-P. Coupling: tests/test_run_service_applicability_pin.py (no question); tests/test_run_service_retained_gaps.py (X06, no question). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X05 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 65 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X07 -- tests/test_run_service_crash_matrix.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "X07, tests/test_run_service_crash_matrix.py (packet section X07; DOUT-01, D67-07): 49 site(s) change (run_id 1, terminal_sha256 12, crash_digest 36), 420671 B sha256 3b472071 -> 420671 B sha256 d4f7bdc7; it turns green 581 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X07 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 581 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X08 -- tests/test_run_service_retained_seal.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "X08, tests/test_run_service_retained_seal.py (packet section X08; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 13426 B sha256 4c57f40f -> 13426 B sha256 4da7094a; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X08 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X09 -- tests/test_run_service_command.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "X09, tests/test_run_service_command.py (packet section X09; DOUT-01, D67-07): 2 site(s) change (terminal_sha256 2), 54312 B sha256 18baa3d3 -> 54312 B sha256 084d90d9; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X09 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X12 -- tests/test_run_service_duplicate.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "X12, tests/test_run_service_duplicate.py (packet section X12; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 19282 B sha256 4d7751cd -> 19282 B sha256 97ce7139; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X12 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X13 -- tests/test_run_service_ledger.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "X13, tests/test_run_service_ledger.py (packet section X13; DOUT-01, D67-07): 3 site(s) change (run_id 1, manifest_sha 1, terminal_sha256 1), 26466 B sha256 1da9edb5 -> 26466 B sha256 47a0841b; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X13 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X15 -- tests/test_run_service_identity.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "X15, tests/test_run_service_identity.py (packet section X15; DOUT-01, D67-07): 5 site(s) change (run_id 4, manifest_sha 1), 10158 B sha256 b526077c -> 10158 B sha256 37af0f34; it turns green 5 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X15 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 5 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X16 -- tests/test_run_service_single_use.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "X16, tests/test_run_service_single_use.py (packet section X16; DOUT-01, D67-07): 1 site(s) change (run_id 1), 18206 B sha256 756881f6 -> 18206 B sha256 aca467b9; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X16 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X17 -- tests/test_run_service_store_sealed.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "X17, tests/test_run_service_store_sealed.py (packet section X17; DOUT-01, D67-07): 2 site(s) change (manifest_sha 1, manifest_length 1 (the X67-11 site)), 21542 B sha256 f96cdceb -> 21542 B sha256 6d1ec950; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X17 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## X18 -- tests/test_run_service_terminal.py

**Asked:** 2026-11-30, by the orchestrator's own AskUserQuestion, batch 4.

**Question as asked (verbatim):** "X18, tests/test_run_service_terminal.py (packet section X18; DOUT-01, D67-07): 1 site(s) change (sealed_record 1), 38482 B sha256 f695b6a6 -> 38482 B sha256 9f1eea91; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X18 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none
