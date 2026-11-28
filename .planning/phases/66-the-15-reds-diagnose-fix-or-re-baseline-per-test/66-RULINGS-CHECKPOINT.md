# Phase 66 -- per-test checkpoint rulings (D66-04, D66-05)

**Source.** The developer's selections in the orchestrator's own `AskUserQuestion` during `/gsd-execute-phase 66` (plan 66-03), 2026-11-28. The options were agent-prepared from `66-DIAGNOSIS.md` (C66-D `91554633350a6a891c489fa5700a995e46a50d6e`), and "(Recommended)" marks the orchestrator's recommendation. Free-text notes (verbatim): none.

## R66-C01 -- tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible

**Question (verbatim):** "R66-C01, tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible (66-DIAGNOSIS.md #1, cluster EMS): FAILED at F, F641 and BASE65, E line `registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected CANDIDATE` (:1309). Cause: ENVIRONMENTAL: the test reads two untracked onboarding files in the live ../ems clone; they no longer classify CANDIDATE. Whether the code is SOURCE_PATH_ABSENT or SOURCE_PATH_GITIGNORED is not measured: no agent reads ../ems (D66-03), so this is a disclosed assumption. Prior: PASSED at 50-08; FAILED since the Phase 62 baseline; R62-B1 'Accept as reference'. No fix is offered: the only hayes-side change (a committed git-state fixture) would stop the test proving that a real untracked EMS file cannot raise DEMO-eligibility; restoring the files is a developer action in ../ems. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C02 -- tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected

**Question (verbatim):** "R66-C02, tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected (66-DIAGNOSIS.md #2, cluster EMS): FAILED at F, F641 and BASE65, E line `assert ['ems_commit'...IES_MODIFIED'] == []`, 3 items (:409). Cause: ENVIRONMENTAL: the committed demo_0_summary.json pins EMS 62a8955; the live ../ems identity has moved. Middle item measured by the 66-02 -vv run: 'ems_latest_tag'. Prior: Known-failed since Phase 40; Phase 50 'Keep as expected'; R62-B1. No fix is offered: regenerating the summary re-pins DEMO-0 to a moved EMS (a builder that reads ../ems); comparing with the recorded pin would stop proving the summary is live-current. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C03 -- tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value

**Question (verbatim):** "R66-C03, tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value (66-DIAGNOSIS.md #3, cluster EMS): FAILED at F, F641 and BASE65, E line `assert ['ems_commit'...IES_MODIFIED'] == []`, 3 items (:404). Cause: ENVIRONMENTAL: same cause as #2. Middle item measured by the 66-02 -vv run: 'ems_latest_tag'. Prior: Known-failed since Phase 40; Phase 50 'Keep as expected'; R62-B1. No fix is offered, for the reasons given at #2. The D66-03 pin-to-committed fix a request would prepare: compare the committed generated/demo/demo_0_summary.json with its recorded EMS pin (62a8955) instead of the live ../ems identity, which would stop the test proving that the summary is live-current. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C04 -- tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest

**Question (verbatim):** "R66-C04, tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest (66-DIAGNOSIS.md #4, cluster EVIDENCE): FAILED at F, F641 and BASE65, E line `AssertionError: evidence/demo1a_runs` / `assert not True` (:1549). Cause: ENVIRONMENTAL: evidence/demo1a_runs/ holds the one authorized DEMO-1B package of the consumed v4.1 run (.planning/v4.1-DEMO1B-CONSUMPTION.json); the test asserts every replay-removed path is absent. Prior: DI-31-SUITE-01; Phase 50 'Keep as expected'; 64-WREG F01 'Accept the new outcome'. Research open question 5: #4 has a fix (F4a) while #5 and #6, with the same cause, cannot be fixed (their file is blob-pinned by docs/demo1a). Fixing #4 alone treats the cluster unevenly; re-baselining all three keeps it even. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental, as #5/#6 (Recommended)`; `Fix F4a`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental, as #5/#6 (Recommended)"

