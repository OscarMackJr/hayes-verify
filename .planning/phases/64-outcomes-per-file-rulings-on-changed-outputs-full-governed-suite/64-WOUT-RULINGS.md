# Phase 64 -- WOUT-01 rulings (per file and per R64-02 node)

Written and committed by the orchestrator, one commit per batch, from its own AskUserQuestion, in plan 64-06
Task 2 (orchestrator plan; dispatch rule `.planning/v6.5-DISPATCH-RULE.md`). The questions, headers and options
are byte-copied from the committed packet `64-WOUT-PACKET.md` (C64-5 `a3231e3823`). An option marked
"(Recommended)" was an agent recommendation recorded in the packet; selecting it is the developer's act. A
recorded section is never edited. CHECK64 leg D11 and REGEN `admitted_ids` read this record.

## W01 -- docs/ems_v2/ems_v2_run_service_package_golden.json

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WOUT-01 W01, new file docs/ems_v2/ems_v2_run_service_package_golden.json (packet section W01; R64-01): the clean run's package, 28818 B sha256 500a8e73, added as a new file; docs/demo3/FIXTURE_RUN_PACKAGE.json stays byte-unchanged. It clears 10 carried nodes and, with W03, turns N07 red (off-tree probe A). Coupling: read only through the W03 re-point of PACKAGE_GOLDEN_PATH; W02 and W04 must match it; the W05 and W06 nodes clear only with it. Attribution flags: none. Accept (add the file), Keep old (not added, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 adds docs/ems_v2/ems_v2_run_service_package_golden.json with exactly the bytes shown in packet section W01 (28818 B, sha256 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704), in this batch's apply commit. docs/demo3/FIXTURE_RUN_PACKAGE.json stays byte-unchanged (R64-01)."
- `Keep old` -- "The file is not added; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W02 -- docs/run_service/TERMINAL_RECORD_GOLDEN.json

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WOUT-01 W02, docs/run_service/TERMINAL_RECORD_GOLDEN.json (packet section W02): the whole file, 9862 B 991ca255 -> 7374 B 06fbadbd, the clean run's terminal record. It clears 1 carried node. Coupling: must match W01 and W04: test_the_terminal_golden_is_independently_consistent, green at HEAD, turns red if W02 is accepted without W01, W03 and W04. Attribution flags: none. Accept the regenerated file, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes the whole file shown in packet section W02 (7374 B, sha256 06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd), in this batch's apply commit."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W03 -- tests/test_run_service_entry.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WOUT-01 W03, tests/test_run_service_entry.py (packet section W03): 5 edits (digest chain 3, R64-01 re-point 1, evaluators run 1): 4 constants and the R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to the W01 golden, ruled here with this file, regenerated from the run-service code path. It clears 6 carried nodes and, with W01, turns N07 red (off-tree probe A). Coupling: its re-point makes the tests read W01; its terminal constants must match W02. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 5 edited lines of packet section W03 (diff sha256 a28ac1c568fb412d7d95784d64164486b3937aa12f93d40fcea27b555c59fdb9), from the committed edits table, in this batch's apply commit. No other byte of the file changes. This includes the R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to docs/ems_v2/ems_v2_run_service_package_golden.json."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W04 -- tests/test_run_service_replay.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WOUT-01 W04, tests/test_run_service_replay.py (packet section W04): 4 constant edits (digest chain 3, evaluators run 1), regenerated from the run-service code path. It clears 2 carried nodes. Coupling: its constants must match W01 and W02 (the same replay test as W02). Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 4 edited lines of packet section W04 (diff sha256 cde6f3500eb2c2b3142adfd859b75002459fa1f1ecae9c1f62f597e5283009fa), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none
