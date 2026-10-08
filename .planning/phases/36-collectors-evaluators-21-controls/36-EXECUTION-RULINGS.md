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

## R36-E3 and R36-E4 — Two chain legs of 36-05 (2026-10-07)

**Trigger.** 36-05's executor stopped with nothing committed (HEAD `f2353ba4e8`, `src` clean, one
untracked draft helper `tests/demo3_degraded_matrix.py`). An in-memory probe matched the plan on all
126 degraded cases, all 126 follow-ons (105 CODE_CHANGED, 21 CLEAN) and 15 of the 17 chain-position
legs. Two legs diverged from the plan's pre-registration. Both questions were asked in one
AskUserQuestion call.

### R36-E3 — The PATTERN_NOT_DEVELOPER_RULED leg

The plan (Task 2) pre-registers that each value code, disarmed, falls to `COMPARISON_NOT_COMPARABLE`
(the kind criterion lacks its value). Measured on control 042 with `PATTERN` set to `NOT_RULED` and
`_pattern_not_ruled` rebound in memory to never apply: FAIL with `ARTIFACT_NOT_OBSERVED`.
`_kind_criterion` in `src/hayes_verify/demo3_control_evaluators.py` hands the string `NOT_RULED` to the
comparison as a literal pattern; its docstring says a value the entry does not carry reads None and the
comparison answers NOT_COMPARABLE.

**Question:** With the PATTERN_NOT_DEVELOPER_RULED check disarmed, the evaluators hand the marker string
NOT_RULED to the comparison as a literal pattern (measured: FAIL / ARTIFACT_NOT_OBSERVED) where 36-05
pre-registers COMPARISON_NOT_COMPARABLE. How should this be resolved?

**Options as offered, in order:**
1. "Fix the module (Recommended)": Minimal edit to _kind_criterion in
   src/hayes_verify/demo3_control_evaluators.py so a ruled value equal to NOT_RULED reads None for every
   value id, as its docstring already states; the plan's COMPARISON_NOT_COMPARABLE follow-on then holds
   unchanged. RED first (the 042 leg failing as measured), then GREEN. Re-run the module-surface test,
   the full Phase 36 set, the boundaries test and the line-length gate now; the DEMO-0 regression is
   covered by the phase-close suite rather than re-run here.
2. "Fix it and re-run DEMO-0 now": Same module fix, and additionally re-run every tests/test_demo0_*.py
   in this plan (about 75 minutes last time) before continuing, instead of leaving it to the phase-close
   suite.
3. "Keep the module, correct the plan": No src edit. The leg's pre-registered follow-on for
   PATTERN_NOT_DEVELOPER_RULED becomes FAIL / ARTIFACT_NOT_OBSERVED, as measured. The marker string
   stays usable as a literal pattern if that check is ever bypassed.
4. "Stop here": Leave 36-05 unexecuted (one untracked draft helper in the tree) and end execution so you
   can look at it yourself.

**Selected (verbatim):** "Fix the module (Recommended)"

**Scope of this ruling:** one minimal edit to `_kind_criterion` in
`src/hayes_verify/demo3_control_evaluators.py`, so that a ruled value equal to `NOT_RULED` reads None
for every value id. The 042 leg is shown failing as measured before the edit and passing after it. The
module-surface test, the full Phase 36 test set, `tests/test_demo1a_profile_boundaries.py` and the
line-length gate are re-run in 36-05; the DEMO-0 regression is left to the phase-close suite. It does
not authorise any other `src` edit, any change to the comparison engine or the collectors, or any
change to an existing assertion. Each of those is a new stop.

### R36-E4 — The RECORDED_REASON leg

The plan puts this leg's driver on control 030 and pre-registers that, disarmed with a test criterion,
it gives the control's comparison result. Measured for 030 with `_recorded_reason` rebound in memory to
never apply: `CRITERION_NOT_DEVELOPER_RULED` with the clean case's own criteria (no entry for 030), and
`CRITERIA_MALFORMED` with a test criterion entry, because 030 has no design criterion row. Control 033
with a test entry for its design kind gives UNSUPPORTED with `COMPARISON_NOT_COMPARABLE`.

**Question:** The RECORDED_REASON chain leg is planned on control 030 with the follow-on 'the control's
comparison result', but 030 can never reach a comparison. Which driver and follow-on should the leg use?