## R66-C05 -- tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces

**Question (verbatim):** "R66-C05, tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces (66-DIAGNOSIS.md #5, cluster EVIDENCE): FAILED at F, F641 and BASE65, E line `assert True is False` where `(... / 'evidence').exists` (:315). Cause: ENVIRONMENTAL: the authorized evidence/ package exists (as #4). Prior: F02 'Accept'; Phase 50 'Keep as expected'. No fix is offered: the test file is blob-pinned by docs/demo1a/DEMO_1A_CERTIFICATION.json (never-edited); any edit turns test_every_digest_matches_the_committed_blob_at_head red. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C06 -- tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify

**Question (verbatim):** "R66-C06, tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify (66-DIAGNOSIS.md #6, cluster EVIDENCE): FAILED at F, F641 and BASE65, E line `assert True is False` where `(... / 'evidence').exists` (:448). Cause: ENVIRONMENTAL: as #5; the shadowed-import assertions before it pass. Prior: F09 'Accept'; Phase 50 'Keep as expected'. No fix is offered, for the reasons given at #5. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C07 -- tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set

**Question (verbatim):** "R66-C07, tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set (66-DIAGNOSIS.md #7, cluster PROFILE): FAILED at F, F641 and BASE65, E line `assert 62 == 60` (:1160). Cause: STALE_PIN + worktree: ems_v2_run_records.py (62-03) was never added, and the untracked Wave 2D evaluator_registry.py is counted by the disk glob; red in a clean clone too (61 vs 60). Prior: F03 'Accept'. F7a counts tracked names only, pins 61 and adds ems_v2_run_records.py to new_since_phase_23. Forward note: Phase 68's new fetch module will move the figure again. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Fix F7a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`.

**Selected (verbatim):** "Fix F7a (Recommended)"

## R66-C08 -- tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set

**Question (verbatim):** "R66-C08, tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set (66-DIAGNOSIS.md #8, cluster PROFILE): FAILED at F, F641 and BASE65, E line `Extra items in the left set: 'ems_v2_decision_reader.py'` (:1052). Cause: STALE_PIN: the decision reader carries the 2.0.3 applicability string NOT_APPLICABLE, which the detector reads as a control outcome (a name collision, not a code defect). Prior: F10 'Accept the new outcome'. F8a adds ems_v2_decision_reader.py to the routing exemptions and pins 11. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Fix F8a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`.

**Selected (verbatim):** "Fix F8a (Recommended)"

## R66-C09 -- tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record

**Question (verbatim):** "R66-C09, tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record (66-DIAGNOSIS.md #9, cluster REFLOG): FAILED at F, F641 and BASE65, E line `the reflog line carries no identity segment` / `assert ''` (:1151). Cause: ENVIRONMENTAL: .git/logs/refs/remotes/origin/main is 0 bytes while the ref still equals the pinned commit (git housekeeping; first recorded in docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json). Prior: DI-28-SUITE-01; Phase 50 'Keep as expected'; F-series 'Accept'. No fix is offered: recreating the reflog line is fabricated evidence and an agent reflog write; the other repairs edit never-edited src/hayes_verify/demo1a_*.py or docs/demo1a/, or stop proving no fetch happened. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C10 -- tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim

**Question (verbatim):** "R66-C10, tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim (66-DIAGNOSIS.md #10, cluster REFLOG): FAILED at F, F641 and BASE65, E line `assert False is True` (all_layers_hold) (:524). Cause: ENVIRONMENTAL: as #9; it depends on #11's REF layer. Prior: DI-28-SUITE-01; Phase 50 'Keep as expected'; F-series 'Accept'. No fix is offered, for the reasons given at #9. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C11 -- tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch

**Question (verbatim):** "R66-C11, tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch (66-DIAGNOSIS.md #11, cluster REFLOG): FAILED at F, F641 and BASE65, E line `assert None is not None` (:491); the ref assertion at :488 passes. Cause: ENVIRONMENTAL: as #9. Prior: DI-28-SUITE-01; Phase 50 'Keep as expected'; F-series 'Accept'. No fix is offered, for the reasons given at #9. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C12 -- tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build

