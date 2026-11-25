# Phase 64 -- WREG-01 full-run rulings

Written and committed by the orchestrator, one commit per batch, from its own AskUserQuestion in the main session
(plan 64-09 Task 4). The question form is the developer's ruling R64-07 ("Accept the pair form (Recommended)",
64-RULINGS-PLAN.md § R64-07): one question per file, single-select for one node, multi-select Accept/Carry pairs for
two, stated 'part i of m' questions for more than two. A node's ruling is its `**Ruling for <node>:**` line only; a
node with neither or both of its pair selected has no ruling line and is asked again in a later question.

## F01 -- tests/test_demo1a_certification_gate_record.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WREG-01 F01, tests/test_demo1a_certification_gate_record.py (64-WREG-RESULT.md, Phase 64): 1 unaccounted node, test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest. Before: no node-level baseline; in the Phase 55 failed ids (v6.2). After: FAILED (shard-3). Recorded fact: it asserts evidence/demo1a_runs does not exist; that gitignored directory is present in this working tree. Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F02 -- tests/test_demo1a_certification_replay.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WREG-01 F02, tests/test_demo1a_certification_replay.py (64-WREG-RESULT.md, Phase 64): 2 unaccounted nodes. (1) test_each_golden_replays_through_the_entry_point_and_reproduces and (2) test_main_exits_non_zero_under_a_shadowed_hayes_verify. Before, both: no node-level baseline; in the Phase 55 failed ids (v6.2). After, both: FAILED (shard-6). Recorded fact: each asserts that evidence/ does not exist; the gitignored evidence/ directory is present in this working tree. Select exactly one of each node's pair (Accept or Carry red); Stop via Other."

**Options offered, in order:**

- `Accept: test_each_golden_replays` -- "Node (1) test_each_golden_replays_through_the_entry_point_and_reproduces: FAILED recorded as accepted; no change."
- `Carry red: test_each_golden_replays` -- "Node (1): stays an open red, named and carried to the milestone audit."
- `Accept: test_main_exits_non_zero` -- "Node (2) test_main_exits_non_zero_under_a_shadowed_hayes_verify: FAILED recorded as accepted; no change."
- `Carry red: test_main_exits_non_zero` -- "Node (2): stays an open red, named and carried to the milestone audit."

**Option selected (verbatim):** "Accept: test_each_golden_replays"

**Ruling for tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces:** "Accept: test_each_golden_replays"

**Free-text notes (verbatim):** none

## F03 -- tests/test_demo1a_profile_boundaries.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WREG-01 F03, tests/test_demo1a_profile_boundaries.py (D64-11, 64-WREG-RESULT.md D64-11 table): 2 unaccounted nodes. (1) test_the_module_scope_figures_are_the_measured_set: FAILED (shard-5), 62 vs 60 module-scope figure; history: green at f46c390cc9, red since adcb1c1c74 (after ems_v2_run_records.py). (2) test_the_outside_glob_routing_exemptions_are_the_measured_set: FAILED (shard-5), extra items in the routing set; history: red at f46c390cc9, disclosed, not ruled. The run is in the real tree with untracked Wave 2D files present. Select exactly one of each node's pair; Stop via Other."

**Options offered, in order:**

- `Accept: module_scope_figures` -- "Node (1) test_the_module_scope_figures_are_the_measured_set: FAILED recorded as accepted; no change."
- `Carry red: module_scope_figures` -- "Node (1): stays an open red, named and carried to the milestone audit."
- `Accept: outside_glob_routing` -- "Node (2) test_the_outside_glob_routing_exemptions_are_the_measured_set: FAILED recorded as accepted; no change."
- `Carry red: outside_glob_routing` -- "Node (2): stays an open red, named and carried to the milestone audit."

**Option selected (verbatim):** "Accept: module_scope_figures"

**Ruling for tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set:** "Accept: module_scope_figures"

**Free-text notes (verbatim):** none

## F04 -- tests/test_demo1a_readonly_proof.py, part 1 of 2

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "WREG-01 F04, tests/test_demo1a_readonly_proof.py, part 1 of 2 (the file has 3 unaccounted nodes; part 2 asks the third): (1) test_no_reflog_identity_enters_the_record and (2) test_the_layers_hold_together_and_cover_what_they_claim. Before, both: no node-level baseline; in the Phase 55 failed ids (v6.2). After, both: FAILED (shard-3, same in its clean re-run). Recorded fact: the origin/main reflog line carries no identity segment. Select exactly one of each node's pair; Stop via Other."

**Options offered, in order:**

