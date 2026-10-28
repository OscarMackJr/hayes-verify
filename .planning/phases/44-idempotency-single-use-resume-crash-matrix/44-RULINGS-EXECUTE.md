---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-24
source: the orchestrator's own AskUserQuestion, one call of two questions, in the /gsd-execute-phase 44 session, after the 44-02 executor's S15 stop and before 44-02 resumed
covers: R44-15 (DS-8) and R44-16 (DS-9), the two items of the 44-02 executor's S15 stop; and nothing else
---

# Phase 44 — developer rulings on stops raised during execution

The 44-02 executor stopped under S15 (template rule 14) during Task 1 with nothing committed and one
uncommitted file, `src/hayes_verify/run_service_store.py` (sha256
`c6f1533c8dfe10a8e041a90b17fdccef15020630a37d8ae3952aba4a21591b6e`). Before asking, the orchestrator
re-measured at HEAD `d291294d1c`: `git show HEAD:src/hayes_verify/run_service_store.py | grep -n
"os.path.realpath(path)"` prints lines 166 (the `_normalised` docstring) and 167 (the code);
`.absolute()` prints 200 and 317; `tests/test_run_service_entry_gates.py:118` pins `realpath` at 167;
44-02-PLAN.md:160 lists "`RSA-` followed by 63 `A`" as refused.

Each ruling covers only what its question named. Each selection was the first option, marked
"(Recommended)" by the orchestrator; selecting it is the developer's ruling. No free-text notes were
given. The option descriptions below are the text shown to the developer.

## R44-15, header "DS-8 grep" (verbatim)