**Question (verbatim):** "R66-C12, tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build (66-DIAGNOSIS.md #12, cluster REFLOG): FAILED at F, F641 and BASE65, E line `At index 4381 diff: b'f' != b't'` (:750). Cause: ENVIRONMENTAL: a fresh build differs from the committed record only in the REF layer (holds false, REFLOG_UNAVAILABLE); not .gitignore, not untracked files. Prior: DI-28-SUITE-01; Phase 50 'Keep as expected'; F-series 'Accept'. No fix is offered: the committed record docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json is never-edited. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Re-baseline: environmental (Recommended)`; `Leave and pause`.

**Selected (verbatim):** "Re-baseline: environmental (Recommended)"

## R66-C13 -- tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor

**Question (verbatim):** "R66-C13, tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor (66-DIAGNOSIS.md #13, cluster SHARD): FAILED at F, F641 and BASE65, E line `shard counts sum to 8863, not 9387` (:396). Cause: STALE_PIN: the S2 ruling 'Minimal: shard-6 and the sum' left shards 1-5 at their old counts. Prior: Phase 63 F2 'Carry red to Ph 64'; 64 S2 'Minimal'. F13a is the exact manifest text rehearsed in the clone: the R66-03 shard-6 row of tests/test_v66_ruled_reds.py plus all six collected counts and unsharded_collected measured with a 14-node stand-in of that file. The fix plan re-measures one collect-only at the final Phase 66 tree; if it differs from this text, it STOPs and asks again. Figures and worktree dependence: faithful real-tree read-only collect 57/1534/1628/1498/1305/3404, total 9426 (R66-E2); clone collects ignore tests/test_demo0_population_gate_mutation_kills.py (20 shard-5 nodes; its module scope resolves the sibling clone, which the scratch clone sits beside none of), so the overlay clone collects 57/1534/1628/1498/1285/3404, total 9406; clean clone (overlay stripped, same ignore) 57/1524/1624/1495/1273/3387, clean 9360; the 13 untracked manifest-listed developer test files carry 46 nodes; F13a 57/1534/1628/1498/1305/3418, total 9440 = 9426 + 14 stand-in nodes; #7 clean clone FAILED, AssertionError: assert 61 == 60; R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with `untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP. Research open question 4: every test added in Phases 67-69 re-reds it unless that phase re-records (asked as R66-D13). Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Fix F13a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`.

**Selected (verbatim):** "Fix F13a (Recommended)"

## R66-C14 -- tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs

**Question (verbatim):** "R66-C14, tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs (66-DIAGNOSIS.md #14, cluster V62): FAILED at F, F641 and BASE65, E line `At index 2006 diff: b'2' != b'e'` (:1326); the byte moved between F and F641. Cause: TEST_DEFECT: the closed v6.2 packet is compared with HEAD's run_service_entry.py blob; the code values (exit codes 0,30-36, count 8) are unchanged. Prior: R64-03 'Keep old / Stop only' (did not select the logic fix); WOUT P01 'Keep old'; D64-10 (the packet is never edited). F14a pins the packet's code section to packet_commit() in the render and the sweep; the packet is untouched. Selecting it supersedes R64-03 for Phase 66. Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Fix F14a (Recommended)`; `Re-baseline: test defect`; `Leave and pause`.

**Selected (verbatim):** "Fix F14a (Recommended)"

## R66-C15 -- tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep

**Question (verbatim):** "R66-C15, tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep (66-DIAGNOSIS.md #15, cluster V62): FAILED at F, F641 and BASE65, E line `code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD` (:1349). Cause: TEST_DEFECT: as #14. Prior: R64-03 'Keep old / Stop only'; WOUT P01 'Keep old'; D64-10. F14a as at #14 (one change serves both). Options are agent-prepared. Fix, re-baseline, or leave and pause?"

