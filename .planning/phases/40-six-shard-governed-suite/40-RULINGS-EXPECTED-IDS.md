# Phase 40 -- Developer rulings on the two DEMO-0 provenance ids (plan 40-09)

Asked on 2026-10-16 by the orchestrator's own AskUserQuestion in the main session, one question per call. Each selection below is written verbatim; a typed answer is written as Other followed by the typed text, verbatim, between two lines of four backticks, and approves nothing. This record does not edit, re-rule or re-verify 40-CHECKPOINT-SHARD-EDITS.md (R40 c9efeddc27) or any earlier Phase 40 ruling record. The question text and options are copied from 40-09-PLAN.md § The questions; this record holds no recommendation.

## Q1, header "Ids edit" (verbatim)

Your Q6 ruling (40-RULINGS-PASS1-ACCEPT.md) lists the two test_demo0_summary provenance ids as known failures. This asks for your ruling on the two code edits that carry it out; nothing is edited before your answer. X1 (scripts/suite_shard_tools.py, the node EXPECTED_FAILED_IDS, which R40 signs under item E7a): its value becomes KNOWN_FAILED_IDS + S13_TIMEOUT_IDS + a literal tuple of tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected and tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value, thirteen ids in all. No other node of the file changes: KNOWN_FAILED_IDS keeps nine and S13_TIMEOUT_IDS two, so the Phase 39 test and its record keep their eleven; union-check, measure-record and the record field known_failed_ids then expect thirteen. X2 (tests/test_suite_shard_six_tools.py): every assertion that pins eleven pins thirteen, and the plant figures that follow from it change (12, 17, 18 and 'failed 11' become 14, 19, 20 and 'failed 13'); test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids keeps its name (D40-07) and asserts thirteen; the module docstring's first line and its sentence on the expected ids say thirteen, with its line count unchanged; two tests are added, with the imports they need, one pinning the two ids by literal and one showing in memory that the union check reports them as unexpected under the eleven-id rule and as absent when they pass. Stated effects: while the EMS checkout differs from the DEMO-0 record the two tests fail and the run counts that as expected, so neither gates anything; test_a_stale_provenance_value_is_detected stops at its first assertion, so its planted stale-value control does not run; if EMS matches the record again, both pass, union-check reports them absent, and that is a stop for you. `Approve` means X1 and X2 may be made as stated, and no other edit. `Not ruling now` leaves both unmade and the fifth pass does not start. A typed answer is recorded verbatim and approves nothing.

Options offered:
1. "Approve": X1 and X2 may be made exactly as stated; nothing else is covered.
2. "Not ruling now": X1 and X2 are not made; the fifth pass does not start.

**Selection (verbatim):** "Approve"

## Q2, header "Plan text" (verbatim)

Four documents say eleven where the run will now expect thirteen. This asks for your ruling on editing them; R40, 40-CONTEXT.md and every ruling record stay as they are. X3 (40-07-PLAN.md): its five statements of eleven (the D40-13 must-have, the union-check acceptance criterion, the verification, the success criterion and threat T-40-49) say thirteen, the eleven known ids and the two DEMO-0 provenance ids, from the fifth pass on; one line each, line count unchanged. X4 (40-08-PLAN.md): it runs after 40-09 (its depends_on and wave); its must-have on PROBLEMS 0 names the fifth pass; its Task 1 verify and acceptance expect 13 failed ids; its planned test test_the_failed_ids_are_exactly_the_eleven, which does not exist yet, is named test_the_failed_ids_are_exactly_the_thirteen in its behavior line and in threat T-40-62; its verification and success criterion say thirteen; line count unchanged. X5 (.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md, item E9): lines 171-172 are replaced by two lines, written out in 40-09-PLAN.md, saying that the expected failed set is the thirteen ids of EXPECTED_FAILED_IDS, which include the two provenance ids of tests/test_demo0_summary.py; line count unchanged. X6 (ROADMAP.md, Phase 40 criterion 3, edited by the orchestrator by hand): 'the eleven known ids' becomes 'the eleven known ids and the two DEMO-0 provenance ids (40-09)'. D40-13 in 40-CONTEXT.md is not edited; this record states that for Phase 40, from the fifth pass on, its 'eleven known ids' reads as these thirteen. `Approve` means X3 to X6 may be made as stated, and no other edit. `Not ruling now` leaves them unmade and the fifth pass does not start. A typed answer is recorded verbatim and approves nothing.

Options offered:
1. "Approve": X3 to X6 may be made exactly as stated; nothing else is covered.
2. "Not ruling now": X3 to X6 are not made; the fifth pass does not start.

**Selection (verbatim):** "Approve"

## Q3, header "Signed list" (verbatim)

Template rule 4 lets an executor edit an existing file under tests/ or scripts/ only where the signed record of Phase 40 names the edit, and R40 (c9efeddc27) can never be edited. X1 changes the value of EXPECTED_FAILED_IDS, which R40 signs under E7a as an added node; X2 edits tests/test_suite_shard_six_tools.py, which R40 does not list. Do you rule that this record is a signed addendum to R40 for exactly X1 to X6, so that template rule 4 allows those edits and no others? `Approve` means yes. `Not ruling now` means no; X1 to X6 are not made and the fifth pass does not start. A typed answer is recorded verbatim and approves nothing.

Options offered:
1. "Approve": This record is a signed addendum to R40 for exactly X1 to X6, and for nothing else.
2. "Not ruling now": Nothing is signed; X1 to X6 are not made and the fifth pass does not start.

**Selection (verbatim):** "Approve"

## Q4, header "Bound test" (verbatim)

Plan 40-08's bound completeness test reads R40 alone. Its comparator compares each top-level node with the opening commit 409ceff8a2 by its parsed form (ast.dump) and signs a changed or new node by name. EXPECTED_FAILED_IDS did not exist at the opening commit, so it is always reported as new and signed by name under E7a, whatever value it holds; the comparator therefore cannot tell one value of it from another, and X2's literal test pins the value instead. tests/test_suite_shard_six_tools.py did not exist at the opening commit, so the comparator never reads it. Measured from source before this question: with X1 as stated the comparator reports nothing, over the tool and over the whole tree. A separate new top-level tuple was considered and is not proposed: the comparator would report it as named by no item, and the test would then have to read this record as a second signed list, as in option 2 of your 40-RULINGS-PASS1-VOID Q3. Do you rule that 40-08's bound completeness test stays as designed, reading R40 alone? `Approve` means it stays as designed. `Not ruling now` leaves this open; X1 to X6 are not made and the fifth pass does not start. A typed answer is recorded verbatim and approves nothing.

Options offered:
1. "Approve": 40-08's bound completeness test stays as designed and reads R40 alone.
2. "Not ruling now": Left open; X1 to X6 are not made and the fifth pass does not start.

**Selection (verbatim):** "Approve"

## Q5, header "Pass dir" (verbatim)

The fourth pass 1 attempt's outputs are in C:/temp/standars/hayes-verify-run40-outputs/pass-1. Your Q3 in 40-RULINGS-PASS1-ACCEPT.md accepted that attempt as the measured pass, that record and 40-07-SUMMARY.md cite it by that path, and the reading of your Q4 there keeps its outputs unchanged. Plan 40-07's Task 1 and Task 2 commands, its route command (which accepts only pass-1 or pass-2) and plan 40-08's measure-record commands all name pass-1. Where do the fifth pass's outputs go? `Rename pass-1 aside`: the directory is renamed to pass-1-fourth-ems-drift, every file's sha256 is compared before and after and nothing inside is edited; the fifth pass writes a fresh pass-1; no plan command changes; the fourth attempt's path citations then point to a renamed directory, which a new section of 40-07-SUMMARY.md records. `New directory pass-5`: pass-1 is left untouched; the fifth pass writes pass-5; that needs edits to the pass-1 paths in 40-07's commands, to its route command's pass-name check and to 40-08's commands, which this plan does not list; the edits you approve in Q1 to Q4 and their review are still made, and the work stops before the fifth pass for a plan revision and a ruling on those lines. `Not ruling now`: the fifth pass does not start. A typed answer is recorded verbatim and selects nothing.

Options offered:
1. "Rename pass-1 aside": Rename pass-1 to pass-1-fourth-ems-drift with a sha256 check; the fifth pass writes pass-1.
2. "New directory pass-5": Leave pass-1 untouched; approved edits and review go ahead, then stop before the fifth pass for a plan revision.
3. "Not ruling now": Neither; the fifth pass does not start.

**Selection (verbatim):** "Rename pass-1 aside"

## Q6, header "Measured" (verbatim)

If the fifth pass ends with union-check PROBLEMS 0 and the route command EXIT 3, which pass does plan 40-08 record? `Approve` means: the fifth pass is the measured pass that 40-08's measure-record reads; the fourth attempt stays recorded as you ruled it in 40-RULINGS-PASS1-ACCEPT.md Q3, its outputs byte-identical, and 40-08 does not read it. `Not ruling now` means 40-08 is not dispatched after the fifth pass until you rule. If the fifth pass does not reach PROBLEMS 0 and EXIT 3, it is a stop for you either way. A typed answer is recorded verbatim and approves nothing.

Options offered:
1. "Approve": If the fifth pass is clean, 40-08 records it; the fourth stays as ruled and is not read.
2. "Not ruling now": 40-08 waits for your ruling after the fifth pass.

**Selection (verbatim):** "Approve"
