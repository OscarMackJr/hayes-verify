**Agent-written. Recommendations only; this packet rules on nothing.**

# Phase 80 sitting packet (plan 80-01, D80-11)

This packet is written before the Phase 80 sitting (D80-11) and committed with the two read-only checks
`.planning/v7.1-RECORD-DEBT-CHECK.py.txt` and `.planning/v7.1-DISPOSITION-CHECK.py.txt`. For each entry it gives the
evidence re-measured at HEAD (D80-10), the proposed disposition and the alternative with its follow-on phase and named
test or check (D80-02). Every "(Recommended)" mark is the agent's recommendation (D80-03) and is never recorded as a
ruling; each entry is ruled only by the developer's own selection at the sitting. The sitting asks each entry as one
question, at most 4 per `AskUserQuestion` call, in P80 order (the order is an agent pick, not a ruling). Of the 21
distinct test names below, 19 are (proposed) names not given by RESEARCH.md § 3 (REQUIREMENTS.md § Enforcement); each
is marked "(proposed)" where it appears. The Decline options of the record-only rows follow the planning rulings R80-P1
and R80-P2 (`80-PLANNING-RULINGS.md`), which rule on no row.

Re-measure basis: HEAD 83068575da08089083decaa9a201c4bb65d46e75 against BASE 45ea4b20c0383f8d2ce9834b74dbf44a516d7906;
every cited file of P80-01..38 and P80-40 reads `git diff --quiet` exit 0 and every cited line was found; the one moved
entry is P80-39 (R72-E23), flagged below.

## Not asked

- OA-SYNTH: confirmed closed, not asked. f925311a6a changed `.planning/PROJECT.md:42` 13 -> 14, and e904ffacef changed the REQUIREMENTS Out-of-Scope row 13 -> 14 (RESEARCH.md § 6).
- OA-D7810: closed as a FIX by Phase 79, not asked. 79-BASELINE-FINDINGS.md § Store legs shows the three store legs of `tests/test_demo5_real_render.py` PASSED in pass-1 shard-1.
- V79-W1 and V79-W2, disclosed, not ruled (Q8 agent pick). V79-W1: CHECK79's `tests/suite_shards.json` pin has been stale at HEAD since C79-M, so the Phase 83 comparison uses the FROZEN1 manifest. V79-W2: `SUITE-MEASURE-PHASE-79.json` does not name R79-03 or the 4 findings; the Phase 80 records name both beside it. No file is edited for either.

## Entries

### P80-01 -- META-66
- HEADER: META-66
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE META-66 equals the pre-registered line (DEBTCHECK --measure, MEASURE_EQUAL)
- EVIDENCE: 57 v6.6 SUMMARY files: 43 with no requirements key, 7 empty, 7 non-empty (FIGURE META-66, measured at HEAD)
- DETAIL: phases 65, 65.1, 66-69; empty 67-06..67-12; RESEARCH.md § 3 F Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-01 META-66: 57 v6.6 SUMMARY files: 43 with no requirements key, 7 empty, 7 non-empty (FIGURE META-66, measured at HEAD). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-02 -- AUD67-3
- HEADER: AUD67-3
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE AUD67-3 equals the pre-registered line (DEBTCHECK --measure, MEASURE_EQUAL)
- EVIDENCE: 31 v6.7 SUMMARY files: 21 with no requirements key, 2 empty, 8 non-empty (FIGURE AUD67-3, measured at HEAD)
- DETAIL: phases 70-74, 74.1; empty 71-01, 74-01; RESEARCH.md § 3 D Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-02 AUD67-3: 31 v6.7 SUMMARY files: 21 with no requirements key, 2 empty, 8 non-empty (FIGURE AUD67-3, measured at HEAD). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-03 -- AUD70-1
- HEADER: AUD70-1
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE AUD70-1 equals the pre-registered line (DEBTCHECK --measure, MEASURE_EQUAL)
- EVIDENCE: 21 v7.0 SUMMARY files: 17 with no requirements key, 4 empty (77-01..77-04), 0 non-empty (FIGURE AUD70-1)
- DETAIL: phases 75-78; the four empty keys carry an inline comment and count EMPTY; RESEARCH.md § 3 B Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-03 AUD70-1: 21 v7.0 SUMMARY files: 17 with no requirements key, 4 empty (77-01..77-04), 0 non-empty (FIGURE AUD70-1). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-04 -- NYQ-66
- HEADER: NYQ-66
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- the FIGURE NYQ lines for 65-69 equal the pre-registered lines (MEASURE_EQUAL)
- EVIDENCE: v6.6 VALIDATION: 65, 68, 69 draft/false/false; 65.1 planned/true/true; 66, 67 planned/true/false (FIGURE NYQ)
- DETAIL: status/nyquist_compliant/wave_0_complete from each VALIDATION.md frontmatter; RESEARCH.md § 3 F Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-04 NYQ-66: v6.6 VALIDATION: 65, 68, 69 draft/false/false; 65.1 planned/true/true; 66, 67 planned/true/false (FIGURE NYQ). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-05 -- AUD67-4
- HEADER: AUD67-4
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- the FIGURE NYQ lines for 70-74.1 equal the pre-registered lines (MEASURE_EQUAL)
- EVIDENCE: v6.7 VALIDATION: 70 draft/false/false, 71 draft/true/false, 72 draft/false/false; 73, 74 and 74.1 missing (FIGURE NYQ)
- DETAIL: RESEARCH.md § 3 D Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-05 AUD67-4: v6.7 VALIDATION: 70 draft/false/false, 71 draft/true/false, 72 draft/false/false; 73, 74 and 74.1 missing (FIGURE NYQ). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-06 -- AUD70-2
- HEADER: AUD70-2
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- the FIGURE NYQ lines for 75-78 and NYQ TOTAL equal the pre-registered lines (MEASURE_EQUAL)
- EVIDENCE: v7.0 VALIDATION: 75 and 76 missing; 77 and 78 planned/true/false; across 65-78: 5 missing, 6 draft, 5 planned, 0 compliant
- DETAIL: RESEARCH.md § 3 B Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-06 AUD70-2: v7.0 VALIDATION: 75 and 76 missing; 77 and 78 planned/true/false; across 65-78: 5 missing, 6 draft, 5 planned, 0 compliant. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-07 -- AUD67-6
- HEADER: AUD67-6
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE VERIFIED 74 and FIGURE AUD67-6 equal the pre-registered lines (MEASURE_EQUAL)
- EVIDENCE: 74-VERIFICATION verified: 2026-12-06T00:00:00Z (placeholder); evidence commit 698f3c5441 at 2026-12-06T19:22:23-05:00
- DETAIL: commit time from `git log -1 --format=%cI 698f3c5441`; RESEARCH.md § 3 D Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-07 AUD67-6: 74-VERIFICATION verified: 2026-12-06T00:00:00Z (placeholder); evidence commit 698f3c5441 at 2026-12-06T19:22:23-05:00. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-08 -- AUD70-4
- HEADER: AUD70-4
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE VERIFIED 75-78 and the four FIGURE AUD70-4 lines equal the pre-registered lines (MEASURE_EQUAL)
- EVIDENCE: 75-78 verified: instants all end T00:00:00Z; evidence commits 2e09c94b37, 81b9e312c5, a05498dffd, 96e20f5f7d (FIGURE AUD70-4)
- DETAIL: also measured, not carried: v6.6 placeholders 65, 65.1, 67, 68 (FIGURE V66-ZERO); RESEARCH.md § 3 B Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-08 AUD70-4: 75-78 verified: instants all end T00:00:00Z; evidence commits 2e09c94b37, 81b9e312c5, a05498dffd, 96e20f5f7d (FIGURE AUD70-4). Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-09 -- AUD67-1
- HEADER: AUD67-1
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE AUD67-1 equals the pre-registered line (MEASURE_EQUAL)
- EVIDENCE: The v6.7 dispatch check (sha256-pinned, run with -B) prints PLANS 31, PROBLEMS 7: 1 D.union on 73-02, 6 D.cite/D.heading on 74-01..03
- DETAIL: the D.union is expected by R73-P2; a seam appended now would edit a cited rule file; RESEARCH.md § 3 D Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-09 AUD67-1: The v6.7 dispatch check (sha256-pinned, run with -B) prints PLANS 31, PROBLEMS 7: 1 D.union on 73-02, 6 D.cite/D.heading on 74-01..03. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- Q4 retires record-only debt by ruling; the extent is measured, not edited.

