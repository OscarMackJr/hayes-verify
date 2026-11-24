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
