# Phase 50 -- the Nyquist residual question packet (D50-13, HNYQ-01)

Status: prepared by an agent (the plan 50-12 Task 1 executor). This packet rules on nothing and
records no answer. It holds the exact questions the orchestrator asks the developer at plan 50-12
Task 2, with its own `AskUserQuestion`, pasted unchanged. No option in this packet is labelled
"(Recommended)", and the packet makes no recommendation: had one been made, it would be the
agent's recommendation with its basis stated under the question, not a ruling, and selecting it
would be the developer's act. The standing instruction "keep going unattended" rules none of these
questions, and `workflow.auto_advance` does not apply (S16). The record is written only by
`50-CHECKPOINT-NYQ-CHECK.py.txt --render`, which reads the `- Header:`, `- File:`, `- Question:`
and `- Option` lines below; the other lines are notes for the reader.

Each file question quotes every gap the committed map lists for that file, verbatim, from
`50-NYQUIST-MAP.md` § Gaps (committed at `1903577c33`, written by code, ruling on nothing), each
as `(n)`, the map's gap line in backticks, and its `50-NYQUIST-MAP.md:<line>`. The check compares
those quotes with the map, line for line. The map lists gaps in five files: 40 (10), 43 (2), 44
(7), 45 (4) and 46 (10), 33 in all; 41 and 42 have none and get no question.

The two option labels of every file question are fixed literals. `50-NYQUIST-CHECK.py.txt`
matches them exactly in its Approval exemption (`50-12-PLAN.md` § Q8 ledger row 2), so they must
be pasted unchanged. A typed "Other" answer counts as neither accept nor reject: it is recorded
verbatim and re-asked, and closes nothing.

Call plan (`50-12-PLAN.md` § Pre-registered ground truth): files with gaps in number order, then
`NYQ cite` last, at most four questions per call. Call 1 asks `NYQ 40`, `NYQ 43`, `NYQ 44` and
`NYQ 45`. Call 2 asks `NYQ 46` and `NYQ cite`.

## Call 1

### NYQ 40

- Header: NYQ 40
- File: 40-VALIDATION.md
- Question: Accept as ruled residuals, or carry open to Phase 51: the 10 remaining Nyquist gaps of 40-VALIDATION.md, each quoted verbatim from the committed map's `## Gaps` (50-NYQUIST-MAP.md:149-160, written by code at 1903577c33; it rules on nothing): (1) `40-VALIDATION.md:57 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:151); (2) `40-VALIDATION.md:58 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:152); (3) `40-VALIDATION.md:65 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:153); (4) `40-VALIDATION.md:66 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:154); (5) `40-VALIDATION.md:67 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:155); (6) `40-VALIDATION.md:68 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:156); (7) `40-VALIDATION.md:72 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:157); (8) `40-VALIDATION.md:73 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:158); (9) `40-VALIDATION.md:75 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:159); (10) `40-VALIDATION.md:76 -- no test reference -- stale-green` (50-NYQUIST-MAP.md:160). Reading the reasons: `no test reference` means the row names no test; `stale-green` means the row reads ✅ but no passing test backs it, which is true of all ten here (50-NYQUIST-MAP.md:207-216). The file's flags read nyquist_compliant false, wave_0_complete false (50-NYQUIST-MAP.md:220), and plan 50-11 left them so. Accept these 10 gaps as developer-ruled residuals of 40-VALIDATION.md (D50-13), or carry them open to Phase 51?
- Option 1 (accept) label: Accept as ruled residuals
- Option 1 (accept) description: The 10 listed gaps of 40-VALIDATION.md stay as they are and are recorded in 50-CHECKPOINT-NYQ.md as developer-ruled residuals, citing this ruling (D50-13). The file's flags stay as plan 50-11 left them (nyquist_compliant false, wave_0_complete false). No row, test or code changes; the last line changes only as the NYQ cite answer rules.
- Option 2 (carry) label: Do not accept; carry open to Phase 51
- Option 2 (carry) description: The 10 listed gaps of 40-VALIDATION.md are not accepted and are carried to the Phase 51 packet as open items. Nothing in 40-VALIDATION.md changes for them in Phase 50 (the last line only as the NYQ cite answer rules), and any Phase 51 change comes back for ruling (Q8).