**Options as offered, in order:**
1. "Drive it on 033 (Recommended)": Move the leg's driver to control 033 with a test criterion entry for
   its design kind. Disarmed, it reaches the comparison and gives UNSUPPORTED /
   COMPARISON_NOT_COMPARABLE, which keeps the plan's follow-on wording ('the comparison result'). No src
   edit, no forced comparison.
2. "Keep 030, next code": Keep the driver on 030 as planned and pre-register the follow-on as
   CRITERION_NOT_DEVELOPER_RULED (the clean case carries no criteria entry for 030). The leg then shows
   the recorded reason is load-bearing, but never shows a comparison being reached. No src edit.
3. "Stop here": Leave 36-05 unexecuted and end execution so you can look at it yourself.

**Selected (verbatim):** "Drive it on 033 (Recommended)"

**Scope of this ruling:** the `RECORDED_REASON` leg of 36-05's chain table only. Its driver is control
033 with a test criterion entry for its design kind, and its follow-on is UNSUPPORTED with
`COMPARISON_NOT_COMPARABLE`. No `src` edit and no forced comparison. It does not move any other leg's
driver or change any other pre-registered follow-on.

## R36-E5 — The word "tests" in test_no_src_file_spells_a_test_only_module_name (2026-10-07)

**Trigger.** 36-06's executor stopped before writing or committing anything (HEAD `f5460cdd54`). The
plan's Task 1 states that `test_no_src_file_spells_a_test_only_module_name` walks every
`src/hayes_verify/**/*.py` and that no `Constant`, `Name`, `Attribute` or import alias equals a
`TEST_ONLY_TOPS` member, and `TEST_ONLY_TOPS` includes `tests`. A read-only probe over 84 src files
found six sites where a string constant equals `"tests"`, all path segments in modules that predate
this phase (`aa4_fixture_evidence_provider.py` line 53, `aa4_run_record_sink.py` line 57,
`demo0_control_support_matrix.py` line 725, `demo0_runtime_gap_matrix.py` line 1461,
`demo1a_platform_evidence_provider.py` line 65, `demo1b_run.py` line 110), none an import. The four
seam-module names have 0 hits. The test is not yet written; no existing assertion and no `src` file is
involved.

**Question:** 36-06's test_no_src_file_spells_a_test_only_module_name forbids the bare word "tests" in
every position across all of src, but six existing certified modules use "tests" as a path segment. How
should the check treat "tests"?

**Options as offered, in order:**
1. "Split by position (Recommended)": The four seam-module names stay forbidden in every position across
   all of src, as planned. The word "tests" is forbidden in import positions across all of src, and in
   every position inside the src/hayes_verify/demo3_* modules. Path-segment strings in the six older
   modules are then outside the check. Planted controls prove each half fires. No src edit.
2. "Scope to demo3 modules": Run the whole walk, all five names in every position, over the
   src/hayes_verify/demo3_* modules only. Simpler, but the four seam-module names are then no longer
   swept across the rest of src. No src edit.
3. "Drop "tests" from the set": Keep the walk over all of src in every position but with the four
   seam-module names only. A src module importing the tests package by its top-level name would be left
   to the closure-walk test alone. No src edit.
4. "Stop here": Leave 36-06 unexecuted (clean tree, nothing to unwind) and end execution so you can look
   at it yourself.

**Selected (verbatim):** "Split by position (Recommended)"

**Scope of this ruling:** `test_no_src_file_spells_a_test_only_module_name` only. The four seam-module
names (`demo3_applicability_seam`, `demo3_synthetic_criteria`, `demo3_fixture_content`,
`demo3_degraded_matrix`) stay forbidden in every position across all of `src/hayes_verify`. The word
`tests` is forbidden in import positions across all of `src/hayes_verify`, and in every position inside
the `src/hayes_verify/demo3_*` modules. Planted controls prove each half fires. No `src` file is edited.
It does not change `TEST_ONLY_TOPS` as the closure-walk test uses it, and it does not change any other
expectation in 36-06.

## R36-E6 — Observed text in mismatch_detail (2026-10-07)

