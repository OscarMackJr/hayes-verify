# Phase 72 -- Plan-time rulings

**Recorded:** 2026-12-04, during `/gsd-plan-phase 72`. The questions came after research (`72-RESEARCH.md`, committed
476f0f1c5c), under D72-08, D72-09 and R70-01.

- **How the selections were made.** The developer made them through the orchestrator's own AskUserQuestion in the
  main session. No subagent stood between question and answer.
- **What was selected.** Every selection was the option marked "(Recommended)". No free-text notes were given.
- **Scope of each ruling.** Each ruling covers only what its question named.
- **Unattended mode.** Before these questions, the developer said "continue unattended using recommendations". That
  covers workflow prompts, warnings and checker revisions, and the orchestrator records each such choice as an agent
  pick, not a ruling. It covers none of the rulings below, which were asked.

**Not asked here.** These were not put to the developer at plan time:
- CR71-WR-03, WR-04 and WR-05 are fixed as research classifies them, each with its named test and leg (D72-08).
- CR71-IN-06 was ruled by D72-09. The shape of `replay()`'s return on overlap is the planner's, after reading the
  pinned replay tests.
- Research Open Questions 3, 5, 6 and 8 are within Claude's Discretion: ordering against the overlap guard, the
  record name and fields, the `STORE_ROOT_UNDER_PLANNING` gate, and the shard-6 ceiling.
- Research Open Question 1 was not ruled: does the record write at the D44-02 point turn the crash matrix or other
  regen-pinned tests red? It has not been measured. If it does, that is a STOP for a separate ruling, together with
  any seam amendment that ruling needs.

## R72-01 -- CR71-WR-07

**Question (verbatim):** "CR71-WR-07 (tests/test_ems_v2_output_regen.py): the ADMISSION_CHAIN check never ties a
row's ruling to the row's commit and path. Research measured that the review's own fix is wrong: the short hash
appears in 0 of 3 ruling sections, and R67-03's section names neither the file nor the path. A replacement holds for
all 3 rows: the row's commit subject must name the ruling id (edc3132a4c R65-01, 7b4c3b05ab R65.1-E4, 2df4ee02fc
R67-03), and that commit must change the row's path. The harness is outside the drafted seam, as it was before Phase
71 fixed CR651-W1 there. How should WR-07 be handled?"

**Options offered, in order:**
- `Fix with the replacement (Recommended)` -- "Add tests/test_ems_v2_output_regen.py to the Phase 72 seam. Bind each
  row by commit subject naming the ruling id plus the commit changing the row's path. Add an in-memory leg that pairs
  a real ancestor commit with an unrelated real ruling (e.g. R67-03 on the CRASH row) and shows it refused."
- `Fix with the review's literal text` -- "Require commit[:10] and Path(path).name in the ruling section. All 3
  existing rows fail this today, so the ruling records would need edits too."
- `Carry to a later phase` -- "Leave the harness untouched and outside the seam. WR-07 stays open debt."

**Option selected (verbatim):** "Fix with the replacement (Recommended)"

## R72-02 -- CR71-IN-04

**Question (verbatim):** "CR71-IN-04 (tests/test_ems_v2_output_regen.py:2669-2690): CR69-IN-06 was fixed for table
entries but not for questions or containers. A non-dict question raises AttributeError, and a truthy non-list
edits/overlay raises TypeError, instead of TableError. Research recommended carry, because the harness was outside
its seam draft. If WR-07 brings the harness into the seam, the fix is small. What should happen to IN-04?"

**Options offered, in order:**
- `Fix if harness is in seam (Recommended)` -- "If WR-07 adds the harness to the seam, check type(question) is dict
  and edits/overlay are lists, raise TableError, and add a leg per shape. If WR-07 is carried, carry IN-04 too."
- `Carry` -- "Leave it open as debt for a later phase, whatever WR-07 decides."
- `Close as accepted` -- "Accept the crash-not-TableError behaviour for malformed tables; record it closed."

