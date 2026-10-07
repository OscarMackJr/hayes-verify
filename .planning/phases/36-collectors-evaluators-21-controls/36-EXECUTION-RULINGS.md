# Phase 36 — Execution-time rulings

Asked by the execute-phase orchestrator at its own AskUserQuestion in the main session, after an
executor stopped under D36-17 (a forced change to an existing assertion). Selections are recorded
verbatim. The question text is the orchestrator's; nothing beyond the selected option is inferred.
These are execution rulings, not the D36-01 criteria ruling, which is still unperformed.

## R36-E1 — The ARTIFACT_PRESENT rows of KIND_CASES against the sentinel-prefix assertion (2026-10-07)

**Trigger.** 36-03's executor stopped with nothing committed (HEAD `f7b10e0f48`). The comparison engine
(`src/hayes_verify/demo3_comparison_kinds.py`, committed by 36-02) returns NOT_COMPARABLE for
ARTIFACT_PRESENT unless the criterion carries `expected == "present"`, the design record's own
proposal value. The two `KIND_CASES` rows 36-01 wrote for ARTIFACT_PRESENT MATCH and MISMATCH carry an
empty criterion, so 36-03's new parametrised test fails on them. Repairing the rows puts the plain
string `present` into `KIND_CASES`, and the existing 36-01 assertion at
`tests/test_demo3_fixture_content.py` line 219, in
`test_every_synthetic_string_carries_the_sentinel_prefix`, then fails on `['present', 'present']`.

**Question:** 36-03's repair of the two ARTIFACT_PRESENT rows in KIND_CASES needs the criterion value
"present", which the existing 36-01 assertion in test_every_synthetic_string_carries_the_sentinel_prefix
(tests/test_demo3_fixture_content.py line 219) rejects. How should this be resolved?

**Options as offered, in order:**
1. "Narrow the assertion (Recommended)": Edit that one 36-01 test so it skips exactly the `expected`
   value of ARTIFACT_PRESENT rows when it equals the engine's own fixed token `present`; every other
   string must still carry SYNTHETIC_ONLY_. SYNTHETIC_VALUES stays at 5 and src is not edited. A new RED
   proves a different unprefixed value on those rows still fails.
2. "Drop the two rows": Remove the ARTIFACT_PRESENT MATCH and MISMATCH rows from KIND_CASES and drive
   those two verdicts from a separate table inside the new 36-03 test. No existing assertion changes,
   but KIND_CASES no longer covers all five kinds across all three verdicts as 36-01 planned.
3. "Change the engine": Edit src/hayes_verify/demo3_comparison_kinds.py so ARTIFACT_PRESENT does not
   require `expected == "present"`. No test assertion changes, but the 36-02 module contract and its
   committed module change, and its surface tests and DEMO-0 regression must be re-run.
4. "Stop here": Leave the tree as it is (four uncommitted edits, nothing committed for 36-03) and end
   execution so you can look at it yourself.

**Selected (verbatim):** "Narrow the assertion (Recommended)"

**Scope of this ruling:** only the change it names. In
`test_every_synthetic_string_carries_the_sentinel_prefix`, the collection of `KIND_CASES` criterion
strings skips exactly the `expected` value of an ARTIFACT_PRESENT row when that value equals the
engine's own fixed token `present`. Every other string that test collects must still carry
`SYNTHETIC_ONLY_`; `SYNTHETIC_VALUES` stays at five; no `src` file is edited; a new RED shows that a
different unprefixed value on those rows still fails. It does not authorise any other assertion edit,
any other exemption, or any edit to another existing test. Each of those is a new stop.

## R36-E2 — The control 033 leg of test_no_presence_only_control_emits_pass (2026-10-07)

**Trigger.** 36-04's executor stopped before writing or committing anything (HEAD `660412b249`). The
plan's Task 1 states that `test_no_presence_only_control_emits_pass` drives control 033 with a
hypothetical test criterion, after rebinding `_recorded_reason` in memory to never apply, and that the
outcome set is a subset of {HUMAN_REVIEW_REQUIRED, FAIL}. A read-only probe measured UNSUPPORTED with
`COMPARISON_NOT_COMPARABLE` for 033 on both the clean and the mismatch case: the 033 collector returns
`observed` None, the criteria contract gives 033 no required value ids, and the comparison is therefore
NOT_COMPARABLE whatever the evidence is. The test is not yet written; no existing assertion and no
`src` file is involved.

**Question:** 36-04 expects control 033, driven with a hypothetical criterion, to land in
{HUMAN_REVIEW_REQUIRED, FAIL}; the committed evaluators give UNSUPPORTED / COMPARISON_NOT_COMPARABLE
because 033 reads no fact. How should the 033 leg of test_no_presence_only_control_emits_pass be
written?

**Options as offered, in order:**
1. "Spy the comparison (Recommended)": Keep the plan's assertion as written. In the 033 leg only, also
   rebind the comparison in memory to return MATCH, then MISMATCH: a forced MATCH must give
   HUMAN_REVIEW_REQUIRED (not PASS) and a forced MISMATCH must give FAIL. This proves the presence-only
   guard is what blocks PASS for 033 'were it admitted'. The unforced UNSUPPORTED /
   COMPARISON_NOT_COMPARABLE result is asserted too. No src edit.
2. "Assert what it does": For 033 assert the outcome is not PASS and equals UNSUPPORTED with
   COMPARISON_NOT_COMPARABLE; keep the {HUMAN_REVIEW_REQUIRED, FAIL} subset for the six asked controls
   only. Simpler, but the 033 leg then never exercises the presence-only guard. No src edit. This is the
   executor's proposal.
3. "Change the modules": Edit the 36-02 collector and criteria contract so 033 reads its workflow text
   and takes a pattern value, making the plan's outcome reachable through the real comparison. This
   edits committed src and moves 033 toward being evaluable, against its 'By design' ruling; surface
   tests and the DEMO-0 regression would be re-run.
4. "Stop here": Leave 36-04 unexecuted and end execution so you can look at it yourself.

**Selected (verbatim):** "Spy the comparison (Recommended)"

**Scope of this ruling:** only the 033 leg of `test_no_presence_only_control_emits_pass`. In that leg,
in addition to the plan's in-memory rebinding of `_recorded_reason`, the comparison is rebound in memory
to return MATCH and then MISMATCH; a forced MATCH gives HUMAN_REVIEW_REQUIRED and never PASS, a forced
MISMATCH gives FAIL, and the plan's subset assertion stands as written over those forced results. The
unforced result, UNSUPPORTED with `COMPARISON_NOT_COMPARABLE`, is asserted as well. No `src` file is
edited. It does not authorise a spied comparison in any other test or for any other control, and it
does not change any other expectation in 36-04.