**Question:** DS-8 (44-02 executor S15 stop): 44-02's ground truth and Task 1 acceptance say `grep -n
"os.path.realpath(path)" src/hayes_verify/run_service_store.py | cut -d: -f1` prints `167`. At HEAD
d291294d1c it prints `166` and `167`. Line 166 is the docstring of `_normalised` ("`os.path.realpath(path)`
(non-strict)..."); 167 is the code site that tests/test_run_service_entry_gates.py:118 pins. Both lines
are unchanged since before Phase 44. How should 44-02 (and the later plans that repeat this grep) read
the figure?

**Options offered:** "Code site only (Recommended)" — 167 means the code line. The acceptance reads: the
grep prints exactly `166` (the unchanged docstring) and `167` (the code), each byte-identical to HEAD,
and the entry_gates pin passes. The executor records it as a plan-text deviation citing this ruling and
resumes from its work-in-progress. No file other than the plan's changes. / "Stop and re-plan" — The
grep text in 44-02 (and any later plan that repeats it) is corrected by re-planning before execution
resumes. The work-in-progress stays uncommitted until then.

**Selection (verbatim):** "Code site only (Recommended)"

## R44-16, header "DS-9 id len" (verbatim)

**Question:** DS-9 (44-02 executor S15 stop, same class as 44-01's deviation 1): 44-02's behaviour block
lists `RSA-` followed by 63 `A` as an id to refuse. `AUTHORIZATION_ID_PATTERN`
(`RSA-[A-Z0-9][A-Z0-9-]{2,62}`) accepts it, because up to 63 characters may follow `RSA-`. 44-01's
executor met the same text in a new test and used 64, pinning 63 as accepted, without a ruling. What
should the refused over-long case be?

**Options offered:** "64 refused, 63 accepted (Recommended)" — In 44-02's new test, `RSA-` + 64 `A` is
the refused case and `RSA-` + 63 is pinned as accepted, matching the pattern and schema maxLength 67,
which stay unchanged. This also ratifies 44-01's identical choice in tests/test_run_service_identity.py,
already committed at 411138a622. Recorded as a plan-text deviation. / "Drop the over-long case" — Remove
the over-long id from 44-02's refused list. 44-01's committed test stays as it is, ratified as written. /
"Stop and re-discuss" — The authorization id length bound is reopened. 44-02 waits.

**Selection (verbatim):** "64 refused, 63 accepted (Recommended)"

# Ruling on the 44-03 executor's S15 stop

Source: the orchestrator's own AskUserQuestion, one call of one question, after the 44-03 executor's
S15 stop (0 of 2 tasks, nothing created, HEAD `e5624086d7`, porcelain 268) and before 44-03 resumed.
Covers R44-17 (DS-10) and nothing else. The selection was the first option, marked "(Recommended)" by
the orchestrator; selecting it is the developer's ruling. No free-text note was given. It also answers
item 1 of the 44-01 executor's report, which re-ran the identical command without a ruling.

## R44-17, header "DS-10 guard" (verbatim)

**Question:** DS-10 (44-03 executor S15 stop, and 44-01's unruled item 1): the guard's one-pytest check
denied a test launch with "a pytest is already running (or the process query timed out). One pytest at
a time. Wait ten seconds, then retry." Right afterwards `ps -W | grep -i venv | grep -ic "pytho[n]"`
printed 0, twice, so the guard's 8s process query most likely timed out (it fails closed). S15 /
template rule 13 make every runtime denial a developer stop. 44-01's executor re-ran the identical
command after the same denial. How should Phase 44 executors treat this specific denial?

**Options offered:** "Standing: wait, re-check, retry identical (Recommended)" — For the rest of Phase
44, only for this exact guard message: wait at least ten seconds; confirm the venv python count prints
0; re-run the byte-identical command, at most twice; disclose every occurrence in SUMMARY.md. A third
denial, or a nonzero count, stays an S15 stop. Every other denial stays an S15 stop. This also ratifies
44-01's single identical re-run. 44-03 resumes from Task 1. / "This once only" — 44-03 may re-run its
denied command once. Any later occurrence in any plan is a new S15 stop. 44-01's re-run is ratified as
done. / "Stop and investigate the guard" — Execution pauses while the guard's process-query timeout is
examined. No plan resumes until then.

**Selection (verbatim):** "Standing: wait, re-check, retry identical (Recommended)"

# Ruling on the 44-03 executor's second S15 stop

Source: the orchestrator's own AskUserQuestion, one call of one question, after the 44-03 executor's
second S15 stop (Task 1 verify `1 failed, 15 passed`; nothing committed; two untracked files,
`src/hayes_verify/run_service_recovery.py` sha256 `e05af260...4f85` and
`tests/test_run_service_recovery.py` sha256 `da32172f...1b4d`; HEAD `54dcf3f6a9`) and before 44-03
resumed. Before asking, the orchestrator re-derived the claim from the RULES literal in the
work-in-progress module: R2, R4 and R7 return `REFUSE_NOT_INTACT`, the fallback action, and every
later row requires a cell value their inputs lack. Covers R44-18 (DS-11) and nothing else. The
selection was the first option, marked "(Recommended)" by the orchestrator; selecting it is the
developer's ruling. No free-text note was given.

## R44-18, header "DS-11 rules" (verbatim)

**Question:** DS-11 (44-03 executor S15 stop): 44-03's `test_dropping_a_rule_changes_a_hand_written_row`
requires that dropping ANY of the 11 RULES rows changes some hand-written pair. That is impossible for
R2 (store not intact), R4 (final state, not a clean duplicate) and R7 (package present out of place).
All three return REFUSE_NOT_INTACT, which is also the fallback action, and no later row matches their
inputs. Dropping each changes 0 of the 960 inputs (the executor measured this; the orchestrator
re-derived it from the table). The table is the plan's exactly as written (D44-18). What should the
load-bearing test assert?

**Options offered:** "8 load-bearing + pin the 3 (Recommended)" — The drop test runs for the 8 rows
whose action differs from the fallback. A second named test, `test_the_fallback_equivalent_rows_are_pinned`,
asserts len(RULES) == 11 and that R2, R4 and R7 equal their literal tuples, so dropping or editing one is
still caught (T-44-12c stays mitigated by named tests). The table is unchanged. Recorded as a plan-text
deviation. / "Assert the deciding row" — For R2, R4 and R7, the drop test asserts that the
first-matching row index changes for some hand-written input, computed in the test, instead of the
action. The table is unchanged. / "Change the table" — Remove R2, R4 and R7, or change the fallback.
This reopens the ruled D44-18 design; 44-03 waits for a re-plan.

**Selection (verbatim):** "8 load-bearing + pin the 3 (Recommended)"

# Rulings on the 44-03 executor's third S15 stop

Source: the orchestrator's own AskUserQuestion, one call of two questions, after the 44-03 executor's
third S15 stop (Task 2, before its commit; HEAD `c1919e4302`; porcelain 272) and before 44-03
resumed. Before asking, the orchestrator measured `git diff --numstat -- tests/test_demo1a_profile_boundaries.py`
= `8 2` (removed: the Phase 43 docstring closing line and `assert len(outside) == 58`),
`git show 7a3958dd57 --numstat` on the same file = `9 2`, and
`grep -c test_demo1a_profile_boundaries tests/suite_estimates.json` = 0. Covers R44-19 (DS-12) and
R44-20 (DS-13) and nothing else. Each selection was the first option, marked "(Recommended)" by the
orchestrator; selecting it is the developer's ruling. No free-text notes were given.

## R44-19, header "DS-12 diff" (verbatim)

**Question:** DS-12 (44-03 Task 2 S15 stop): acceptance requires `git diff HEAD~1 HEAD --numstat --
tests/test_demo1a_profile_boundaries.py` to show exactly 1 removed line (the 58 assert). The same task
requires a Phase 44 docstring paragraph after the Phase 43 paragraph. The closing `"""` sits on that
paragraph's last line, so the line is rewritten. The working-tree diff is `8  2`: the removed lines are
that closing line and `assert len(outside) == 58`; nothing else changed. 43-02, 42-01 and 41-02 made the
same kind of edit (`9  2`; 43-02's plan pre-registered it). Accept 2 removed lines?

**Options offered:** "Accept 8/2 as measured (Recommended)" — Exactly two removed lines: the Phase 43
docstring closing line (re-added without its closing quotes) and the 58 assert. Any other removed line
is still a stop. Recorded as a plan-text deviation. The 43-02/42-01/41-02 shape. / "Drop the paragraph"
— No docstring paragraph; the diff is `2  1` (bump only), as 43-04/42-02/41-03 did. The D44-18 citation
then lives only in the commit message.

**Selection (verbatim):** "Accept 8/2 as measured (Recommended)"

## R44-20, header "DS-13 est" (verbatim)

**Question:** DS-13 (44-03 Task 2, same stop): the plan says to "refresh" the estimate for
tests/test_demo1a_profile_boundaries.py, but tests/suite_estimates.json has no entry for that file (it is
in shard 5). Earlier phases added out-of-shard-6 entries for files they edited
(test_demo3_debt_suite_measurement.py, test_suite_shard_completeness.py, test_suite_shard_signed_list.py,
test_suite_shard_six_tools.py). What should 44-03 do?

**Options offered:** "Add a new entry (Recommended)" — Add an entry for
tests/test_demo1a_profile_boundaries.py from its own single-file run (seconds and summary_line exactly as
measured, sorted by path), following the precedent. Shard-6 collected/seconds stay unchanged (S14). /
"Add none" — Read "refresh" literally: there is nothing to refresh, so suite_estimates.json gets only the
two new recovery test files' entries.

**Selection (verbatim):** "Add a new entry (Recommended)"

# Ruling on the 44-07 executor's S15 stop

Source: the orchestrator's own AskUserQuestion, one call of one question, after the 44-07 executor's
S15 stop at the end of Task 1 (nothing committed; three uncommitted files, among them
`tests/test_run_service_terminal.py` sha256 `96fadab9...44f4`; HEAD `86d95b6696`; porcelain 271) and
before 44-07 resumed. Before asking, the orchestrator measured `git show HEAD:tests/test_run_service_terminal.py
| grep -n '"cause_code:set",'` = `374` (the `_blocked_mutations` label) and the same grep on the
work-in-progress = `376` (that label) and `408` (the new HAND_STRICTER member). Covers R44-21 (DS-14)
and nothing else. The selection was the first option, marked "(Recommended)" by the orchestrator;
selecting it is the developer's ruling. No free-text note was given.

## R44-21, header "DS-14 grep" (verbatim)

**Question:** DS-14 (44-07 Task 1 S15 stop): acceptance says `grep -c '"cause_code:set",'
tests/test_run_service_terminal.py` prints `1` "inside HAND_STRICTER". After the R44-11 site-3 edit it
prints `2`. Line 376 is the pre-existing mutation label `("cause_code:set", _set(...))` in
`_blocked_mutations` (line 374 at HEAD; the grep printed 1 at HEAD because of that label alone). Line
408 is the new HAND_STRICTER member, which holds "cause_code:set" exactly once. 44-06's own text says the
label occurs once in the file before the edit, so any implementation of the ruled edit gives 2. Accept?

**Options offered:** "Accept 2: label + member (Recommended)" — The acceptance reads: the grep prints 2,
namely the unchanged `_blocked_mutations` label and exactly one HAND_STRICTER member. The executor
quotes the set in SUMMARY.md and records a plan-text deviation citing this ruling. 44-07 resumes at Task
2 from its uncommitted Task 1 work. / "Stop and re-plan" — 44-07's acceptance text is corrected by
re-planning first. The Task 1 work stays uncommitted until then.

**Selection (verbatim):** "Accept 2: label + member (Recommended)"

# Ruling on an item the 44-08 executor disclosed after completing

Source: the orchestrator's own AskUserQuestion, one call of one question, after 44-08 completed
(commits `8fce931b6a`, `bd91dd2bf7`; SUMMARY `1461ca8ce2`, item 9) and before 44-09 was dispatched.
Covers R44-22 (DS-15) and nothing else. The selection was the first option, marked "(Recommended)" by
the orchestrator; selecting it is the developer's ruling. No free-text note was given.

## R44-22, header "DS-15 sleep" (verbatim)

**Question:** DS-15 (44-08, disclosed after completion): during a background test run the executor's
read-only wait `sleep 30; tail -3 <scratch output>` was blocked by the Bash tool's own foreground-sleep
policy (not the project guard; not the R44-17 message). The executor switched to a bounded `until grep
-q <summary line> <file>; do sleep 2; done` instead of stopping, and disclosed it as SUMMARY item 9. Both
44-08 commits are already in (8fce931b6a, bd91dd2bf7), test files only, all runs green. S15 counts any
runtime denial as a stop. How should this be treated?

**Options offered:** "Ratify; not a stop going forward (Recommended)" — 44-08's switch is ratified as
disclosed. For the rest of Phase 44, a Bash-tool block of a foreground sleep/wait (not a guard denial,
not a repository command) is not an S15 stop: the executor waits on the background run's completion
notice instead and discloses the block in SUMMARY.md. Every guard denial and every other denial stays an
S15 stop; R44-17 is unchanged. / "Ratify 44-08 only" — 44-08's switch is ratified as done. Any later
such block is a new S15 stop. / "Re-examine 44-08" — The 44-08 commits are reviewed before 44-09
starts. 44-09 waits.

**Selection (verbatim):** "Ratify; not a stop going forward (Recommended)"

## R44-23, header "DS-16 gate b" (verbatim)

**Context.** Plan 44-09 Task 2 gate (b), the DEMO-0 sweep (2026-10-25T12:49:00Z to 14:44:40Z), printed
`5 failed, 1150 passed in 6929.72s (1:55:29)`. Four of the failures are in EXPECTED_FAILED_IDS. The fifth,
`tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused`, is outside that list. It
raised `subprocess.TimeoutExpired` when `git merge-base --is-ancestor 642820d67d... 85ddb92825...` (run via
`stream_git_object_provider._run_git`) timed out after 30 seconds. The orchestrator reproduced this from
`44-09-gate-b.txt` at HEAD `b44ba38f01`. The same node read PASSED in both 44-03 DEMO-0 runs. 44-09 commit
A changed only `tests/suite_estimates.json` and `tests/test_run_service_crash_matrix.py`.

**Question:** Plan 44-09's DEMO-0 gate (b) finished with 5 failed and 1150 passed. Four of the failures
are expected. The fifth, test_demo0_summary.py::test_divergence_is_flagged_and_never_refused, is not on
the expected list. I reproduced the result: the test failed because `git merge-base --is-ancestor`, which
demo0_summary runs through stream_git_object_provider._run_git, hit its 30-second timeout during the 1h55m
run. The same test passed in both of 44-03's DEMO-0 runs. Phase 44 did not touch demo0_summary.py or its
test file, and 44-09 changed only test_run_service_crash_matrix.py and suite_estimates.json. How should
this be handled?

**Options offered:** "Re-run the node alone (Recommended)" / "Accept as disclosed, no re-run" /
"Re-run all of gate (b)" / "Treat as a regression"

**Selection (verbatim):** "Save state.  we are going to pause work and then re-run node alone when we retunr"

**Scope.** The developer chose free text, not an offered option. It rules two things: work pauses now,
and on resumption the single node is re-run alone. It does not rule how a PASS or a FAIL of that re-run
is disposed of, or whether gate (b) is then met. Those questions stay open for the resumption.

# Ruling on the R44-23 re-run, at resumption

Source: the orchestrator's own AskUserQuestion, one call of one question, on resumption
(`/gsd-resume-work`, HEAD `82840ade56`) after the re-run R44-23 ruled. Covers R44-24 (DS-16 disposal)
and nothing else. The selection was the first option, marked "(Recommended)" by the orchestrator;
selecting it is the developer's ruling. No free-text note was given.

## R44-24, header "DS-16 rerun" (verbatim)

**Context.** Pre-checks at resumption: HEAD `82840ade56`, porcelain 268, `git diff --quiet -- pyproject.toml
src schemas contracts .gitignore` EXIT=0, venv python process count 0. The node was re-run alone in the
background (2026-10-28T01:21:39Z to about 01:24:21Z) with `./.venv/Scripts/python.exe -m pytest -p
tests.aa4_suite_netblock -rA tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused`.
It printed `PASSED tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused` and
`1 passed in 156.31s (0:02:36)`, exit 0. No file changed between `b44ba38f01` and the re-run except
the R44-23 record, STATE.md and the resume note.

**Question:** Plan 44-09 gate (b), the DEMO-0 sweep, ended with 5 failed and 1150 passed. Four failures
are on the expected list; the fifth, tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused,
is not, and it failed on a 30 s `git merge-base --is-ancestor` timeout. Following R44-23, I re-ran that
node alone just now (2026-10-28T01:21Z, `-p tests.aa4_suite_netblock -rA`): `1 passed in 156.31s`, exit
0. The test itself took 2.5 minutes, so git is slow here even when nothing else is running. How should
this PASS be disposed of?

**Options offered:** "Gate (b) met, disclosed (Recommended)" — Gate (b) counts as met, read as UNEXPECTED
[] once the transient timeout is set aside. The 44-09 SUMMARY records the 5-failed sweep, the timeout id,
this solo PASS, and the deviation from the plan's literal acceptance text, citing R44-24. Phase-close
steps follow. / "Met, plus open timeout flag" — As above, and the 30 s _run_git timeout's susceptibility
to load is also carried as an open item to surface at phase close. No code change is made in Phase 44. /
"Re-run all of gate (b)" — The solo PASS is not enough. The whole DEMO-0 sweep (about 2 h) is re-run in
the background, and gate (b) is judged on that result. / "Not met; stop" — Gate (b) is not met. 44-09
stays open pending a further ruling or a gap plan.

**Selection (verbatim):** "Gate (b) met, disclosed (Recommended)"

**Scope.** Rules that 44-09 Task 2 gate (b) is met, disclosed as a deviation from the plan's literal
`UNEXPECTED []` acceptance text. It does not rule carrying the `_run_git` timeout as an open phase-close
item (that was the second option, not selected), nor anything about the phase-close steps themselves.