### NYQ 43

- Header: NYQ 43
- File: 43-VALIDATION.md
- Question: Accept as ruled residuals, or carry open to Phase 51: the 2 remaining Nyquist gaps of 43-VALIDATION.md, each quoted verbatim from the committed map's `## Gaps` (50-NYQUIST-MAP.md:170-173, written by code at 1903577c33; it rules on nothing): (1) `43-VALIDATION.md:53 -- no test reference` (50-NYQUIST-MAP.md:172); (2) `43-VALIDATION.md:73 -- failing: tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected, tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value, tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected, tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (50-NYQUIST-MAP.md:173). Reading the reasons: `no test reference` means the row names no test; `failing:` names the nodes of the row's reference that did not read PASSED in the two committed node lists (50-08-RUN-NODES.txt, 50-09-RUN-NODES.txt). Neither gap is stale-green. The file's flags read nyquist_compliant true, wave_0_complete false (50-NYQUIST-MAP.md:223), and plan 50-11 left them so. Accept these 2 gaps as developer-ruled residuals of 43-VALIDATION.md (D50-13), or carry them open to Phase 51?
- Option 1 (accept) label: Accept as ruled residuals
- Option 1 (accept) description: The 2 listed gaps of 43-VALIDATION.md stay as they are and are recorded in 50-CHECKPOINT-NYQ.md as developer-ruled residuals, citing this ruling (D50-13). The file's flags stay as plan 50-11 left them (nyquist_compliant true, wave_0_complete false). No row, test or code changes; the last line changes only as the NYQ cite answer rules.
- Option 2 (carry) label: Do not accept; carry open to Phase 51
- Option 2 (carry) description: The 2 listed gaps of 43-VALIDATION.md are not accepted and are carried to the Phase 51 packet as open items. Nothing in 43-VALIDATION.md changes for them in Phase 50 (the last line only as the NYQ cite answer rules), and any Phase 51 change comes back for ruling (Q8).

### NYQ 44

- Header: NYQ 44
- File: 44-VALIDATION.md
- Question: Accept as ruled residuals, or carry open to Phase 51: the 7 remaining Nyquist gaps of 44-VALIDATION.md, each quoted verbatim from the committed map's `## Gaps` (50-NYQUIST-MAP.md:175-183, written by code at 1903577c33; it rules on nothing): (1) `44-VALIDATION.md:56 -- unresolved tests/test_run_service_duplicate.py -k not_intact` (50-NYQUIST-MAP.md:177); (2) `44-VALIDATION.md:58 -- unresolved tests/test_run_service_ledger.py -k at_most_once` (50-NYQUIST-MAP.md:178); (3) `44-VALIDATION.md:59 -- unresolved tests/test_run_service_ledger.py -k race` (50-NYQUIST-MAP.md:179); (4) `44-VALIDATION.md:60 -- unresolved tests/test_run_service_ledger.py -k "read_consumed_ids or link"` (50-NYQUIST-MAP.md:180); (5) `44-VALIDATION.md:62 -- unresolved tests/test_run_service_resume.py -k failed_then_new_request` (50-NYQUIST-MAP.md:181); (6) `44-VALIDATION.md:63 -- unresolved tests/test_run_service_resume.py -k order` (50-NYQUIST-MAP.md:182); (7) `44-VALIDATION.md:65 -- unresolved tests/test_run_service_resume.py -k authorization_refused` (50-NYQUIST-MAP.md:183). Reading the reasons: `unresolved <reference>` means the map's code (50-NYQUIST-CHECK.py.txt `resolve`) could not resolve the row's reference to any test node in the two committed node lists, so no passing node backs the row. None of the seven is stale-green. The file's flags read nyquist_compliant false, wave_0_complete false (50-NYQUIST-MAP.md:224), and plan 50-11 left them so. Accept these 7 gaps as developer-ruled residuals of 44-VALIDATION.md (D50-13), or carry them open to Phase 51?
- Option 1 (accept) label: Accept as ruled residuals
- Option 1 (accept) description: The 7 listed gaps of 44-VALIDATION.md stay as they are and are recorded in 50-CHECKPOINT-NYQ.md as developer-ruled residuals, citing this ruling (D50-13). The file's flags stay as plan 50-11 left them (nyquist_compliant false, wave_0_complete false). No row, test or code changes; the last line changes only as the NYQ cite answer rules.
- Option 2 (carry) label: Do not accept; carry open to Phase 51
- Option 2 (carry) description: The 7 listed gaps of 44-VALIDATION.md are not accepted and are carried to the Phase 51 packet as open items. Nothing in 44-VALIDATION.md changes for them in Phase 50 (the last line only as the NYQ cite answer rules), and any Phase 51 change comes back for ruling (Q8).