**Trigger.** 36-06's executor stopped with Task 1 committed (`da0316cc5e`) and Task 2 unstarted (one
untracked draft `tests/demo3_evaluator_output_builder.py`; `src` unchanged). The plan's Task 2 types
`mismatch_detail` as closed `read`, `expected` and `observed` strings behind the control-character
guard and requires every wrapper from the clean, mismatch, degraded, unruled and real-authority runs to
validate against the fixture variant. Measured over 3024 wrappers: one fails, the control 042 mismatch
FAIL, whose `observed` is the workflow file text itself with four newline characters.
`_mismatch_detail` in `src/hayes_verify/demo3_control_evaluators.py` passes
`kinds.canonical_text(observed)` through a length clip only, and `canonical_text` returns a string
unchanged. The orchestrator reproduced the 042 value over the 16 mismatch cases; the other 15 carry a
short extracted fact.

**Question:** For control 042 a clean mismatch puts the raw workflow file text into
mismatch_detail.observed, which 36-06's schema (single-line, control-character guarded) rejects. How
should observed text be carried in the evaluator output?

**Options as offered, in order:**
1. "Digest, not text (Recommended)": Minimal edit to _mismatch_detail in
   src/hayes_verify/demo3_control_evaluators.py: when the observed fact is file text (a
   TEXT_PATTERN_PRESENT read), observed becomes the text's sha256 digest reference instead of the text;
   any other observed or expected string carrying a control character is rendered JSON-escaped. No
   repository content enters the output, and the schema stays as planned. RED first, then GREEN; surface
   test, full Phase 36 set, boundaries and line-length re-run; DEMO-0 left to the phase-close suite.
2. "Escape the text": Minimal src edit that JSON-escapes any observed or expected string carrying a
   control character, so the 042 text validates as one escaped line. The schema stays as planned, but
   the clipped workflow text is still copied into the evaluator output. Same re-runs.
3. "Loosen the schema": No src edit. mismatch_detail.observed and expected drop the single-line pattern
   and control-character guard in the new schema, so raw multi-line text validates. The output keeps raw
   repository text and the guard no longer covers those two fields.
4. "Stop here": Leave 36-06 with Task 1 committed and Task 2 unstarted (one untracked draft builder in
   the tree) and end execution so you can look at it yourself.

**Selected (verbatim):** "Digest, not text (Recommended)"

**Scope of this ruling:** one minimal edit to `_mismatch_detail` (and a private helper beside it if one
is needed) in `src/hayes_verify/demo3_control_evaluators.py`. When the observed fact is file text, the
read of a TEXT_PATTERN_PRESENT control, `observed` is the sha256 digest reference of that text and never
the text. Any other `observed` or `expected` string carrying a control character is rendered
JSON-escaped. The schema stays as 36-06 plans it. The failing case is shown before the edit and passing
after it; the module-surface test, the full Phase 36 test set, `tests/test_demo1a_profile_boundaries.py`
and the line-length gate are re-run in 36-06; the DEMO-0 regression is left to the phase-close suite. It
does not authorise any change to the comparison engine, the collectors, the comparison's own inputs or
verdicts, any other `src` edit, or any change to an existing assertion. Each of those is a new stop.

## R36-E7 — The two on-disk schema REDs of 36-06 Task 2 (2026-10-07)

**Trigger.** 36-06's executor stopped on a runtime denial (HEAD `360cff3b4e`; the Task 2 files
`docs/demo3/EVALUATOR_OUTPUT.schema.json`, `tests/demo3_evaluator_output_builder.py` and
`tests/test_demo3_evaluator_output.py` written and uncommitted). The plan's Task 2 REDs include two made
by a temporary edit of the new schema file on disk: widening the live variant's
`"const": "EMS_AUTHORITY"` to admit `TEST_ONLY_SEAM`, and changing one byte of the committed schema. The
first edit was refused; the denial text as the executor reported it: `Permission for this action was
denied by the Claude Code auto mode classifier. Reason: [Security Weaken].` The executor did not retry
and did not substitute another form. The schema file's sha256 is
`5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`, equal to the executor's backup. The
second edit was not attempted.

**Question:** The auto-mode classifier denied the on-disk edit that temporarily widens the new schema's
live-variant const (a planned RED for the stamped-result rejection test). How should the two schema REDs
in 36-06 Task 2 be handled?