### P80-10 -- AUD67-5
- HEADER: AUD67-5
- GROUP: CLREC
- STATUS AT HEAD: UNCHANGED -- FIGURE AUD67-5 equals the pre-registered line (MEASURE_EQUAL)
- EVIDENCE: 71-09-disposition.py: tracked 0, untracked 0 (not reproducible); 71-VERIFICATION.md :72 and :135 record PROBLEMS 1
- DETAIL: the fix itself is covered by `tests/test_demo1a_profile_boundaries.py`; Decline per R80-P2; keeping AUD67-5 under CLREC-02 is an agent pick (not a ruling); RESEARCH.md § 3 D Disp: ACCEPT-BY-RULING (Q4).
- QUESTION: Phase 80 sitting, P80-10 AUD67-5: 71-09-disposition.py: tracked 0, untracked 0 (not reproducible); 71-VERIFICATION.md :72 and :135 record PROBLEMS 1. Accept the proposed disposition (retired by ruling under Q4), or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: retired with its measured extent in the debt record; no cited file is edited (Q4).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: `tests/test_demo1a_profile_boundaries.py` goes into Phase 82's last plan's verify set as the named check that the defect stays fixed; the missing 71-09 script is recorded as not reproducible in the CLREC-02 correction record.
- ROUTE 2: 82 || `tests/test_demo1a_profile_boundaries.py`
- RECOMMENDED: 1 -- the script cannot be reproduced and the fix is already test-covered.

### P80-11 -- IN-06
- HEADER: IN-06
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_labels.py DIFF 0; :256 `_origin_of` FOUND
- EVIDENCE: demo5_labels.py:256 _origin_of: fetched+placeholder gives mixed, synthetic+placeholder gives synthetic fixture; neither shape occurs
- DETAIL: :256-265; origin counts 14/2/1/4 in the real run; RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING (the label words are ruled, D76-14).
- QUESTION: Phase 80 sitting, P80-11 IN-06: demo5_labels.py:256 _origin_of: fetched+placeholder gives mixed, synthetic+placeholder gives synthetic fixture; neither shape occurs. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the label words are ruled (D76-14), and neither combination occurs in the fixtures or in the real run (origin counts 14/2/1/4).
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: refuse a mixed origin that carries a stand-in record, with `test_a_mixed_origin_with_a_stand_in_record_is_refused` (proposed) in `tests/test_demo5_labels.py`.
- ROUTE 2: 81 || `test_a_mixed_origin_with_a_stand_in_record_is_refused`
- RECOMMENDED: 1 -- the review asked to leave the ruled label words alone, and no real or fixture run has either shape.

