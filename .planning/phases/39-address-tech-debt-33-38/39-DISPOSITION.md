# Phase 39 disposition record: the 43 audit items of v5.0

This record gives every item of the v5.0 milestone audit's `tech_debt` list exactly one home. It
supersedes statements in shipped Phase 33 to 38 records (section "Superseding statements") and
edits none of them. Where a developer ruling is cited, the quoted line is copied from the committed
blob named in "Cited rulings"; nothing is cited from memory or from a relayed summary except where
a row says it is a relayed copy.

- Audit: `.planning/v5.0-MILESTONE-AUDIT.md`, committed unchanged at
  `a5fa4d30c6877956920c68ae233140cc9f13a18e` (plan 39-01).
- Base commit of the audit's own measurements: `87b5711700d9c5446c81c4686210d3860d4d17b8`.
- No row in this record is an acceptance. A row reads `closed` when a named test in the tree
  closes it, `ruled` when a quoted line in a committed record covers it, and `NOT YET RULED`
  otherwise. Anything the developer has not ruled on is put to the developer at the checkpoint of
  plan 39-10, and this record does not answer for the developer.
- Tally: 43 parents, 56 leaf rows, 11 closed, 12 ruled, 33 NOT YET RULED (29 routed to a
  checkpoint group, 4 to the close run).

## Row-ID map

| Parent | Audit group | Item digest | Leaves |
|--------|-------------|-------------|--------|
| TD33-01 | 33-governed-suite-runtime-sharded-full-suite | 73257487fc7af657 | TD33-01 |
| TD33-02 | 33-governed-suite-runtime-sharded-full-suite | dd22c8de555191ec | TD33-02 |
| TD33-03 | 33-governed-suite-runtime-sharded-full-suite | 9cd1931e623db9a4 | TD33-03 |
| TD33-04 | 33-governed-suite-runtime-sharded-full-suite | 4d7f6d5df80bb227 | TD33-04a TD33-04b |
| TD33-05 | 33-governed-suite-runtime-sharded-full-suite | 06e79d6e6fee23a0 | TD33-05 |
| TD33-06 | 33-governed-suite-runtime-sharded-full-suite | adb65503dc5cf258 | TD33-06 |
| TD34-01 | 34-per-control-evidence-design-w1-request-blocking-design-rulin | d221517537178d74 | TD34-01 |
| TD34-02 | 34-per-control-evidence-design-w1-request-blocking-design-rulin | 76024ee5e19d5db4 | TD34-02a TD34-02b |
| TD34-03 | 34-per-control-evidence-design-w1-request-blocking-design-rulin | 51af9a1d050e9107 | TD34-03 |
| TD35-01 | 35-acquisition-for-the-four-classes | 1b064242dc10b219 | TD35-01a TD35-01b |
| TD35-02 | 35-acquisition-for-the-four-classes | 63c0134e4ad3a715 | TD35-02 |
| TD35-03 | 35-acquisition-for-the-four-classes | 1e6b44bdb8461ea9 | TD35-03 |
| TD35-04 | 35-acquisition-for-the-four-classes | d79f41abc553d3d2 | TD35-04 |
| TD35-05 | 35-acquisition-for-the-four-classes | 4336f5f0bbb9d49c | TD35-05 |
| TD35-06 | 35-acquisition-for-the-four-classes | 97fb2b5c5cd41aff | TD35-06a TD35-06b TD35-06c |
| TD36-01 | 36-collectors-evaluators-21-controls | 776d1a1736ddff82 | TD36-01 |
| TD36-02 | 36-collectors-evaluators-21-controls | d49c4abfa8d62326 | TD36-02 |
| TD36-03 | 36-collectors-evaluators-21-controls | 999102cb668ba712 | TD36-03 |
| TD36-04 | 36-collectors-evaluators-21-controls | 155a3c524f3565f5 | TD36-04 |
| TD37-01 | 37-fixture-end-to-end-package | 1e9ffcb11bdb1014 | TD37-01 |
| TD37-02 | 37-fixture-end-to-end-package | 17fc229060bf6162 | TD37-02 |
| TD37-03 | 37-fixture-end-to-end-package | 460a36715d2afaca | TD37-03 |
| TD37-04 | 37-fixture-end-to-end-package | 7c5b01f0539b97b1 | TD37-04 |
| TD37-05 | 37-fixture-end-to-end-package | a8341a2505aaae4e | TD37-05 |
| TD37-06 | 37-fixture-end-to-end-package | 2250468c1d1b38f9 | TD37-06 |
| TD37-07 | 37-fixture-end-to-end-package | 27261679d8ce5ad7 | TD37-07a TD37-07b |
| TD37-08 | 37-fixture-end-to-end-package | 9a10b534285e01f4 | TD37-08 |
| TD37-09 | 37-fixture-end-to-end-package | a540984c84169fdd | TD37-09 |
| TD37-10 | 37-fixture-end-to-end-package | d7beda207344cd34 | TD37-10 |
| TD38-01 | 38-closing-gate-run-request-blocking-ruling | ad5ee40c266130e1 | TD38-01a TD38-01b |
| TD38-02 | 38-closing-gate-run-request-blocking-ruling | fc2d1adef7b5908a | TD38-02 |
| TD38-03 | 38-closing-gate-run-request-blocking-ruling | ed3aa12d38d5c884 | TD38-03 |
| TD38-04 | 38-closing-gate-run-request-blocking-ruling | cb622a8d8e8836db | TD38-04 |
| TD38-05 | 38-closing-gate-run-request-blocking-ruling | 8a4a8cd18c80a25d | TD38-05a TD38-05b |
| TD38-06 | 38-closing-gate-run-request-blocking-ruling | afe358d8a267fb30 | TD38-06a TD38-06b |
| TD38-07 | 38-closing-gate-run-request-blocking-ruling | 61c37836d7b9dfc8 | TD38-07a TD38-07b |
| TD38-08 | 38-closing-gate-run-request-blocking-ruling | 4b29f2f0efe571c6 | TD38-08 |
| TD38-09 | 38-closing-gate-run-request-blocking-ruling | fbfc69638b759085 | TD38-09 |
| TD38-10 | 38-closing-gate-run-request-blocking-ruling | 2dd43e0afbb3ccb7 | TD38-10 |
| TDMS-01 | milestone | 9b40e1f3664e0594 | TDMS-01a TDMS-01b TDMS-01c |
| TDMS-02 | milestone | d790e7f48a19433b | TDMS-02 |
| TDMS-03 | milestone | 8ff11a004f4ef04d | TDMS-03 |
| TDMS-04 | milestone | d238f85bce2118a4 | TDMS-04a TDMS-04b |

