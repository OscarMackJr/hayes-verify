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