**Option selected (verbatim):** "Fix if harness is in seam (Recommended)". R72-01 and R72-09 put the harness in the
seam, so IN-04 is fixed.

## R72-03 -- RREC-01 refusal applies to new starts only

**Question (verbatim):** "RREC-01 refuses any run start once the v6.7 consumption record exists. Research flagged a
gap (Open Question 2). The run service also answers duplicate and resume requests for an already-started run from
its stored files. If the refusal covers those too, a run interrupted after its consumption point can never be
sealed. Should the refusal apply only to a new start, meaning no stored manifest for this run_id, and leave
duplicate/resume answers from stored files working?"

**Options offered, in order:**
- `New starts only (Recommended)` -- "Refuse when the record exists and this run_id has no stored manifest.
  Duplicate/resume answers for the one consumed run still work, so it can be sealed. A named test covers both
  sides."
- `Refuse everything` -- "Every invocation after the record is refused, including resume of the consumed run. An
  interrupted run stays unsealed."

**Option selected (verbatim):** "New starts only (Recommended)"

## R72-04 -- CR71-IN-01

**Question (verbatim):** "CR71-IN-01: the run service's exact-str clause on control ids has no load-bearing leg
proving it is needed (run_service_entry.py ~:621; tests/test_run_service_applicability_pin.py:1426). The fix is a
control_id_type leg using a str subclass that lies about equality (_LiarEqStr). Inside the drafted seam. Fix, carry
or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Add the control_id_type leg in
tests/test_run_service_applicability_pin.py. Test-only."; `Carry` -- "Leave open as debt."; `Close as accepted` --
"Record it closed without a leg."

**Option selected (verbatim):** "Fix (Recommended)"

## R72-05 -- CR71-IN-02

**Question (verbatim):** "CR71-IN-02: tests/test_v61_closing_packet.py:71-82 and tests/test_v66_gate_records.py:190-197
and :324-339 restate their own construction as the expected value, so they cannot catch a change in it. The fix
derives each expectation independently. Inside the drafted seam. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Derive each expected value independently of the code under
test. Test-only. The outcome must stay green."; `Carry` -- "Leave open as debt."; `Close as accepted` -- "Record it
closed unchanged."

**Option selected (verbatim):** "Fix (Recommended)"

## R72-06 -- CR71-IN-03

**Question (verbatim):** "CR71-IN-03: tests/test_v67_repin.py has a dead `digest` parameter, and its P6 check is not
scoped to its section. The fix removes the parameter and scopes P6. Inside the drafted seam. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Remove the dead parameter and scope P6 to its section, with a
leg showing that an out-of-section match no longer passes."; `Carry` -- "Leave open as debt."; `Close as accepted` --
"Record it closed unchanged."

**Option selected (verbatim):** "Fix (Recommended)"

## R72-07 -- CR71-IN-05

**Question (verbatim):** "CR71-IN-05: run_service_entry.py `path_key` (:995-998) folds case with `.lower()`. NTFS
folds to upper case, so a few non-ASCII letters compare differently. The fix uses `.upper()` and adds a test row. The
behaviour changes only for non-ASCII case folding in the overlap/path comparison. Inside the drafted seam. Fix, carry
or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Switch to .upper() and add a test row with a letter whose lower
and upper folds differ. Run the entry tests that call entry.main after the commit."; `Carry` -- "Leave open as
debt."; `Close as accepted` -- "Keep .lower() and record it closed."

**Option selected (verbatim):** "Fix (Recommended)"

## R72-08 -- CR71-IN-07

**Question (verbatim):** "CR71-IN-07: tests/test_v66_gate_records.py:318-323 and tests/test_v67_gate_records.py:204-207
compare raw bytes to blobs, which is line-ending sensitive. Research found that the blob-id comparison the review asks
for already exists just above (:312-317). It reads the bytes comparison as the intended pin under autocrlf, so it
recommends close-as-accepted. Fix, carry or close?"