### P80-12 -- GI-04
- HEADER: GI-04
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_read_model.py DIFF 0; :256 `_category_qualifier` FOUND
- EVIDENCE: demo5_read_model.py:256 _category_qualifier, :277-278: no evaluator emits AUTHORITY_GAP or NOT_APPLICABLE (77-RESEARCH § 1.1)
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING; the review's fix is "record these consequences for the developer".
- QUESTION: Phase 80 sitting, P80-12 GI-04: demo5_read_model.py:256 _category_qualifier, :277-278: no evaluator emits AUTHORITY_GAP or NOT_APPLICABLE (77-RESEARCH § 1.1). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the consequences are recorded, and any future evaluator work that emits these categories must re-ask.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: refuse a category-qualifier lookup for a category no evaluator emits, with `test_an_unemitted_category_qualifier_lookup_is_refused` (proposed) in `tests/test_demo5_read_model.py`.
- ROUTE 2: 81 || `test_an_unemitted_category_qualifier_lookup_is_refused`
- RECOMMENDED: 1 -- the path is unreachable today, and the review's own fix is to record the consequences.

### P80-13 -- DEMO0-TIMEOUT
- HEADER: DEMO0-TMO
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo0_summary.py and tests/test_demo0_terminal_determinism.py DIFF 0; :1181, :1212, :1234, :1252, :143, :185 FOUND
- EVIDENCE: demo0_summary.py:1181-1252 walk functions unchanged; both terminal-determinism ids time out (about 8,341 git calls, 780 s limit)
- DETAIL: both ids were pre-registered as TimeoutExpired-only reds in the Phase 79 baseline; RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING (proposed), FIX alternative L (batched git walk).
- QUESTION: Phase 80 sitting, P80-13 DEMO0-TIMEOUT: demo0_summary.py:1181-1252 walk functions unchanged; both terminal-determinism ids time out (about 8,341 git calls, 780 s limit). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: environment-bound; the walk functions are mutation-pinned (trap 10), so a rewrite is large and reopens the M19 mutant set.
- OPTION 2: Decline -> Phase 82.1 || Phase 82.1, inserted between 82 and 83, FIX with a batched git walk; check: both `tests/test_demo0_terminal_determinism.py` ids pass in the Phase 83 suite and `tests/test_demo0_summary_mutation_kills.py` still kills every M19 mutant.
- ROUTE 2: 82.1 || `tests/test_demo0_terminal_determinism.py` `tests/test_demo0_summary_mutation_kills.py`
- RECOMMENDED: 1 -- the cause is the environment, and the fix is large and reopens a mutation-pinned set.

### P80-14 -- CR77-IN-04
- HEADER: CR77-IN-04
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_report.py DIFF 0; :194 `_registry`, :598 FOUND
- EVIDENCE: demo5_report.py:194 _registry and :598-611: the checker re-derives the registry with the same code (the D77-02 design)
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING; the independent check was the pre-registered figures, re-checked over the real render in 78-02 (figures check 0).
- QUESTION: Phase 80 sitting, P80-14 CR77-IN-04: demo5_report.py:194 _registry and :598-611: the checker re-derives the registry with the same code (the D77-02 design). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: follows from the D77-02 design; the pre-registered figures were re-checked over the real render in 78-02 (figures check 0).
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: check the registry by an independent derivation, with `test_the_registry_is_checked_by_an_independent_derivation` (proposed) in `tests/test_demo5_report.py`.
- ROUTE 2: 81 || `test_the_registry_is_checked_by_an_independent_derivation`
- RECOMMENDED: 1 -- a design consequence, already backed by the pre-registered figures over the real render.

### P80-15 -- CR77-IN-05
- HEADER: CR77-IN-05
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_citations.py and demo5_report.py DIFF 0; :51, :336 `_value_safe` FOUND
- EVIDENCE: demo5_citations.py:51-58; demo5_report.py:336 _value_safe refuses backtick and ** only; no requirement asks for escaping
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING; REPORT_VALUE_UNSAFE covers claim forging; escaping may move the 6f4cffb1 pin (trap 7).
- QUESTION: Phase 80 sitting, P80-15 CR77-IN-05: demo5_citations.py:51-58; demo5_report.py:336 _value_safe refuses backtick and ** only; no requirement asks for escaping. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: REPORT_VALUE_UNSAFE covers claim forging, and escaping would change rendered bytes and may move the 6f4cffb1 pin (trap 7).
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: escape or refuse a Markdown metacharacter in a value, with `test_a_markdown_metacharacter_in_a_value_is_escaped_or_refused` (proposed) in `tests/test_demo5_report.py`; may move the 6f4cffb1 pin (trap 7).
- ROUTE 2: 81 || `test_a_markdown_metacharacter_in_a_value_is_escaped_or_refused`
- RECOMMENDED: 1 -- no requirement asks for escaping, and the change risks the real-render pin.

### P80-16 -- CR77-IN-07
- HEADER: CR77-IN-07
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_report.py DIFF 0; :620 FOUND
- EVIDENCE: demo5_report.py:620 `if name not in DERIVATION_NAMES or citation not in known`: the first clause is implied by the second
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING; redundant, no behaviour change (FIX alternative S).
- QUESTION: Phase 80 sitting, P80-16 CR77-IN-07: demo5_report.py:620 `if name not in DERIVATION_NAMES or citation not in known`: the first clause is implied by the second. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the clause is redundant with no behaviour change, and removing it leaves nothing for a test to enforce.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: drop the redundant clause, with `test_the_known_citation_check_has_one_clause` (proposed) in `tests/test_demo5_report.py`.
- ROUTE 2: 81 || `test_the_known_citation_check_has_one_clause`
- RECOMMENDED: 1 -- no behaviour depends on it.