## Dispositions

| Row | Item | State | Route | Evidence |
|-----|------|-------|-------|----------|
| TD33-01 | G1 (worse): the manifest's recorded counts and seconds are stale | closed | check | Measured by the Phase 39 close run at d0667e2278268d5721d66490372c3da5a63e0a42 on 2026-10-13 and recorded in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (plan 39-12), built by code from the run's three output files. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures`. The manifest's recorded figures stay the Phase 33 snapshot (D39-12). |
| TD33-02 | G1: the under-3600 s ceiling test reads recorded seconds only | closed | check | Measured by the Phase 39 close run at d0667e2278268d5721d66490372c3da5a63e0a42 on 2026-10-13 and recorded in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (plan 39-12), built by code from the run's three output files. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_every_measured_shard_is_inside_the_two_hour_limit` and `tests/test_demo3_debt_suite_measurement.py::test_shards_over_the_resharding_threshold_are_reported_not_failed`. The existing test `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` is not edited and still judges the Phase 33 recorded figures only (D39-14). All three shards measured at d0667e2278268d5721d66490372c3da5a63e0a42 are over the 3600 s re-sharding threshold (5959.28 s, 5070.82 s, 5269.63 s) and under the 7200 s limit; the record reports this and no test fails on it. Re-sharding stays a developer decision (row TD33-03). |
| TD33-03 | The re-sharding decision | ruled | citation:C01 | The cited line records the option selected at GATE-02 for CARRIED_RESHARD. Re-sharding is Deferred (Phase 39 CONTEXT, out of scope). |
| TD33-04a | I2: the 13 untracked manifest files are pinned | closed | check | The set was measured at the commit that holds the pin test, by listing the manifest's files against the tracked tree; it is not a figure of the close run, and `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` holds no untracked-file field. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`, with the control `tests/test_demo3_debt_suite_measurement.py::test_a_planted_tracked_or_extra_file_moves_the_untracked_set`. The 13 Wave 2D files are pinned and stay untracked (D39-15). |
| TD33-04b | I2: a clean checkout fails the partition test | ruled | checkpoint:G1 | D39-15 words the clean-checkout failure as a limit to be accepted. Whether it is accepted is the checkpoint's question; this record does not answer it. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G1, line `**Option selected (verbatim):** "Accept"`. |
| TD33-05 | SUITE-03's baseline has no executable link to today's suite | ruled | checkpoint:G1 | D39-16, as a statement: the unsharded baseline is a Phase 33 snapshot (4995 collected) and later closes compare shard runs with the known-failure ids only. No unsharded run is made in Phase 39. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G1, line `**Option selected (verbatim):** "Accept"`. |
| TD33-06 | CR-33-01..06 (Warnings), IN-01, IN-02 (Info) | ruled | checkpoint:G1 | `33-REVIEW-DISPOSITION.md` states a standing ruling in the orchestrator's words ("Standing ruling (2026-09-17, extended to Phase 33 on 2026-10-04)"). No developer quote naming these ids was found, and no numbered decision covers the Warnings. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G1, line `**Option selected (verbatim):** "Accept"`. |
| TD34-01 | The "quick < 60 s" latency box in 34-VALIDATION.md is unticked | NOT YET RULED | checkpoint:G2 | Statement S3 below. The box is at `34-VALIDATION.md` ("Feedback latency < 60s"). After the checkpoint: still NOT YET RULED. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G2, line `**Option selected (verbatim):** "Not ruling now"`. |
| TD34-02a | G6: the ruling record is compared with the fork vocabulary | closed | check | `tests/test_demo3_design_ruling_record.py::test_ruling_input_follows_the_label_map_and_never_maps_free_text`, `tests/test_demo3_design_ruling_record.py::test_the_ruling_input_is_admitted_by_derive`, `tests/test_demo3_design_ruling_record.py::test_the_ruling_schema_is_closed_and_tightly_constrained` (already in the tree; confirmed present by name in this plan). |
| TD34-02b | G6: the evaluator side was not re-read | ruled | checkpoint:G5 | Planner grep, not a ruling: in `src`, `ADMITTED_VALUES` is referenced only by `demo3_support_derivation.py`. Whether the evaluators spell fork values as literals was not determined. No numbered decision covers this. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD34-03 | CR34-01..07 (Warnings), CR34-08..13 (Info) | ruled | citation:C10 | `34-REVIEW-DISPOSITION.md` at the cited commit holds the quoted line. |
| TD35-01a | 35-UAT.md was untracked | closed | check | Committed byte-unchanged in plan 39-01 (D39-23), blob `4d513112819fcb21d9eebad0811b31c69cd61e1c`; `tests/test_demo3_debt_pins.py::test_the_uat_record_is_tracked_and_unchanged`. |
| TD35-01b | The UAT was not performed, 6 of 6 pending | ruled | checkpoint:G3 | The UAT was not performed. No agent marked a test passed. Committing the file did not perform it. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G3, line `**Option selected (verbatim):** "Accept"`. |
| TD35-02 | The CTRL-052 authority disagreement is proven only by planted facts | ruled | checkpoint:G4 | D39-11. Source records: the audit's Phase 35 item 2, and `35-CONTEXT.md` and `35-RESEARCH.md` (found by text search for CTRL-052); routed to the checkpoint, not re-triaged. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD35-03 | The four supplied artifacts (030, 052, 062, 075) are synthetic | ruled | checkpoint:G3 | Cannot be closed on fixtures. No numbered decision covers it. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G3, line `**Option selected (verbatim):** "Accept"`. |
| TD35-04 | I4: the acquisition schema is not applied to the entry's output | closed | check | `tests/test_demo3_debt_seam_and_schema.py::test_the_entry_acquisition_output_is_valid_under_its_schema`, `tests/test_demo3_debt_seam_and_schema.py::test_an_undeclared_key_in_the_entry_acquisition_output_is_refused` (plan 39-02). |
| TD35-05 | F10: supplied classes' provenance and disclosure fields never reach the Phase 37 document | ruled | checkpoint:G4 | D39-11. Source records: the audit's Phase 35 item 5, and `38-CONTEXT.md` and `38-RESEARCH.md` (found by text search for F10); routed to the checkpoint, not re-triaged. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD35-06a | CR35R2-I1, I3, I4 | ruled | citation:C11,C12 | R35-G4 in `35-GAP-RULINGS.md`: the selected option's text says the Info items (I1-I4) are recorded as debt. Note: the audit string omits CR35R2-I2; see Limits and residuals. |
| TD35-06b | CR35R3-I1..I5 | ruled | citation:C13,C14 | R35-G6 in `35-GAP-RULINGS.md`: the selected option's text says I1-I5 are recorded as debt. |
| TD35-06c | CR35-13..17, CR35V-I1, CR35V-I2 | ruled | checkpoint:G4 | No ruling question naming these ids was found. R35-G1's scope paragraph says it does not cover CR35-13..17, and the "recorded debt" sentence for them under R35-G4 is the orchestrator's. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD36-01 | G4: TEST_ONLY_TOPS names none of the Phase 37 or 38 tests-side modules | closed | check | `tests/test_demo3_debt_seam_and_schema.py::test_every_tests_side_demo3_module_is_in_the_banned_set`, `tests/test_demo3_debt_seam_and_schema.py::test_no_src_closure_reaches_any_tests_side_demo3_module` (plan 39-02, helper `side_demo3_stems`). The check enforces a derived set; the hand-kept `TEST_ONLY_TOPS` literal was not edited. |
| TD36-02 | Real reply shapes for 079 and 013 are unverified | ruled | checkpoint:G3 | Cannot be closed on fixtures. No numbered decision covers it. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G3, line `**Option selected (verbatim):** "Accept"`. |
| TD36-03 | T-36-182; PG-IN-01..06, PG2-IN-01..08, PG3-IN-01..03, CR36-I1..I4 | ruled | checkpoint:G4 | D39-11 for the Info ids, routed and not re-triaged. T-36-182 rests on an orchestrator note, not a developer quote. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD36-04 | 36-VERIFICATION.md carries no fingerprint | NOT YET RULED | checkpoint:G2 | Statement S2 below. After the checkpoint: still NOT YET RULED. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G2, line `**Option selected (verbatim):** "Not ruling now"`. |
| TD37-01 | G2 / CR37-W2: the entry never reads the acquisition run state | ruled | citation:C04 | D39-09: no `src` change and no parity test. The cited line is the CARRIED_WARNINGS answer, which named CR37-W2. |
| TD37-02 | G5: the certified git reader has no replace-ref guard | closed | check | `tests/test_demo3_debt_reader_callers.py::test_every_reader_caller_binds_its_blob_digest`, `tests/test_demo3_debt_reader_callers.py::test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them` (plan 39-04). The reader is not edited, and the no-replace branch is impossible without a ruled edit. Four callers are RECORDS_ONLY per `39-04-SUMMARY.md`: each records a digest and compares none with a pin, so each is not bound: `tests/demo3_criteria_builder.py::blob_bytes_at`, `tests/demo3_ruling_builder.py::blob_bytes_at`, `tests/demo3_run_request_ruling_builder.py::blob_bytes_at`, `tests/demo3_field_measurement.py::ems_documents_at_pin`. |
| TD37-03 | G7 / CR37-W3: slot ids admitted case-insensitively, collector matches exactly | ruled | citation:C04 | D39-09. The cited line is the CARRIED_WARNINGS answer, which named CR37-W3. |
| TD37-04 | F12 (Info): COMPARISON_NOT_COMPARABLE in the fail-code vocabulary | ruled | checkpoint:G4 | D39-11. Source records: `38-CONTEXT.md` and `38-RESEARCH.md` (found by text search for F12); routed and not re-triaged. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD37-05 | CR37G-W1: entry and launcher are Windows-only | ruled | citation:C06 | E4 in `37-EXECUTION-RULINGS.md`. The source says the statement was typed free text in the main session and was not an AskUserQuestion answer. |
| TD37-06 | CR37G-W2: the zero-index test has no observed failing run | ruled | checkpoint:G4 | D39-11. Source records: `37-EXECUTION-RULINGS.md` E4 and `37-RED-OBSERVATIONS.md` (phase close entry); routed and not re-triaged. E4 (C06) covers closing W2 as one additive test; whether its failing run was observed is not settled by this record. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD37-07a | CR37-W1, W4, W5, W6 | ruled | citation:C04 | Named in the CARRIED_WARNINGS question. CR37-W7 is closed by 38-01. |
| TD37-07b | CR37-I1..I10, CR37G-I1..I4 | ruled | checkpoint:G4 | D39-11, routed and not re-triaged. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD37-08 | A not-local output is refused with the misnamed code OUTPUT_UNDER_PROTECTED_TREE | ruled | citation:C02 | The cited line is the CARRIED_CODE answer. |
| TD37-09 | 37-SECURITY: the network-loopback flag, T-37-90 | closed | check | `tests/test_demo3_debt_security_rows.py::test_the_loopback_legs_address_only_loopback_hosts`, `tests/test_demo3_debt_security_rows.py::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` (plan 39-04). Superseding rows T-39-22 and T-39-23 are in `39-04-PLAN.md`. The loopback check reads share-path literals as well, by an orchestrator decision on a plan defect (see Differences). |
| TD37-10 | Seven 37-04 refusal codes shown load-bearing only by in-memory disarm legs | ruled | checkpoint:G5 | Orchestrator note only; no developer quote. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-01a | CR38R3-W1: the builder's on-disk comparison and the header digests | closed | check | `tests/test_demo3_debt_checkout_independence.py::test_the_on_disk_checkpoint_comparison_is_checkout_independent`, `tests/test_demo3_debt_checkout_independence.py::test_the_skeleton_header_digests_are_checkout_independent` (plan 39-05; two tests-side builders edited, commits c386f59ed9 RED and 134b76489e GREEN). |
| TD38-01b | CR38R3-W1: what remains checkout-dependent | ruled | checkpoint:G5 | `39-05-SUMMARY.md` names two tests in `tests/test_demo3_run_request_ruling_record.py`, three assertions in all: `test_run_request_record_binds_to_the_ruling_commit` (the blob digest against the working-tree checkpoint digest, and its `b"\r" not in raw` assertion) and `test_the_record_is_judged_against_the_checkpoint_at_head` (working-tree equality). Changing them is a developer stop. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-02 | CR38-W3: the network-import check is a ten-head denylist | closed | check | `tests/test_demo3_debt_closure_allowlist.py::test_the_phase_38_builders_import_closure_is_allowlisted` (plan 39-03, ten planted forms). Superseding rows T-39-10..16 are in `39-03-PLAN.md`. Limit: third-party package internals are not walked. |
| TD38-03 | CLAUDE.md's Scope amendment is cited by name with no digest | closed | check | `tests/test_demo3_debt_pins.py::test_the_cited_scope_amendment_section_is_pinned` (plan 39-06). |
| TD38-04 | CR38R3-W3: the authorizes-nothing test will go red at adoption | closed | check | `tests/test_demo3_debt_records.py::test_the_handoff_names_the_authorizes_nothing_test` (created in plan 39-08; not yet in the tree when this record is written). The check proves the hand-off `39-HANDOFF-CR38R3-W3.md` exists and names the test. The red at the next milestone's opening is still expected. |
| TD38-05a | CR38R3-W2: the three named history conditions | closed | check | `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing`, `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` (already in the tree since `8e4ff75af8`; D39-03 adds nothing). |
| TD38-05b | CR38R3-W2: four error-path limbs with no control | ruled | checkpoint:G5 | The four messages listed in `39-RESEARCH.md` Q2 (ancestry cannot be read, the ruling commit's changes cannot be read, the packet commit is not the ruling commit's parent or ancestor, the packet commit cannot be placed). Outside D39-03's three conditions. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-06a | CR38-W2, CR38-W6 | ruled | checkpoint:G5 | Orchestrator note only. The audit string's third id, CR38-W8, is not asked here: it is decision 4 of the seven in row TDMS-04b (group G6) and is asked once, there. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-06b | The Info items of 38-REVIEW.md, R2, R3 | ruled | checkpoint:G4 | D39-11, routed and not re-triaged. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G4, line `**Option selected (verbatim):** "Accept"`. |
| TD38-07a | In-memory legs substituted for on-disk disarm legs | ruled | citation:C07,C08 | The words are cited from a relayed copy: C07 is the orchestrator's disclosure in `38-VERIFICATION.md`, and C08 is the earliest commit holding the words in `STATE.md`. The developer's own message is in no committed file. |
| TD38-07b | CR38-W6: several in-memory legs blind a whole predicate | ruled | checkpoint:G5 | Orchestrator note only; `38-VERIFICATION.md` disclosure 1 says CR38-W6 is not closed. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-08 | 38-10 runs a binding test before the ruling commit exists | ruled | checkpoint:G5 | The developer's selection "Commit, then re-run (Recommended)" (`38-VERIFICATION.md` disclosure 5) covered that one pre-commit failure, not the step-order defect. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-09 | RED-evidence gaps | ruled | checkpoint:G5 | Orchestrator note only (`38-VERIFICATION.md` disclosure 6). After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G5, line `**Option selected (verbatim):** "Accept"`. |
| TD38-10 | 38-VERIFICATION.md disclosure 8 is out of date | NOT YET RULED | checkpoint:G2 | Statement S1 below. After the checkpoint: still NOT YET RULED. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G2, line `**Option selected (verbatim):** "Not ruling now"`. |
| TDMS-01a | The two S13 DEMO-0 timeouts | ruled | citation:C09 | The cited line is in `34-SUITE-RUN.md`. R35-G5 of `35-GAP-RULINGS.md` is not cited for this. |
| TDMS-01b | The nine long-known failures | ruled | checkpoint:G7 | No developer quote naming the nine was found. They are the nine entries of `KNOWN_FAILED_IDS` in `scripts/suite_shard_tools.py`, read there at the ids below. `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`, `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`, `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`, `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`, `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`, `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`, `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G7, line `**Option selected (verbatim):** "Accept"`. |
| TDMS-01c | The suite has not been re-run since 8e4ff75af8 | closed | check | Measured by the Phase 39 close run at d0667e2278268d5721d66490372c3da5a63e0a42 on 2026-10-13 and recorded in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (plan 39-12), built by code from the run's three output files. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_the_run_failures_are_only_the_known_ids` and `tests/test_demo3_debt_suite_measurement.py::test_the_measured_run_commit_is_in_history`. The run collected 7141: 11 failed, 7129 passed, 1 skipped, and the failed ids are the eleven known ids. |
| TDMS-02 | STATE.md is stale | NOT YET RULED | checkpoint:G2 | The audit records STATE.md as stale about Phase 38. STATE.md is the orchestrator's hand-written tracking file, not a shipped record, and no check in this phase reads it. This is the audit's statement, not a verified fact. After the checkpoint: still NOT YET RULED. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G2, line `**Option selected (verbatim):** "Not ruling now"`. |
| TDMS-03 | SUMMARY frontmatter is inconsistent | NOT YET RULED | checkpoint:G2 | Statement S4 below. After the checkpoint: still NOT YET RULED. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G2, line `**Option selected (verbatim):** "Not ruling now"`. |
| TDMS-04a | The four Phase 37 orchestrator decisions | ruled | citation:C02,C03,C04,C05 | Each was asked at GATE-02 as CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS and CARRIED_REPAIR. |
| TDMS-04b | The seven Phase 38 orchestrator decisions | ruled | checkpoint:G6 | D39-21. The seven are `38-VERIFICATION.md` disclosure 4: (1) the 38-01 writer-halt test corrected to plant the stop alone, (2) the OWNER option description reworded off an authorizing term, (3) the packet lists the carried Warnings by id only, (4) CR38-W8 left unfixed because a fix would force a change to an existing assertion, (5) free-text choices given under Other rather than as labels, (6) List B shown in three labelled groups as an interpretation of D38-10, (7) the CARRIED_WARNINGS question names seven Warnings because 38-01 closes CR37-W7. After the checkpoint: ruled. Source: `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` at ac4940634d5f80a7b71095f336d69a8ca6329503, block G6, line `**Option selected (verbatim):** "Accept"`. |

