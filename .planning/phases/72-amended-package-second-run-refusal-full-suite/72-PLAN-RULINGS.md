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

## R72-E2 .. R72-E13 -- Phase 72 code review dispositions (72-REVIEW.md, 665129393b)

**Why asked.** D72-11 runs the code review of plans 72-01..08 before the suite. 72-REVIEW.md (committed alone at
665129393b) has 2 critical, 4 warning and 8 info findings. The orchestrator verified both critical findings against
the code (run_service_entry.py: the refusal follows `_existing_run`, :1931-1935; the write at :1695 checks no marker;
riskmvp_fetch.py:150-154 derives its own root). Asked by the orchestrator through its own AskUserQuestion on
2026-12-05, in three calls; the Recommended option was listed first in each question. Each ruling covers only the
finding its question named. The questions' three non-ASCII characters (a sharp s and an fi ligature in R72-E6, a
section sign in R72-E11) are spelled out in words to keep this file ASCII; every other character is verbatim.

### R72-E2 -- CR72-CR-01

**Question (verbatim):** "CR72-CR-01 (critical): the v6.7 close-marker refusal is skipped for any run that already
has a stored manifest. A v6.7 run opened before the close but not yet consumed can therefore resume after the v6.7
milestone audit file exists. It then consumes, writes the record and seals; the reviewer proved this on temp roots.
R72-03 ('new starts only') was asked about the consumption RECORD refusal only, not the close marker. How should the
close-marker refusal apply?"

**Options offered, in order:**
- `At consumption too (Recommended)` -- "Also check the close marker at the consumption point in _run_opened, so a
  resumed run that has not consumed is sealed BLOCKED (SVC_AUTHORIZATION_EXPIRED) after the close. Duplicate and
  post-consumption answers keep working, which is what R72-03 protects. Named test plus in-memory leg."
- `Every invocation` -- "Refuse every invocation once the close marker exists, including duplicate/resume answers
  for an already consumed run. An interrupted run stays unsealed after the close."
- `Leave as is` -- "Keep the close refusal for new starts only. A pre-close, unconsumed run may still consume after
  the close. Record CR-01 as accepted."

**Option selected (verbatim):** "At consumption too (Recommended)"

### R72-E3 -- CR72-CR-02

**Question (verbatim):** "CR72-CR-02 (critical): the run service's v6.7 record and close-marker checks use the
caller-supplied --repository-root. Any other directory holding copies of the pinned files, plus a fresh
--store-root, bypasses the second-run refusal and writes its own record there. The fetch instead derives its root
from its own module location, as D72-01 intended. How should the run service bind its root?"

**Options offered, in order:**
- `Own root + v6.7 pin (Rec.)` -- "Derive the repository root from the module location, as the fetch does. Refuse a
  new start if a record or close marker exists under either the argument root or the own root. For the v6.7 id,
  also refuse unless --repository-root resolves to the own root, so the one recorded run can only write the fixed
  file. Tests inject the own root in memory."
- `Check both roots only` -- "Refuse if a record or marker exists under either root, but do not require the v6.7
  run to use the own root. A v6.7 run started elsewhere would write its record outside the repository."
- `Accept as is` -- "Rely on the command template's hard-coded --repository-root and the developer starting the one
  run (start ruling Q4). Record CR-02 as accepted."

**Option selected (verbatim):** "Own root + v6.7 pin (Rec.)"

### R72-E4 -- CR72-WR-01..04

**Question (verbatim):** "The Phase 72 review also has 4 warnings. CR72-WR-01: a v6.7 run that meets another run's
record stays open forever, failing with STORE_RECORD_EXISTS (exit 33) and never sealed. CR72-WR-02: R72-03's resume
side has no test. CR72-WR-03: the CR71-WR-05 fix is never applied to the real tree, so the blind spot is unchanged.
CR72-WR-04: v6.7 sweep rule (d) recognises only the literal name REPO_ROOT, and its main coverage passes vacuously.
How should they be handled?"

**Options offered, in order:**
- `Fix all 4 in gap plan (Rec.)` -- "Fix WR-01..04 in the same gap plan as the critical fixes, before the suite
  (D72-11): WR-01 seals BLOCKED mirroring the R44-06 ledger-race branch; WR-02 adds the resume test and leg; WR-03
  applies the check to untracked src/hayes_verify only; WR-04 widens rule (d) with plants."
