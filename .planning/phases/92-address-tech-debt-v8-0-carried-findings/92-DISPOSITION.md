# Phase 92: AUD80 disposition table (D92-10, D92-11)

Agent-written record (92-08). It rules on nothing. Every ACCEPTED row cites a developer ruling already recorded;
every FIXED or PINNED row cites the commit and the named test from the plan SUMMARY that names it.

Check command (D92-10), run from the repository root:

`./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-disposition-check.py .planning/v8.0-MILESTONE-AUDIT.md .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-DISPOSITION.md`

CHECK_SHA `539dd6b16e8f0b47976b562a2c61e073b60f096c45fb6728f35f57c5f22f5692`. It derives 45 ids from the audit
frontmatter `needs_developer_ruling`, adds the group rows SECTION-E and RCKEY-02, and must print
`IDS 45 MISSING 0 [] EXTRA 0 [] COUNTS True` and exit 0.

Ruling records cited: `92-RULINGS.md` (R92-01 for D92-05, R92-02 for D92-02, R92-03 for D92-08),
`92-SITTING-D92-06.md` (R92-S1..S4), D89-02 (kept by D92-07), `92-RUN-RULINGS.md` (R92-E01). Test runs: the
touched-shard run at FROZEN92 305ad58be9 (`92-RUN-RECORD.md`, FINDINGS 0, d0002982c2).

| Id | Disposition | Evidence |
|----|-------------|----------|
| AUD80-1 | see the finding rows below | CR91-*, CR91C-*, CR91R-*, CR90-*, CR90G2-*, CR89-*, CR89G-*, G2I-03, R7-IN-* rows |
| AUD80-2 | FIXED | 92-01 C92-X 7b85162a2d and C92-G bbc385c523; `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals` and `test_the_entry_reach_allowlist_is_load_bearing`, PASSED at FROZEN92 (92-RUN-RECORD FINDINGS 0); R91-E03 accept superseded for this node (D92-02, R92-02, R92-S2) |
| AUD80-3 | REVIEWED | 92-REVIEW.md 9238a9b46b (D92-03), Critical 0, so no gap plan (no 92-09); Warning/Info carried under R86-STOP-01, listed below |
| AUD80-4 | NOTED | destination "v8.0 close note" (D92-11): (a) R91-W05 usability on a partial walk, (b) CHECK91 changed after FROZEN1 (R91-E04), (c) Phase 88 agent picks T-88-78 / T-88-99 (subst, `\\127.0.0.1` / `\\?\UNC` untested) |
| AUD80-5 | NOTED | destination "v8.0 close note" (D92-11): the `requirements-contributed` metadata; no record or SUMMARY edited |
| AUD80-6 | see R7-IN, SECTION-E and RCKEY-02 rows | R92-03 (D92-08); 92-03 (D92-09) |
| CR91-WR-01 | FIXED | 92-02 dfd8c7960b (RED) and 50a276f2f6 (fix), D92-01; `test_an_approval_with_a_lone_surrogate_approver_is_a_problem`, `test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read`, `test_a_planted_lone_surrogate_approval_is_refused_not_a_dropped_connection` |
| CR91-WR-02 | FIXED as a pin | 92-02 17a88a8011, D92-04; `test_a_held_result_for_another_run_id_is_not_shown`, `test_run_status_does_not_link_another_runs_held_start_result`, `test_the_held_result_run_filter_is_load_bearing` |
| CR91-IN-01 | FIXED | 92-04 3fe9d5864e; `test_a_non_fixture_run_status_keeps_the_held_start_result_link`, `test_the_non_fixture_refusal_links_are_load_bearing` |
| CR91-IN-02 | FIXED | 92-04 3fe9d5864e; `test_the_start_result_page_explains_a_refused_ledger_read_after_a_start`, `test_the_start_result_explanation_is_load_bearing` |
| CR91-IN-03 | FIXED by comment | 92-05 495d4528cb; `92-astequal.py` AST_EQUAL (comment-only) |
| CR91-IN-04 | FIXED by comment | 92-05 495d4528cb; `92-astequal.py` AST_EQUAL (comment-only) |
| CR91-IN-05 | ACCEPTED | R92-S1: accepted residual, no code change |
| CR91C-WR-01 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-WR-02 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-WR-03 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-IN-01 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-IN-02 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-IN-03 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-IN-04 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91C-IN-05 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-WR-01 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-WR-02 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-IN-01 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-IN-02 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-IN-03 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-IN-04 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR91R-IN-05 | ACCEPTED | R92-01 (D92-05): checker spent; no CHECK91 byte edited |
| CR90-IN-01 | FIXED | 92-04 ae082ad714, R92-S3 (six exact-pair exemptions); `test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs`, `test_the_forbidden_reach_sweep_is_load_bearing` |
| CR90-IN-02 | FIXED by comment | 92-05 495d4528cb; `92-astequal.py` AST_EQUAL (comment-only) |
| CR90-IN-03 | FIXED | 92-05 81c2943356; `test_the_truncation_note_names_the_cap`, `test_the_truncation_note_is_load_bearing` |
| CR90-IN-04 | FIXED by comment | 92-05 495d4528cb; `92-astequal.py` AST_EQUAL (comment-only) |
| CR90-IN-07 | FIXED | 92-04 ae082ad714; `test_console_inspection_passes_no_retained_set_and_no_consumption`, `test_the_inspection_argument_shape_check_is_load_bearing` |
| CR90G2-IN-02 | FIXED | 92-04 3fe9d5864e; `test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link`, `test_the_export_page_withholds_the_report_on_a_generic_report_step_error` |
| CR89-IN-05 | FIXED | 92-05 7fedcaa598, R92-S4 (`_ConsoleServer`, `daemon_threads = False`); `test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads`, `test_the_console_server_class_is_load_bearing` |
| CR89-IN-06 | FIXED in part | 92-05 7fedcaa598, R92-S4 (`allow_reuse_address = False`); `test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads`, `test_a_ctrl_c_closes_the_server_once_and_exits_zero`; the exit code after Ctrl-C stays 0 and is not fixed (disclosed) |
| CR89-IN-11 | FIXED by comment | 92-05 495d4528cb; `92-astequal.py` AST_EQUAL (comment-only) |
| CR89G-IN-04 | FIXED | 92-04 ae082ad714; `test_every_route_response_carries_the_security_headers` |
| G2I-03 | ACCEPTED | D89-02, kept by D92-07; no new ruling, no code |
| R7-IN-01 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| R7-IN-02 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| R7-IN-03 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| R7-IN-04 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| R7-IN-05 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| R7-IN-06 | ACCEPTED | R92-03 (D92-08): accepted and closed; no cited file edited |
| SECTION-E | ACCEPTED | 43 section-E ids, R92-03 (D92-08): accepted and closed; no cited file edited |
| RCKEY-02 | PINNED | 9 rows, 92-03 7f542ecd10 (D92-09); `test_the_rckey02_carried_sites_still_escape_uncoded`, `test_the_rckey02_wrong_typed_keys_beyond_the_two_are_coded`, `test_the_rckey02_pins_are_load_bearing` |