**Options offered, in order:** `Close as accepted (Recommended)` -- "Record it closed. The blob-id comparison already
covers it, and the bytes pin is deliberate. No edit."; `Fix` -- "Normalise line endings or compare blob ids only, in
both files."; `Carry` -- "Leave open as debt."

**Option selected (verbatim):** "Close as accepted (Recommended)"

## R72-09 -- CR71-IN-08

**Question (verbatim):** "CR71-IN-08: the docstring wrap in tests/test_v66_gate_records.py:6-7 is broken ('form:'
split onto its own line). The fix rewraps it, docstring only. Inside the drafted seam. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Rewrap the docstring in the same plan that edits
test_v66_gate_records.py for IN-02."; `Carry` -- "Leave open as debt."; `Close as accepted` -- "Record it closed
unchanged."

**Option selected (verbatim):** "Fix (Recommended)"

## R72-10 -- Phase 72 seam

**Question (verbatim):** "Phase 72 seam (R70-01), to be appended verbatim to .planning/v6.7-DISPATCH-RULE.md before the
first plan. Research's draft, plus tests/test_ems_v2_output_regen.py for your WR-07/IN-04 rulings, passes the
dispatch check on a scratch copy (check_rule []; research's self-test 70/70). existing: run_service_entry.py,
run_service_store.py, riskmvp_fetch.py, and tests test_riskmvp_fetch, test_demo1a_profile_boundaries,
test_v66_gate_records, test_v61_closing_packet, test_v67_repin, test_run_service_applicability_pin,
test_run_service_entry_gates, test_run_service_store_gates, test_ems_v2_output_regen, suite_shards.json. new:
tests/test_v67_gate_records.py, test_v67_run_package.py, test_v67_consumption_record.py, and docs/v67_run_package/
RUN_PACKAGE.md, WALKTHROUGH.md, CLAUDE_MD_AMENDMENT_DRAFT.md, RUN_REQUEST_DRAFT.json, RUN_AUTHORIZATION_DRAFT.json.
Excluded: CLAUDE.md, .gitignore, pyproject.toml, docs/v66_run_package/**, test_v66_run_package.py, the R70-03 frozen
modules, scripts/, and the other regen-candidate test_run_service_*.py files. If the RREC-01 record write turns the
crash matrix red (not yet measured), that is a STOP for a separate ruling. Which seam?"

**Options offered, in order:**
- `Draft + output_regen (Recommended)` -- "Append the seam exactly as listed. Any later need outside it, such as
  crash-matrix fallout from the record write, is a STOP and a seam amendment by ruling."
- `Research draft only` -- "Leave out tests/test_ems_v2_output_regen.py. This contradicts the WR-07/IN-04 fix
  rulings, which would then be carried."

**Option selected (verbatim):** "Draft + output_regen (Recommended)"

**Applied.** The seam was appended to `.planning/v6.7-DISPATCH-RULE.md` (12530 B to 13389 B, append-only, LF, as on
the scratch copy). The dispatch check then reported `SELF-TEST 70/70` and `COVERAGE OK`, and its default run over the
15 existing v6.7 plans reported `PROBLEMS 0`.

## R72-06a -- CR71-IN-03, the P6 scope (follow-up to R72-06)

**Why asked.** The planner measured, and the orchestrator re-checked, that in both ruled records
(`67-CHECKPOINT-1-FILE-CHOICE.md`, `67-CHECKPOINT-2-DIGEST.md`) the single `**Source.**` paragraph sits at line 3,
before the `## CPn --` heading at line 5. R72-06's question had not named this, so it was asked separately.

**Question (verbatim):** "R72-06a (follow-up to R72-06, CR71-IN-03). R72-06 said 'scope P6 to its section', but I
checked: in both ruled records (67-CHECKPOINT-1-FILE-CHOICE.md, 67-CHECKPOINT-2-DIGEST.md) the single '**Source.**'
paragraph is at line 3, BEFORE the '## CPn --' heading at line 5. Scoping P6 literally to _section(lines, n) turns
test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim red, and the records are never edited. The
review's own fix said to scope it 'if section scoping is still intended'. The dead-parameter half of R72-06 is
unaffected. How should P6 be scoped?"

**Options offered, in order:**
- `Scope P6 to the record preamble (Recommended)` -- "The Source paragraph must lie in the lines before the first
  '## ' heading and be the only one there. A Source paragraph moved into or after the CP section fails P6. Every
  existing test stays green."
- `Scope P6 to the CP section literally` -- "The existing record test turns red. That needs a separate ruling on the
  record or the test; 72-06 commits only the dead-parameter half and stops."
- `Remove the dead parameter only` -- "P6 stays whole-record; IN-03's scope half is closed as accepted."

**Option selected (verbatim):** "Scope P6 to the record preamble (Recommended)"

## R72-E1 -- RREC-01 write point after the 72-01 measurement (VERDICT STOP)

**Why asked.** Plan 72-01 measured the D72-02 design on a scratch copy (C72-MEAS c6668d9ab2,
`72-RREC-MEASURE.md`, last line `VERDICT STOP`): P1 RED_SET 318, of which 314 OUT_OF_SEAM
(`tests/test_run_service_crash_matrix.py` 310, `tests/test_run_service_command.py` 1,
`tests/test_run_service_duplicate.py` 1, `tests/test_run_service_single_use.py` 2) and 4 IN_SEAM_PIN
(`tests/test_run_service_store_gates.py`, one `_remove_temporary` call-site pin). P3 (option B) RED_SET 1.
72-02's dispatch precondition requires this ruling before dispatch. Asked by the orchestrator through
AskUserQuestion on 2026-12-05.

**Question (verbatim):** "Plan 72-01 measured where the v6.7 consumption record should be written, and the planned
design fails the check. Writing the record at the run service's consumption point (D72-02) turns 318 existing
run-service tests red. 314 of those are outside Phase 72's seam: 310 crash-matrix tests (the record shows up in the
test repository's tree), 1 command test, 1 duplicate-check test and 2 single-use tests. Writing it from main()
instead turns 1 test red. Writing it only for the v6.7 authorization id RSA-V67-RISKMVP-42AA362C turns 0 red outside
the seam. Every option except C also needs 4 in-seam store-gate pin updates (an allowlist of the functions that may
call _remove_temporary). Which option should plan 72-02 implement?"

**Options offered, in order:**
- `D: v6.7 id only (Recommended)` -- "Write the record at the D72-02 point only when the authorization id is
  RSA-V67-RISKMVP-42AA362C. The refusal is unchanged and checks every id. 0 reds outside the seam, plus the 4
  in-seam pins. This narrows RREC-01's write to the v6.7 run, which is the only run authorized."
- `B: write from main()` -- "Move the write and the refusal into main(), before run(). 1 red outside the seam
  (test_the_command_reads_the_consumption_ledger), which would need its own ruling. Callers that use run() directly
  are neither recorded nor refused. This moves the D72-02 point."
- `A: keep D72-02, edit tests` -- "Keep the planned design and edit 314 byte-pinned tests in 4 files, with one
  ruling per file and a seam amendment. Highest churn."
- `C: skip if .planning absent` -- "Skip the write when the .planning directory is absent. Same 318 reds as the
  planned design, because every test repository has .planning. Research advises against it."

**Option selected (verbatim):** "D: v6.7 id only (Recommended)"

**Consequence.** The selection is not "proceed with P1 as measured", so per 72-02-PLAN.md section objective the
orchestrator returns 72-02 to the planner for revision before dispatch. The ruling covers only the write condition
and the 4 IN_SEAM_PIN updates it names; any further out-of-seam red found in the real tree is a new STOP.