- `Accept: no_reflog_identity` -- "Node (1) test_no_reflog_identity_enters_the_record: FAILED recorded as accepted; no change."
- `Carry red: no_reflog_identity` -- "Node (1): stays an open red, named and carried to the milestone audit."
- `Accept: layers_hold_together` -- "Node (2) test_the_layers_hold_together_and_cover_what_they_claim: FAILED recorded as accepted; no change."
- `Carry red: layers_hold_together` -- "Node (2): stays an open red, named and carried to the milestone audit."

**Option selected (verbatim):** "Accept: no_reflog_identity"

**Ruling for tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record:** "Accept: no_reflog_identity"

**Free-text notes (verbatim):** none

## F05 -- tests/test_demo1a_readonly_proof.py, part 2 of 2

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WREG-01 F05, tests/test_demo1a_readonly_proof.py, part 2 of 2 (part 1 asked two of the file's 3 unaccounted nodes): test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch. Before: no node-level baseline; in the Phase 55 failed ids (v6.2). After: FAILED (shard-3, same in its clean re-run). Recorded fact: assert None is not None on the origin/main ref and its newest reflog entry. Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F06 -- tests/test_demo1a_reconciliation.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WREG-01 F06, tests/test_demo1a_reconciliation.py (64-WREG-RESULT.md, Phase 64): 1 unaccounted node, test_the_committed_record_equals_a_fresh_build. Before: no node-level baseline; in the Phase 55 failed ids (v6.2). After: FAILED (shard-5). Recorded fact: the committed record differs from a fresh build (At index 4381 diff: b'f' != b't'). Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F07 -- tests/test_demo1a_run_entrypoint.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WREG-01 F07, tests/test_demo1a_run_entrypoint.py (64-WREG-RESULT.md, Phase 64): 1 unaccounted node, test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed. Before: no node-level baseline; not failed at v6.2. After: SKIPPED (shard-6): ac63778db8 is a root commit for src/hayes_verify/cli.py; no parent revision to plant against. Neither PASSED nor red, so B1/B2 do not settle it. Accept the new outcome (SKIPPED), Carry (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records SKIPPED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open item, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F08 -- tests/test_run_service_entry_sources.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WREG-01 F08, tests/test_run_service_entry_sources.py (64-WREG-RESULT.md, Phase 64): 1 unaccounted node, test_the_pin_split_record_names_both_pin_checks. Before: ABSENT from the baseline (added after EV62-B by bea0f18e08, 63-07 WSPLIT-01). After: PASSED (shard-6). Accept the new outcome (PASSED), Carry (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records PASSED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open item, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F09 -- tests/test_demo1a_certification_replay.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WREG-01 F09, tests/test_demo1a_certification_replay.py (asked again: in F02 neither option of this node's pair was selected): test_main_exits_non_zero_under_a_shadowed_hayes_verify. Before: no node-level baseline; in the Phase 55 failed ids (v6.2). After: FAILED (shard-6). Recorded fact: it asserts that evidence/ does not exist; the gitignored evidence/ directory is present in this working tree. Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F10 -- tests/test_demo1a_profile_boundaries.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WREG-01 F10, tests/test_demo1a_profile_boundaries.py (D64-11; asked again: in F03 neither option of this node's pair was selected): test_the_outside_glob_routing_exemptions_are_the_measured_set. After: FAILED (shard-5), extra items in the routing set; history: red at f46c390cc9 (the v6.5 base), disclosed, not ruled. The run is in the real tree with untracked Wave 2D files present. Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set:** "Accept the new outcome"

**Free-text notes (verbatim):** none

## F11 -- tests/test_demo1a_readonly_proof.py

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 3.

**Question as asked (verbatim):** "WREG-01 F11, tests/test_demo1a_readonly_proof.py (asked again: in F04 neither option of this node's pair was selected): test_the_layers_hold_together_and_cover_what_they_claim. Before: no node-level baseline; in the Phase 55 failed ids (v6.2). After: FAILED (shard-3, same in its clean re-run). Recorded fact: the origin/main reflog line carries no identity segment. Accept the new outcome, Carry red (named), or Stop?"

**Options offered, in order:**

- `Accept the new outcome` -- "WREG-01 records FAILED for this node as accepted by you; no code or test changes."
- `Carry red, named` -- "The node stays an open red, named in the record and carried to the milestone audit."
- `Stop` -- "Pause the phase here; no later question is asked."

**Option selected (verbatim):** "Accept the new outcome"

**Ruling for tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim:** "Accept the new outcome"

**Free-text notes (verbatim):** none
