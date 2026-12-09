# Phase 80 disposition sitting -- developer rulings (CLDISP-01)

The orchestrator asks every question in the main session through its own AskUserQuestion, at most four per call,
multiSelect false, with no subagent between question and answer. "(Recommended)" marks the orchestrator's
recommendation (an agent pick, D80-03), never a ruling. Each question's options are those of its packet entry
(80-SITTING-PACKET.md, committed at C80-K b2b2398a91), in order. A partial ruling closes only the row it names.

**OA-SYNTH:** confirmed closed, not asked: f925311a6a (PROJECT.md 13 -> 14 of 21 controls) and e904ffacef (REQUIREMENTS Out-of-Scope row 13 -> 14); RESEARCH.md § 6.

**V79-W1 (disclosed, not ruled):** CHECK79's tests/suite_shards.json pin has been stale at HEAD since C79-M, so the Phase 83 comparison uses the FROZEN1 manifest. No file is edited.

**V79-W2 (disclosed, not ruled):** SUITE-MEASURE-PHASE-79.json does not name R79-03 or the 4 findings; this record names both beside it: R79-03 (79-RULINGS.md) and the findings P80-33..P80-36. No file is edited.

## R80-01 -- META-66 (header "META-66")

**Packet row:** P80-01
**Question as asked:** Phase 80 sitting, P80-01 META-66: 57 v6.6 SUMMARY files: 43 with no requirements key, 7 empty, 7 non-empty (FIGURE META-66, measured at HEAD). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-02 -- AUD67-3 (header "AUD67-3")

**Packet row:** P80-02
**Question as asked:** Phase 80 sitting, P80-02 AUD67-3: 31 v6.7 SUMMARY files: 21 with no requirements key, 2 empty, 8 non-empty (FIGURE AUD67-3, measured at HEAD). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-03 -- AUD70-1 (header "AUD70-1")

**Packet row:** P80-03
**Question as asked:** Phase 80 sitting, P80-03 AUD70-1: 21 v7.0 SUMMARY files: 17 with no requirements key, 4 empty (77-01..77-04), 0 non-empty (FIGURE AUD70-1). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-04 -- NYQ-66 (header "NYQ-66")

**Packet row:** P80-04
**Question as asked:** Phase 80 sitting, P80-04 NYQ-66: v6.6 VALIDATION: 65, 68, 69 draft/false/false; 65.1 planned/true/true; 66, 67 planned/true/false (FIGURE NYQ). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-05 -- AUD67-4 (header "AUD67-4")

**Packet row:** P80-05
**Question as asked:** Phase 80 sitting, P80-05 AUD67-4: v6.7 VALIDATION: 70 draft/false/false, 71 draft/true/false, 72 draft/false/false; 73, 74 and 74.1 missing (FIGURE NYQ). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-06 -- AUD70-2 (header "AUD70-2")

**Packet row:** P80-06
**Question as asked:** Phase 80 sitting, P80-06 AUD70-2: v7.0 VALIDATION: 75 and 76 missing; 77 and 78 planned/true/false; across 65-78: 5 missing, 6 draft, 5 planned, 0 compliant. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-07 -- AUD67-6 (header "AUD67-6")

**Packet row:** P80-07
**Question as asked:** Phase 80 sitting, P80-07 AUD67-6: 74-VERIFICATION verified: 2026-12-06T00:00:00Z (placeholder); evidence commit 698f3c5441 at 2026-12-06T19:22:23-05:00. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-08 -- AUD70-4 (header "AUD70-4")

**Packet row:** P80-08
**Question as asked:** Phase 80 sitting, P80-08 AUD70-4: 75-78 verified: instants all end T00:00:00Z; evidence commits 2e09c94b37, 81b9e312c5, a05498dffd, 96e20f5f7d (FIGURE AUD70-4). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-09 -- AUD67-1 (header "AUD67-1")

**Packet row:** P80-09
**Question as asked:** Phase 80 sitting, P80-09 AUD67-1: The v6.7 dispatch check (sha256-pinned, run with -B) prints PLANS 31, PROBLEMS 7: 1 D.union on 73-02, 6 D.cite/D.heading on 74-01..03. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-10 -- AUD67-5 (header "AUD67-5")

**Packet row:** P80-10
**Question as asked:** Phase 80 sitting, P80-10 AUD67-5: 71-09-disposition.py: tracked 0, untracked 0 (not reproducible); 71-VERIFICATION.md :72 and :135 record PROBLEMS 1. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: `tests/test_demo1a_profile_boundaries.py` goes into Phase 82's last plan's verify set as the named check that the defect stays fixed; the missing 71-09 script is recorded as not reproducible in the CLREC-02 correction record."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-11 -- IN-06 (header "IN-06")