## Cited rulings

GATE-02 is `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md`
at `d667f67bdae58ed821e0758f7c6423d7d730e7a7`. It is quoted here and is not re-ruled or restated.

| Cite | Rows | File | Commit | Anchor | Quote |
|------|------|------|--------|--------|-------|
| C01 | TD33-03 | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` | d667f67bdae58ed821e0758f7c6423d7d730e7a7 | `## CARRIED_RESHARD` | `**Option selected (verbatim):** "Let stand"` |
| C02 | TD37-08 TDMS-04a | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` | d667f67bdae58ed821e0758f7c6423d7d730e7a7 | `## CARRIED_CODE` | `**Option selected (verbatim):** "Let stand"` |
| C03 | TDMS-04a | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` | d667f67bdae58ed821e0758f7c6423d7d730e7a7 | `## CARRIED_CRLF` | `**Option selected (verbatim):** "Let stand"` |
| C04 | TD37-01 TD37-03 TD37-07a TDMS-04a | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` | d667f67bdae58ed821e0758f7c6423d7d730e7a7 | `## CARRIED_WARNINGS` | `**Option selected (verbatim):** "Let stand"` |
| C05 | TDMS-04a | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` | d667f67bdae58ed821e0758f7c6423d7d730e7a7 | `## CARRIED_REPAIR` | `**Option selected (verbatim):** "Let stand"` |
| C06 | TD37-05 | `.planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md` | abbba1edb9d362cd4294aa9f3a1482bf46df5ea6 | `## E4` | `"fix W2 now, carry W1 as Windows-only"` |
| C07 | TD38-07a | `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-VERIFICATION.md` | 0904fcc2e723693d9421ad39a128f0e043e2658b | - | `"leave it as is, keep going"` |
| C08 | TD38-07a | `.planning/STATE.md` | 565dd1c750a6e01cd3d2d1096b522492d717193d | - | `'leave it as is, keep going'` |
| C09 | TDMS-01a | `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-SUITE-RUN.md` | f7ceef3b583f8c3f61738beebc84a84677c5a053 | - | `"Record and continue (Recommended)"` |
| C10 | TD34-03 | `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-DISPOSITION.md` | f7ceef3b583f8c3f61738beebc84a84677c5a053 | - | `"ok, carry them as debt and finish"` |
| C11 | TD35-06a | `.planning/phases/35-acquisition-for-the-four-classes/35-GAP-RULINGS.md` | d945bebbca50f70bfd93320402d1e88cccbdc609 | `## R35-G4` | `**"Gap-close all 4 Warnings (Recommended)"**` |
| C12 | TD35-06a | `.planning/phases/35-acquisition-for-the-four-classes/35-GAP-RULINGS.md` | d945bebbca50f70bfd93320402d1e88cccbdc609 | `## R35-G4` | `The Info items (I1-I4) are recorded as` |
| C13 | TD35-06b | `.planning/phases/35-acquisition-for-the-four-classes/35-GAP-RULINGS.md` | ba9ebed0fda174f9bf947bd9363d2a7648039e9b | `## R35-G6` | `**"Gap-close W1-W3 (Recommended)"**` |
| C14 | TD35-06b | `.planning/phases/35-acquisition-for-the-four-classes/35-GAP-RULINGS.md` | ba9ebed0fda174f9bf947bd9363d2a7648039e9b | `## R35-G6` | `I1-I5 recorded as debt` |