### P80-17 -- CR78-IN-04
- HEADER: CR78-IN-04
- GROUP: CODE
- STATUS AT HEAD: UNCHANGED -- scripts/demo5_real_render.py and tests/test_demo5_real_render.py DIFF 0; :247, :204, :599 FOUND
- EVIDENCE: scripts/demo5_real_render.py:247 values[:], :204 _hits; tests/test_demo5_real_render.py:599 strict=False: tidiness only
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING; strict=True at :599 needs len(blocks) == len(digests), already checked at :596.
- QUESTION: Phase 80 sitting, P80-17 CR78-IN-04: scripts/demo5_real_render.py:247 values[:], :204 _hits; tests/test_demo5_real_render.py:599 strict=False: tidiness only. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: tidiness only, with no behaviour change.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: drop the slice and the alias and use strict=True, with `test_the_driver_has_no_redundant_slice_or_alias` (proposed) in `tests/test_demo5_real_render_driver.py`.
- ROUTE 2: 82 || `test_the_driver_has_no_redundant_slice_or_alias`
- RECOMMENDED: 1 -- no behaviour changes either way.

### P80-18 -- OA-DEMO0-3
- HEADER: OA-DEMO0-3
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- tests/test_demo0_source_classifier.py, tests/test_demo0_summary.py and .planning/v6.6-RULED-REDS.json DIFF 0; the three defs and R66-C03 FOUND
- EVIDENCE: The three demo0 ids are already ruled reds R66-C01..C03 (v6.6-RULED-REDS.json); they read live EMS HEAD; pre-registered in Phase 79
- DETAIL: RESEARCH.md § 3 C Disp: ACCEPT-BY-RULING (already ruled in v6.6; v7.1 confirms the ruling).
- QUESTION: Phase 80 sitting, P80-18 OA-DEMO0-3: The three demo0 ids are already ruled reds R66-C01..C03 (v6.6-RULED-REDS.json); they read live EMS HEAD; pre-registered in Phase 79. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: already ruled in v6.6; v7.1 confirms that ruling and keeps the three ids pre-registered.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLRS-05: the R66-C01..C03 ids stop reading live EMS HEAD, with `test_the_demo0_provenance_reads_a_pinned_ems_commit_not_live_head` (proposed) in `tests/test_demo0_summary.py`; check: the three R66-C01..C03 ids PASSED in the Phase 83 suite.
- ROUTE 2: 82 || `test_the_demo0_provenance_reads_a_pinned_ems_commit_not_live_head`
- RECOMMENDED: 1 -- the three reds were already ruled in v6.6.

### P80-19 -- OA-7609
- HEADER: OA-7609
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_read_model.py and 76-CHECKPOINT-G03-PLACEHOLDERS.md DIFF 0; :221 `_check_placeholders` FOUND
- EVIDENCE: demo5_read_model.py:221 _check_placeholders is omit-only for non-SEALED runs, as option-b at G76-03 selected
- DETAIL: G76-03 option-a reads "Refuse every disagreement in every state"; RESEARCH.md § 3 C Disp: ACCEPT-BY-RULING (record it as disposed by the G76-03 ruling).
- QUESTION: Phase 80 sitting, P80-19 OA-7609: demo5_read_model.py:221 _check_placeholders is omit-only for non-SEALED runs, as option-b at G76-03 selected. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the developer already selected option-b at G76-03; this records the row as disposed by that ruling.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX (G76-03 option-a): refuse a non-SEALED run whose placeholder listing disagrees with its label, with `test_a_non_sealed_run_whose_listing_disagrees_with_its_label_is_refused` (proposed) in `tests/test_demo5_read_model.py`.
- ROUTE 2: 81 || `test_a_non_sealed_run_whose_listing_disagrees_with_its_label_is_refused`
- RECOMMENDED: 1 -- the behaviour is what G76-03 already ruled.

### P80-20 -- OA-I2
- HEADER: OA-I2
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- 77-VERIFICATION.md DIFF 0; I-2 FOUND (:129)
- EVIDENCE: 77-VERIFICATION I-2: on BLOCKED and FAILED runs the D77-07 sentence reads "Of 21 controls, 0 ... 0 ..." (N is not a+b+c+d)
- DETAIL: the sentence form is AP77-03, an agent pick, so it needs a developer ruling; a change alters fixture renders, not the real SEALED render; RESEARCH.md § 3 C Disp: ACCEPT-BY-RULING.
- QUESTION: Phase 80 sitting, P80-20 OA-I2: 77-VERIFICATION I-2: on BLOCKED and FAILED runs the D77-07 sentence reads "Of 21 controls, 0 ... 0 ..." (N is not a+b+c+d). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the AP77-03 sentence form stands; it affects only fixture renders, not the real SEALED render.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: make the count sentence add up on BLOCKED and FAILED runs, with `test_the_count_sentence_adds_up_on_blocked_and_failed_runs` (proposed) in `tests/test_demo5_report.py`.
- ROUTE 2: 81 || `test_the_count_sentence_adds_up_on_blocked_and_failed_runs`
- RECOMMENDED: 1 -- the real render is unaffected.

### P80-21 -- OA-78D2
- HEADER: OA-78D2
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- 78-VERIFICATION.md DIFF 0; Disclosure 2 FOUND
- EVIDENCE: 78-VERIFICATION Disclosure 2: the 78-03 map grep printed 3 against at least 4; D5REAL-01 and SC1 share one line, all four mapped
- DETAIL: accepted by the verifier as an agent pick only; Decline per R80-P1; RESEARCH.md § 3 C Disp: ACCEPT-BY-RULING.
- QUESTION: Phase 80 sitting, P80-21 OA-78D2: 78-VERIFICATION Disclosure 2: the 78-03 map grep printed 3 against at least 4; D5REAL-01 and SC1 share one line, all four mapped. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: all four are mapped; the shortfall is one shared line.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- record-only, with nothing unmapped.