**Packet row:** P80-11
**Question as asked:** Phase 80 sitting, P80-11 IN-06: demo5_labels.py:256 _origin_of: fetched+placeholder gives mixed, synthetic+placeholder gives synthetic fixture; neither shape occurs. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the label words are ruled (D76-14), and neither combination occurs in the fixtures or in the real run (origin counts 14/2/1/4)."
- `Decline -> Phase 81` -- "Phase 81 FIX: refuse a mixed origin that carries a stand-in record, with `test_a_mixed_origin_with_a_stand_in_record_is_refused` (proposed) in `tests/test_demo5_labels.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-12 -- GI-04 (header "GI-04")

**Packet row:** P80-12
**Question as asked:** Phase 80 sitting, P80-12 GI-04: demo5_read_model.py:256 _category_qualifier, :277-278: no evaluator emits AUTHORITY_GAP or NOT_APPLICABLE (77-RESEARCH § 1.1). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the consequences are recorded, and any future evaluator work that emits these categories must re-ask."
- `Decline -> Phase 81` -- "Phase 81 FIX: refuse a category-qualifier lookup for a category no evaluator emits, with `test_an_unemitted_category_qualifier_lookup_is_refused` (proposed) in `tests/test_demo5_read_model.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-13 -- DEMO0-TIMEOUT (header "DEMO0-TMO")

**Packet row:** P80-13
**Question as asked:** Phase 80 sitting, P80-13 DEMO0-TIMEOUT: demo0_summary.py:1181-1252 walk functions unchanged; both terminal-determinism ids time out (about 8,341 git calls, 780 s limit). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: environment-bound; the walk functions are mutation-pinned (trap 10), so a rewrite is large and reopens the M19 mutant set."
- `Decline -> Phase 82.1` -- "Phase 82.1, inserted between 82 and 83, FIX with a batched git walk; check: both `tests/test_demo0_terminal_determinism.py` ids pass in the Phase 83 suite and `tests/test_demo0_summary_mutation_kills.py` still kills every M19 mutant."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-14 -- CR77-IN-04 (header "CR77-IN-04")

**Packet row:** P80-14
**Question as asked:** Phase 80 sitting, P80-14 CR77-IN-04: demo5_report.py:194 _registry and :598-611: the checker re-derives the registry with the same code (the D77-02 design). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: follows from the D77-02 design; the pre-registered figures were re-checked over the real render in 78-02 (figures check 0)."
- `Decline -> Phase 81` -- "Phase 81 FIX: check the registry by an independent derivation, with `test_the_registry_is_checked_by_an_independent_derivation` (proposed) in `tests/test_demo5_report.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-15 -- CR77-IN-05 (header "CR77-IN-05")

**Packet row:** P80-15
**Question as asked:** Phase 80 sitting, P80-15 CR77-IN-05: demo5_citations.py:51-58; demo5_report.py:336 _value_safe refuses backtick and ** only; no requirement asks for escaping. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: REPORT_VALUE_UNSAFE covers claim forging, and escaping would change rendered bytes and may move the 6f4cffb1 pin (trap 7)."
- `Decline -> Phase 81` -- "Phase 81 FIX: escape or refuse a Markdown metacharacter in a value, with `test_a_markdown_metacharacter_in_a_value_is_escaped_or_refused` (proposed) in `tests/test_demo5_report.py`; may move the 6f4cffb1 pin (trap 7)."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-16 -- CR77-IN-07 (header "CR77-IN-07")

**Packet row:** P80-16
**Question as asked:** Phase 80 sitting, P80-16 CR77-IN-07: demo5_report.py:620 `if name not in DERIVATION_NAMES or citation not in known`: the first clause is implied by the second. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the clause is redundant with no behaviour change, and removing it leaves nothing for a test to enforce."
- `Decline -> Phase 81` -- "Phase 81 FIX: drop the redundant clause, with `test_the_known_citation_check_has_one_clause` (proposed) in `tests/test_demo5_report.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-17 -- CR78-IN-04 (header "CR78-IN-04")

**Packet row:** P80-17
**Question as asked:** Phase 80 sitting, P80-17 CR78-IN-04: scripts/demo5_real_render.py:247 values[:], :204 _hits; tests/test_demo5_real_render.py:599 strict=False: tidiness only. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: tidiness only, with no behaviour change."
- `Decline -> Phase 82` -- "Phase 82 FIX: drop the slice and the alias and use strict=True, with `test_the_driver_has_no_redundant_slice_or_alias` (proposed) in `tests/test_demo5_real_render_driver.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-18 -- OA-DEMO0-3 (header "OA-DEMO0-3")