## Superseding statements

S1. Supersedes `38-VERIFICATION.md`, section Disclosures, item 8 ("`38-VALIDATION.md` is still
`status: draft` ... No `38-SECURITY.md` exists yet"). Current truth: `38-SECURITY.md` exists in
the Phase 38 directory, and `38-VALIDATION.md` carries `status: validated` and
`nyquist_compliant: true` in its frontmatter (both read at HEAD in this plan). The audit
(`a5fa4d30c6`) states the same.

S2. Supersedes the implied reading of `36-VERIFICATION.md` frontmatter line 8, which reads
`fingerprint: omitted` followed by the reason. Current truth: no fingerprint exists for that
record, none is recomputed by hand here, and the record is not edited.

S3. Supersedes the unticked box in `34-VALIDATION.md` ("Feedback latency < 60s"). Current truth:
the box is correctly unticked. By the audit's figure the eight Phase 34 files take about 650 s;
that figure is the audit's and was not re-measured in this plan.

S4. Supersedes the audit's wording that "most plans use `requirements:`" for the SUMMARY
frontmatter of Phases 33 to 38. Re-measured at HEAD by script over
`.planning/phases/3[3-8]-*/*-SUMMARY.md`: 63 SUMMARY files; 33 carry a `requirements:` key, 13 carry a `requirements-completed:` key, 17 carry neither key, and 2 carry an empty list (`37-10-SUMMARY.md` and `38-10-SUMMARY.md`). These match the figures registered before this record was written. The record does not edit any SUMMARY file.

## Differences from the decisions as worded

Each item is an orchestrator or planner reading. The developer has not ruled on any of them.

- D39-07 (orchestrator reading): the no-replace branch of the certified reader cannot be reached
  without an edit to the certified reader, so the additive guard is a digest binding at the
  callers, not a change to the reader.
- D39-05 (planner reading): the fix covers the builder's on-disk comparison and the skeleton
  header digests, and leaves the assertions named in row TD38-01b (two tests, three assertions).
  The plan text for this record counts three existing assertions; `39-05-SUMMARY.md` lists two
  tests.
- D39-19 (planner reading): the "11 known failures" quote covers the two S13 DEMO-0 timeouts
  only; the nine long-known failures have no located developer quote (row TDMS-01b).
- "leave it as is, keep going" is cited from a relayed copy (row TD38-07a). The developer's own
  message is in no committed file. The developer listed this item among the already-ruled ones in
  D39-19 and can correct the row at the checkpoint.
- ROADMAP criterion 1's manifest clause is checked on parsed figures (plan 39-12), not by a
  literal string.
- D39-03 (planner reading): the three named conditions were already closed by tests in the tree;
  no new test is written, and four error-path limbs remain (row TD38-05b).
- D39-01 (planner reading): the check enforces a derived set and does not edit the hand-kept
  `TEST_ONLY_TOPS` literal (row TD36-01).
- CR35-13..17, CR35V-I1 and CR35V-I2 have no located ruling question (row TD35-06c).
- The loopback check of plan 39-04 was widened to read share-path literals. That was an
  orchestrator decision on a plan defect, not a developer ruling (`39-04-SUMMARY.md`, section
  "Orchestrator decision on a plan defect"); the sixth host site of `39-RESEARCH.md` Q7 is spelled
  inside a share-path literal.
- `ruled_row_problems` and `consistency_problems` (plans 39-09 and 39-11) tie a `ruled`
  checkpoint row to the commit that holds the answer. That is a consistency check between this
  disposition record and the ruling, not the packet K/R binding that D39-17 excludes.

## Limits and residuals

- The certified reader itself still applies replace refs. The guard is a digest binding at each
  caller (row TD37-02), not a change to the reader.
- Four callers are RECORDS_ONLY, from `39-04-SUMMARY.md`: a digest is recorded and nothing is bound.
  They are `tests/demo3_criteria_builder.py::blob_bytes_at`,
  `tests/demo3_ruling_builder.py::blob_bytes_at`,
  `tests/demo3_run_request_ruling_builder.py::blob_bytes_at` and
  `tests/demo3_field_measurement.py::ems_documents_at_pin`.
- Third-party package internals are not walked by the closure allowlist (row TD38-02).
- Cross-file consumers of read helpers are outside the caller table of plan 39-04.
- Ids found in source but absent from the audit string: CR35R2-I2 is recorded as "debt, not
  claimed" in `35-08-SUMMARY.md`, and R35-G4 names the Info items I1-I4 as debt. CR35R4-I1..I4 are
  named as recorded debt in `35-12-PLAN.md` and in the scope-boundary line of R35-G8 in
  `35-GAP-RULINGS.md`. This record cites no quote for them and leaves them outside the 43 items.
- CR37-W8 is named by the CARRIED_WARNINGS question (citation C04) but is not in the audit's item
  string; this record does not add a row for it.
- The existing ceiling test judges the Phase 33 recorded figures only (row TD33-02).
- The unsharded baseline (unsharded_collected 4995) is a Phase 33 snapshot; later closes compare
  shard runs with the known-failure ids only (row TD33-05).
- Nothing in this plan ran a test process. Every test name above was confirmed present in the
  tree by a text search for its definition, and none was executed.
- The row TD38-04 test does not exist until plan 39-08.

## Carried forward (NOT YET RULED)

These leaf rows still read NOT YET RULED after plan 39-11, by id with their routes. A row that reads NOT YET RULED is carried by name and is not accepted by this record. This section holds list items and prose only.

- TD34-01: route checkpoint:G2; the record at ac4940634d5f80a7b71095f336d69a8ca6329503 holds "Not ruling now" for block G2.
- TD36-04: route checkpoint:G2; the record at ac4940634d5f80a7b71095f336d69a8ca6329503 holds "Not ruling now" for block G2.
- TD38-10: route checkpoint:G2; the record at ac4940634d5f80a7b71095f336d69a8ca6329503 holds "Not ruling now" for block G2.
- TDMS-02: route checkpoint:G2; the record at ac4940634d5f80a7b71095f336d69a8ca6329503 holds "Not ruling now" for block G2.
- TDMS-03: route checkpoint:G2; the record at ac4940634d5f80a7b71095f336d69a8ca6329503 holds "Not ruling now" for block G2.

A row the developer pulls out for a fix is handled by a gap plan that plan 39-11 does not write (D39-20).

Tally after plan 39-11: 11 closed, 36 ruled, 9 NOT YET RULED (5 routed to a checkpoint group, 4 to the close run). The tally in the preamble is the plan 39-07 figure and is not edited.
Tally after plan 39-12: 15 closed, 36 ruled, 5 NOT YET RULED (5 routed to a checkpoint group, 0 to the close run).