**Options offered, in order:** `Fix F14a (Recommended)`; `Re-baseline: test defect`; `Leave and pause`.

**Selected (verbatim):** "Fix F14a (Recommended)"

## R66-P01 -- tests/suite_shards.json

**Question (verbatim):** "R66-P01, per-file item (D66-05) for tests/suite_shards.json: you selected a fix that edits this pinned or assertion-moving file. Permit exactly the F13a text (the R66-03 shard-6 row of tests/test_v66_ruled_reds.py plus the six collected values and unsharded_collected measured with the 14-node stand-in; seconds and files otherwise unchanged), in one manifest edit in the same commit as the new test file, together with the procedure: one collect-only at the final Phase 66 tree must reproduce exactly these figures, else the fix plan STOPs and the edit is asked again. Supersedes S2's 'Minimal' for these numbers. `tests/suite_shards.json` cc7296357b09 -> 053e0e5b1b07, diff a49b87b8d5d4 Options are agent-prepared."

**Options offered, in order:** `Permit (Recommended)`; `Refuse`.

**Selected (verbatim):** "Permit (Recommended)"

## R66-P02 -- tests/test_demo1a_profile_boundaries.py

**Question (verbatim):** "R66-P02, per-file item (D66-05) for tests/test_demo1a_profile_boundaries.py: you selected a fix that edits this pinned or assertion-moving file. Permit exactly the selected F7a and/or F8a texts (assertion pins move: 60 -> 61 and/or 10 -> 11). Not a regen candidate, not a WOUT path, not certification-digested. `tests/test_demo1a_profile_boundaries.py` 8722b76c4c9c -> 69141d4f7de7, diff 4c7451b17996 `tests/test_demo1a_profile_boundaries.py` 8722b76c4c9c -> 76db92c65791, diff 90005e122285 Options are agent-prepared."

**Options offered, in order:** `Permit (Recommended)`; `Refuse`.

**Selected (verbatim):** "Permit (Recommended)"

## R66-P03 -- tests/test_v62_closing_packet.py

**Question (verbatim):** "R66-P03, per-file item (D66-05) for tests/test_v62_closing_packet.py: you selected a fix that edits this pinned or assertion-moving file. Permit exactly the F14a sweep change (WOUT P01's path, kind packet, edits []), superseding R64-03 for Phase 66. `tests/test_v62_closing_packet.py` fb40391dcc97 -> 3a339e823d27, diff cbc4ff0638c9; `tests/v62_closing_packet.py` 479519133329 -> 16fdc898e76e, diff c9c1094b3589 Options are agent-prepared."

**Options offered, in order:** `Permit (Recommended)`; `Refuse`.

**Selected (verbatim):** "Permit (Recommended)"

## R66-P04 -- tests/v62_closing_packet.py

**Question (verbatim):** "R66-P04, per-file item (D66-05) for tests/v62_closing_packet.py: you selected a fix that edits this pinned or assertion-moving file. Permit exactly the F14a render change, superseding R64-03 for Phase 66. `tests/test_v62_closing_packet.py` fb40391dcc97 -> 3a339e823d27, diff cbc4ff0638c9; `tests/v62_closing_packet.py` 479519133329 -> 16fdc898e76e, diff c9c1094b3589 Options are agent-prepared."

**Options offered, in order:** `Permit (Recommended)`; `Refuse`.

**Selected (verbatim):** "Permit (Recommended)"

## R66-D13 -- tests/suite_shards.json durability

**Question (verbatim):** "R66-D13, research open question 4 (#13 durability under F13a): every test node added in Phases 67-69 re-reds #13 unless that phase re-records the counts. Options are agent-prepared. How should later phases treat it?"

**Options offered, in order:** `Standing re-record rule (Recommended)`; `Ask again per phase`.

**Selected (verbatim):** "Standing re-record rule (Recommended)"

## Not asked

- R66-P05 -- tests/test_demo1a_certification_gate_record.py: not asked; no selected fix edits it.

## Unanswered

- none