**Packet row:** P80-18
**Question as asked:** Phase 80 sitting, P80-18 OA-DEMO0-3: The three demo0 ids are already ruled reds R66-C01..C03 (v6.6-RULED-REDS.json); they read live EMS HEAD; pre-registered in Phase 79. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: already ruled in v6.6; v7.1 confirms that ruling and keeps the three ids pre-registered."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLRS-05: the R66-C01..C03 ids stop reading live EMS HEAD, with `test_the_demo0_provenance_reads_a_pinned_ems_commit_not_live_head` (proposed) in `tests/test_demo0_summary.py`; check: the three R66-C01..C03 ids PASSED in the Phase 83 suite."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-19 -- OA-7609 (header "OA-7609")

**Packet row:** P80-19
**Question as asked:** Phase 80 sitting, P80-19 OA-7609: demo5_read_model.py:221 _check_placeholders is omit-only for non-SEALED runs, as option-b at G76-03 selected. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the developer already selected option-b at G76-03; this records the row as disposed by that ruling."
- `Decline -> Phase 81` -- "Phase 81 FIX (G76-03 option-a): refuse a non-SEALED run whose placeholder listing disagrees with its label, with `test_a_non_sealed_run_whose_listing_disagrees_with_its_label_is_refused` (proposed) in `tests/test_demo5_read_model.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-20 -- OA-I2 (header "OA-I2")

**Packet row:** P80-20
**Question as asked:** Phase 80 sitting, P80-20 OA-I2: 77-VERIFICATION I-2: on BLOCKED and FAILED runs the D77-07 sentence reads "Of 21 controls, 0 ... 0 ..." (N is not a+b+c+d). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the AP77-03 sentence form stands; it affects only fixture renders, not the real SEALED render."
- `Decline -> Phase 81` -- "Phase 81 FIX: make the count sentence add up on BLOCKED and FAILED runs, with `test_the_count_sentence_adds_up_on_blocked_and_failed_runs` (proposed) in `tests/test_demo5_report.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-21 -- OA-78D2 (header "OA-78D2")

**Packet row:** P80-21
**Question as asked:** Phase 80 sitting, P80-21 OA-78D2: 78-VERIFICATION Disclosure 2: the 78-03 map grep printed 3 against at least 4; D5REAL-01 and SC1 share one line, all four mapped. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: all four are mapped; the shortfall is one shared line."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-22 -- OA-78D3 (header "OA-78D3")

**Packet row:** P80-22
**Question as asked:** Phase 80 sitting, P80-22 OA-78D3: 78-VERIFICATION Disclosure 3: 78-01 widened the plan's output-line regex to allow digits; no effect on the goal. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: a minor deviation with no effect on the goal."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-23 -- AUD70-3 (header "AUD70-3")

**Packet row:** P80-23
**Question as asked:** Phase 80 sitting, P80-23 AUD70-3: Plans 75-01..03 name only test_suite_shard_partition.py; the Phase 79 baseline ran the three gate files: 718 PASSED, 0 other. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: plans are not edited after the fact, and the Phase 79 baseline ran the three gate files over the tree holding the 75 tests (718 PASSED, 0 other)."
- `Decline -> Phase 82` -- "Phase 82 FIX under CLRS-06: `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py` and `tests/test_demo0_component_discovery.py` go into Phase 82's last plan's verify set."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-24 -- CR72-CR-01 (header "CR72-CR-01")

**Packet row:** P80-24
**Question as asked:** Phase 80 sitting, P80-24 CR72-CR-01: run_service_entry.py:1919 _existing_run runs before _v67_start_refusal; :1696 publishes with no close-marker check; record and marker exist. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: moot at HEAD, where the consumption record and the close marker exist and no unconsumed v6.7 run is in the one store."
- `Decline -> Phase 82` -- "Phase 82 FIX: a close-marker check at the consumption step, with `test_a_pre_close_unconsumed_v67_run_does_not_consume_after_the_close` in a new test file."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-25 -- CR72-CR-02 (header "CR72-CR-02")

**Packet row:** P80-25
**Question as asked:** Phase 80 sitting, P80-25 CR72-CR-02: run_service_entry.py:1840 _v67_start_refusal(repository_root) uses the caller's root only; riskmvp_fetch.py:158 uses its own location. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: a fix would change the consumption design, and the point is moot for the spent v6.7 id."
- `Decline -> Phase 82` -- "Phase 82 FIX: the start refusal reads its own repository root, with `test_the_v67_start_refusal_reads_its_own_repository_root` (proposed) in a new test file."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-26 -- CR72-WR-01 (header "CR72-WR-01")