**Options as offered, in order:**
1. "In-memory REDs": The executor shows both REDs without touching the schema file: a scratchpad plugin
   hands the tests a weakened copy of the loaded schema (const widened; one byte changed) in memory only.
   The file on disk and in git is never weakened. This departs from the plan's 'edited working tree'
   wording for these two REDs, and it is the alternative form the classifier's message cautioned
   against, so it needs your say-so.
2. "I'll make the edits myself": Execution pauses. You make each temporary schema edit by hand, the
   executor runs the one named test and reports the failure, and you restore the file; the executor then
   confirms the sha256 equals 5320c2d8… and continues. Keeps the plan's on-disk form without any agent
   weakening the file.
3. "Record as not performed": The two on-disk schema REDs are recorded in the ledger and SUMMARY as not
   performed, with the denial text. The tests themselves still run green, but their power to fail is
   unproven for these two checks, and the plan's acceptance criterion for them is recorded as unmet for
   the verifier and code review to weigh.
4. "Stop here": Leave 36-06 as it is (two commits, three untracked Task 2 files) and end execution so
   you can look at it yourself.

**Selected (verbatim):** "In-memory REDs"

**Scope of this ruling:** the two schema REDs of 36-06 Task 2 only. Each is shown through a scratchpad
plugin that hands the tests a weakened copy of the loaded schema in memory: the live variant's const
widened, and one byte changed. `docs/demo3/EVALUATOR_OUTPUT.schema.json` is never edited to weaken it,
on disk or in git. The ledger records that these two REDs are in-memory and why. It does not authorise
any on-disk weakening of the schema by an agent, any change to the schema's content, or an in-memory
form for a RED the plan can still perform as written.

## R36-E8 and R36-E9 — The pre-gate review findings (2026-10-07)

**Trigger.** 36-07 froze the stage-1 machinery at K `b75c7036e8bd8bd96aedc9259a4b30613b75fca9`. 36-08's
objective says that plan does not start until the orchestrator has finished any review and fix rounds
for 36-01..36-07. Before starting 36-08 the orchestrator ran a deep, read-only code review of the frozen
tree (`36-REVIEW-PREGATE.md`, reviewed commit K, finding ids prefixed `PG-`): 2 Critical, 10 Warning,
6 Info. The orchestrator reproduced both Criticals independently before asking: PG-CR-01 (a class status
that is absent, non-string or unknown passes the evidence-quality chain, and controls 011, 017, 020 and
021 emit FAIL) and PG-CR-02 (control 013 drops a tag-target ruleset with no usable include, so one good
ruleset plus a bare one gives PASS under EVERY and ANY). The ten Warnings were reproduced by the reviewer
and not re-run by the orchestrator. The D36-01 checkpoint had not been started; no item had been asked.
Both questions were asked in one AskUserQuestion call.

### R36-E8 — When the findings are fixed relative to the D36-01 checkpoint

**Question:** The pre-gate review found 2 Critical and 10 Warning findings in the machinery frozen at K
(b75c7036e8). When should they be fixed relative to the D36-01 criteria checkpoint?

**Options as offered, in order:**
1. "Fix all, then re-freeze (Recommended)": Gap-closure plans for both Criticals and the ten Warnings are
   written, plan-checked and executed now. The packet is rebuilt by code, a new freeze commit K2 replaces
   K for 36-08 and 36-09, a confirmation review runs, and only then do I bring you the 25 questions. You
   rule once, on corrected machinery and corrected packet wording. Slowest route to the checkpoint.
2. "Fix Criticals, then re-freeze": Gap-closure now for PG-CR-01 and PG-CR-02 and the packet wording they
   affect only; new freeze commit K2; then the checkpoint. The other Warnings are gap-closed after your
   ruling, before the phase closes. Faster, but you rule while the presence-control, reviewer-count,
   slot-ownership and record-parser warnings are still open.
3. "Rule now, fix after": The checkpoint proceeds on the tree frozen at K as it is. All findings are
   gap-closed after the ruling commit and before the phase closes. Fastest, but you rule on a packet with
   two inexact statements and on control 013's reading while its dropped-ruleset behaviour is unfixed.
4. "Stop here": End execution with the tree frozen at K, 7 of 11 plans done, and the review report
   uncommitted, so you can read 36-REVIEW-PREGATE.md yourself first.

**Selected (verbatim):** "Fix all, then re-freeze (Recommended)"

