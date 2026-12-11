# Phase 83 disposition sitting -- developer rulings (D83-01, D83-02)

The orchestrator asks every question in the main session through its own AskUserQuestion, at most four per call,
multiSelect false, with no subagent between question and answer. "(Recommended)" marks the recommendation written in
the sitting packet (`83-SITTING-PACKET.md`, committed at C83-K fcf2da3ac234a877843850c8403266fcbe5229d3); it is never a
ruling. Each question's options are those of its packet entry, in order. A partial ruling closes only the items its
questions named. The section B id list is the one frozen in the packet and is not changed by this record (D83-06).

## R83-01 -- CR81-WR-01 (header "CR81-WR-01")

**Packet row:** P83-01

**Question as asked:** Phase 83 sitting, P83-01 CR81-WR-01: probe at HEAD: `_loads(b"[" * 200000)` raises RecursionError, not ReadModelRefused; `_loads` (demo5_read_model.py:163) catches ValueError only. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_deeply_nested_run_record_is_refused_unreadable` in tests/test_demo5_read_model.py, RED first; `_loads` catches (ValueError, RecursionError) and refuses with READ_RECORDS_UNREADABLE. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-02 -- CR81-WR-02 (header "CR81-WR-02")

**Packet row:** P83-02

**Question as asked:** Phase 83 sitting, P83-02 CR81-WR-02: demo5_read_model.py:485 still parses the packaged schema through `_loads`, so a corrupt installed schema is refused as an unreadable run record. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record` in tests/test_demo5_read_model.py, RED first; the schema is loaded with plain `json.loads`, as at BASE, or given its own code. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-03 -- CR81-WR-03 (header "CR81-WR-03")

**Packet row:** P83-03

**Question as asked:** Phase 83 sitting, P83-03 CR81-WR-03: the load-bearing leg at test_demo5_read_model.py:1557 disarms the rule with only the repeat plant, which the schema's uniqueItems also refuses. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch` in tests/test_demo5_read_model.py, RED first; the leg also runs over a branch with no downstream net and asserts on the recorder. Test-only."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-04 -- CR81-WR-04 (header "CR81-WR-04")

**Packet row:** P83-04

**Question as asked:** Phase 83 sitting, P83-04 CR81-WR-04: the CR77-WR-04 leg exercises the test-local `_claim_form_parity` at test_demo5_citations.py:195, not the parity gate's own inline equality. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The gate's inline equality still holds; the fix edits a test under the CR77-WR-04 byte-unchanged rule and needs that rule lifted by a ruling first (81-REVIEW.md:144)."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_claim_form_gate_and_its_leg_share_one_predicate` in tests/test_demo5_citations.py, RED first; `test_the_claim_form_is_demo0_reports` asserts `_claim_form_parity()` in place of its inline equality."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-05 -- CR81-WR-05 (header "CR81-WR-05")

**Packet row:** P83-05

**Question as asked:** Phase 83 sitting, P83-05 CR81-WR-05: the posix-root pattern at demo5_report_support.py:216 still misses Unicode, colon-prefixed and tilde absolute-path forms (not a regression). Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_posix_root_pattern_catches_unicode_colon_and_tilde_paths` in tests/test_demo5_report_hygiene.py, RED first; the pattern spares only URL schemes, requires one path character and adds a home-tilde class. D81-05 binds it: the three R81-P3 nodes and the pin re-run."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-06 -- CR81-IN-01 (header "CR81-IN-01")

**Packet row:** P83-06

**Question as asked:** Phase 83 sitting, P83-06 CR81-IN-01: demo5_labels.py:436 binds the retained index digest through `fixture_corpus_sha256` of the parsed manifest, not the sha256 of its stored bytes. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_retained_index_digest_is_bound_on_stored_bytes` in tests/test_demo5_labels.py, RED first; `build_results` binds on the sha256 of the stored manifest bytes. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-07 -- CR81-IN-02 (header "CR81-IN-02")

**Packet row:** P83-07

**Question as asked:** Phase 83 sitting, P83-07 CR81-IN-02: the retained pair's parsed shapes are never checked (`_supplied_kinds`, demo5_labels.py:286), and the GI-01 disclosure does not say so. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_malformed_retained_pair_is_refused_with_a_code` in tests/test_demo5_read_model.py, RED first; the retained pair's shapes are checked and refused with a code, or the disclosure names them. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-08 -- CR81-IN-03 (header "CR81-IN-03")