**Packet row:** P80-26
**Question as asked:** Phase 80 sitting, P80-26 CR72-WR-01: run_service_entry.py:1696 publish; the StoreRefusedError envelope at :1733-1736 does not seal; reachable only by the spent v6.7 id. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: reachable only by the spent v6.7 id; a fix needs a new cause code with a ruled semantics row (trap 8)."
- `Decline -> Phase 82` -- "Phase 82 FIX: a store-refused v6.7 publish seals the run, with `test_a_store_refused_v67_publish_seals_the_run` (proposed) in a new test file; needs a ruled semantics-table row (trap 8)."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-27 -- CR72-WR-02 (header "CR72-WR-02")

**Packet row:** P80-27
**Question as asked:** Phase 80 sitting, P80-27 CR72-WR-02: tests/test_v67_consumption_record.py:487 covers new starts and duplicates; no interrupted-consumed case; the one v6.7 run sealed. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the one v6.7 run sealed, and the property protects only a v6.7-id run."
- `Decline -> Phase 82` -- "Phase 82 FIX: `test_an_interrupted_consumed_v67_run_still_seals_after_its_record` with an ordering leg in `tests/test_v67_consumption_record.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-28 -- CR72-WR-04 (header "CR72-WR-04")

**Packet row:** P80-28
**Question as asked:** Phase 80 sitting, P80-28 CR72-WR-04: test_v67_consumption_record.py:574 RUN_CALL_NAMES; rule (d) matches only REPO_ROOT; the record now exists and its publish is exclusive. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the record exists and its publish is exclusive, so a test can no longer write it silently."
- `Decline -> Phase 82` -- "Phase 82 FIX: the run-call sweep resolves root expressions, with `test_the_run_call_sweep_resolves_root_expressions` (proposed) in `tests/test_v67_consumption_record.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-29 -- CR72-IN-03 (header "CR72-IN-03")

**Packet row:** P80-29
**Question as asked:** Phase 80 sitting, P80-29 CR72-IN-03: run_service_entry.py:2072-2073 an overlap returns REPLAY_RECORDS_UNREADABLE, as the replay docstring states; test docstring at :732. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the reuse is documented, and a new code would touch the byte-pinned REPLAY_FINDING_CODES (trap 2)."
- `Decline -> Phase 82` -- "Phase 82 FIX: an overlapping replay root gets its own code, with `test_an_overlapping_replay_root_has_its_own_code` (proposed) in `tests/test_v67_run_package.py`; touches a byte-pinned regen candidate (trap 2)."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-30 -- CR72-IN-04 (header "CR72-IN-04")

**Packet row:** P80-30
**Question as asked:** Phase 80 sitting, P80-30 CR72-IN-04: tests/test_riskmvp_fetch.py: the leg disarms all of _consumption_problem; no marker-only leg and no dangling-link case; the fetch is spent. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the fetch is spent, and at HEAD it refuses on both the close marker and the record."
- `Decline -> Phase 82` -- "Phase 82 FIX: `test_the_close_marker_alone_and_a_dangling_link_refuse_the_fetch` (proposed) in `tests/test_riskmvp_fetch.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-31 -- CR72-IN-05 (header "CR72-IN-05")

**Packet row:** P80-31
**Question as asked:** Phase 80 sitting, P80-31 CR72-IN-05: riskmvp_fetch.py:158 REPOSITORY_ROOT from parents[2]; _consumption_problem at :706; no .planning directory check; editable install only. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: a spent fetch, used from an editable install only."
- `Decline -> Phase 82` -- "Phase 82 FIX: refuse with a distinct code when the repository root has no .planning directory, with `test_a_repository_root_without_planning_is_refused` (proposed) in `tests/test_riskmvp_fetch.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-32 -- CR72-IN-06 (header "CR72-IN-06")

**Packet row:** P80-32
**Question as asked:** Phase 80 sitting, P80-32 CR72-IN-06: docs/v67_run_package/RUN_PACKAGE.md:55 and WALKTHROUGH.md:35 say "before any target read"; RECORD_WRITE_STATEMENT is pinned in a test. Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the package documents a consumed run, and editing it changes a cited, pinned record."
- `Decline -> Phase 82` -- "Phase 82 FIX: align the package docs with the record-write statement, with `test_the_package_docs_match_the_record_write_statement` (proposed) in `tests/test_v67_run_package.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-33 -- R66-C07 (header "R66-C07")