## Disclosures

- **R90-P2 widening (R92-S3).** CR90-IN-01 widened the R90-P2 exemption set to six exact pairs, among them
  `("consumed", "read_consumed_ids")`, pinned by `test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs`.
- **CR89-IN-06 is a partial fix (R92-S4).** Address reuse is refused, but the exit code after Ctrl-C stays 0; that
  part of the finding is not fixed.
- **RCKEY-02 row 9 is pinned as measured.** The audit wording overstates it: only 2 of the 11 wrong-typed keys escape
  uncoded (92-03). The 92-03 sweep found nothing beyond the Phase 87 list (`SWEEP_BEYOND_ROWS none`).
- **Replaced composition-tuple entry (92-05).** The plan's one stated exception, disclosed in 92-05-SUMMARY.
- **Tree-side `post_69_tree` design (92-01).** An agent pick, not a ruling (see CR92-WR-02 below).
- **Touched-shard set (92-07).** Shards 3, 4 and 6 were run at FROZEN92 305ad58be9, not the full suite (research A5,
  D92-12); FINDINGS 0 against 91-CLASS-END.txt.
- **R92-E01 (92-RUN-RULINGS.md, ruled "Accept").** Shard 3's `test_new_summaries_carry_a_requirements_completed_list`
  is red because two 92-05-SUMMARY.md frontmatter lines carry a word the test refuses. Accepted residual; it is not
  one of the 45 ids.
- **CHECK91 id count.** The ranges D92-05 names expand to 15 ids, not "18"; the two CHECK91 review files hold exactly
  15 distinct CR91C-/CR91R- ids. R92-01 keeps "18" as worded and lists the 15. No ruling text is changed.
- **Console-src provenance, for the v8.0 close.** D91-16's "no src difference" holds only up to FROZEN1 641da05b57.
  Phase 92 changed `demo6_console*.py` after the walked commit d3507359ea, with no re-walk (research OQ4).

## D92-03 review findings carried (R86-STOP-01)

Carried to the v8.0 close (92-06-SUMMARY); none is a Critical.

- CR92-WR-01: with `daemon_threads = False` and no handler timeout, one idle or half-open connection blocks
  `server_close` after Ctrl-C without limit. It bears on the R92-S4 fix.
- CR92-WR-02: `post_69_tree` cannot admit a second ruled edit of the same path.
- CR92-IN-01: the server-side held-result mutants never run the test they are said to guard.
- CR92-IN-02: the RCKEY-02 deletion sweep pins (kind, key), not the escaping class.
- CR92-IN-03: the truncation-note load-bearing test prints its RED line by hand.
- CR92-IN-04: implicit string concatenation in the `RULING_FILES` entry.
- CR92-IN-05: a browser that sends no `Sec-Fetch-Site` cannot POST under the null-Origin rule.
