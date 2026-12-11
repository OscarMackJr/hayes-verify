**Agent-written. Recommendations only; this packet rules on nothing.**

# Phase 83 sitting packet (plan 83-01, D83-01, D83-02)

This packet is written before the Phase 83 disposition sitting (D83-01) and committed with the read-only sitting check
`83-SITTING-CHECK.py.txt`, before any question is asked. For each of the 33 entries it gives the evidence measured at
HEAD, the Accept option and the Fix in Phase 83 option with its named RED-first test (D83-03). Every "(Recommended)"
mark is the agent's recommendation (83-CONTEXT § Claude's Discretion) and is never recorded as a ruling; each entry is
ruled only by the developer's own selection at the sitting (plan 83-02). The sitting asks each entry as one question,
at most 4 per `AskUserQuestion` call, in P83 order (the order is an agent pick, not a ruling). A partial ruling closes
only the entries it names. The 33 Fix test names are (proposed): none exists under `tests/` at HEAD
(`git grep -c "def <name>(" -- tests` gives no file for any of them), and no Fix test file is byte-pinned by a
`*-WOUT-EDITS.json` record. The id `CHECKER-W-1` stands for "the plan-checker's W-1 for 82-04" (agent pick, not a
ruling).

Re-measure basis: HEAD f8539d984b6bb4b8f83d61ca57c44d1dd3c874ae; UNCHANGED 23, CHANGED 10, MOVED 0

UNCHANGED means `git diff --quiet <review commit> HEAD -- <cited file>` exits 0 and the anchor is found; CHANGED means
it exits 1 and the anchor is still found, so the defect is judged by the anchor at the HEAD line given. Review
commits: `81-REVIEW.md` 46e480d53e; `82-REVIEW.md` e943400566; `82-REVIEW-GAPS.md` c756ac77df; `82-RESEARCH.md`
bb177324a2; `82-VERIFICATION.md` 9aecb4430a; `82-EXECUTION-RULINGS.md` 15eba784ff.

## Not asked

- R66-C07, R66-C08, RSG-STAGE-TWO and RSG-GATE: the four baseline findings, ruled "Fix in Phase 82" at R80-33..R80-36 and fixed by 82-03. They are in section B by D83-06; their PASS belongs to the end suite.
- CR82-CR-01 and CR82-CR-02: closed by 82-04 under R82-E1 (verified 9aecb4430a). They are not in section B.
- A3, OBS82-V-01 and CHECKER-W-1 are carries no ruling covers (82-EXECUTION-RULINGS.md:64, 82-VERIFICATION.md:121-122). They are asked here, one question each, per D83-02, and are entries P83-31..P83-33 below.

## Section B id list (frozen, D83-06)

The round-2 disposition table's section B id set must equal this list, in content; these 37 lines are frozen here,
before the sitting.

- BID: R66-C07
- BID: R66-C08
- BID: RSG-STAGE-TWO
- BID: RSG-GATE
- BID: CR81-WR-01
- BID: CR81-WR-02
- BID: CR81-WR-03
- BID: CR81-WR-04
- BID: CR81-WR-05
- BID: CR81-IN-01
- BID: CR81-IN-02
- BID: CR81-IN-03
- BID: CR81-IN-04
- BID: CR81-IN-05
- BID: CR81-IN-06
- BID: CR81-IN-07
- BID: CR82-WR-01
- BID: CR82-WR-02
- BID: CR82-WR-03
- BID: CR82-WR-04
- BID: CR82-WR-05
- BID: CR82-IN-01
- BID: CR82-IN-02
- BID: CR82-IN-03
- BID: CR82-IN-04
- BID: CR82-IN-05
- BID: K-1
- BID: K-2
- BID: CR82G-WR-01
- BID: CR82G-IN-01
- BID: CR82G-IN-02
- BID: CR82G-IN-03
- BID: CR82G-IN-04
- BID: CR82G-IN-05
- BID: A3
- BID: OBS82-V-01
- BID: CHECKER-W-1

## Entries