**Packet row:** P80-33
**Question as asked:** Phase 80 sitting, P80-33 R66-C07: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
**Options offered, in order:**
- `Fix in Phase 82 (Recommended)` -- "Phase 82 updates the stale pin; `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` must pass in the Phase 83 suite."
- `Accept as a registered red` -- "The node is pre-registered as a red for the Phase 83 suite, with no fix."
**Selection (verbatim):** "Fix in Phase 82 (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-34 -- R66-C08 (header "R66-C08")

**Packet row:** P80-34
**Question as asked:** Phase 80 sitting, P80-34 R66-C08: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
**Options offered, in order:**
- `Fix in Phase 82 (Recommended)` -- "Phase 82 updates the stale pin; `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` must pass in the Phase 83 suite."
- `Accept as a registered red` -- "The node is pre-registered as a red for the Phase 83 suite, with no fix."
**Selection (verbatim):** "Fix in Phase 82 (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-35 -- RSG-STAGE-TWO (header "RSG stage2")

**Packet row:** P80-35
**Question as asked:** Phase 80 sitting, P80-35 RSG-STAGE-TWO: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
**Options offered, in order:**
- `Fix in Phase 82 (Recommended)` -- "Phase 82 updates the stale pin; `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` must pass in the Phase 83 suite."
- `Accept as a registered red` -- "The node is pre-registered as a red for the Phase 83 suite, with no fix."
**Selection (verbatim):** "Fix in Phase 82 (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-36 -- RSG-GATE (header "RSG gate")

**Packet row:** P80-36
**Question as asked:** Phase 80 sitting, P80-36 RSG-GATE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
**Options offered, in order:**
- `Fix in Phase 82 (Recommended)` -- "Phase 82 updates the stale pin; `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing` must pass in the Phase 83 suite."
- `Accept as a registered red` -- "The node is pre-registered as a red for the Phase 83 suite, with no fix."
**Selection (verbatim):** "Fix in Phase 82 (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-37 -- IN-07-TEXT (header "IN-07 text")

**Packet row:** P80-37
**Question as asked:** Phase 80 sitting, P80-37 IN-07-TEXT: RESULTS.schema.json run_label_unauthorized / run_label_authorized leave text an unconstrained string; the label words are ruled (D76-14). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: pinning label words in the schema would need a D76-14 ruling, and the label words themselves are already ruled."
- `Decline -> Phase 81` -- "Phase 81 FIX: tie the run label text to its case, with `test_the_run_label_text_is_tied_to_its_case` (proposed) in `tests/test_demo5_results_schema.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-38 -- IN-07-DISPLAY (header "IN-07 disp")

**Packet row:** P80-38
**Question as asked:** Phase 80 sitting, P80-38 IN-07-DISPLAY: RESULTS.schema.json outcome_display is ["string","null"], not tied to outcome; the category enum is already tied (test_demo5_results_schema.py:460). Accept the proposed disposition, or decline with its follow-on?
**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: tying the display text to the outcome pins ruled label words and would need a D76-14 ruling."
- `Decline -> Phase 81` -- "Phase 81 FIX: tie outcome_display to outcome, with `test_outcome_display_is_tied_to_outcome` (proposed) in `tests/test_demo5_results_schema.py`."
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-39 -- R72-E23 (header "R72-E23")

**Packet row:** P80-39
**Question as asked:** Phase 80 sitting, P80-39 R72-E23: Phase 79 measured every shard under 3600 s; shard-3 3584.91 s, 15.09 s under the line (79-RUN-RECORD.md); manifest updated at C79-M. Close R72-E23, or reshard pre-emptively in Phase 82?
**Options offered, in order:**
- `Close (Recommended)` -- "Close: measured under the ceiling (shard-3 3584.91 s in Phase 79). Phase 83's end suite stays governed by the Re-sharding rule as written."
- `Reshard in Phase 82` -- "Reshard pre-emptively in Phase 82 for headroom. Check: `tests/test_suite_shard_partition.py` (`ceiling_problems` over measured seconds) and `tests/test_suite_shard_six_measurement.py`."
**Selection (verbatim):** "Close (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R80-40 -- REAL-RENDER-PIN (header "Pin check")

**Packet row:** P80-40
**Question as asked:** Phase 80 sitting, P80-40 REAL-RENDER-PIN: tests/test_demo5_real_render.py is in shard-1 and in no verify set (D78-10); its 3 store legs PASSED in the Phase 79 baseline. How should Phase 81 check the real-render pin?
**Options offered, in order:**
- `Phase 81 last verify (Recommended)` -- "Run tests/test_demo5_real_render.py in Phase 81's last verify set, overriding D78-10 for that file."
- `Phase 83 suite` -- "Rely on the Phase 83 suite."
**Selection (verbatim):** "Phase 81 last verify (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent
