# Phase 64 -- suite rulings (D64-09)

Written and committed alone by the orchestrator, from its own AskUserQuestion, in plan 64-02 Task 2 (orchestrator
plan; dispatch rule `.planning/v6.5-DISPATCH-RULE.md`). The option marked "(Recommended)" was the orchestrator's
recommendation (basis: R64-05 measured the admitted path; a src location moves demo1a figures and crash-matrix
sweeps); selecting it is the developer's act. CHECK64 leg D7 reads this record (`D7.ruled_row` from § S1; the S2
manifest numbers and the B1/B2 comparison basis are added by plan 64-08, one section per question).

## S1 -- tests/suite_shards.json row for tests/test_ems_v2_output_regen.py

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "Phase 64, D64-09 / R64-05: the generator and determinism tests go in a new tests/test_ems_v2_output_regen.py (an admitted ems_v2_ path; agent pick R64-05). It needs one shard-3 row in tests/suite_shards.json, in the same commit as the file, at its sorted place (line 113, between test_ems_v2_decision_view.py and test_ems_v2_pin_copy.py), with no other byte changed: 16235 B -> 16280 B, sha256 e3fe58a6... -> f814d39c.... Add the row?"

**Options offered, in order:**

- `Add the row (Recommended)` -- "Plan 64-03 commits the module and this one line together (R62-01 form). Shard counts (F2) are a separate question before the full run."
- `Stop` -- "No module, no row; the phase pauses and the generator's location goes back to you."

**Option selected (verbatim):** "Add the row (Recommended)"

**Free-text notes (verbatim):** none

## S2 -- tests/suite_shards.json numbers

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "Phase 64, D64-09 (F2): tests/suite_shards.json records stale counts (unsharded_collected 7227; collect-only at HEAD 57be9da609 now 9387; shard-6 records 1735 below its AST floor 1748, the carried F2 red). Which manifest numbers go in before the full run? Exact bytes, diffs and measured consequences are in 64-SUITE-PACKET.md section S2. No option re-measures seconds (Phase 55 measured shard-6 at 4121 s, over the 3600 s ceiling)."

**Options offered, in order:**

- `Minimal: shard-6 and the sum` -- "Manifest becomes 16280 B sha256 cc7296357b0968aa; files unchanged; other manifest readers (clone delta vs HEAD): none; shape []; counts ["shard counts sum to 8863, not 9387"]; ceiling []; partition []; partition tests red: test_the_recorded_collected_counts_sum_and_clear_the_ast_floor"
- `Numbers only, all six (Recommended)` -- "Manifest becomes 16280 B sha256 193eb02e0c8fd69c; files unchanged; other manifest readers (clone delta vs HEAD): none; shape []; counts []; ceiling []; partition []; partition tests red: none"
- `Unmeasured form` -- "Manifest becomes 16265 B sha256 6561881b15645e17; files unchanged; other manifest readers (clone delta vs HEAD): newly red tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them; shape []; counts []; ceiling []; partition []; partition tests red: none"
- `Stop` -- "No manifest change; the phase pauses before the full run."

**Option selected (verbatim):** "Minimal: shard-6 and the sum"

**Free-text notes (verbatim):** none

## B1 -- full-run comparison basis

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "Phase 64, full-run comparison basis (64-RESEARCH.md, Comparison basis for the full run): the WGOV-01 baseline (62-WREG-BASELINE-RUN.txt runs A/B/C at 09c6665017) covers 98 of the suite's test files; for about two-thirds of the nodes there is no node-level before. How should the 64-09 classifier judge each node of the full run?"

**Options offered, in order:**

- `Baselined + no-baseline split (Recommended)` -- "BASELINED nodes (files in runs A/B/C) are compared with A/B/C and any changed outcome is a finding; NO_BASELINE-PASS nodes are info only; NO_BASELINE-RED nodes are reported with their Phase 55 status (in its 9 failed ids, not failed at v6.2, or file absent at v6.2) and handled per B2."
- `Baselined files only` -- "Only nodes in the baselined files are judged against A/B/C; every other node's outcome is listed in the run record without a comparison or a question."
- `Stop` -- "No full run; the phase pauses before 64-09."

**Option selected (verbatim):** "Baselined + no-baseline split (Recommended)"

**Free-text notes (verbatim):** none

## B2 -- NO_BASELINE reds

**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "Phase 64, D64-14: how are NO_BASELINE reds (red in the full run, with no node-level baseline) handled?"

**Options offered, in order:**

- `Ask per test, grouped by file (Recommended)` -- "Each such red is put to you through AskUserQuestion in the Accept/Carry pair form (R64-07), grouped by file, before the phase closes."
- `List in the record, no ask` -- "They are listed in 64-WREG-RESULT.md with their Phase 55 status and carried; no question is asked."
- `Stop` -- "No full run; the phase pauses before 64-09."

**Option selected (verbatim):** "Ask per test, grouped by file (Recommended)"

**Free-text notes (verbatim):** none