**Scope of this ruling:** gap-closure plans for PG-CR-01, PG-CR-02 and PG-WR-01..PG-WR-10 are written,
plan-checked and executed before the D36-01 checkpoint. This authorises the `src` edits to the three
`src/hayes_verify/demo3_*` modules that closing those twelve findings needs, the corresponding changes
to Phase 36 test-side helpers and tests, and a packet and unruled record rebuilt by code. The freeze at
K is lifted for that work; a new freeze commit K2 replaces K wherever 36-08 and 36-09 name K. A
confirmation review runs before the checkpoint. It does not rule on any D36-01 item, does not authorise
a fourth `src/hayes_verify` module, any edit to a certified demo1a/demo1b/demo2 file or to an assertion
outside Phase 36's own files, or any change to the 25 questions' pinned options beyond wording that a
finding shows to be inexact; each of those is a new stop. The six Info findings are not in scope.

### R36-E9 — Repository-derived values in the output for 013 and 079 (PG-WR-05)

**Question:** PG-WR-05: for controls 013 and 079 a FAIL's mismatch detail and summary carry
repository-derived values (013's ruleset include list; 079's readme and security file objects). R36-E6
replaced file text with a digest but did not cover these. How should they be carried?

**Options as offered, in order:**
1. "Digest these too": For 013 and 079 the observed value in the output becomes a sha256 digest reference
   of its canonical form, like file text under R36-E6. No repository-derived structure or string enters
   the output for these two controls; a reader must go to the evidence to see what differed.
2. "Keep extracted facts": No change. The include list and the file objects are the extracted facts the
   comparison used, and D36-09 asks a FAIL to name the expected and observed values. Only whole file text
   is digested, as R36-E6 ruled.
3. "Keep, but reduce 079": 013 keeps its include list as the compared fact. 079's observed value is
   reduced to which of the two files is present or absent, instead of the file objects themselves.
4. "Not ruling now": Leave PG-WR-05 open as a recorded Warning; it is not fixed in this gap closure and
   is raised again at phase close.

**Selected (verbatim):** "Digest these too"

**Scope of this ruling:** controls 013 and 079 only. In the evaluator output, the observed value of a
FAIL for those two controls is the sha256 digest reference of its canonical form, in `mismatch_detail`
and therefore in the rationale summary. It does not change what the comparison reads or its verdict, and
it does not extend to any other control's observed value.

## R36-E10 — The confirmation review's four Warnings (2026-10-08)

**Trigger.** Gap plans 36-12..36-16 closed the pre-gate review's findings and re-froze the tree at K2
`470b60ad0bdbe79ea32f957066b3ea4436407db2`. The confirmation review R36-E8 calls for
(`36-REVIEW-PREGATE-2.md`, commit e424779a45, reviewed commit K2, finding ids prefixed `PG2-`) found 0
Critical, 4 Warning and 8 Info; eleven of the twelve earlier findings CLOSED and PG-WR-08 PARTIALLY
CLOSED. The Warnings: PG2-WR-01 (a Phase 35 record id that is not `EV-NNNN` is echoed into the output,
giving a wrapper its own schema rejects), PG2-WR-02 (control 014's collector reads and validates every
pull request node, where the pinned SAMPLE_SIZE_014 question says the first N are taken; a malformed
node beyond the sample refuses the control and a FAIL's detail lists out-of-sample counts of any JSON
type), PG2-WR-03 (a lone surrogate in a repository string gives output that cannot be encoded as
UTF-8), PG2-WR-04 (a ruling written outside its item's ruling section is neither read nor reported by
the record parser). The orchestrator reproduced PG2-WR-02 independently before asking; the other three
were reproduced by the reviewer and not re-run by the orchestrator. R36-E8 covered the first review's
twelve findings only. The D36-01 checkpoint had not been started; no item had been asked.

**Question:** The confirmation review at K2 found 0 Critical and 4 new Warnings (PG2-WR-01..04).
PG2-WR-02 makes the pinned SAMPLE_SIZE_014 sentence inexact: the collector reads every pull request
node, not only the first N. How should these be handled relative to the D36-01 checkpoint?

**Options as offered, in order:**
1. "Fix all four, re-freeze (Recommended)": One more gap-closure round now: control 014 reads and shows
   only the first N nodes when a size is ruled (so the code matches the pinned sentence and no question
   is reworded), record ids are validated, surrogates are escaped, and the parser reports a misplaced
   ruling. Plan, plan-check, execute, DEMO-0 regression, new freeze K3, a short confirmation pass, then
   the 25 questions. Roughly another three to four hours before the checkpoint.
2. "Fix 014 only, re-freeze": Gap-close PG2-WR-02 alone so the SAMPLE_SIZE_014 question is exact,
   re-freeze at K3, then the checkpoint. PG2-WR-01, 03 and 04 are gap-closed after your ruling, before
   the phase closes. Still needs the DEMO-0 regression, so the saving is modest.
3. "Rule now, fix after": The checkpoint proceeds on the tree frozen at K2. I point out the
   SAMPLE_SIZE_014 inexactness before asking that item, alongside READING_014 and REVIEW_COUNT_039. All
   four warnings are gap-closed after the ruling commit and before the phase closes; control 014's fix
   then changes behaviour you ruled on only for nodes beyond the sample.
4. "Stop here": End execution with the tree frozen at K2, 12 of 16 plans done and the checkpoint not
   performed, so you can read 36-REVIEW-PREGATE-2.md yourself first.

**Selected (verbatim):** "Fix all four, re-freeze (Recommended)"

**Scope of this ruling:** gap-closure plans for PG2-WR-01, PG2-WR-02, PG2-WR-03 and PG2-WR-04 are
written, plan-checked and executed before the D36-01 checkpoint. For PG2-WR-02 the code is brought to
the pinned sentence: when a sample size is ruled, control 014 reads and shows only the first N nodes; no
pinned question, label or option is reworded. This authorises the `src` edits to the
`src/hayes_verify/demo3_*` modules that closing those four findings needs, the corresponding changes to
Phase 36 test-side helpers and tests, and a packet and unruled record rebuilt by code. The freeze at K2
is lifted for that work; a new freeze commit K3 replaces K2 wherever 36-08 and 36-09 name K. A short
confirmation pass runs before the checkpoint. It does not rule on any D36-01 item, does not authorise a
fourth `src/hayes_verify` module, any edit to a certified demo1a/demo1b/demo2 file or to an assertion
outside Phase 36's own files; each of those is a new stop. The eight Info findings are not in scope.

## R36-E11 — A pre-ruling test that pins the checkpoint record as unruled (2026-10-08)

**Trigger.** After the developer performed the D36-01 checkpoint (ruling commit R
`268fca792c965df699d1f0ba7608faec8b421757`), 36-10's fifteen-file run read `1 failed, 954 passed`. The
failing node is `tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`,
row `committed_record`, created by gap plan 36-17 before the gate. The row reads the checkpoint record
from the working tree and pins it as unruled: state `NOT_PERFORMED`, no selections, and the unruled
file's sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`. The record at R reads
`PERFORMED`, so the row fails by construction. The record is correct and is not touched. 36-10's
executor did not edit the assertion and reported it.

**Question:** tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported
fails at row `committed_record` because it pins the checkpoint record as unruled (NOT_PERFORMED, no
selections, the unruled sha256) and you have since ruled it at R. The record is not touched. How should
the test be repaired?

**Options as offered, in order:**
1. "Pin both states (Recommended)": The existing row keeps every assertion it has, but reads the unruled
   record from git at the freeze commit K3 instead of the working tree, so it still proves the unruled
   record reads NOT_PERFORMED with its pinned hash. A new row asserts the record at the ruling commit R
   reads PERFORMED with no parser problems, 25 selections, and R's own hash. Additive: nothing the test
   asserted before is dropped.
2. "Re-pin to the ruled record": The row's expectations are changed to the ruled state: PERFORMED, 25
   selections, the ruled sha256. Simpler, but the test no longer proves anything about the unruled
   record.
3. "Drop the row": Remove the committed_record row; the skeleton row beside it already proves an unruled
   record built by the renderer reads NOT_PERFORMED. The test stops checking the committed file at all.
4. "Stop here": Leave the failing test as it is and end execution with 17 of 18 plans done, so you can
   look at it yourself.

**Selected (verbatim):** "Pin both states (Recommended)"

