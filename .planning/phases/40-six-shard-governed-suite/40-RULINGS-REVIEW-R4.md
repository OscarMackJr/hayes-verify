# Phase 40 — Developer rulings on code review round 4 (40-REVIEW-R4.md)

Asked 2026-10-14 by the orchestrator's own AskUserQuestion in the main session, after
`40-REVIEW-R4.md` was committed at `ff1816ae77` (1 Critical, 6 Warning, 10 Info) and before the
frozen commit of plan 40-07. Four questions in two calls; every answer is an offered label. This
record does not edit, re-rule or re-verify `40-CHECKPOINT-SHARD-EDITS.md` (R40 `c9efeddc27`) or
`40-RULING-D3-WORDING.md` (`0393f51214`).

## Call 1

### Q1, header "Fix scope" (verbatim)

Review round 4 (40-REVIEW-R4.md, ff1816ae77) found one Critical, CR40R4-01. A test in tests/test_suite_shard_six_tools.py reads the live estimates file. Your D4 'Every case' second pass trims that file, so the test fails with KeyError and blocks the F2 commit mid-run. The file was created in this phase (40-01), so it is not on the pinned list, but dispatch rule 4 still forbids editing an existing tests/ file without a ruling. What gets fixed before the frozen commit?

Options offered:
1. "Critical+W2-4+W6 (Recommended)": Fix CR40R4-01: the test plants a literal entry instead of reading the live file. Fix the procedure prose for W2-W4: trim estimates before a re-assign; build records only after the last pass; say what is committed with the manifest. Add the missing tests for W6: the shard-sum refusal and a collect-only count that differs from the shard sum. No new tool node names. Then one more review round of the fix.
2. "Critical only": Fix CR40R4-01 alone, then one more review round. W2-W4 and W6 are carried as disclosed debt. W6 means threat row T-40-28 names a test that cannot detect its threat.
3. "Stop for now": Fix nothing. The 40-07 measurement does not start. The review stands as committed until you rule.

**Selection (verbatim):** "Critical+W2-4+W6 (Recommended)"

### Q2, header "Skip hole" (verbatim)

CR40R4-05: if every test except the eleven expected failures is skipped, union-check still prints PROBLEMS 0, and measure-record writes measured:true (probe P1). Closing it adds a condition to your D40-13 same-suite rule. How should it be handled?

Options offered:
1. "Add skip ceiling (Recommended)": union_problems also refuses when any id is skipped other than the skipped ids registered from the whole-tree collect-only. Phase 39 had exactly one skipped id. In code, plus a planted control test.
2. "Carry as residual": No code change. The record keeps each shard's skipped count, and the orchestrator reads every summary line in 40-07; this is stated as a known limitation in the SUMMARY.

**Selection (verbatim):** "Add skip ceiling (Recommended)"

**Superseded by Q4 below.** The orchestrator found after the answer that the selected option's
mechanism, skipped ids "registered from the whole-tree collect-only", cannot be built (a
collect-only output does not say which ids will skip). The defect was the orchestrator's wording.
The question was re-asked with buildable options rather than reinterpreted; Q2's selection is not
acted on.

### Q3, header "Record input" (verbatim)

CR40R4-07: measure-record accepts a forged prior record, a third pass, the date 2026-99-99, an all-zero commit and any run order (probe P3, exit 0). Fix it inside the existing E7a function bodies (no new top-level name)?

Options offered:
1. "Validate inputs (Recommended)": Refuse an invalid ISO date, a run commit that is not a 40-hex object in the repo, a run order that is not a permutation of the six names, a pass number other than 1 or 2, and a prior record whose pass is not 1 or whose runs do not re-check. Planted controls added.
2. "Carry as debt": The orchestrator types those arguments itself in 40-08, and they are checked by eye in the SUMMARY. Recorded as disclosed debt.

**Selection (verbatim):** "Validate inputs (Recommended)"

## Call 2

### Q4, header "Skip rule" (verbatim)

Correction to CR40R4-05: the option you chose, 'skipped ids registered from the whole-tree collect-only', cannot be built. Collect-only output does not say which tests will skip. The Phase 39 close run skipped exactly one id: tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed (its parent commit is a root commit). Which rule closes the all-skipped hole?

Options offered:
1. "Skips = known set (Recommended)": union_problems refuses any skipped id outside a literal set inside its body, holding that one Phase 39 id, the same way the eleven expected failures are pinned. A new skip anywhere is a stop for you, not a pass. Planted control added. No new top-level name.
2. "Skip count ceiling": Refuse when the six runs skip more than one id in total, whatever the ids are. Looser: a different single skip would pass.
3. "Carry as residual": No code change. The record keeps each shard's skipped count, and the orchestrator reads every summary line in 40-07.

**Selection (verbatim):** "Skips = known set (Recommended)"

## What it routes to (orchestrator's reading; the selections above are the authority)

- CR40R4-01: `tests/test_suite_shard_six_tools.py`, the estimates test plants a literal entry
  and no longer reads the live estimates file.
- CR40R4-02, 03, 04: prose edits in `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (item E9).
- CR40R4-06: additive tests for the shard-sum refusal and for a collect-only count that differs
  from the shard sum.
- CR40R4-05: `union_problems` refuses a skipped id outside a literal set in its body holding the
  one Phase 39 id above; planted control.
- CR40R4-07: input validation inside the existing bodies of `_cmd_measure_record` and the E7a
  nodes; planted controls.
- No new top-level name in `scripts/suite_shard_tools.py`. One further review round of the fix
  before the frozen commit.
- Carried, not fixed: CR40R4-08 to CR40R4-17 (Info).