**Packet row:** P83-08

**Question as asked:** Phase 83 sitting, P83-08 CR81-IN-03: the docstring at demo5_read_model.py:39 still says R043 "still refuses a code its pattern rejects", though the read model refuses it first. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_read_model_docstring_states_r043_codes_are_refused_first` in tests/test_demo5_read_model.py, RED first; line 39 is reworded to say the read model refuses such codes first (GI-02, R81-E1). It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-09 -- CR81-IN-04 (header "CR81-IN-04")

**Packet row:** P83-09

**Question as asked:** Phase 83 sitting, P83-09 CR81-IN-04: the posix-root pattern at demo5_report_support.py:216 flags HTML closing tags, links and query strings such as `</details>` as posix roots. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_posix_root_pattern_spares_html_links_and_queries` in tests/test_demo5_report_hygiene.py, RED first; the pattern also spares `<`, `(`, `]` and `=` context. D81-05 binds it: the three R81-P3 nodes and the pin re-run."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-10 -- CR81-IN-05 (header "CR81-IN-05")

**Packet row:** P83-10

**Question as asked:** Phase 83 sitting, P83-10 CR81-IN-05: `derivation_count_problems` (test_demo5_report.py:671) counts every digit run on a line, and the sha256 oracle counts only attribute calls. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_report_oracles_skip_ruling_ids_and_count_every_sha256_form` in tests/test_demo5_report.py, RED first; the oracle matches only number words or digits next to "names" and counts every sha256 call form."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-11 -- CR81-IN-06 (header "CR81-IN-06")

**Packet row:** P83-11

**Question as asked:** Phase 83 sitting, P83-11 CR81-IN-06: with the whole-id pattern at demo5_labels.py:143, label tokens such as `EMS-CTRL-0991` are no longer reported as malformed. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_partial_control_id_token_in_the_label_is_refused` in tests/test_demo5_labels.py, RED first; a separate check refuses any `EMS-CTRL-` token that is not a whole id. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-12 -- CR81-IN-07 (header "CR81-IN-07")

**Packet row:** P83-12

**Question as asked:** Phase 83 sitting, P83-12 CR81-IN-07: the GI-05 refusal detail at demo5_labels.py:370 interpolates an input-derived `evidence_record_id` into its message. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_origin_refusal_detail_carries_no_record_id` in tests/test_demo5_labels.py, RED first; the id is dropped from the refusal detail. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-13 -- CR82-WR-01 (header "CR82-WR-01")

**Packet row:** P83-13

**Question as asked:** Phase 83 sitting, P83-13 CR82-WR-01: `deliver` (demo5_real_render.py:393) failures and a file-valued --output-dir escape the exit set 0/2/3/4/5/6 with a path-bearing traceback. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; the D82-01 order is kept, and the write and the directory probe are contained."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-14 -- CR82-WR-02 (header "CR82-WR-02")

**Packet row:** P83-14

**Question as asked:** Phase 83 sitting, P83-14 CR82-WR-02: statements around the guarded detectors (`first.encode("utf-8")`, demo5_real_render.py:360) still raise uncaught for malformed results. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; the preamble moves into a guarded step, and the `check_counts` call itself is guarded."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-15 -- CR82-WR-03 (header "CR82-WR-03")

**Packet row:** P83-15

**Question as asked:** Phase 83 sitting, P83-15 CR82-WR-03: `runs.retained_run(base)` (test_demo5_real_render_driver.py:126) nests the fixture roots, so the main-level legs cannot tell the roots apart. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_each_root_alone_overlapping_is_refused_by_main` in tests/test_demo5_real_render_driver.py, RED first; a layout with sibling roots shows each root alone refused by `main`. Test-only."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-16 -- CR82-WR-04 (header "CR82-WR-04")

**Packet row:** P83-16