### P80-22 -- OA-78D3
- HEADER: OA-78D3
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- 78-VERIFICATION.md DIFF 0; Disclosure 3 FOUND
- EVIDENCE: 78-VERIFICATION Disclosure 3: 78-01 widened the plan's output-line regex to allow digits; no effect on the goal
- DETAIL: Decline per R80-P1; RESEARCH.md § 3 C Disp: ACCEPT-BY-RULING.
- QUESTION: Phase 80 sitting, P80-22 OA-78D3: 78-VERIFICATION Disclosure 3: 78-01 widened the plan's output-line regex to allow digits; no effect on the goal. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: a minor deviation with no effect on the goal.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLREC-02: the correction record `.planning/v7.1-RECORD-DEBT-CORRECTIONS.json` holds the corrected value per affected file, enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v71_record_debt_corrections.py`.
- ROUTE 2: 82 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- record-only, no effect on the goal.

### P80-23 -- AUD70-3
- HEADER: AUD70-3
- GROUP: OA
- STATUS AT HEAD: UNCHANGED -- 79-WREG-BASELINE.txt: 718 outcome lines of the three gate files, all PASSED, 0 other
- EVIDENCE: Plans 75-01..03 name only test_suite_shard_partition.py; the Phase 79 baseline ran the three gate files: 718 PASSED, 0 other
- DETAIL: 718/0 counted over tests/test_run_service_pins.py, tests/test_run_service_crash_matrix.py and tests/test_demo0_component_discovery.py in 79-WREG-BASELINE.txt; the CLRS-06 id and its check are an agent pick (not a ruling); RESEARCH.md § 3 B Disp: ACCEPT-BY-RULING (plans are not edited after the fact).
- QUESTION: Phase 80 sitting, P80-23 AUD70-3: Plans 75-01..03 name only test_suite_shard_partition.py; the Phase 79 baseline ran the three gate files: 718 PASSED, 0 other. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: plans are not edited after the fact, and the Phase 79 baseline ran the three gate files over the tree holding the 75 tests (718 PASSED, 0 other).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX under CLRS-06: `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py` and `tests/test_demo0_component_discovery.py` go into Phase 82's last plan's verify set.
- ROUTE 2: 82 || `tests/test_run_service_pins.py` `tests/test_run_service_crash_matrix.py` `tests/test_demo0_component_discovery.py`
- RECOMMENDED: 1 -- the invariant holds and the baseline already exercised the three gate files.

### P80-24 -- CR72-CR-01
- HEADER: CR72-CR-01
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/run_service_entry.py DIFF 0; :1919 `_existing_run`, :1696 FOUND
- EVIDENCE: run_service_entry.py:1919 _existing_run runs before _v67_start_refusal; :1696 publishes with no close-marker check; record and marker exist
- DETAIL: carried by R-SR-S2 (5219f1f4b5) "Accept, carry (Recommended)"; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING, FIX alternative M; test name from RESEARCH.md § 3.
- QUESTION: Phase 80 sitting, P80-24 CR72-CR-01: run_service_entry.py:1919 _existing_run runs before _v67_start_refusal; :1696 publishes with no close-marker check; record and marker exist. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: moot at HEAD, where the consumption record and the close marker exist and no unconsumed v6.7 run is in the one store.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: a close-marker check at the consumption step, with `test_a_pre_close_unconsumed_v67_run_does_not_consume_after_the_close` in a new test file.
- ROUTE 2: 82 || `test_a_pre_close_unconsumed_v67_run_does_not_consume_after_the_close`
- RECOMMENDED: 1 -- the v6.7 id is spent and the path cannot be reached at HEAD.

### P80-25 -- CR72-CR-02
- HEADER: CR72-CR-02
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- run_service_entry.py, run_service_store.py, riskmvp_fetch.py DIFF 0; :1840, :918, :158 FOUND
- EVIDENCE: run_service_entry.py:1840 _v67_start_refusal(repository_root) uses the caller's root only; riskmvp_fetch.py:158 uses its own location
- DETAIL: the review says it "changes the consumption design, so it needs a ruling"; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING (R-SR-S2), FIX alternative M.
- QUESTION: Phase 80 sitting, P80-25 CR72-CR-02: run_service_entry.py:1840 _v67_start_refusal(repository_root) uses the caller's root only; riskmvp_fetch.py:158 uses its own location. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: a fix would change the consumption design, and the point is moot for the spent v6.7 id.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: the start refusal reads its own repository root, with `test_the_v67_start_refusal_reads_its_own_repository_root` (proposed) in a new test file.
- ROUTE 2: 82 || `test_the_v67_start_refusal_reads_its_own_repository_root`
- RECOMMENDED: 1 -- design change for a spent id.

### P80-26 -- CR72-WR-01
- HEADER: CR72-WR-01
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/run_service_entry.py DIFF 0; :1733 `StoreRefusedError`, :1696 FOUND
- EVIDENCE: run_service_entry.py:1696 publish; the StoreRefusedError envelope at :1733-1736 does not seal; reachable only by the spent v6.7 id
- DETAIL: the ledger-race branch at :1712-1730 does seal; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING, FIX alternative M (trap 8).
- QUESTION: Phase 80 sitting, P80-26 CR72-WR-01: run_service_entry.py:1696 publish; the StoreRefusedError envelope at :1733-1736 does not seal; reachable only by the spent v6.7 id. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: reachable only by the spent v6.7 id; a fix needs a new cause code with a ruled semantics row (trap 8).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: a store-refused v6.7 publish seals the run, with `test_a_store_refused_v67_publish_seals_the_run` (proposed) in a new test file; needs a ruled semantics-table row (trap 8).
- ROUTE 2: 82 || `test_a_store_refused_v67_publish_seals_the_run`
- RECOMMENDED: 1 -- unreachable for any live id.