### P83-01 -- CR81-WR-01
- HEADER: CR81-WR-01
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:66 -- routed by 82-DISCUSSION-LOG.md:41
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_read_model.py:163 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: probe at HEAD: `_loads(b"[" * 200000)` raises RecursionError, not ReadModelRefused; `_loads` (demo5_read_model.py:163) catches ValueError only
- DETAIL: `_loads` catches only ValueError, so deeply nested JSON reaching `build_results` fails uncoded, which IN-02 exists to stop. `_parse_consumption` has the same, older gap (81-REVIEW.md:66-84).
- QUESTION: Phase 83 sitting, P83-01 CR81-WR-01: probe at HEAD: `_loads(b"[" * 200000)` raises RecursionError, not ReadModelRefused; `_loads` (demo5_read_model.py:163) catches ValueError only. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_deeply_nested_run_record_is_refused_unreadable` in tests/test_demo5_read_model.py, RED first; `_loads` catches (ValueError, RecursionError) and refuses with READ_RECORDS_UNREADABLE. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_read_model.py::test_a_deeply_nested_run_record_is_refused_unreadable
- RECOMMENDED: 1 -- a coded-refusal gap in demo5 src (RecursionError uncoded); a one-line fix, with the `6f4cffb1` real-render pin test in the fix plan's last verify set (R80-40 precedent)

### P83-02 -- CR81-WR-02
- HEADER: CR81-WR-02
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:85 -- routed by 82-DISCUSSION-LOG.md:41
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_read_model.py:485 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: demo5_read_model.py:485 still parses the packaged schema through `_loads`, so a corrupt installed schema is refused as an unreadable run record
- DETAIL: `schema = _loads(SCHEMA_PATH.read_bytes())` sends the module's own installed schema through the run-record refusal, blaming the run records for a corrupt package (81-REVIEW.md:85-97).
- QUESTION: Phase 83 sitting, P83-02 CR81-WR-02: demo5_read_model.py:485 still parses the packaged schema through `_loads`, so a corrupt installed schema is refused as an unreadable run record. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record` in tests/test_demo5_read_model.py, RED first; the schema is loaded with plain `json.loads`, as at BASE, or given its own code. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_read_model.py::test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record
- RECOMMENDED: 1 -- a coded-refusal gap in demo5 src (a corrupt packaged schema blamed on the run records); a one-line fix, with the `6f4cffb1` pin test in the last verify set

### P83-03 -- CR81-WR-03
- HEADER: CR81-WR-03
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:98 -- routed by 82-DISCUSSION-LOG.md:41
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_read_model.py:1557 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the load-bearing leg at test_demo5_read_model.py:1557 disarms the rule with only the repeat plant, which the schema's uniqueItems also refuses
- DETAIL: `test_the_condition_code_shape_rule_is_load_bearing` shows only that the rule changes the refusal code for repeats; a mutant keeping only the repeat branch passes it (81-REVIEW.md:98-127).
- QUESTION: Phase 83 sitting, P83-03 CR81-WR-03: the load-bearing leg at test_demo5_read_model.py:1557 disarms the rule with only the repeat plant, which the schema's uniqueItems also refuses. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch` in tests/test_demo5_read_model.py, RED first; the leg also runs over a branch with no downstream net and asserts on the recorder. Test-only.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_read_model.py::test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch
- RECOMMENDED: 1 -- a test that claims load-bearing coverage it does not have; test-only fix

