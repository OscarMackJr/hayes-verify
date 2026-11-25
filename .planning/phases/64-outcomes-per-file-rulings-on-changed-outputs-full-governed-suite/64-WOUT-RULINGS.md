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

## W05 -- tests/test_run_service_resume.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WOUT-01 W05, tests/test_run_service_resume.py (packet section W05): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 7 carried nodes. Coupling: its 7 nodes clear only with W01 and the W03 re-point. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 2 edited lines of packet section W05 (diff sha256 5819f6547d808416f14550e1f24930eca43ae71b75627f2ab990730242e3dad9), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W06 -- tests/test_run_service_retained_gaps.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WOUT-01 W06, tests/test_run_service_retained_gaps.py (packet section W06): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 5 carried nodes. Coupling: its fixture-only-run node clears only with W01 and the W03 re-point. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 1 edited line of packet section W06 (diff sha256 a840abe7d6fce3f9d73ecfa6ac96342bed56298a9f8bfb3c70403b9c6bdf2ad1), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W07 -- tests/test_run_service_crash_matrix.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WOUT-01 W07, tests/test_run_service_crash_matrix.py (packet section W07): 22 constant edits (digest chain 22), regenerated from the run-service code path. It clears 53 carried nodes. Coupling: none across files named by research; its layer-2 values follow its layer-1 values, so the file is ruled whole. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 22 edited lines of packet section W07 (diff sha256 46919d78ce9a718646ae6809f493e16bfb2e0468ff3b9e9cbe6015c5ca684087), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W08 -- tests/test_run_service_retained_seal.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WOUT-01 W08, tests/test_run_service_retained_seal.py (packet section W08): 3 constant edits (digest chain 3), regenerated from the run-service code path. It clears 8 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 3 edited lines of packet section W08 (diff sha256 2db081fccf49c90261decf63f2b88e625a9459f9f57091f2c975b9476289a8fc), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W09 -- tests/test_run_service_command.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WOUT-01 W09, tests/test_run_service_command.py (packet section W09): 5 constant edits (digest chain 5), regenerated from the run-service code path. It clears 3 carried nodes. Accept admits exactly these 5 constant lines, in one apply commit; any other change to the file stays a stop (R64-04). Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 5 edited lines of packet section W09 (diff sha256 c071391c1c2e1cfa1a5b6fc85deaa16e67c1c2248b8a192814181d4cb6c7fb5b), from the committed edits table, in this batch's apply commit. No other byte of the file changes. Accept admits exactly these 5 constant lines, in one apply commit; any other change to the file stays a stop (R64-04)."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W10 -- tests/test_run_service_retained_recovery.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WOUT-01 W10, tests/test_run_service_retained_recovery.py (packet section W10): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 3 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 1 edited line of packet section W10 (diff sha256 fb65c645dd1a43cd903983151dbe59f9be51b2cb22be839e91f6871388c93540), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W11 -- tests/test_run_service_retained_entry.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WOUT-01 W11, tests/test_run_service_retained_entry.py (packet section W11): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 2 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 2 edited lines of packet section W11 (diff sha256 288fabb878dfb444bd49e9705a8f19817f17227dadf655ff660f1dc64ab3ac79), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W12 -- tests/test_run_service_duplicate.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WOUT-01 W12, tests/test_run_service_duplicate.py (packet section W12): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 2 edited lines of packet section W12 (diff sha256 82eb5a1e6859f26458a3a044ce7b3b5a119b09b21d6e9101a6ec2b597df7b092), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W13 -- tests/test_run_service_ledger.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 4.

**Question as asked (verbatim):** "WOUT-01 W13, tests/test_run_service_ledger.py (packet section W13): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 1 edited line of packet section W13 (diff sha256 9c6031c862f5d813c9b187418c622f69a09e0db5eb2df1a3f6f016640d2ec54a), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## W14 -- tests/test_run_service_retained_gaps_two.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 4.

**Question as asked (verbatim):** "WOUT-01 W14, tests/test_run_service_retained_gaps_two.py (packet section W14): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?"

**Options offered, in order:**

- `Accept (Recommended)` -- "64-07 writes exactly the 1 edited line of packet section W14 (diff sha256 4c6b540a77b94ef313187f13c9f5d9e1c3b4e7ff2227fdf3663905f5d3799dac), from the committed edits table, in this batch's apply commit. No other byte of the file changes."
- `Keep old` -- "The file stays byte-unchanged; the nodes it would clear stay red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

## P01 -- tests/test_v62_closing_packet.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 4.

**Question as asked (verbatim):** "WOUT-01 P01, tests/test_v62_closing_packet.py (packet section P01; R64-03, D64-10): the R63-04 node and P1 compare the closed packet 55-REVIEW-PACKET.md:28-29 (run_service_entry.py@25030a9006) with the render from HEAD (@970ce0fdc8). There is no constant to change and the closed packet is never edited, so Accept is not offered. 0 edits; 2 nodes stay red under Keep old. Coupling: none. Attribution flags: none. Keep old (both nodes carried red, named) or Stop?"