### P80-27 -- CR72-WR-02
- HEADER: CR72-WR-02
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- tests/test_v67_consumption_record.py DIFF 0; :487 FOUND
- EVIDENCE: tests/test_v67_consumption_record.py:487 covers new starts and duplicates; no interrupted-consumed case; the one v6.7 run sealed
- DETAIL: RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING, FIX alternative M; test name from RESEARCH.md § 3.
- QUESTION: Phase 80 sitting, P80-27 CR72-WR-02: tests/test_v67_consumption_record.py:487 covers new starts and duplicates; no interrupted-consumed case; the one v6.7 run sealed. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the one v6.7 run sealed, and the property protects only a v6.7-id run.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: `test_an_interrupted_consumed_v67_run_still_seals_after_its_record` with an ordering leg in `tests/test_v67_consumption_record.py`.
- ROUTE 2: 82 || `test_an_interrupted_consumed_v67_run_still_seals_after_its_record`
- RECOMMENDED: 1 -- the only run it protects has sealed.

### P80-28 -- CR72-WR-04
- HEADER: CR72-WR-04
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- tests/test_v67_consumption_record.py DIFF 0; :574 `RUN_CALL_NAMES`, :813 FOUND
- EVIDENCE: test_v67_consumption_record.py:574 RUN_CALL_NAMES; rule (d) matches only REPO_ROOT; the record now exists and its publish is exclusive
- DETAIL: :672-687 rule (d); the :813 plant cannot be a real call; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING (proposed), FIX alternative M.
- QUESTION: Phase 80 sitting, P80-28 CR72-WR-04: test_v67_consumption_record.py:574 RUN_CALL_NAMES; rule (d) matches only REPO_ROOT; the record now exists and its publish is exclusive. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the record exists and its publish is exclusive, so a test can no longer write it silently.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: the run-call sweep resolves root expressions, with `test_the_run_call_sweep_resolves_root_expressions` (proposed) in `tests/test_v67_consumption_record.py`.
- ROUTE 2: 82 || `test_the_run_call_sweep_resolves_root_expressions`
- RECOMMENDED: 1 -- the risk the sweep guards against is closed by the exclusive publish.

### P80-29 -- CR72-IN-03
- HEADER: CR72-IN-03
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- run_service_entry.py and tests/test_v67_run_package.py DIFF 0; :2072-2073, :732 FOUND
- EVIDENCE: run_service_entry.py:2072-2073 an overlap returns REPLAY_RECORDS_UNREADABLE, as the replay docstring states; test docstring at :732
- DETAIL: REPLAY_FINDING_CODES is pinned by tests/test_run_service_replay.py, a byte-pinned regen candidate (trap 2); RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING.
- QUESTION: Phase 80 sitting, P80-29 CR72-IN-03: run_service_entry.py:2072-2073 an overlap returns REPLAY_RECORDS_UNREADABLE, as the replay docstring states; test docstring at :732. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the reuse is documented, and a new code would touch the byte-pinned REPLAY_FINDING_CODES (trap 2).
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: an overlapping replay root gets its own code, with `test_an_overlapping_replay_root_has_its_own_code` (proposed) in `tests/test_v67_run_package.py`; touches a byte-pinned regen candidate (trap 2).
- ROUTE 2: 82 || `test_an_overlapping_replay_root_has_its_own_code`
- RECOMMENDED: 1 -- documented behaviour; the fix disturbs a byte pin.

### P80-30 -- CR72-IN-04
- HEADER: CR72-IN-04
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- tests/test_riskmvp_fetch.py DIFF 0; `_consumption_problem` FOUND
- EVIDENCE: tests/test_riskmvp_fetch.py: the leg disarms all of _consumption_problem; no marker-only leg and no dangling-link case; the fetch is spent
- DETAIL: :2487-2499; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING (proposed), FIX alternative S.
- QUESTION: Phase 80 sitting, P80-30 CR72-IN-04: tests/test_riskmvp_fetch.py: the leg disarms all of _consumption_problem; no marker-only leg and no dangling-link case; the fetch is spent. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the fetch is spent, and at HEAD it refuses on both the close marker and the record.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: `test_the_close_marker_alone_and_a_dangling_link_refuse_the_fetch` (proposed) in `tests/test_riskmvp_fetch.py`.
- ROUTE 2: 82 || `test_the_close_marker_alone_and_a_dangling_link_refuse_the_fetch`
- RECOMMENDED: 1 -- the fetch is spent and refuses on two independent grounds.

### P80-31 -- CR72-IN-05
- HEADER: CR72-IN-05
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/riskmvp_fetch.py DIFF 0; :158 `REPOSITORY_ROOT`, :706 `_consumption_problem` FOUND
- EVIDENCE: riskmvp_fetch.py:158 REPOSITORY_ROOT from parents[2]; _consumption_problem at :706; no .planning directory check; editable install only
- DETAIL: RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING, FIX alternative S.
- QUESTION: Phase 80 sitting, P80-31 CR72-IN-05: riskmvp_fetch.py:158 REPOSITORY_ROOT from parents[2]; _consumption_problem at :706; no .planning directory check; editable install only. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: a spent fetch, used from an editable install only.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: refuse with a distinct code when the repository root has no .planning directory, with `test_a_repository_root_without_planning_is_refused` (proposed) in `tests/test_riskmvp_fetch.py`.
- ROUTE 2: 82 || `test_a_repository_root_without_planning_is_refused`
- RECOMMENDED: 1 -- spent fetch, editable install only.