**Question as asked:** Phase 83 sitting, P83-16 CR82-WR-04: the `.partial` cleanup (demo5_real_render.py:406) and the errors-only refusal in `deliver` have no leg; `.partial` appears 0 times in the two test files. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_deliver_leaves_no_partial_on_failure` in tests/test_demo5_real_render_driver.py, RED first; the write is made to fail in memory, and no `.partial` file may remain. Test-only."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-17 -- CR82-WR-05 (header "CR82-WR-05")

**Packet row:** P83-17

**Question as asked:** Phase 83 sitting, P83-17 CR82-WR-05: `labels_retained_use_problems` (test_run_service_retained_gates.py:126) refuses eight things, but its plants prove four, one firing two rules. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_each_labels_retained_use_rule_fires_alone` in tests/test_run_service_retained_gates.py, RED first; one plant per rule, each firing that rule alone. Test-only."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-18 -- CR82-IN-01 (header "CR82-IN-01")

**Packet row:** P83-18

**Question as asked:** Phase 83 sitting, P83-18 CR82-IN-01: `_errored` (demo5_real_render.py:333) books a results, render or reverification failure as a `figures` hit. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_step_failure_is_booked_under_its_own_step` in tests/test_demo5_real_render_driver.py, RED first; `derived` is computed once before `check_counts`, and step failures are booked under their own step."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-19 -- CR82-IN-02 (header "CR82-IN-02")

**Packet row:** P83-19

**Question as asked:** Phase 83 sitting, P83-19 CR82-IN-02: the R72-07 rows at test_v67_run_package.py:644 say U+017F and U+0131 "fold as NTFS does", which the measured volume contradicts. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_r72_07_over_fold_rows_are_stated_as_conservative` in tests/test_v67_run_package.py, RED first; the rows are reworded as deliberate over-folds, refused conservatively."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-20 -- CR82-IN-03 (header "CR82-IN-03")

**Packet row:** P83-20

**Question as asked:** Phase 83 sitting, P83-20 CR82-IN-03: the real-tree untracked-bypass test asserts `untracked_fallback_bypasses() == []` (test_demo1a_profile_boundaries.py:1223) without a non-empty population. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_untracked_bypass_population_is_not_empty` in tests/test_demo1a_profile_boundaries.py, RED first; the population is asserted non-empty, as D82-06 permits."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-21 -- CR82-IN-04 (header "CR82-IN-04")

**Packet row:** P83-21

**Question as asked:** Phase 83 sitting, P83-21 CR82-IN-04: the T-82-07 guard (`_inside(tree, "_run_main")`, test_demo5_real_render_driver.py:467) exempts calls inside every function named `_run_main`. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_only_one_top_level_run_main_is_exempt` in tests/test_demo5_real_render_driver.py, RED first; only the single top-level `_run_main` is exempt, and exactly one must exist."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-22 -- CR82-IN-05 (header "CR82-IN-05")

**Packet row:** P83-22

**Question as asked:** Phase 83 sitting, P83-22 CR82-IN-05: `_draft_bytes` (test_v67_run_package.py:1106) turns every OSError from git into "draft absent". Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_draft_bytes_reports_a_git_failure_as_itself` in tests/test_v67_run_package.py, RED first; only the `cat-file` failure for a missing path reads as absent, with `head_commit` checked first."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-23 -- K-1 (header "K-1")

**Packet row:** P83-23

**Question as asked:** Phase 83 sitting, P83-23 K-1: `check_counts` still evaluates `claim_values(text)` outside `_guarded` (demo5_real_render.py:292). Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_claim_values_failure_is_a_hit_not_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; `claim_values` is evaluated inside a guarded step."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-24 -- K-2 (header "K-2")

**Packet row:** P83-24

**Question as asked:** Phase 83 sitting, P83-24 K-2: the `_two_caller_store` docstring (test_v67_consumption_record.py:189) still says "`publish` renamed"; the fixture is now `_publish_exclusive`. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_two_caller_store_docstring_names_the_renamed_fixture` in tests/test_v67_consumption_record.py, RED first; the docstring names `_publish_exclusive`."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-25 -- CR82G-WR-01 (header "CR82G-WR-01")

**Packet row:** P83-25

**Question as asked:** Phase 83 sitting, P83-25 CR82G-WR-01: probe at HEAD, output dir inside the root: plain root 1 problem; `\\?\` and `\\localhost\C$` spellings of it 0 problems (`[]`), a fail-open. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Fix in Phase 83 (Recommended)` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` in tests/test_demo5_real_render_driver.py, RED first; the drive-letter rule applies to every resolved root, refusing when any root is not plain."
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling."

**Selection (verbatim):** "Fix in Phase 83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-26 -- CR82G-IN-01 (header "CR82G-IN-01")

**Packet row:** P83-26

**Question as asked:** Phase 83 sitting, P83-26 CR82G-IN-01: a colon-bearing part (`root:x`) passes `output_overlap_problems` (demo5_real_render.py:447); no write follows, but `main` ends in a traceback. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_colon_bearing_output_part_is_refused` in tests/test_demo5_real_render_driver.py, RED first; the check also refuses any part after the drive that contains `:`."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-27 -- CR82G-IN-02 (header "CR82G-IN-02")