**Scope of this ruling:** that one test only. Its existing `committed_record` row keeps every assertion
it has and reads the unruled record from git at K3 `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63` instead of
the working tree. A new row asserts that the record at R reads `PERFORMED`, with no parser problems, 25
selections, and the sha256 of the blob at R. Nothing the test asserted before is dropped. The checkpoint
record is not edited. It does not authorise any other assertion change; any other pre-ruling test found
to fail over the ruled record is reported to the developer before it is repaired.

## R36-E12 — How Phase 36 closes: two open threat rows and four carried Warnings (2026-10-08)

**Trigger.** All eighteen plans are executed and the D36-01 checkpoint is performed (R
`268fca792c965df699d1f0ba7608faec8b421757`). The phase-close code review (`36-REVIEW.md`, commit
70fd0743e7) found 0 Critical, 4 Warning (CR36-W1..W4) and 4 Info, all in test-side builders, schemas
and the hygiene sweep. The security audit (`36-SECURITY.md`, first audit) found 161 threat rows, 159
closed, 18 of them accepted, and 2 OPEN, both Low: T-36-33 (`_problem_tokens` in
`src/hayes_verify/demo3_control_evaluators.py` reads a non-list `problems` as none, so a hand-built
bundle evaluates as clean; not reachable from the collectors; PG2-IN-04) and T-36-145 (a misplaced
ruling line that is indented, prefixed or lower-cased is neither read nor reported by the record
parser; fails safe; PG3-IN-01). Suite shard 1 at the phase-close tree read `5 failed, 1980 passed in
2302.29s`, the same five ids as Phase 35's phase-close shard 1.

**Question:** The security audit left 2 Low threat rows open (T-36-33: a non-list `problems` value in a
hand-built bundle reads as clean; T-36-145: an indented misplaced ruling line is ignored), and the
phase-close review carries 4 Warnings (CR36-W1..W4) in test-side builders, schemas and the hygiene
sweep. How should Phase 36 close?

**Options as offered, in order:**
1. "Fix all six, then close (Recommended)": One final gap plan: the small src edit for T-36-33, the
   parser fix for T-36-145, and CR36-W1..W4 (builder refuses notes on an offered option; cross-field
   coupling in the two schemas; the 12 files added to the hygiene sweeps). Plan-check, execute, re-audit
   to 0 open rows, then the full suite on the fixed tree. The shard now running would be discarded.
   Roughly three more hours; this session's context is about three-quarters used, so it may need a fresh
   session to finish.
2. "Fix the two open rows only": A final gap plan for T-36-33 and T-36-145 only, re-audit to 0 open rows,
   then the suite. CR36-W1..W4 stay carried as disclosed debt for Phase 37 to close before it uses those
   builders. Shorter, but still needs the src edit and a suite re-run.
3. "Accept both rows as Low": You accept T-36-33 and T-36-145 as Low risks: both are unreachable from
   real acquisition output or fail safe. The audit is re-recorded with those two rows as accepted by your
   ruling, no code changes, the running suite stands, and the four Warnings are carried as debt. Fastest
   route to close.
4. "Stop here": End execution with all 18 plans executed, the checkpoint performed, and the phase not
   closed: 2 open threat rows, 4 carried Warnings, suite shard 1 in progress. You decide later.

**Selected (verbatim):** "Fix all six, then close (Recommended)"

**Scope of this ruling:** one final gap plan closing T-36-33, T-36-145 and CR36-W1..CR36-W4. It
authorises the one `src` edit T-36-33 needs in `src/hayes_verify/demo3_control_evaluators.py`, the
parser change in `tests/demo3_criteria_gate.py`, the builder and schema changes in
`tests/demo3_criteria_builder.py` and `tests/demo3_post_criteria_builder.py` with the two schemas
rebuilt by code, the hygiene-list changes in `tests/test_demo3_layer_hygiene.py`, the one-line change
in `tests/test_demo3_expected_counts_post_criteria.py`, and the pre-registered assertion changes those
force in Phase 36's own tests. The checkpoint record at R is not edited, and the two committed records
(`CRITERIA_RULING_RECORD.json`, `EXPECTED_COUNTS_POST_CRITERIA.json`) must rebuild byte-identical. A
re-audit and the full suite on the fixed tree follow. It does not authorise any other `src` edit, a
fourth module, an edit to a certified file, or any change to a ruling; each is a new stop. The Info
findings are not in scope.