### NYQ 45

- Header: NYQ 45
- File: 45-VALIDATION.md
- Question: Accept as ruled residuals, or carry open to Phase 51: the 4 remaining Nyquist gaps of 45-VALIDATION.md, each quoted verbatim from the committed map's `## Gaps` (50-NYQUIST-MAP.md:185-190, written by code at 1903577c33; it rules on nothing): (1) `45-VALIDATION.md:45 -- no test reference` (50-NYQUIST-MAP.md:187); (2) `45-VALIDATION.md:59 -- no test reference` (50-NYQUIST-MAP.md:188); (3) `45-VALIDATION.md:60 -- no test reference` (50-NYQUIST-MAP.md:189); (4) `45-VALIDATION.md:61 -- no test reference` (50-NYQUIST-MAP.md:190). Reading the reasons: `no test reference` means the row names no test. None of the four is stale-green. The file's flags read nyquist_compliant true, wave_0_complete false (50-NYQUIST-MAP.md:225), and plan 50-11 left them so. Accept these 4 gaps as developer-ruled residuals of 45-VALIDATION.md (D50-13), or carry them open to Phase 51?
- Option 1 (accept) label: Accept as ruled residuals
- Option 1 (accept) description: The 4 listed gaps of 45-VALIDATION.md stay as they are and are recorded in 50-CHECKPOINT-NYQ.md as developer-ruled residuals, citing this ruling (D50-13). The file's flags stay as plan 50-11 left them (nyquist_compliant true, wave_0_complete false). No row, test or code changes; the last line changes only as the NYQ cite answer rules.
- Option 2 (carry) label: Do not accept; carry open to Phase 51
- Option 2 (carry) description: The 4 listed gaps of 45-VALIDATION.md are not accepted and are carried to the Phase 51 packet as open items. Nothing in 45-VALIDATION.md changes for them in Phase 50 (the last line only as the NYQ cite answer rules), and any Phase 51 change comes back for ruling (Q8).

## Call 2

### NYQ 46