**Packet row:** P83-27

**Question as asked:** Phase 83 sitting, P83-27 CR82G-IN-02: the `path_key` docstring (run_service_entry.py:990) still claims NTFS equivalence, which the measured volume contradicts in the fail-closed direction. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_path_key_docstring_states_a_superset_of_ntfs_equivalence` in tests/test_v67_run_package.py, RED first; the sentence is reworded to "a superset of NTFS's upcase equivalence on the store volume"."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-28 -- CR82G-IN-03 (header "CR82G-IN-03")

**Packet row:** P83-28

**Question as asked:** Phase 83 sitting, P83-28 CR82G-IN-03: the junction leg's `finally: link.rmdir()` (test_demo5_real_render_driver.py:253) does not cover a process kill between creation and finally. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_junction_leg_clears_a_leftover_junction_first` in tests/test_demo5_real_render_driver.py, RED first; the leg checks for a leftover junction at its start and clears it."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-29 -- CR82G-IN-04 (header "CR82G-IN-04")

**Packet row:** P83-29

**Question as asked:** Phase 83 sitting, P83-29 CR82G-IN-04: the `isascii()` guard (demo5_real_render.py:461) has no leg; no test feeds a digit drive such as `1:` or a non-ASCII letter drive. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_digit_or_non_ascii_drive_is_refused` in tests/test_demo5_real_render_driver.py, RED first; overlap legs with a digit drive and a non-ASCII letter drive each give the not-drive-letter problem."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-30 -- CR82G-IN-05 (header "CR82G-IN-05")

**Packet row:** P83-30

**Question as asked:** Phase 83 sitting, P83-30 CR82G-IN-05: a trailing-space component resolves to a `\\?\` form (`target.drive`, demo5_real_render.py:457) and is refused even outside every root. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_real_trailing_space_component_takes_the_resolved_branch` in tests/test_demo5_real_render_driver.py, RED first; a real trailing-space leg is added next to the patched one."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-31 -- A3 (header "A3")

**Packet row:** P83-31

**Question as asked:** Phase 83 sitting, P83-31 A3: failures in `build_inputs` (demo5_real_render.py:532) or the listing, such as a missing store file, end in a traceback with exit 1. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Outside D82-02's step list by R82-P4; a missing store file stops the driver before any write."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_a_build_inputs_or_listing_failure_exits_without_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; `build_inputs` and listing failures are contained in a coded exit without a traceback."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-32 -- OBS82-V-01 (header "OBS82-V-01")

**Packet row:** P83-32

**Question as asked:** Phase 83 sitting, P83-32 OBS82-V-01: suite_estimates.json:48 records the driver file as "8 passed in 2.70s"; it now defines 9 tests, and shard-1 still records collected 311. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The end suite re-measures every shard, and D83-05 records the seconds without writing them back."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_shard_estimates_count_every_driver_test` in tests/test_suite_shard_partition.py, RED first; the driver entry in tests/suite_estimates.json is corrected. It edits tests/suite_estimates.json only; tests/suite_shards.json stays unchanged under D83-05."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-33 -- CHECKER-W-1 (header "CHECKER-W-1")

**Packet row:** P83-33

**Question as asked:** Phase 83 sitting, P83-33 CHECKER-W-1: `import_problems` (test_demo5_real_render.py:232) admits any hayes_verify import, so the allowlist test at :250 pins no run-service edge. Accept it as it stands, or fix it in Phase 83 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The allowlist test exists and runs in the Phase 83 end suite; 82-04's import diff gate showed 0 new imports."
- `Fix in Phase 83` -- "Phase 83 fix plan, before the freeze (D83-03): `test_the_driver_import_allowlist_is_pinned_without_the_store` in tests/test_demo5_real_render_driver.py, RED first; a durable assertion pins the driver's exact import set, `hayes_verify` modules included."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