- `Fix WR-01/02, carry 03/04` -- "Fix the two run-service warnings now; carry WR-03 and WR-04 (test-sweep strength)
  to a later phase as open debt."
- `Ask per item` -- "Put each warning to you separately as fix / carry / close before the gap plan is written."

**Option selected (verbatim):** "Fix all 4 in gap plan (Rec.)"

### R72-E5 -- CR72-IN-01..08 disposition method

**Question (verbatim):** "The review also has 8 Info items, CR72-IN-01..08. Examples: .upper() over-folds 102
characters and fails closed; the allowlist only applies from 2 call sites; replay answers an overlap with
RECORDS_UNREADABLE; the fetch's close-marker clause has no own leg and its root is not checked to be a repository;
the package wording 'before any target read' is broader than the code; the sweep reads untracked files; and the
draft comparisons mix the working tree with HEAD. All are listed in 72-REVIEW.md. How should they be handled?"

**Options offered, in order:** `Ask per item at gap-plan time (Rec.)` -- "Same pattern as Phase 72 plan time
(D72-08): each Info item is put to you as fix / carry / close before the gap plan is finalised."; `Carry all to
Phase 73` -- "Record all 8 as carried debt; the gap plan covers only the critical and warning items."; `Fix all in
the gap plan` -- "Fix every Info item in the gap plan alongside the criticals and warnings."

**Option selected (verbatim):** "Ask per item at gap-plan time (Rec.)". Asked at once, R72-E6..E13 below.

### R72-E6 -- CR72-IN-01

**Question (verbatim):** "CR72-IN-01: path_key's new .upper() uses Python's full case mapping, so 102 BMP characters
expand (e.g. 'strasse-with-sharp-s' matches 'STRASSE', 'fi-ligature-le' matches 'FILE'). NTFS folds one-to-one, so
a legitimate store/retained pair can be refused as overlapping (fails closed, exit 35), and the test docstring's
claim 'fold as NTFS does' is not established. The fix folds per character one-to-one and adds an sharp-s/SS row
expected False. Fix, carry or close?" (The non-ASCII sharp s and fi ligature are spelled out here to keep this file
ASCII.)

**Options offered, in order:** `Fix (Recommended)` -- "One-to-one per-character upper fold, sharp-s/SS row expected
False, docstring reworded. Small src + test change in the gap plan."; `Carry` -- "Leave open as debt; it fails
closed."; `Close as accepted` -- "Accept over-folding as a fail-closed behaviour and record it closed."

**Option selected (verbatim):** "Fix (Recommended)"

### R72-E7 -- CR72-IN-02

**Question (verbatim):** "CR72-IN-02: the R72-E1 _remove_temporary allowlist pin is enforced only at two or more
call sites, so a lone call inside some other store function would be admitted. The fix checks every caller name
against REMOVE_TEMPORARY_CALLERS whatever the count, and adds a single-stray plant. (The plan applied it only at 2+
to keep the clean synthetic store green; the fix must keep that test green, e.g. by allowing the synthetic store's
own caller there.) Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Check every caller name regardless of count, with a
single-stray plant; keep test_the_no_delete_gate_passes_a_clean_synthetic_store green without editing its
expectation. Any other gate red is a STOP."; `Carry` -- "Leave open as debt."; `Close as accepted` -- "The 2+ rule
is what R72-E1's pin needed; record it closed."

**Option selected (verbatim):** "Fix (Recommended)"

### R72-E8 -- CR72-IN-03

**Question (verbatim):** "CR72-IN-03: replay() answers an overlapping store/retained root with
REPLAY_RECORDS_UNREADABLE (agent pick in 72-04), so a caller cannot tell an overlap from a corrupt store. A distinct
REPLAY_ROOTS_OVERLAP code would change REPLAY_FINDING_CODES, which tests/test_run_service_replay.py pins and the v6
packet counts (outside the seam). Fix, carry or close?"

**Options offered, in order:** `Document the reuse (Rec.)` -- "Keep the code; document the reuse at
REPLAY_FINDING_CODES and in the replay docstring, and correct the test docstring's 'reads nothing past the guard'
claim. No pinned test changes."; `New REPLAY_ROOTS_OVERLAP code` -- "Add a distinct code; needs edits to the pinned
replay test and v6 packet counts (seam amendment)."; `Carry` -- "Leave open as debt."

**Option selected (verbatim):** "Document the reuse (Rec.)"

### R72-E9 -- CR72-IN-04

**Question (verbatim):** "CR72-IN-04: on the fetch side only the whole consumption check has a load-bearing leg. The
close-marker clause has no leg of its own, and the fetch's dangling-symlink marker branch is untested. The fix adds
an in-memory leg that disarms only the marker loop (patch V67_CLOSE_MARKER_PATHS to () in a MonkeyPatch.context)
plus a dangling-link case. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Add the per-clause in-memory leg and the dangling-link test in
tests/test_riskmvp_fetch.py."; `Carry` -- "Leave open as debt."; `Close as accepted` -- "Behaviour tests already
cover the clause; record it closed."

**Option selected (verbatim):** "Fix (Recommended)"

### R72-E10 -- CR72-IN-05

**Question (verbatim):** "CR72-IN-05: the fetch derives its repository root as Path(__file__).resolve().parents[2].
That is correct for the editable install (measured: C:\temp\standars\hayes-verify), but from a non-editable
install it would be .venv/Lib, where no record or marker can exist, so the refusal would pass silently. Under the
CR72-CR-02 ruling the run service will derive the same kind of own root. The fix refuses, with a distinct code, when
<own root>/.planning is not a directory, on the fetch side and on the run service's new own-root check. Fix, carry or
close?"

**Options offered, in order:** `Fix both sides (Recommended)` -- "Fetch and run service both refuse with a distinct
code when the derived own root has no .planning directory; named test and in-memory leg each."; `Fix fetch only` --
"Add the check to the fetch; the run service's own-root check relies on its v6.7 pin to the argument root.";
`Carry` -- "Leave open as debt; the editable install is the only supported layout."

**Option selected (verbatim):** "Fix both sides (Recommended)"

### R72-E11 -- CR72-IN-06

**Question (verbatim):** "CR72-IN-06: RUN_PACKAGE.md section Consumption record and WALKTHROUGH step 6 say the record
is written 'before any target read'. But before the consumption point, run() already hashes and checks the retained
set, which is fetched target material. The record is written before ACQUISITION, which matches D72-02's D44-02
point. The fix rewords to 'before acquisition' (or 'before the target material is evaluated') and updates the
pinned RECORD_WRITE_STATEMENT in tests/test_v67_run_package.py. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Reword both documents to 'before acquisition' and update the
pinned statement in the same commit."; `Carry` -- "Leave the wording; fix at Phase 73 wording adoption.";
`Close as accepted` -- "Accept the wording as is."

**Option selected (verbatim):** "Fix (Recommended)"

### R72-E12 -- CR72-IN-07

**Question (verbatim):** "CR72-IN-07: the v6.7 real-record sweep parses every test file the recursive search finds,
including the 13 untracked Wave 2D test files. A non-UTF-8 untracked file would raise UnicodeDecodeError, and a rule
hit in unrelated untracked work would turn the sweep red on this machine only. The fix decodes strictly inside a
try, reports a failure as rule (e), and names untracked files separately in the failure message. Fix, carry or
close?"

**Options offered, in order:** `Fix (Recommended)` -- "Strict decode in a try reported as rule (e); untracked
offenders named as such in the message; the swept set itself is unchanged (still covers untracked files)."; `Sweep
tracked files only` -- "Restrict the sweep to git ls-files; untracked test files are no longer swept."; `Carry` --
"Leave open as debt."

**Option selected (verbatim):** "Fix (Recommended)"

### R72-E13 -- CR72-IN-08

**Question (verbatim):** "CR72-IN-08: the draft proofs (test_the_v67_request_draft_is_proven_against_head and the
authorization-draft test) read the v6.7 drafts from the working tree but the v6.6 drafts from HEAD. So the proof is
line-ending sensitive and does not prove the COMMITTED draft, despite its name; CONTEXT's pattern says gate and
package tests read committed blobs. The fix reads the v6.7 drafts through packet46.blob_at(REPO_ROOT, 'HEAD', ...),
as _v66_text does. Fix, carry or close?"

**Options offered, in order:** `Fix (Recommended)` -- "Read both sides from HEAD blobs; the test then proves the
committed draft."; `Carry` -- "Leave open as debt."; `Close as accepted` -- "Working-tree read is acceptable; record
it closed."

**Option selected (verbatim):** "Fix (Recommended)"

**Consequence.** Every finding is fixed (IN-03 by documentation) in orchestrator-written gap plan(s) before plans
72-09/72-10 (D72-11). Orchestrator adjudication, an agent pick and not a ruling: 72-08's frozen-file diff exiting 1
is caused only by the pre-existing Wave 2D working-tree edits under scripts/ (no commit since 262a85abba touches
scripts/ or schemas/), so it was not a STOP. 72-03's subset cross-check (agent pick) was judged by the reviewer not
to weaken the sweep; its side effect is CR72-IN-07.

## R72-E14 .. R72-E21 -- gap-plan rulings for 72-11/72-12 (first drafts uncommitted)

**Why asked.** The first 72-11 draft (sha256 9228e7f5...) measured a STOP and open questions A-G; the first 72-12
draft (9513dacd...) raised P2, P5, P6. Asked by the orchestrator through its own AskUserQuestion on 2026-12-05, in
two calls, under the developer's 'continue unattended using recommendations' (rulings and STOPs are still asked).
R72-E15 narrows R72-E3: the own-root checks apply to the v6.7 id only. R72-E14 returns 72-11 to the planner. Each
ruling covers only what its question named.

### R72-E14 -- Seal sites (72-11 STOP)

**Question (verbatim):** "STOP from the 72-11 gap plan (CR72-CR-01 and WR-01 fixes). Sealing the run BLOCKED at the consumption point adds new _seal call sites in _run_opened. Measured on a scratch copy, that turns 13 tests red in tests/test_run_service_crash_matrix.py (outside the seam, and a regen byte-pin candidate): the seal-site pins, EXPECTED_SEAL_CALL_SITES and the seal-plant legs. It also turns 1 entry-gate test red (test_the_coded_seal_placement_rule_is_load_bearing). Neither R72-E2 nor R72-E4 named these. How should 72-11 proceed?"

**Options offered, in order:**
- `Redesign via pinned site (Rec.)` -- "Route both new BLOCKED outcomes through an already-pinned seal site (the R44-06 ledger-race branch), so no seal-site pin changes. 72-11 goes back to the planner and is re-measured; any remaining red outside the seam is a new STOP."
- `Amend seam + regen ruling` -- "Keep the new seal sites; add the crash-matrix file to the Phase 72 seam and edit its 13 pinned nodes plus the entry gate through a regen byte-pin ruling."
- `Drop the seal (fail open)` -- "Refuse with an envelope instead of sealing: no new seal site, but the run stays unsealed (WR-01's defect remains for that path)."

**Option selected (verbatim):** "Redesign via pinned site (Rec.)"

### R72-E15 -- Own-root scope (R72-E3 hazard)

**Question (verbatim):** "Design hazard in R72-E3 (CR72-CR-02) as written. The run service would refuse ANY new start when the v6.7 record or a close marker exists under its OWN repository root, for every authorization id. Once the real record exists (Phase 74), or the v6.7 audit file exists at the close (it stays archived under .planning/milestones/ forever), every run-service test that starts a run on a temp root would be refused. That is most of the suite, much of it outside the seam, and it would stay red in all later milestones. How should the own-root checks be scoped?"

**Options offered, in order:**
- `v6.7 id only (Recommended)` -- "The own-root record/close-marker/.planning checks apply only when run_authorization_id is RSA-V67-RISKMVP-42AA362C (matching R72-E1's narrowing). The argument-root refusals stay for every id. Tests and later milestones are unaffected by the real record."
- `Every id, tests inject` -- "Keep R72-E3 as written; every run-service test that starts a run must inject the own root in memory (large out-of-seam edit, needs a seam amendment)."
- `Every id, accept reds` -- "Keep it as written and accept that the suite turns red once the record or close marker exists."

**Option selected (verbatim):** "v6.7 id only (Recommended)"

### R72-E16 -- Own-root source

**Question (verbatim):** "R72-E3 said to derive the run service's own root 'from the module location, as the fetch does'. In the entry, __file__ fails test_the_new_modules_discover_nothing_from_file_cwd_or_environment, and resolve() breaks the D43-15 location pins (15 sites, 8 pairs). The store forbids __file__ as well. The 72-11 plan instead reads the existing aa4_run_record_sink.REPOSITORY_ROOT, which is already one of the 15 measured sites. Its only gate edit is adding one name to ENTRY_FIRST_PARTY in tests/test_run_service_entry_gates.py, which is in the seam. Accept this source and pin edit?"

**Options offered, in order:**
- `Use sink REPOSITORY_ROOT (Rec.)` -- "Read aa4_run_record_sink.REPOSITORY_ROOT at call time; add that module to ENTRY_FIRST_PARTY (one in-seam pin edit)."
- `Ask for another design` -- "Return 72-11 to the planner for a different own-root source with no gate edit."

**Option selected (verbatim):** "Use sink REPOSITORY_ROOT (Rec.)"

### R72-E17 -- Seal code

**Question (verbatim):** "R72-E2 said a resumed, unconsumed run is 'sealed BLOCKED (SVC_AUTHORIZATION_EXPIRED)' after the close. But a BLOCKED reason code must be in run_service_terminal.STATE_OF_CODE, which is outside the seam. The 72-11 plan instead seals with reason SVC_RESUME_AUTHORIZATION_REFUSED and cause SVC_AUTHORIZATION_EXPIRED. That is the same shape a resume refused for an expired authorization window already produces. Accept this shape?"

**Options offered, in order:**
- `Reason/cause shape (Rec.)` -- "Seal reason SVC_RESUME_AUTHORIZATION_REFUSED, cause SVC_AUTHORIZATION_EXPIRED; no change to run_service_terminal."
- `Add to STATE_OF_CODE` -- "Make SVC_AUTHORIZATION_EXPIRED a BLOCKED reason in run_service_terminal (outside the seam; seam amendment)."

**Option selected (verbatim):** "Reason/cause shape (Rec.)"

### R72-E18 -- Consumption-point checks

**Question (verbatim):** "72-11 also applies the v6.7 pin, the own-.planning check and the both-roots close-marker check at the consumption point, so a resumed v6.7 run started under another root cannot write its record elsewhere. Following your 'v6.7 id only' scoping, these consumption-point own-root checks would apply only to the v6.7 id; the argument-root close-marker check at consumption (R72-E2) stays for every id. Is that within R72-E2/E3, or should it be dropped?"

**Options offered, in order:**
- `Include, v6.7 id only (Rec.)` -- "Apply the own-root pin and own-root marker/.planning checks at the consumption point for the v6.7 id only; the argument-root close-marker check at consumption for every id."
- `New starts only` -- "Keep own-root checks at the new-start refusal only; the consumption point checks only the argument-root close marker (R72-E2)."

**Option selected (verbatim):** "Include, v6.7 id only (Rec.)"

### R72-E19 -- WR-03 git listing

**Question (verbatim):** "72-12's fix for CR72-WR-03 needs a git file listing (git ls-files --others) inside tests/test_demo1a_profile_boundaries.py. Because that file names demo1b_run, the v4.1 sweep's rule (l) bans subprocess in it. The plan routes the call through the existing helper v6_closing_packet._git_out instead, as tests/test_v61_closing_packet.py already does. Is calling git through that helper acceptable here?"

**Options offered, in order:**
- `Use _git_out helper (Rec.)` -- "Call the existing helper (precedent in test_v61_closing_packet); rule (l) is unchanged and still passes."
- `Pass listing as parameter` -- "The real-tree check takes the untracked listing from a fixture defined in a file not under rule (l); more plumbing, no helper call in the boundaries file."

**Option selected (verbatim):** "Use _git_out helper (Rec.)"

### R72-E20 -- WR-03 scope

**Question (verbatim):** "R72-E4 said WR-03 'applies the check to untracked src/hayes_verify only'. 72-12 limits it to top-level src/hayes_verify/*.py, which is the scope of the F8a routing sweep itself (_MODULE_DIR). Today that is 1 untracked module; 10 more untracked entries sit under evaluator_families/ and would be excluded. Top-level only, or include subpackages?"

**Options offered, in order:**
- `Top-level only (Rec.)` -- "Match the F8a sweep's own module scope; subpackages are not routed by that sweep."
- `Include subpackages` -- "Also scan the untracked evaluator_families/ entries."

**Option selected (verbatim):** "Top-level only (Rec.)"

### R72-E21 -- Docs for the new codes

**Question (verbatim):** "The gap plans add new refusal codes: FETCH_REPOSITORY_ROOT_REFUSED (fetch, exit 3), plus SVC_REPOSITORY_ROOT_NOT_OWN and SVC_OWN_ROOT_NOT_A_REPOSITORY (run service). The run service also gets the own-root binding for the v6.7 id and the BLOCKED seal at consumption. RUN_PACKAGE.md and WALKTHROUGH.md name refusal codes but none of these, and R72-E10/E3 named no document. Should 72-12 document them?"

**Options offered, in order:**
- `Document in 72-12 (Rec.)` -- "72-12 adds the new codes, the v6.7 own-root binding and the consumption-point seal to RUN_PACKAGE.md and WALKTHROUGH.md, with pinned statements in test_v67_run_package.py."
- `Leave docs as they are` -- "Code-only; fix the wording at Phase 73's adoption."

**Option selected (verbatim):** "Document in 72-12 (Rec.)"

## R-SR-S1 .. R-SR-S4 -- v6.7 short route (2026-12-05, supersession pointer)

Ruled verbatim in `.planning/v6.7-SHORT-ROUTE-PROPOSAL.md` (5219f1f4b5). R-SR-S2 "Accept, carry (Recommended)" and
R-SR-S3 "Carry + withdraw (Recommended)" supersede the fix dispositions and gap rulings R72-E2..E21 as scoped
there: CR72-CR-01/02 accepted, CR72-WR-01..04 and CR72-IN-01..08 carried to the post-demo cleanup milestone,
gap drafts 72-11/72-12 withdrawn unexecuted to `withdrawn/`. R72-E1 and R72-01..10/R72-06a stand. 72-09/72-10
run next, ordering unchanged (72-09 depends_on [72-08]); R-SR-S4: unnamed outcome changes ruled in one batch.

## R72-E22 -- 72-09 Task 2 citation of new nodes no SUMMARY names (2026-12-05)

Raised by: 72-09 Task 2 STOP "a new node no Phase 70-72 SUMMARY names" (dry run at 95c5c40200, nothing committed):
181 new nodes, 108 named by a Phase 70-72 SUMMARY, 73 (37 functions) named only in a Phase 70-72 PLAN (70-01, 70-03,
70-04, 71-01, 71-02, 71-04, 72-02, 72-08); none named nowhere. Precedent: 69-WREG-EXPECTED.txt cites 10 ACCEPTED nodes
to PLAN files. Asked through the orchestrator's own AskUserQuestion, header "72-09 cite".

Options: "Cite first PLAN (Recommended)", "Mark ASK_IF_RED".
**Selection (verbatim):** "Cite first PLAN (Recommended)"

Option text: "Fall back to the first Phase 70-72 PLAN naming the function, as v6.6 did. Expected to pass (ACCEPTED).
72-09 re-runs from the start with that one rule added."

Consequence: in 72-09 Task 2 an ACCEPTED node cites the first Phase 70-72 SUMMARY naming its function, else the first
Phase 70-72 PLAN naming it; a node named in neither is still a STOP. 72-09-PLAN.md is not edited.

## R72-E23 -- 72-10 shard seconds at or above 3600 (2026-12-06)

Raised by: 72-10 STOP "any shard's seconds at or above 3600" (Task 3 rule, seen in Task 1; nothing committed; HEAD
FROZEN 2e1403d439, porcelain 266). Shard 3: 4379.85 s first run (TimeoutExpired in
tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test, a git
cat-file call, not fetch/run_service code), 4242.12 s on the counted D64-13 re-run (that node PASSED). Every shard 1.2-1.8x
slower than 69-11; KP events 0 for all seven reads; CLASS72 exit 1, FINDINGS 3 = the three GONE nodes. Asked through
the orchestrator's own AskUserQuestion, header "72-10 secs".

Options: "Accept run, carry reshard (Recommended)", "Reshard and re-run".
**Selection (verbatim):** "Accept run, carry reshard (Recommended)"

Option text: "Keep this run. Record shard 3's overrun and the slowdown in 72-COMPARE.md; reshard goes to the cleanup
milestone. 72-10 commits the node record (both shard-3 runs listed), shard-6 seconds, SUMMARY, then 72-COMPARE.md."