### P83-04 -- CR81-WR-04
- HEADER: CR81-WR-04
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:128 -- routed by 82-DISCUSSION-LOG.md:41
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_citations.py:195 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the CR77-WR-04 leg exercises the test-local `_claim_form_parity` at test_demo5_citations.py:195, not the parity gate's own inline equality
- DETAIL: the planted control in `test_the_claim_form_is_demo0_reports` still uses its inline equality (test_demo5_citations.py:55-57); the leg proves a copy of the predicate (81-REVIEW.md:128-146).
- QUESTION: Phase 83 sitting, P83-04 CR81-WR-04: the CR77-WR-04 leg exercises the test-local `_claim_form_parity` at test_demo5_citations.py:195, not the parity gate's own inline equality. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The gate's inline equality still holds; the fix edits a test under the CR77-WR-04 byte-unchanged rule and needs that rule lifted by a ruling first (81-REVIEW.md:144).
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_claim_form_gate_and_its_leg_share_one_predicate` in tests/test_demo5_citations.py, RED first; `test_the_claim_form_is_demo0_reports` asserts `_claim_form_parity()` in place of its inline equality.
- FIX: tests/test_demo5_citations.py::test_the_claim_form_gate_and_its_leg_share_one_predicate
- RECOMMENDED: 1 -- the gate's inline equality still holds; the fix edits a test under the CR77-WR-04 byte-unchanged rule and needs that rule lifted by a ruling first

### P83-05 -- CR81-WR-05
- HEADER: CR81-WR-05
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:147 -- routed by 82-DISCUSSION-LOG.md:41
- STATUS AT HEAD: UNCHANGED -- tests/demo5_report_support.py:216 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the posix-root pattern at demo5_report_support.py:216 still misses Unicode, colon-prefixed and tilde absolute-path forms (not a regression)
- DETAIL: `(?<![\w#:/.~-])/` is the absolute-path class of the redaction gate the driver imports; the pre-phase two-segment pattern missed the same forms (81-REVIEW.md:147-176).
- QUESTION: Phase 83 sitting, P83-05 CR81-WR-05: the posix-root pattern at demo5_report_support.py:216 still misses Unicode, colon-prefixed and tilde absolute-path forms (not a regression). Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_posix_root_pattern_catches_unicode_colon_and_tilde_paths` in tests/test_demo5_report_hygiene.py, RED first; the pattern spares only URL schemes, requires one path character and adds a home-tilde class. D81-05 binds it: the three R81-P3 nodes and the pin re-run.
- FIX: tests/test_demo5_report_hygiene.py::test_the_posix_root_pattern_catches_unicode_colon_and_tilde_paths
- RECOMMENDED: 1 -- not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin

### P83-06 -- CR81-IN-01
- HEADER: CR81-IN-01
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:177 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_labels.py:436 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: demo5_labels.py:436 binds the retained index digest through `fixture_corpus_sha256` of the parsed manifest, not the sha256 of its stored bytes
- DETAIL: the run service defines `materialised_manifest_sha256` as the sha256 of the stored bytes; the IN-01 binding uses a different digest definition (81-REVIEW.md:177-189).
- QUESTION: Phase 83 sitting, P83-06 CR81-IN-01: demo5_labels.py:436 binds the retained index digest through `fixture_corpus_sha256` of the parsed manifest, not the sha256 of its stored bytes. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_retained_index_digest_is_bound_on_stored_bytes` in tests/test_demo5_labels.py, RED first; `build_results` binds on the sha256 of the stored manifest bytes. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- FIX: tests/test_demo5_labels.py::test_the_retained_index_digest_is_bound_on_stored_bytes
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-07 -- CR81-IN-02
- HEADER: CR81-IN-02
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:190 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_labels.py:286 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the retained pair's parsed shapes are never checked (`_supplied_kinds`, demo5_labels.py:286), and the GI-01 disclosure does not say so
- DETAIL: the retained-set bytes go through `_loads`, but their parsed shapes are not checked; the GI-01 disclosure omits the pair (81-REVIEW.md:190-201).
- QUESTION: Phase 83 sitting, P83-07 CR81-IN-02: the retained pair's parsed shapes are never checked (`_supplied_kinds`, demo5_labels.py:286), and the GI-01 disclosure does not say so. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_malformed_retained_pair_is_refused_with_a_code` in tests/test_demo5_read_model.py, RED first; the retained pair's shapes are checked and refused with a code, or the disclosure names them. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- FIX: tests/test_demo5_read_model.py::test_a_malformed_retained_pair_is_refused_with_a_code
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-08 -- CR81-IN-03
- HEADER: CR81-IN-03
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:202 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_read_model.py:39 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the docstring at demo5_read_model.py:39 still says R043 "still refuses a code its pattern rejects", though the read model refuses it first
- DETAIL: a stale docstring statement under GI-02 and R81-E1 (81-REVIEW.md:202-209).
- QUESTION: Phase 83 sitting, P83-08 CR81-IN-03: the docstring at demo5_read_model.py:39 still says R043 "still refuses a code its pattern rejects", though the read model refuses it first. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_read_model_docstring_states_r043_codes_are_refused_first` in tests/test_demo5_read_model.py, RED first; line 39 is reworded to say the read model refuses such codes first (GI-02, R81-E1). It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- FIX: tests/test_demo5_read_model.py::test_the_read_model_docstring_states_r043_codes_are_refused_first
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-09 -- CR81-IN-04
- HEADER: CR81-IN-04
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:210 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- tests/demo5_report_support.py:216 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the posix-root pattern at demo5_report_support.py:216 flags HTML closing tags, links and query strings such as `</details>` as posix roots
- DETAIL: false positives probed by the review with the venv interpreter (81-REVIEW.md:210-219); fail-closed, since a false positive refuses rather than passes.
- QUESTION: Phase 83 sitting, P83-09 CR81-IN-04: the posix-root pattern at demo5_report_support.py:216 flags HTML closing tags, links and query strings such as `</details>` as posix roots. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_posix_root_pattern_spares_html_links_and_queries` in tests/test_demo5_report_hygiene.py, RED first; the pattern also spares `<`, `(`, `]` and `=` context. D81-05 binds it: the three R81-P3 nodes and the pin re-run.
- FIX: tests/test_demo5_report_hygiene.py::test_the_posix_root_pattern_spares_html_links_and_queries
- RECOMMENDED: 1 -- not a regression; the real render and the seven fixture renders are clean; a pattern change reopens D81-05 and the pin

### P83-10 -- CR81-IN-05
- HEADER: CR81-IN-05
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:220 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_report.py:671 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: `derivation_count_problems` (test_demo5_report.py:671) counts every digit run on a line, and the sha256 oracle counts only attribute calls
- DETAIL: a ruling id such as D77-02 on a line naming DERIVATION_NAMES would read as two miscounts; `_is_content_digest_call` misses other call forms (81-REVIEW.md:220-234).
- QUESTION: Phase 83 sitting, P83-10 CR81-IN-05: `derivation_count_problems` (test_demo5_report.py:671) counts every digit run on a line, and the sha256 oracle counts only attribute calls. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_report_oracles_skip_ruling_ids_and_count_every_sha256_form` in tests/test_demo5_report.py, RED first; the oracle matches only number words or digits next to "names" and counts every sha256 call form.
- FIX: tests/test_demo5_report.py::test_the_report_oracles_skip_ruling_ids_and_count_every_sha256_form
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-11 -- CR81-IN-06
- HEADER: CR81-IN-06
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:235 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_labels.py:143 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: with the whole-id pattern at demo5_labels.py:143, label tokens such as `EMS-CTRL-0991` are no longer reported as malformed
- DETAIL: `\bEMS-CTRL-[0-9]{3}\b` skips partial tokens; the review says no fix is required (81-REVIEW.md:235-245).
- QUESTION: Phase 83 sitting, P83-11 CR81-IN-06: with the whole-id pattern at demo5_labels.py:143, label tokens such as `EMS-CTRL-0991` are no longer reported as malformed. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_partial_control_id_token_in_the_label_is_refused` in tests/test_demo5_labels.py, RED first; a separate check refuses any `EMS-CTRL-` token that is not a whole id. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- FIX: tests/test_demo5_labels.py::test_a_partial_control_id_token_in_the_label_is_refused
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-12 -- CR81-IN-07
- HEADER: CR81-IN-07
- SOURCE: .planning/phases/81-demo5-contract-hardening/81-REVIEW.md:246 -- routed by 82-DISCUSSION-LOG.md:53
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/demo5_labels.py:370 anchor found; diff since 46e480d53e exit 0
- EVIDENCE: the GI-05 refusal detail at demo5_labels.py:370 interpolates an input-derived `evidence_record_id` into its message
- DETAIL: the review says no fix is required now (81-REVIEW.md:246-end of section).
- QUESTION: Phase 83 sitting, P83-12 CR81-IN-07: the GI-05 refusal detail at demo5_labels.py:370 interpolates an input-derived `evidence_record_id` into its message. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_origin_refusal_detail_carries_no_record_id` in tests/test_demo5_labels.py, RED first; the id is dropped from the refusal detail. It touches demo5 src, so the real-render pin test joins the fix plan's last verify set.
- FIX: tests/test_demo5_labels.py::test_the_origin_refusal_detail_carries_no_record_id
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-13 -- CR82-WR-01
- HEADER: CR82-WR-01
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:168 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:393 anchor found; diff since e943400566 exit 1
- EVIDENCE: `deliver` (demo5_real_render.py:393) failures and a file-valued --output-dir escape the exit set 0/2/3/4/5/6 with a path-bearing traceback
- DETAIL: the driver changed after the review (82-04), and `def deliver(` is still found at :393 with the write uncontained (82-REVIEW.md:168-198).
- QUESTION: Phase 83 sitting, P83-13 CR82-WR-01: `deliver` (demo5_real_render.py:393) failures and a file-valued --output-dir escape the exit set 0/2/3/4/5/6 with a path-bearing traceback. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; the D82-01 order is kept, and the write and the directory probe are contained.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback
- RECOMMENDED: 1 -- a reachable path-bearing traceback outside the 0/2/3/4/5/6 exit set (SC1, D82-02)

### P83-14 -- CR82-WR-02
- HEADER: CR82-WR-02
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:199 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:360 anchor found; diff since e943400566 exit 1
- EVIDENCE: statements around the guarded detectors (`first.encode("utf-8")`, demo5_real_render.py:360) still raise uncaught for malformed results
- DETAIL: the rest of `check_counts` and its preamble are unguarded, and the guarded `derived_figures` step is unreachable for malformed results (82-REVIEW.md:199-230).
- QUESTION: Phase 83 sitting, P83-14 CR82-WR-02: statements around the guarded detectors (`first.encode("utf-8")`, demo5_real_render.py:360) still raise uncaught for malformed results. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; the preamble moves into a guarded step, and the `check_counts` call itself is guarded.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback
- RECOMMENDED: 1 -- a reachable path-bearing traceback outside the 0/2/3/4/5/6 exit set (SC1, D82-02)

### P83-15 -- CR82-WR-03
- HEADER: CR82-WR-03
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:231 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- tests/test_demo5_real_render_driver.py:126 anchor found; diff since e943400566 exit 1
- EVIDENCE: `runs.retained_run(base)` (test_demo5_real_render_driver.py:126) nests the fixture roots, so the main-level legs cannot tell the roots apart
- DETAIL: the store sits at `base/retained/caseN/store`, inside the other roots, so an overlap or listing leg passes whichever root is checked (82-REVIEW.md:231-255).
- QUESTION: Phase 83 sitting, P83-15 CR82-WR-03: `runs.retained_run(base)` (test_demo5_real_render_driver.py:126) nests the fixture roots, so the main-level legs cannot tell the roots apart. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_each_root_alone_overlapping_is_refused_by_main` in tests/test_demo5_real_render_driver.py, RED first; a layout with sibling roots shows each root alone refused by `main`. Test-only.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_each_root_alone_overlapping_is_refused_by_main
- RECOMMENDED: 1 -- a test that claims load-bearing coverage it does not have; test-only fix

### P83-16 -- CR82-WR-04
- HEADER: CR82-WR-04
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:256 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:406 anchor found; diff since e943400566 exit 1
- EVIDENCE: the `.partial` cleanup (demo5_real_render.py:406) and the errors-only refusal in `deliver` have no leg; `.partial` appears 0 times in the two test files
- DETAIL: the D82-01 docstring says the temporary name never outlives the call, and no test exercises it (82-REVIEW.md:256-272).
- QUESTION: Phase 83 sitting, P83-16 CR82-WR-04: the `.partial` cleanup (demo5_real_render.py:406) and the errors-only refusal in `deliver` have no leg; `.partial` appears 0 times in the two test files. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_deliver_leaves_no_partial_on_failure` in tests/test_demo5_real_render_driver.py, RED first; the write is made to fail in memory, and no `.partial` file may remain. Test-only.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_deliver_leaves_no_partial_on_failure
- RECOMMENDED: 1 -- a test that claims load-bearing coverage it does not have; test-only fix

### P83-17 -- CR82-WR-05
- HEADER: CR82-WR-05
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:273 -- routed by R82-E2
- STATUS AT HEAD: UNCHANGED -- tests/test_run_service_retained_gates.py:126 anchor found; diff since e943400566 exit 0
- EVIDENCE: `labels_retained_use_problems` (test_run_service_retained_gates.py:126) refuses eight things, but its plants prove four, one firing two rules
- DETAIL: four of the eight rules have no plant of their own (82-REVIEW.md:273-302).
- QUESTION: Phase 83 sitting, P83-17 CR82-WR-05: `labels_retained_use_problems` (test_run_service_retained_gates.py:126) refuses eight things, but its plants prove four, one firing two rules. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_each_labels_retained_use_rule_fires_alone` in tests/test_run_service_retained_gates.py, RED first; one plant per rule, each firing that rule alone. Test-only.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_run_service_retained_gates.py::test_each_labels_retained_use_rule_fires_alone
- RECOMMENDED: 1 -- a test that claims load-bearing coverage it does not have; test-only fix

### P83-18 -- CR82-IN-01
- HEADER: CR82-IN-01
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:303 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:333 anchor found; diff since e943400566 exit 1
- EVIDENCE: `_errored` (demo5_real_render.py:333) books a results, render or reverification failure as a `figures` hit
- DETAIL: a second figures failure also discards the detector results; diagnostic only (82-REVIEW.md:303-316).
- QUESTION: Phase 83 sitting, P83-18 CR82-IN-01: `_errored` (demo5_real_render.py:333) books a results, render or reverification failure as a `figures` hit. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_step_failure_is_booked_under_its_own_step` in tests/test_demo5_real_render_driver.py, RED first; `derived` is computed once before `check_counts`, and step failures are booked under their own step.
- FIX: tests/test_demo5_real_render_driver.py::test_a_step_failure_is_booked_under_its_own_step
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-19 -- CR82-IN-02
- HEADER: CR82-IN-02
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:317 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- tests/test_v67_run_package.py:644 anchor found; diff since e943400566 exit 1
- EVIDENCE: the R72-07 rows at test_v67_run_package.py:644 say U+017F and U+0131 "fold as NTFS does", which the measured volume contradicts
- DETAIL: the fold refuses them conservatively; the stated equivalence is wrong in the fail-closed direction (82-REVIEW.md:317-328).
- QUESTION: Phase 83 sitting, P83-19 CR82-IN-02: the R72-07 rows at test_v67_run_package.py:644 say U+017F and U+0131 "fold as NTFS does", which the measured volume contradicts. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_r72_07_over_fold_rows_are_stated_as_conservative` in tests/test_v67_run_package.py, RED first; the rows are reworded as deliberate over-folds, refused conservatively.
- FIX: tests/test_v67_run_package.py::test_the_r72_07_over_fold_rows_are_stated_as_conservative
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-20 -- CR82-IN-03
- HEADER: CR82-IN-03
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:329 -- routed by R82-E2
- STATUS AT HEAD: UNCHANGED -- tests/test_demo1a_profile_boundaries.py:1223 anchor found; diff since e943400566 exit 0
- EVIDENCE: the real-tree untracked-bypass test asserts `untracked_fallback_bypasses() == []` (test_demo1a_profile_boundaries.py:1223) without a non-empty population
- DETAIL: the docstring says Wave 2D's `evaluator_registry.py` is in the population, but the test does not assert it (82-REVIEW.md:329-340).
- QUESTION: Phase 83 sitting, P83-20 CR82-IN-03: the real-tree untracked-bypass test asserts `untracked_fallback_bypasses() == []` (test_demo1a_profile_boundaries.py:1223) without a non-empty population. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_untracked_bypass_population_is_not_empty` in tests/test_demo1a_profile_boundaries.py, RED first; the population is asserted non-empty, as D82-06 permits.
- FIX: tests/test_demo1a_profile_boundaries.py::test_the_untracked_bypass_population_is_not_empty
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-21 -- CR82-IN-04
- HEADER: CR82-IN-04
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:341 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- tests/test_demo5_real_render_driver.py:467 anchor found; diff since e943400566 exit 1
- EVIDENCE: the T-82-07 guard (`_inside(tree, "_run_main")`, test_demo5_real_render_driver.py:467) exempts calls inside every function named `_run_main`
- DETAIL: a nested function of that name would also be exempt (82-REVIEW.md:341-350).
- QUESTION: Phase 83 sitting, P83-21 CR82-IN-04: the T-82-07 guard (`_inside(tree, "_run_main")`, test_demo5_real_render_driver.py:467) exempts calls inside every function named `_run_main`. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_only_one_top_level_run_main_is_exempt` in tests/test_demo5_real_render_driver.py, RED first; only the single top-level `_run_main` is exempt, and exactly one must exist.
- FIX: tests/test_demo5_real_render_driver.py::test_only_one_top_level_run_main_is_exempt
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-22 -- CR82-IN-05
- HEADER: CR82-IN-05
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:351 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- tests/test_v67_run_package.py:1106 anchor found; diff since e943400566 exit 1
- EVIDENCE: `_draft_bytes` (test_v67_run_package.py:1106) turns every OSError from git into "draft absent"
- DETAIL: a missing git, a corrupt repository or a failed `rev-parse HEAD` all surface as the draft being absent (82-REVIEW.md:351-end of section).
- QUESTION: Phase 83 sitting, P83-22 CR82-IN-05: `_draft_bytes` (test_v67_run_package.py:1106) turns every OSError from git into "draft absent". Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_draft_bytes_reports_a_git_failure_as_itself` in tests/test_v67_run_package.py, RED first; only the `cat-file` failure for a missing path reads as absent, with `head_commit` checked first.
- FIX: tests/test_v67_run_package.py::test_draft_bytes_reports_a_git_failure_as_itself
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-23 -- K-1
- HEADER: K-1
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:62 -- routed by R82-E2
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:292 anchor found; diff since e943400566 exit 1
- EVIDENCE: `check_counts` still evaluates `claim_values(text)` outside `_guarded` (demo5_real_render.py:292)
- DETAIL: a known item of 82-REVIEW.md (listed, not counted); CR82-WR-02 covers the other unguarded statements around it.
- QUESTION: Phase 83 sitting, P83-23 K-1: `check_counts` still evaluates `claim_values(text)` outside `_guarded` (demo5_real_render.py:292). Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_claim_values_failure_is_a_hit_not_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; `claim_values` is evaluated inside a guarded step.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_a_claim_values_failure_is_a_hit_not_a_traceback
- RECOMMENDED: 1 -- a reachable path-bearing traceback outside the 0/2/3/4/5/6 exit set (SC1, D82-02)

### P83-24 -- K-2
- HEADER: K-2
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md:65 -- routed by R82-E2
- STATUS AT HEAD: UNCHANGED -- tests/test_v67_consumption_record.py:189 anchor found; diff since e943400566 exit 0
- EVIDENCE: the `_two_caller_store` docstring (test_v67_consumption_record.py:189) still says "`publish` renamed"; the fixture is now `_publish_exclusive`
- DETAIL: a known item of 82-REVIEW.md (listed, not counted); a stale docstring only.
- QUESTION: Phase 83 sitting, P83-24 K-2: the `_two_caller_store` docstring (test_v67_consumption_record.py:189) still says "`publish` renamed"; the fixture is now `_publish_exclusive`. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_two_caller_store_docstring_names_the_renamed_fixture` in tests/test_v67_consumption_record.py, RED first; the docstring names `_publish_exclusive`.
- FIX: tests/test_v67_consumption_record.py::test_the_two_caller_store_docstring_names_the_renamed_fixture
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-25 -- CR82G-WR-01
- HEADER: CR82G-WR-01
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:94 -- routed by R82-E3
- STATUS AT HEAD: UNCHANGED -- scripts/demo5_real_render.py:447 anchor found; diff since c756ac77df exit 0
- EVIDENCE: probe at HEAD, output dir inside the root: plain root 1 problem; `\\?\` and `\\localhost\C$` spellings of it 0 problems (`[]`), a fail-open
- DETAIL: `output_overlap_problems` applies the drive-letter rule to the output dir only (82-REVIEW-GAPS.md:94-139); probe on a local scratch dir, loopback only (T-83-14).
- QUESTION: Phase 83 sitting, P83-25 CR82G-WR-01: probe at HEAD, output dir inside the root: plain root 1 problem; `\\?\` and `\\localhost\C$` spellings of it 0 problems (`[]`), a fail-open. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Fix in Phase 83 (Recommended) || Phase 83 fix plan, before the freeze (D83-03): `test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` in tests/test_demo5_real_render_driver.py, RED first; the drive-letter rule applies to every resolved root, refusing when any root is not plain.
- OPTION 2: Accept || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling.
- FIX: tests/test_demo5_real_render_driver.py::test_a_non_plain_root_spelling_is_refused_by_the_overlap_check
- RECOMMENDED: 1 -- a reproduced fail-open of the overlap check (Task 1 probe)

### P83-26 -- CR82G-IN-01
- HEADER: CR82G-IN-01
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:140 -- routed by R82-E4
- STATUS AT HEAD: UNCHANGED -- scripts/demo5_real_render.py:447 anchor found; diff since c756ac77df exit 0
- EVIDENCE: a colon-bearing part (`root:x`) passes `output_overlap_problems` (demo5_real_render.py:447); no write follows, but `main` ends in a traceback
- DETAIL: the traceback carries the path; an alternate-data-stream spelling (82-REVIEW-GAPS.md:140-158).
- QUESTION: Phase 83 sitting, P83-26 CR82G-IN-01: a colon-bearing part (`root:x`) passes `output_overlap_problems` (demo5_real_render.py:447); no write follows, but `main` ends in a traceback. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_colon_bearing_output_part_is_refused` in tests/test_demo5_real_render_driver.py, RED first; the check also refuses any part after the drive that contains `:`.
- FIX: tests/test_demo5_real_render_driver.py::test_a_colon_bearing_output_part_is_refused
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-27 -- CR82G-IN-02
- HEADER: CR82G-IN-02
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:159 -- routed by R82-E4
- STATUS AT HEAD: UNCHANGED -- src/hayes_verify/run_service_entry.py:990 anchor found; diff since c756ac77df exit 0
- EVIDENCE: the `path_key` docstring (run_service_entry.py:990) still claims NTFS equivalence, which the measured volume contradicts in the fail-closed direction
- DETAIL: the fold is a superset of NTFS's upcase equivalence on the store volume (82-REVIEW-GAPS.md:159-184).
- QUESTION: Phase 83 sitting, P83-27 CR82G-IN-02: the `path_key` docstring (run_service_entry.py:990) still claims NTFS equivalence, which the measured volume contradicts in the fail-closed direction. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_path_key_docstring_states_a_superset_of_ntfs_equivalence` in tests/test_v67_run_package.py, RED first; the sentence is reworded to "a superset of NTFS's upcase equivalence on the store volume".
- FIX: tests/test_v67_run_package.py::test_the_path_key_docstring_states_a_superset_of_ntfs_equivalence
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-28 -- CR82G-IN-03
- HEADER: CR82G-IN-03
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:185 -- routed by R82-E4
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_real_render_driver.py:253 anchor found; diff since c756ac77df exit 0
- EVIDENCE: the junction leg's `finally: link.rmdir()` (test_demo5_real_render_driver.py:253) does not cover a process kill between creation and finally
- DETAIL: a killed process can leave a junction in the in-repository `.pytest-temp/`; the review says no fix is needed for correctness (82-REVIEW-GAPS.md:185-201).
- QUESTION: Phase 83 sitting, P83-28 CR82G-IN-03: the junction leg's `finally: link.rmdir()` (test_demo5_real_render_driver.py:253) does not cover a process kill between creation and finally. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_junction_leg_clears_a_leftover_junction_first` in tests/test_demo5_real_render_driver.py, RED first; the leg checks for a leftover junction at its start and clears it.
- FIX: tests/test_demo5_real_render_driver.py::test_the_junction_leg_clears_a_leftover_junction_first
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-29 -- CR82G-IN-04
- HEADER: CR82G-IN-04
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:202 -- routed by R82-E4
- STATUS AT HEAD: UNCHANGED -- scripts/demo5_real_render.py:461 anchor found; diff since c756ac77df exit 0
- EVIDENCE: the `isascii()` guard (demo5_real_render.py:461) has no leg; no test feeds a digit drive such as `1:` or a non-ASCII letter drive
- DETAIL: the guard is untested in both directions (82-REVIEW-GAPS.md:202-214).
- QUESTION: Phase 83 sitting, P83-29 CR82G-IN-04: the `isascii()` guard (demo5_real_render.py:461) has no leg; no test feeds a digit drive such as `1:` or a non-ASCII letter drive. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_digit_or_non_ascii_drive_is_refused` in tests/test_demo5_real_render_driver.py, RED first; overlap legs with a digit drive and a non-ASCII letter drive each give the not-drive-letter problem.
- FIX: tests/test_demo5_real_render_driver.py::test_a_digit_or_non_ascii_drive_is_refused
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-30 -- CR82G-IN-05
- HEADER: CR82G-IN-05
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md:215 -- routed by R82-E4
- STATUS AT HEAD: UNCHANGED -- scripts/demo5_real_render.py:457 anchor found; diff since c756ac77df exit 0
- EVIDENCE: a trailing-space component resolves to a `\\?\` form (`target.drive`, demo5_real_render.py:457) and is refused even outside every root
- DETAIL: fail-closed; the review says no fix is required (82-REVIEW-GAPS.md:215-end of section).
- QUESTION: Phase 83 sitting, P83-30 CR82G-IN-05: a trailing-space component resolves to a `\\?\` form (`target.drive`, demo5_real_render.py:457) and is refused even outside every root. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Info-level, fail-closed or diagnostic only, as the review states.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_real_trailing_space_component_takes_the_resolved_branch` in tests/test_demo5_real_render_driver.py, RED first; a real trailing-space leg is added next to the patched one.
- FIX: tests/test_demo5_real_render_driver.py::test_a_real_trailing_space_component_takes_the_resolved_branch
- RECOMMENDED: 1 -- info-level, fail-closed or diagnostic only, as the review states

### P83-31 -- A3
- HEADER: A3
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-RESEARCH.md:563 -- routed by D83-02 carry
- STATUS AT HEAD: CHANGED -- scripts/demo5_real_render.py:532 anchor found; diff since bb177324a2 exit 1
- EVIDENCE: failures in `build_inputs` (demo5_real_render.py:532) or the listing, such as a missing store file, end in a traceback with exit 1
- DETAIL: carry; no ruling covers it. 82-RESEARCH.md:563 (A3: outside D82-02's list, a traceback can print a path); 82-VERIFICATION.md:122 (out of scope by R82-P4; not asked).
- QUESTION: Phase 83 sitting, P83-31 A3: failures in `build_inputs` (demo5_real_render.py:532) or the listing, such as a missing store file, end in a traceback with exit 1. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. Outside D82-02's step list by R82-P4; a missing store file stops the driver before any write.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_a_build_inputs_or_listing_failure_exits_without_a_traceback` in tests/test_demo5_real_render_driver.py, RED first; `build_inputs` and listing failures are contained in a coded exit without a traceback.
- FIX: tests/test_demo5_real_render_driver.py::test_a_build_inputs_or_listing_failure_exits_without_a_traceback
- RECOMMENDED: 1 -- outside D82-02's step list by R82-P4; a missing store file stops the driver before any write

### P83-32 -- OBS82-V-01
- HEADER: OBS82-V-01
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-VERIFICATION.md:96 -- routed by D83-02 carry
- STATUS AT HEAD: UNCHANGED -- tests/suite_estimates.json:48 anchor found; diff since 9aecb4430a exit 0
- EVIDENCE: suite_estimates.json:48 records the driver file as "8 passed in 2.70s"; it now defines 9 tests, and shard-1 still records collected 311
- DETAIL: carry; no ruling covers it. 82-VERIFICATION.md:96 (info: the shard records lag the tree after 82-04 added a ninth driver test).
- QUESTION: Phase 83 sitting, P83-32 OBS82-V-01: suite_estimates.json:48 records the driver file as "8 passed in 2.70s"; it now defines 9 tests, and shard-1 still records collected 311. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The end suite re-measures every shard, and D83-05 records the seconds without writing them back.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_shard_estimates_count_every_driver_test` in tests/test_suite_shard_partition.py, RED first; the driver entry in tests/suite_estimates.json is corrected. It edits tests/suite_estimates.json only; tests/suite_shards.json stays unchanged under D83-05.
- FIX: tests/test_suite_shard_partition.py::test_the_shard_estimates_count_every_driver_test
- RECOMMENDED: 1 -- the end suite re-measures every shard, and D83-05 records the seconds without writing them back

### P83-33 -- CHECKER-W-1
- HEADER: CHECKER-W-1
- SOURCE: .planning/phases/82-driver-run-service-test-hardening/82-EXECUTION-RULINGS.md:64 -- routed by D83-02 carry
- STATUS AT HEAD: UNCHANGED -- tests/test_demo5_real_render.py:250 anchor found; diff since 15eba784ff exit 0
- EVIDENCE: `import_problems` (test_demo5_real_render.py:232) admits any hayes_verify import, so the allowlist test at :250 pins no run-service edge
- DETAIL: carry; no ruling covers it. The plan-checker's W-1 for 82-04 (a durable driver import-allowlist assertion): 82-04-PLAN.md:609 (T-82-64: `import_problems` admits any `hayes_verify` import), 82-EXECUTION-RULINGS.md:64, 82-VERIFICATION.md:121 and :140. The id CHECKER-W-1 is an agent pick, not a ruling.
- QUESTION: Phase 83 sitting, P83-33 CHECKER-W-1: `import_problems` (test_demo5_real_render.py:232) admits any hayes_verify import, so the allowlist test at :250 pins no run-service edge. Accept it as it stands, or fix it in Phase 83 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, and its section B row reads ACCEPTED citing this ruling. The allowlist test exists and runs in the Phase 83 end suite; 82-04's import diff gate showed 0 new imports.
- OPTION 2: Fix in Phase 83 || Phase 83 fix plan, before the freeze (D83-03): `test_the_driver_import_allowlist_is_pinned_without_the_store` in tests/test_demo5_real_render_driver.py, RED first; a durable assertion pins the driver's exact import set, `hayes_verify` modules included.
- FIX: tests/test_demo5_real_render_driver.py::test_the_driver_import_allowlist_is_pinned_without_the_store
- RECOMMENDED: 1 -- the allowlist test exists and runs in the Phase 83 end suite; 82-04's import diff gate showed 0 new imports