### P80-32 -- CR72-IN-06
- HEADER: CR72-IN-06
- GROUP: CR72
- STATUS AT HEAD: UNCHANGED -- docs/v67_run_package/RUN_PACKAGE.md, WALKTHROUGH.md, tests/test_v67_run_package.py DIFF 0; :55, :35 FOUND
- EVIDENCE: docs/v67_run_package/RUN_PACKAGE.md:55 and WALKTHROUGH.md:35 say "before any target read"; RECORD_WRITE_STATEMENT is pinned in a test
- DETAIL: the pinned RECORD_WRITE_STATEMENT is in tests/test_v67_run_package.py; RESEARCH.md § 3 E Disp: ACCEPT-BY-RULING.
- QUESTION: Phase 80 sitting, P80-32 CR72-IN-06: docs/v67_run_package/RUN_PACKAGE.md:55 and WALKTHROUGH.md:35 say "before any target read"; RECORD_WRITE_STATEMENT is pinned in a test. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the package documents a consumed run, and editing it changes a cited, pinned record.
- OPTION 2: Decline -> Phase 82 || Phase 82 FIX: align the package docs with the record-write statement, with `test_the_package_docs_match_the_record_write_statement` (proposed) in `tests/test_v67_run_package.py`.
- ROUTE 2: 82 || `test_the_package_docs_match_the_record_write_statement`
- RECOMMENDED: 1 -- the package records a consumed run.