**Options offered, in order:**

- `Keep old (Recommended)` -- "Both nodes stay red, carried and named in the record. The closed packet and the renderer stay byte-unchanged (D64-10, R64-03)."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Keep old (Recommended)"

**Free-text notes (verbatim):** none

## N01 -- tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 4.

**Question as asked (verbatim):** "WOUT-01 N01, tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows (packet section N01; R64-02): with every W applied it fails: the clean run's 21 rows now reach their evaluators (6 outcome kinds, 10 PASS with no condition), not 21 EVALUATOR_NOT_INVOKED rows. The rewrite (1 edit, :577-580) asserts the measured outcome counts; off-tree probe B passes it. Coupling: measured only with every W applied (probe B); same file as W03, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 bdf7a12a in section N01), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite (Recommended)` -- "Applies exactly the rewrite in packet section N01, diff sha256 bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite (Recommended)"

**Free-text notes (verbatim):** none

## N02 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 5.

**Question as asked (verbatim):** "WOUT-01 N02, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record] (packet section N02; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (2 rows differ from the clean run) and the run seals. The rewrite (2 edits, :78, :213) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 cc64ec1a in section N02), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite` -- "Applies exactly the rewrite in packet section N02, diff sha256 cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite"

**Free-text notes (verbatim):** none

## N03 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 5.

**Question as asked (verbatim):** "WOUT-01 N03, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record] (packet section N03; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (15 rows differ from the clean run) and the run seals. The rewrite (2 edits, :74, :214) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 ad685f62 in section N03), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite` -- "Applies exactly the rewrite in packet section N03, diff sha256 ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite"

**Free-text notes (verbatim):** none

## N04 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 5.

**Question as asked (verbatim):** "WOUT-01 N04, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record] (packet section N04; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (1 row differs from the clean run) and the run seals. The rewrite (2 edits, :82, :215) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 cc6f7655 in section N04), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite` -- "Applies exactly the rewrite in packet section N04, diff sha256 cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite"

**Free-text notes (verbatim):** none

## N05 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 5.

**Question as asked (verbatim):** "WOUT-01 N05, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99] (packet section N05; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (21 rows differ from the clean run) and the run seals. The rewrite (2 edits, :86, :216) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 0f24bc10 in section N05), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite` -- "Applies exactly the rewrite in packet section N05, diff sha256 0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite"

**Free-text notes (verbatim):** none

## N06 -- tests/test_run_service_replay.py::test_replay_reports_each_planted_difference

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 6.

**Question as asked (verbatim):** "WOUT-01 N06, tests/test_run_service_replay.py::test_replay_reports_each_planted_difference (packet section N06; R64-02): with every W applied it fails: its detail_changed plant writes into the unresolved condition of controls[0], which is now None. The rewrite (1 edit, :232-234) plants the same detail into the first control whose condition is a dict (measured: index 2); off-tree probe B passes it. Coupling: measured only with every W applied (W01, W02 and W04 feed this file). Attribution flags: none. Rewrite (exactly the diff sha256 e44ff02b in section N06), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite (Recommended)` -- "Applies exactly the rewrite in packet section N06, diff sha256 e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question."
- `Keep red` -- "The test stays as written for this node; the node stays red, carried and named."
- `Stop` -- "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite (Recommended)"

**Free-text notes (verbatim):** none

## N07 -- tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 6.

**Question as asked (verbatim):** "WOUT-01 N07, tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed (packet section N07; R64-02, R48-01). Finding, not a ruling: its original miscite plant now seals SEALED on the 2.0.3 verify path, with the package equal to the golden. Whether a miscite sealing is acceptable is yours to rule. Green at HEAD; with W01 and W03 accepted it fails (off-tree probe A). The rewrite (1 edit, :589) swaps the plant to one_control_missing (an agent pick), which seals FAILED; off-tree probe B passes it. Coupling: turns red only with W01 and W03 accepted; measured only with every W applied (probe B). Attribution flags: none. Rewrite (exactly the diff sha256 320119a5 in section N07), Keep red (carried, named), or Stop?"

**Options offered, in order:**

- `Rewrite` -- "Applies exactly the rewrite in packet section N07, diff sha256 320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question. It replaces the miscite plant and asserts nothing about the miscite sealing."
- `Keep red` -- "The test stays as written (the miscite plant); with W01 and W03 accepted the node is red, carried and named."
- `Stop` -- "Pause the phase, for example to investigate the miscite sealing: no later batch is asked and nothing is written (D64-05)."

**Option selected (verbatim):** "Rewrite"

**Free-text notes (verbatim):** none