- Header: NYQ 46
- File: 46-VALIDATION.md
- Question: Accept as ruled residuals, or carry open to Phase 51: the 10 remaining Nyquist gaps of 46-VALIDATION.md, each quoted verbatim from the committed map's `## Gaps` (50-NYQUIST-MAP.md:192-203, written by code at 1903577c33; it rules on nothing): (1) `46-VALIDATION.md:46 -- unresolved ::test_every_figure_traces_to_its_source` (50-NYQUIST-MAP.md:194); (2) `46-VALIDATION.md:47 -- unresolved ::test_the_packet_carries_no_ruling_and_no_unmeasured_figure` (50-NYQUIST-MAP.md:195); (3) `46-VALIDATION.md:48 -- unresolved ::test_every_quote_block_equals_its_source` (50-NYQUIST-MAP.md:196); (4) `46-VALIDATION.md:49 -- unresolved ::test_the_debt_section_separates_ruled_asked_and_listed` (50-NYQUIST-MAP.md:197); (5) `46-VALIDATION.md:51 -- unresolved ::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` (50-NYQUIST-MAP.md:198); (6) `46-VALIDATION.md:52 -- unresolved ::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` (50-NYQUIST-MAP.md:199); (7) `46-VALIDATION.md:53 -- unresolved ::test_apply_answers_refuses_what_it_cannot_store` (50-NYQUIST-MAP.md:200); (8) `46-VALIDATION.md:54 -- unresolved -k load_bearing` (50-NYQUIST-MAP.md:201); (9) `46-VALIDATION.md:55 -- unresolved ::test_claude_md_is_unchanged_over_committed_trees` (50-NYQUIST-MAP.md:202); (10) `46-VALIDATION.md:57 -- unresolved ::test_no_answer_value_starts_a_run` (50-NYQUIST-MAP.md:203). Reading the reasons: `unresolved <reference>` means the map's code (50-NYQUIST-CHECK.py.txt `resolve`) could not resolve the row's reference to any test node in the two committed node lists, so no passing node backs the row. None of the ten is stale-green. The file's flags read nyquist_compliant true, wave_0_complete false (50-NYQUIST-MAP.md:226), and plan 50-11 left them so. Accept these 10 gaps as developer-ruled residuals of 46-VALIDATION.md (D50-13), or carry them open to Phase 51?
- Option 1 (accept) label: Accept as ruled residuals
- Option 1 (accept) description: The 10 listed gaps of 46-VALIDATION.md stay as they are and are recorded in 50-CHECKPOINT-NYQ.md as developer-ruled residuals, citing this ruling (D50-13). The file's flags stay as plan 50-11 left them (nyquist_compliant true, wave_0_complete false). No row, test or code changes; the last line changes only as the NYQ cite answer rules.
- Option 2 (carry) label: Do not accept; carry open to Phase 51
- Option 2 (carry) description: The 10 listed gaps of 46-VALIDATION.md are not accepted and are carried to the Phase 51 packet as open items. Nothing in 46-VALIDATION.md changes for them in Phase 50 (the last line only as the NYQ cite answer rules), and any Phase 51 change comes back for ruling (Q8).

### NYQ cite

- Header: NYQ cite
- File: none
- Question: May each VALIDATION file's last line `**Approval:** pending` be rewritten in place, one line for one line, to cite this record (D50-13 does not name that line)? The seven lines are 40-VALIDATION.md:110, 41-VALIDATION.md:86, 42-VALIDATION.md:86, 43-VALIDATION.md:109, 44-VALIDATION.md:112, 45-VALIDATION.md:98 and 46-VALIDATION.md:90 (50-PREREGISTRATION-ADDENDUM.md § F). If rewritten, each takes exactly one of the two forms of 50-12-PLAN.md § Q8 ledger row 2, written by code (plan 50-12 Task 3), with no other byte of the file changed. If left, the seven files keep `**Approval:** pending` and this record alone carries the outcome.
- Option 1 (cite) label: Rewrite the Approval line
- Option 1 (cite) description: Each of the seven last lines becomes `**Approval:** Nyquist-compliant (50-NYQUIST-MAP.md)` for a file the map lists with no gap (41, 42), or `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ <nn>): <outcome>` for a file with gaps (40, 43, 44, 45, 46), where <nn> is the file's own number and <outcome> is the selected label verbatim, `not ruled`, or `typed answer, re-asked`. One line for one line, by code, line count unchanged.
- Option 2 (leave) label: Leave the VALIDATION files; the record alone carries the outcome
- Option 2 (leave) description: No byte of 40..46-VALIDATION.md changes in plan 50-12. Each keeps its last line `**Approval:** pending`, and 50-CHECKPOINT-NYQ.md alone records the developer's rulings on the gaps.