### P80-33 -- R66-C07
- HEADER: R66-C07
- GROUP: FINDING
- STATUS AT HEAD: UNCHANGED -- tests/test_demo1a_profile_boundaries.py DIFF 0; re-run at HEAD with the other three finding nodes: 4 failed
- EVIDENCE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules
- DETAIL: R66-C07 was already ruled FIXED in v6.6 (v6.6-RULED-REDS.json); 79-BASELINE-FINDINGS.md [P79.expected_pass].
- QUESTION: Phase 80 sitting, P80-33 R66-C07: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
- OPTION 1: Fix in Phase 82 (Recommended) || Phase 82 updates the stale pin; `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` must pass in the Phase 83 suite.
- OPTION 2: Accept as a registered red || The node is pre-registered as a red for the Phase 83 suite, with no fix.
- ROUTE 1: 82 || `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
- RECOMMENDED: 1 -- a stale pin, and C07 was already ruled FIXED in v6.6.

### P80-34 -- R66-C08
- HEADER: R66-C08
- GROUP: FINDING
- STATUS AT HEAD: UNCHANGED -- tests/test_demo1a_profile_boundaries.py DIFF 0; re-run at HEAD with the other three finding nodes: 4 failed
- EVIDENCE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules
- DETAIL: R66-C08 was already ruled FIXED in v6.6 (v6.6-RULED-REDS.json); 79-BASELINE-FINDINGS.md [P79.expected_pass].
- QUESTION: Phase 80 sitting, P80-34 R66-C08: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-5); FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
- OPTION 1: Fix in Phase 82 (Recommended) || Phase 82 updates the stale pin; `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` must pass in the Phase 83 suite.
- OPTION 2: Accept as a registered red || The node is pre-registered as a red for the Phase 83 suite, with no fix.
- ROUTE 1: 82 || `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`
- RECOMMENDED: 1 -- a stale pin, and C08 was already ruled FIXED in v6.6.

### P80-35 -- RSG-STAGE-TWO
- HEADER: RSG stage2
- GROUP: FINDING
- STATUS AT HEAD: UNCHANGED -- tests/test_run_service_retained_gates.py DIFF 0; re-run at HEAD with the other three finding nodes: 4 failed
- EVIDENCE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules
- DETAIL: 79-BASELINE-FINDINGS.md [P79.red_unregistered]; held for this sitting under R79-03.
- QUESTION: Phase 80 sitting, P80-35 RSG-STAGE-TWO: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
- OPTION 1: Fix in Phase 82 (Recommended) || Phase 82 updates the stale pin; `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` must pass in the Phase 83 suite.
- OPTION 2: Accept as a registered red || The node is pre-registered as a red for the Phase 83 suite, with no fix.
- ROUTE 1: 82 || `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path`
- RECOMMENDED: 1 -- a pin that went stale, not a behaviour defect.

### P80-36 -- RSG-GATE
- HEADER: RSG gate
- GROUP: FINDING
- STATUS AT HEAD: UNCHANGED -- tests/test_run_service_retained_gates.py DIFF 0; re-run at HEAD with the other three finding nodes: 4 failed
- EVIDENCE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules
- DETAIL: 79-BASELINE-FINDINGS.md [P79.red_unregistered]; held for this sitting under R79-03.
- QUESTION: Phase 80 sitting, P80-36 RSG-GATE: Phase 79 baseline: 72 PASSED -> 79 FAILED (shard-6), red in no list; FAILED again at HEAD; a pin stale against the Phase 76 demo5 modules. Fix it in Phase 82, or accept it as a registered red for the Phase 83 suite?
- OPTION 1: Fix in Phase 82 (Recommended) || Phase 82 updates the stale pin; `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing` must pass in the Phase 83 suite.
- OPTION 2: Accept as a registered red || The node is pre-registered as a red for the Phase 83 suite, with no fix.
- ROUTE 1: 82 || `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing`
- RECOMMENDED: 1 -- a pin that went stale, not a behaviour defect.

### P80-37 -- IN-07-TEXT
- HEADER: IN-07 text
- GROUP: EXTRA
- STATUS AT HEAD: UNCHANGED -- docs/demo5/RESULTS.schema.json DIFF 0; run_label_unauthorized and run_label_authorized FOUND
- EVIDENCE: RESULTS.schema.json run_label_unauthorized / run_label_authorized leave text an unconstrained string; the label words are ruled (D76-14)
- DETAIL: IN-07's `$id` part is a FIX, not asked here; the category enum is already covered since 9df2e9af2d (tests/test_demo5_results_schema.py:460); RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING for this sub-point.
- QUESTION: Phase 80 sitting, P80-37 IN-07-TEXT: RESULTS.schema.json run_label_unauthorized / run_label_authorized leave text an unconstrained string; the label words are ruled (D76-14). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: pinning label words in the schema would need a D76-14 ruling, and the label words themselves are already ruled.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: tie the run label text to its case, with `test_the_run_label_text_is_tied_to_its_case` (proposed) in `tests/test_demo5_results_schema.py`.
- ROUTE 2: 81 || `test_the_run_label_text_is_tied_to_its_case`
- RECOMMENDED: 1 -- the words are ruled elsewhere; the schema need not repeat them.

### P80-38 -- IN-07-DISPLAY
- HEADER: IN-07 disp
- GROUP: EXTRA
- STATUS AT HEAD: UNCHANGED -- docs/demo5/RESULTS.schema.json and tests/test_demo5_results_schema.py DIFF 0; outcome_display and :460 FOUND
- EVIDENCE: RESULTS.schema.json outcome_display is ["string","null"], not tied to outcome; the category enum is already tied (test_demo5_results_schema.py:460)
- DETAIL: RESEARCH.md § 3 A Disp: ACCEPT-BY-RULING for this sub-point.
- QUESTION: Phase 80 sitting, P80-38 IN-07-DISPLAY: RESULTS.schema.json outcome_display is ["string","null"], not tied to outcome; the category enum is already tied (test_demo5_results_schema.py:460). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: tying the display text to the outcome pins ruled label words and would need a D76-14 ruling.
- OPTION 2: Decline -> Phase 81 || Phase 81 FIX: tie outcome_display to outcome, with `test_outcome_display_is_tied_to_outcome` (proposed) in `tests/test_demo5_results_schema.py`.
- ROUTE 2: 81 || `test_outcome_display_is_tied_to_outcome`
- RECOMMENDED: 1 -- as IN-07 text: the words are ruled elsewhere.

### P80-39 -- R72-E23
- HEADER: R72-E23
- GROUP: EXTRA
- STATUS AT HEAD: MOVED -- tests/suite_shards.json DIFF 1 (changed at 56115cdeb7, C79-M): shard-3 seconds 3074.73 -> 3584.91, measured by the Phase 79 baseline
- EVIDENCE: Phase 79 measured every shard under 3600 s; shard-3 3584.91 s, 15.09 s under the line (79-RUN-RECORD.md); manifest updated at C79-M
- DETAIL: RESEARCH.md § 3 F (SHARD3-RESHARD) cited the pre-Phase-79 3074.73 s; the Re-sharding rule of SUITE-SHARD-PROCEDURE.md governs the Phase 83 suite.
- QUESTION: Phase 80 sitting, P80-39 R72-E23: Phase 79 measured every shard under 3600 s; shard-3 3584.91 s, 15.09 s under the line (79-RUN-RECORD.md); manifest updated at C79-M. Close R72-E23, or reshard pre-emptively in Phase 82?
- OPTION 1: Close (Recommended) || Close: measured under the ceiling (shard-3 3584.91 s in Phase 79). Phase 83's end suite stays governed by the Re-sharding rule as written.
- OPTION 2: Reshard in Phase 82 || Reshard pre-emptively in Phase 82 for headroom. Check: `tests/test_suite_shard_partition.py` (`ceiling_problems` over measured seconds) and `tests/test_suite_shard_six_measurement.py`.
- ROUTE 2: 82 || `tests/test_suite_shard_partition.py` `tests/test_suite_shard_six_measurement.py`
- RECOMMENDED: 1 -- measured under the ceiling, and the Re-sharding rule still governs the end suite.

### P80-40 -- REAL-RENDER-PIN
- HEADER: Pin check
- GROUP: EXTRA
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_real_render.py DIFF 0; test_the_real_render_matches_the_pinned_sha256 FOUND
- EVIDENCE: tests/test_demo5_real_render.py is in shard-1 and in no verify set (D78-10); its 3 store legs PASSED in the Phase 79 baseline
- DETAIL: the Recommended mark and its reason are an agent pick (not a ruling), per 80-CONTEXT § Claude's Discretion.
- QUESTION: Phase 80 sitting, P80-40 REAL-RENDER-PIN: tests/test_demo5_real_render.py is in shard-1 and in no verify set (D78-10); its 3 store legs PASSED in the Phase 79 baseline. How should Phase 81 check the real-render pin?
- OPTION 1: Phase 81 last verify (Recommended) || Run tests/test_demo5_real_render.py in Phase 81's last verify set, overriding D78-10 for that file.
- OPTION 2: Phase 83 suite || Rely on the Phase 83 suite.
- PIN 1: 81
- PIN 2: 83
- RECOMMENDED: 1 -- trap 7: GI-05 and IN-01 are the rows most likely to trip on the real data, and Phase 82 builds on Phase 81
