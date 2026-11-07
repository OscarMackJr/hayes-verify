# Phase 50 -- developer rulings during execution

Rulings are numbered from R50-09, after the planning rulings R50-01..08 in `50-RULINGS-PLAN.md`.
Each question was asked with one `AskUserQuestion` call in the main session. No subagent sat between
any question and its answer. The option marked "(Recommended)" was the orchestrator's
recommendation, and selecting it is the developer's ruling. The standing instruction "keep going
unattended" rules nothing here.

## R50-09, header "50-01 stop"

**The stop.** The 50-01 executor finished Tasks 2 and 3. It made two commits: the check at
e38c051266, then the diagnosis, alone, at 3f3fccc7d0. It then stopped under template rule 14 at
Task 3's last acceptance check. `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and
`ls "$PH"/50-*-PLAN.md | wc -l` each printed 7 where 6 was registered.

**Orchestrator reproduction at 3f3fccc7d0.** The seven matches are `50-01-PLAN.md` through
`50-06-PLAN.md`, plus `50-RULINGS-PLAN.md`. Exactly 6 files match `^50-\d\d-PLAN\.md$`, and no
HXF fix plan exists.

**Question as asked:** Plan 50-01 stopped at its last acceptance check. T-50-06 expects `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and `ls "$PH"/50-*-PLAN.md | wc -l` to print 6; both printed 7. The seventh match is 50-RULINGS-PLAN.md, the planning-rulings record committed before the plans, which the glob also catches. Measured: exactly 6 files match ^50-\d\d-PLAN\.md$ (50-01..06), and no HXF fix plan exists. Every other 50-01 figure matched: 13 failed in 1094.13s with each cause as registered, check self-test 10/10, PROBLEMS 0, and the diagnosis committed alone at 3f3fccc7d0. How should the stop be judged?

**Options offered, in order:**

- `Glob over-match; accept (Recommended)` -- "The 7 is 6 numbered plans plus 50-RULINGS-PLAN.md, so T-50-06's intent (no fix plan before the diagnosis commit) is met. Record it as ruling R50-09 in 50-RULINGS-EXECUTE.md with the measured file list, commit the 50-01 SUMMARY, and mark 50-01 done. No file is edited. Later plans and the re-plan use the numbered pattern 50-[0-9][0-9]-PLAN.md for plan counts."
- `Hold for me` -- "50-01's two commits stay as they are, and nothing further runs until you look."

**Option selected (verbatim):** "Glob over-match; accept (Recommended)"

**Free-text notes (verbatim):** none

## R50-10, header "Stale line"

**The stop.** The 50-03 executor made its three task commits: 33e369cce0, bd54f9159b and
66140ce14d. It then stopped on a guard denial: a read-only grep whose pattern contained the word
"pytest". The orchestrator did not rerun that grep. It ran the plan's remaining checks itself:
partition plus line length gave `19 passed in 33.07s`, and the S13 floor read shard-6 `1666`, as
registered. The executor also asked for one judgement, which goes under R50-08's stop rule: the
comment at `tests/test_run_service_crash_matrix.py:9264`.

**Question as asked:** 50-03 is otherwise complete:
- 3 task commits;
- crash matrix 693 passed, pins + retained_gates 22 passed, all 39 run-service files 1413 passed;
- partition + line length 19 passed;
- shard-6 floor 1666, as registered;
- every RED in memory.
The executor stopped on a guard denial: a read-only grep whose pattern contained the word 'pytest'. I ran the two remaining checks myself and did not rerun that grep. One judgement remains under R50-08 ('Any further prose found false during execution is a stop'). The Phase 44 comment at tests/test_run_service_crash_matrix.py:9264 says 'This test asserts that no tracked src file does; the blob test is unchanged (T-44-107b).' Since 50-03, the paragraph's earlier sentence (:9260) says 'D50-07 limits the CR-stripped match to the seven allowlisted paths', so 'the blob test is unchanged' now reads as false in the present tense. The executor left it as a historical statement and asked for confirmation. How should it be handled?

**Options offered, in order:**

- `Rewrite in a small follow-up commit (Recommended)` -- "One comment-only edit, under R50-08: ':9264' becomes 'the blob test is unchanged by 44-22 (T-44-107b); D50-07 later limited its CR stripping'. It is committed alone before 50-04, and the crash matrix runs once more in the background. No assertion changes."
- `Leave it, historical` -- "The comment stays as written and is read as describing 44-22. The 50-03 SUMMARY records your ruling."

**Option selected (verbatim):** "Rewrite in a small follow-up commit (Recommended)"

**Free-text notes (verbatim):** none

## R50-11, header "EMS #2"

The six initial plans are complete (50-06 at 1a0d10f762). The plan check's W10 left the ordering of
EMS record #2 as an open item for the re-plan (`50-06-SUMMARY.md`). One question was asked in the
main session on 2026-11-06, before the re-plan.

**Question as asked:** Re-plan ordering (W10). All 13 expected failures were kept, so no HXF fix plan is needed. The remaining Phase 50 work is: the D50-04 constant (equal to EXPECTED_FAILED_IDS, in order, as R50-06 says when all are kept), your EMS record #2, the R50-07 extra run over the VALIDATION-named test files, the D50-15 gate run, and the D50-13 Nyquist pass with its end checkpoint. D50-14 places record #2 'after the last' HXF plan. R50-05 put record #1 before 50-01 precisely so the EMS-reading runs fall inside the bracket. Both the R50-07 run and the D50-15 gate run tests that read the EMS tree read-only (the 13-id files, DEMO-0). Where does EMS record #2 go?

**Options offered, in order:**

- `After the gate (Recommended)` -- "Order: D50-04 constant plan, then the R50-07 run, then the D50-15 gate, then your `!` EMS record #2, then Nyquist and its end checkpoint. Every EMS-reading Phase 50 run then falls between record #1 and record #2, and the two records must be equal for SC4."
- `After the constant, as D50-14 reads` -- "Record #2 comes right after the D50-04 constant plan, the last HXF plan. The R50-07 run and the D50-15 gate fall outside the bracket, and that is disclosed in the record."
- `Both points` -- "Record #2 after the constant, plus record #3 after the gate. All three must be equal."

**Option selected (verbatim):** "After the gate (Recommended)"

**Free-text notes (verbatim):** none

## R50-12, header "R50-07 files"

The re-plan's 50-08 has a scope reading that is the planner's, not a ruling. One question was asked
in the main session on 2026-11-06, while the plan check was running.

**Question as asked:** R50-07 scope. Your ruling R50-07 is 'One extra background run (Recommended)': one run of 'exactly the test files the seven VALIDATION files name that the D50-15 gate didn't cover'. Measured by the planner: 40-46-VALIDATION.md name 21 test files outside the gate by explicit path. They also name the glob `tests/test_demo0_*.py`, which matches 29 more files outside the gate. The planner's reading, not a ruling, includes the glob's files: 50 files, an estimated 1.5-3 h, pre-registered 0 failed. With only the 21, rows citing the glob would have no fresh run evidence and would become residuals for you at the 50-12 checkpoint. Which files does the R50-07 run cover?

**Options offered, in order:**

- `All 50, glob included (Recommended)` -- "The run covers the 21 explicit files and the 29 files the tests/test_demo0_*.py glob matches, so every VALIDATION row the gate doesn't cover gets fresh pass evidence. One background run, about 1.5-3 h."
- `Explicit 21 only` -- "Only the 21 explicitly named files. Rows that cite only the demo0 glob have no fresh evidence and come to you as residuals at the 50-12 checkpoint. Shorter run."

**Option selected (verbatim):** "All 50, glob included (Recommended)"

**Free-text notes (verbatim):** none

**Not covered by R50-09:** the timed `demo0_summary` build ran 333.37 s, against prior figures of
178.6-190.6 s and the 180 s bound. 50-PREREGISTRATION.md § A registers the seconds as a
measurement, not a prediction. The diagnosis records the figure without claiming a cause. It goes
to the developer at the 50-02 fix-or-keep checkpoint (the S13 cluster).

## R50-13, header "50-08 stop"

**The stop.** The 50-08 executor ran the R50-07 extra run (50 files, R50-12) once, in the
background, from P0 = 54805027d2. Its final summary line was `2 failed, 1460 passed in 4797.60s
(1:19:57)` where `0 failed` was registered. It stopped under template rule 14 and committed
nothing. The orchestrator reproduced the result by running
`tests/test_demo1b_consumption_record.py` alone, which printed `2 failed, 23 passed in 38.18s`.
The two failures were `test_no_test_writes_the_real_consumption_record` (`:1207`) and
`test_the_binding_reach_sweep_fires_on_planted_sources` (`:1638`). Both flag
`tests/test_run_service_retained_gaps.py:240`, which commit 094eed0d83 (49-05) added.

**Question as asked:** Plan 50-08 stopped. The R50-07 extra run over 50 files ended '2 failed, 1460 passed in 4797.60s', where 0 failed was registered. I reproduced it by running the one file alone: '2 failed, 23 passed'. Both failures are in tests/test_demo1b_consumption_record.py, a v4.1 sweep that only allows the real run-directory name 'demo1b-riskmvp-' in three listed test files (the _FRAGMENT_HOMES tuple at :681-688). Phase 49's commit 094eed0d83 (plan 49-05, D49-09) added tests/test_run_service_retained_gaps.py:236-242. That code builds the path to evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses and reads the 12 recorded provenance files read-only. Phase 49 closed verified without running this sweep. None of the 13 kept expected failures is involved, and the other 49 files had 0 failures. How should this be handled?

**Options offered, in order:**

- `Add it as a measured home (Recommended)` -- "A one-line edit to the sweep: tests/test_run_service_retained_gaps.py becomes a fourth home of the 'demo1b-riskmvp-' fragment only, not of the record or marker fragments. It is committed alone as a fix for a Phase 49 defect, disclosed in the 50-08 record and carried into Phase 49's record of debt. Then this file and retained_gaps rerun in the background, and must pass. The 50 files are not rerun. 50-08 resumes from its record task, with the run's 2 failures and this ruling stated."
- `Rewrite the 49-05 test` -- "Leave the sweep as it is and change test_run_service_retained_gaps.py so it no longer names the real run directory. For example, it could read a copied fixture of the 12 provenance files. This is a larger change that a new small plan would carry, with its own red/green."
- `Hold for me` -- "Nothing is committed. 50-08 stays stopped with the uncommitted check file, and nothing further runs until you look."

**Option selected (verbatim):** "Add it as a measured home (Recommended)"

**Free-text notes (verbatim):** none

## R50-14, header "CR50-C1"

**Context.** The Phase 50 code review (`50-REVIEW.md`, committed at 802509eccb) found one Critical.
The orchestrator reproduced it with the reviewer's probe, which flips
`NAMESPACE_SCOPE_RESOLUTION_ARMED` in memory only. `namespace_binding_problems` returned `[]` for all
five plants under the R50-03 scoping, and 2-3 problems each under P0.

**Question as asked:** Phase 50 code review CR50-C1 (Critical, reproduced by the orchestrator): R50-03's new scope resolution in tests/test_run_service_store_gates.py:622-730 makes the namespace-binding rule return [] for five plants the P0 rule caught (a parameter default, a lambda default, a decorator, a dead `global` binding, a dead `nonlocal` binding), e.g. `namespace = globals(); def g(namespace=namespace): return namespace.get("o"+"s")`. How should it be closed?

**Options offered, in order:**

- `Gap plan: fix in Phase 50 (Recommended)` -- "Recommended because the standing rule is to close a Critical before a phase closes. A gap plan makes scope resolution evaluate defaults/decorators in the enclosing scope and treat global/nonlocal as the outer binding, adds the five plants as must-fail cases, and re-runs the affected test files (and the gate, if you rule it)."
- `Revert rule (c) to P0` -- "A gap plan restores the P0 any-scope binding rule, which caught all five plants, and drops R50-03's scoping. Whatever R50-03 was meant to allow is refused again."
- `Carry to Phase 51 gate` -- "Nothing changes in Phase 50. CR50-C1 is listed open in the Phase 51 packet, and Phase 50 closes with a known Critical."

**Option selected (verbatim):** "Gap plan: fix in Phase 50 (Recommended)"

**Free-text notes (verbatim):** none

## R50-15, header "Warnings"

**Question as asked:** CR50-W1 (suite_shard_tools.py --prior-record re-check still requires EXPECTED_FAILED_IDS while the record writes V61_EXPECTED_FAILED_IDS; latent while all 13 are kept), CR50-W2 (CRLF_WORKING_TREE_ALLOWLIST pinned by no test, can widen silently), CR50-W3 (D50-06 frame-introspection rules miss builtins.breakpoint(), __import__("pdb"), import_module("pdb"), getattr(builtins,"breakpoint"), sys.breakpointhook()). How should these be handled?

**Options offered, in order:**

- `Fix all three in the gap plan (Recommended)` -- "Recommended because each one fixes without changing an existing assertion: the record re-check reads V61, the allowlist gets a value-and-length pin, and the five variants become new must-fail cases."
- `Fix W1 and W2; carry W3` -- "Fix the latent record bug and the allowlist pin; list W3 for the Phase 51 gate."
- `Carry all three to Phase 51` -- "No change in Phase 50; all three are listed as open debt in the Phase 51 packet."

**Option selected (verbatim):** "Fix all three in the gap plan (Recommended)"

**Free-text notes (verbatim):** none

## R50-16, header "Info + rerun"

**Question as asked:** CR50-I1..I5 are info-level (I1: xfail lines with a reason are untested; I2: collect-check misses repeated ids; I3: the read-once test counts only read_bytes; I4: a default checked by source substring; I5: same-file line citations in comments). And if any test file changes, what re-measurement closes it?

**Options offered, in order:**

- `Carry info; rerun changed files (Recommended)` -- "Recommended to keep the fix surface small. I1-I5 are listed as debt for Phase 51. After the fixes, only the changed test files are re-run in the background (under an hour), with their results recorded. The full D50-15 gate is left to Phase 51's governed suite."
- `Carry info; rerun full D50-15 gate` -- "I1-I5 are carried. After the fixes, the 57-file D50-15 gate is re-run in the background (hours) and must show the same 13 kept failures and no others."
- `Fix info too; rerun gate` -- "The gap plan also fixes I1-I5, then re-runs the full D50-15 gate."

**Option selected (verbatim):** "Carry info; rerun changed files (Recommended)"

**Free-text notes (verbatim):** none

All three were asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06.

## R50-17, header "W2 scope"

**Question as asked:** R50-15 selected 'Fix all three', whose text names only 'a value-and-length pin' for CR50-W2 (CRLF_WORKING_TREE_ALLOWLIST). The planner also added a per-entry check, test_each_crlf_allowlist_entry_is_lf_at_head_and_crlf_on_disk (the review asks for it; it catches stale entries), but it makes the test depend on the working tree: it fails on any checkout where those seven files are LF on disk, the same kind of dependency as CR49-W3. Include it?

**Options offered, in order:**

- `Pin only, as R50-15 named (Recommended)` -- "Recommended because it is exactly what was ruled, with no new checkout dependency. 50-14 keeps the value-and-length pin and drops the per-entry test; the counts become pins 9, rerun 1039. Stale-entry detection is carried as debt to Phase 51."
- `Include the per-entry check` -- "50-14 adds both tests (pins 10, rerun 1040). A checkout where the seven files are LF would turn the pins file red."

**Option selected (verbatim):** "Pin only, as R50-15 named (Recommended)"

**Free-text notes (verbatim):** none

## R50-18, header "W3 residue"

**Question as asked:** R50-15 named five debugger spellings for CR50-W3, and 50-14 catches exactly those. Three more still get through: `from sys import breakpointhook`, `from builtins import breakpoint`, and names held in variables. The planner recorded them as an `accept` threat row (T-50-106). How should they be handled?

**Options offered, in order:**

- `Carry to Phase 51 as debt (Recommended)` -- "Recommended because it keeps 50-14 to what was ruled. The three are listed beside CR50-I1..I5 for the Phase 51 gate, and T-50-106 stays `accept`, citing this ruling."
- `Also catch the two from-imports` -- "50-14 adds `from sys import breakpointhook` and `from builtins import breakpoint` as two more must-fail cases. Names held in variables are carried as debt."

**Option selected (verbatim):** "Carry to Phase 51 as debt (Recommended)"

**Free-text notes (verbatim):** none

Both were asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06, before the 50-13/50-14 plan check.

## R50-19, header "R2 Criticals"

**Context.** Round-2 review `50-REVIEW-R2.md` (committed 50e3c6f400). The orchestrator reproduced both
Criticals on the venv's Python 3.12.10: rule (c) returns `[]` for a lambda in a default, a lambda in
a decorator, and a PEP 695 bound, while the R50-14 default plant still reports.

**Question as asked:** Round-2 review of the Phase 50 gap fixes (50-REVIEW-R2.md, committed 50e3c6f400) found 2 new Criticals in 50-13's CR50-C1 fix, both reproduced by the orchestrator on the venv's Python 3.12.10 (rule (c) returns [] for each). CR50R2-C1: a lambda inside a parameter default or a decorator still resolves into the decorated function's own scope, e.g. `def g(f=lambda: namespace.get('o'+'s')): namespace = 0`. The reviewer's in-memory check found that replacing two `_binding_scope` calls with `_evaluation_scope` (store_gates :770, :777) closes it with every existing plant unchanged. CR50R2-C2: PEP 695 type-parameter bounds are judged inside the function, e.g. `def g[T: namespace.get('os')](): namespace = 0`. P0 caught both. How should they be closed?

**Options offered, in order:**

- `Gap plan 50-15: fix both (Recommended)` -- "Recommended because the standing rule is to close a Critical before a phase closes, and both are the same family R50-14 ruled to fix. One small plan: the two-call fix for C1, `type_params` handled in `_evaluation_scope`/`_enclosing_parts` for C2, the plants added as must-fail cases with a genuine RED and in-memory disarm legs, then store_gates, its importers and the walkers re-run. Then a round-3 review of just that diff."
- `Fix C1 only; carry C2` -- "A gap plan fixes only the lambda case. PEP 695 bounds (a newer syntax nothing in src uses today) are carried open to the Phase 51 gate."
- `Carry both to Phase 51` -- "No change in Phase 50; both Criticals are listed open in the Phase 51 packet, and Phase 50 closes with two known Criticals."

**Option selected (verbatim):** "Gap plan 50-15: fix both (Recommended)"

**Free-text notes (verbatim):** none

## R50-20, header "R2 W1 + info"

**Question as asked:** CR50R2-W1 (Warning): the W3 string-argument set adds `breakpoint` but not `breakpointhook`, so `getattr(sys, "breakpointhook")()`, `sys.__breakpointhook__()` and `getattr(sys, "__breakpointhook__")()` give []. Plan-check W2 narrowed the set to what round-1's Fix named, and R50-18 does not carry these, so they are neither caught nor ruled. CR50R2-I1 (a misleading 'bound more than once' message on a global-declared binding; fails closed) and CR50R2-I2 (redundant assertions in the CRLF pin test) are info. How should these be handled?

**Options offered, in order:**

- `Carry W1, I1, I2 to Phase 51 (Recommended)` -- "Recommended to keep 50-15 to the two Criticals and avoid another review round on the crash matrix. All three are listed as Phase 51 debt beside CR50-I1..I5 and the R50-17/18 items. W1 is a near relative of the R50-18 residue."
- `Also fix W1 in 50-15` -- "50-15 also adds `breakpointhook` and `__breakpointhook__` to the string-argument and attribute sets, with must-fail cases, and re-runs the crash matrix. I1 and I2 are carried."

**Option selected (verbatim):** "Carry W1, I1, I2 to Phase 51 (Recommended)"

**Free-text notes (verbatim):** none

Both were asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06.

## R50-21, header "SC5 order"

**Question as asked:** Verification round 1 (50-VERIFICATION.md, 4c70a78cd6) marks SC5/HNYQ-01 UNCERTAIN. ROADMAP criterion 5 says the VALIDATION flags are written 'after the last code commit', but the Nyquist edits (396772f08e, 057744a2b8) came before the 50-13/50-14 code commits, and 50-15 will add more. In their favour: no test def was removed or renamed after the map's baseline, and the changed files re-ran 1039 passed. How should the ordering be closed?

**Options offered, in order:**

- `Record-only re-confirmation (Recommended)` -- "Recommended because it checks the claim in code, with no VALIDATION edit. After 50-15's last code commit, a small committed check confirms that every one of the 86 mapped rows still resolves, and that each of its referenced nodes is either in a file unchanged since the map's baseline, or PASSED in the 50-14/50-15 re-run node lists. Recorded in a 50-15 task; any row that fails is a stop."
- `Accept the ordering as ruled` -- "No check. The ordering is recorded as a developer-ruled exception to criterion 5's wording, citing the 1039-passed re-run and the absence of removed or renamed test defs."
- `Re-run the Nyquist pass` -- "After 50-15, re-run 50-11's map and apply at the new HEAD, with new run evidence for every mapped row. That needs a fresh run over every VALIDATION-named file (the 50-08 + 50-09 scope, hours)."

**Option selected (verbatim):** "Record-only re-confirmation (Recommended)"

**Free-text notes (verbatim):** none

## R50-22, header "Ph49 debt"

**Question as asked:** R50-13's selected option said the Phase 49 defect (094eed0d83, fixed by eeb2c5a295) is 'carried into Phase 49's record of debt'. The 50-08 executor left that entry undone, since it edits no completed phase's file, and the verifier flags it. Where should the orchestrator write it?

**Options offered, in order:**

- `Append to 49-REVIEW-DISPOSITION.md (Recommended)` -- "Recommended because that file already carries Phase 49's debt (CR49 W1-W5/I1-I3). An append-only section in the 50-15 plan names the defect, its fix commit and R50-13, with zero removed lines, committed alone. If 47-DEBT-ALL-CHECK or any test pins that file, it is a stop."
- `Record it in Phase 50 only` -- "No completed-phase file is edited. The entry goes into a Phase 50 record (the 50-15 SUMMARY and the Phase 51 debt list), stating that it stands in for Phase 49's record of debt."

**Option selected (verbatim):** "Append to 49-REVIEW-DISPOSITION.md (Recommended)"

**Free-text notes (verbatim):** none

Both were asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06, after verification round 1.

## R50-23, header "Comp scope"

**Context.** The 50-15 plan-check (pre-commit, read-only) reported blocker B1 and warning W7. The
orchestrator reproduced W7a and W7b at HEAD 3226f898b4: rule (c) returns `[]` for each, and each,
executed with `os` imported, returns the `os` module.

**Question as asked:** The 50-15 plan-check (blocker B1, warning W7) found that the namespace-rule scope resolver counts comprehension targets as bindings of the enclosing function, though Python 3 gives comprehensions their own scope. The orchestrator reproduced two real escapes at HEAD, each reaching `os` at runtime while rule (c) returns []: W7a, `def f(): [namespace for namespace in ()]; return namespace.get('os')` (opened by R50-03 in 50-05; P0 caught it), and W7b, the same comprehension in a nested def's default (opened by 50-13; R50-03 caught it). B1: 50-15's planned `_enclosing_parts` type-param addition would open a third shape of this family (a comprehension in a type-param bound), while its other half, the `_evaluation_scope` line alone, closes CR50R2-C2 as measured. How should 50-15 proceed?

**Options offered, in order:**

- `Add a comprehension-scope rule (Recommended)` -- "Recommended because it closes the root cause rather than one shape at a time, and both W7 shapes are real fail-opens. 50-15 drops the `_enclosing_parts` type-param half (B1), and adds one rule: a comprehension's targets bind only inside the comprehension. W7a, W7b and the B1 shape become must-fail plants with a genuine RED and their own disarm leg, and all kept plants must stay identical. Then a round-3 review of the diff."
- `Drop the B1 half only; carry W7` -- "50-15 keeps to R50-19: it drops the `_enclosing_parts` addition, and adds the B1 shape as a kept/must-not-regress check. W7a and W7b are carried open to the Phase 51 gate as known fail-opens."
- `Revert rule (c) to P0` -- "Restore the P0 any-scope binding rule, which caught every shape found in rounds 1-3. Drop the R50-03, 50-13 and 50-15 scoping; whatever R50-03 was meant to allow is refused again. Needs its own plan and a re-run."

**Option selected (verbatim):** "Add a comprehension-scope rule (Recommended)"

**Free-text notes (verbatim):** none

Asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06.

## R50-24, header "B1 RED"

**Question as asked:** R50-23's selected option says 'W7a, W7b and the B1 shape become must-fail plants with a genuine RED'. The revised 50-15 plan found that the B1 shape (a comprehension inside a type-param bound) cannot have a genuine RED at HEAD: HEAD already catches it, because the type-param half that would have opened it was dropped under R50-23 itself. The planner made B1 a must-not-regress row, plus an in-memory leg 'b1-guard': with the dropped half re-added and the comprehension rule off it gives [], and with the rule on it is caught. W7a and W7b keep genuine REDs. Accept that substitute for B1?

**Options offered, in order:**

- `Accept the b1-guard substitute (Recommended)` -- "Recommended because a RED is impossible when HEAD already catches the shape. The leg shows the comprehension rule is what would guard it against the dropped change. The SUMMARY records the substitution, citing this ruling."
- `Keep B1 as a plain kept row` -- "No b1-guard leg. B1 joins the KEPT set as a must-not-regress plant only, and the plan drops the leg that re-adds the dropped code in memory."

**Option selected (verbatim):** "Accept the b1-guard substitute (Recommended)"

**Free-text notes (verbatim):** none

Asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-06.

## R50-25, header "Rule (c)"

**Context.** The round-2 plan check of the revised 50-15 (uncommitted, HEAD e69c75637e) reported a
class-body escape family. The orchestrator reproduced the first shape at HEAD: rule (c) gives `[]`,
P0 gives `['namespace name bound more than once: namespace', 'attribute of a namespace: get']`, and
the plant, run with `import os` prepended, returns the `os` module. This ruling supersedes the fix
designs of R50-14, R50-19 and R50-23/R50-24 for rule (c). R50-21 and R50-22 stand.

**Question as asked:** The round-2 plan check of 50-15 found a fourth escape family in rule (c)'s scope resolution: class bodies. `def f(): class C: namespace = 0; return namespace.get("os")` gives [] at HEAD and after the planned fix, reaches os at runtime (reproduced by the orchestrator), and P0 catches it. Five more class-body shapes behave the same way, one of which (a class-body load skipping the function scope) needs its own rule. Every escape found in rounds 1-3 (defaults/decorators, global/nonlocal, lambdas, type params, comprehensions, class bodies) was opened by R50-03's scoping or by the fixes built on it, and P0 caught all of them. R50-03's scoping exists only to clear a P0 false positive, 'bound more than once' on the R5-IN42-02 shape, which fails closed. How should rule (c) be closed?

**Options offered, in order:**

- `Revert rule (c) to P0 (Recommended)` -- "Recommended because P0 caught every escape found so far, and the cost is only R5-IN42-02's fail-closed false positive. 50-15 is rewritten to restore P0's any-scope binding count and load rule, and to remove the R50-03/50-13 scoping. All found shapes become must-fail plants that P0 must catch, the R5-IN42-02 false positive is recorded as accepted debt for Phase 51, and the R50-21 and R50-22 tasks stay."
- `Extend 50-15 to class bodies` -- "Keep the scoping approach. 50-15 adds the class-body rules (ClassDef contributes only decorators, bases and keywords to the enclosing function, plus a rule for class-body lookups), with the six shapes as must-fail plants. Expect another review round, since each round so far has found a new family."
- `Fix as planned; carry class bodies` -- "Execute 50-15 as revised (the round-2 plants and comprehensions). The six class-body shapes are carried open to the Phase 51 gate as known fail-opens."

**Option selected (verbatim):** "Revert rule (c) to P0 (Recommended)"

**Free-text notes (verbatim):** none

Asked in one AskUserQuestion call by the orchestrator in the main session, after the developer's
"keep going unattended" (which rules nothing by itself).

## R50-26, header "Class attr"

**Context.** The round-3 plan check of the uncommitted 50-15 (the R50-25 revert, HEAD 8cbf8138a1)
reported blocker B1. The orchestrator reproduced it at HEAD: `class C: namespace = globals()` then
`x = C.namespace.get("o" + "s")` gives `[]` at HEAD and with both scoping flags cleared, and, run
with `import os` prepended, `x` is the `os` module.

**Question as asked:** The round-3 plan check of the P0 revert (50-15) found an escape that P0 and HEAD both miss, so the revert does not cause it: it has been in rule (c) since Phase 42 (eac963013e). A namespace bound in a class body and read as an attribute, `class C: namespace = globals()` then `C.namespace.get("o"+"s")` (also via `self.namespace` or inside a function), gives [] from the whole gate and reaches os at runtime (reproduced by the orchestrator). Rule (c) only sees Name loads, never `C.namespace` attribute reads. The real store module does not do this. How should it be handled?

**Options offered, in order:**

- `Add one fail-closed rule in 50-15 (Recommended)` -- "Recommended because a refusal adds no scope logic, unlike the resolver that kept opening holes. A namespace call bound anywhere inside a class body is itself reported, as 'namespace bound in a class body', whatever the target. The four shapes become must-fail plants with a genuine RED and a disarm leg. The real store module must still give []."
- `Carry to Phase 51 as open` -- "50-15 stays the plain P0 revert. The class-attribute escape is listed in the Phase 51 packet as an open Critical that predates Phase 50, and HTST-04 is recorded as not fully closed."
- `Separate gap plan 50-16` -- "50-15 runs as the revert; a new 50-16 adds the class-body rule afterwards, with its own plan check and review."

**Option selected (verbatim):** "Add one fail-closed rule in 50-15 (Recommended)"

**Free-text notes (verbatim):** none

Asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-07.

## R50-27, header "Self-key"

**Context.** The round-4 plan check of the uncommitted 50-15 (HEAD 30389dd2b6) reported blocker B1.
The orchestrator reproduced it at HEAD: `namespace = globals()` then
`x = globals()["namespace"].get("o" + "s")` gives `[]` from rule (c), and, run with `import os`
prepended, `x` is the `os` module.

**Question as asked:** The round-4 plan check of 50-15 confirmed every figure of the P0 revert and the R50-26 class-body rule, and found no surviving class-body escape. It did find another escape that predates Phase 50 and that P0, HEAD and the plan all miss: reading a namespace back out of itself by key, e.g. `namespace = globals(); x = globals()["namespace"].get("o"+"s")` (also `locals()[...]`, `vars()[...]`, `namespace["namespace"]`). The orchestrator reproduced it: rule (c) gives [] and the code reaches os. This is the fifth escape family found in rule (c) in five review/check rounds. The pattern suggests a structural limit: rule (c) is a denylist of shapes, and each round finds another shape it doesn't list. The real store module does none of this (keys checked at run_service_store.py:206-334). How should 50-15 proceed?

**Options offered, in order:**

- `Execute 50-15 now; carry this to 51 (Recommended)` -- "Recommended to stop the round-by-round widening. 50-15 runs as checked (P0 revert + R50-26). The self-key escape is carried to the Phase 51 packet as an open Critical that predates Phase 50, together with the structural finding and a proposal to replace the denylist with an allowlist (the store module's namespace use limited to the exact shapes it uses today), for you to scope there. HTST-04 is recorded as not fully closed."
- `Add another fail-closed check` -- "50-15 also refuses a literal subscript key equal to a namespace-bound name, and refuses `locals()`/`vars()` outright, with must-fail plants. The real store module would still give []. Expect another plan check, and possibly another family."
- `Switch to an allowlist in 50-15` -- "Re-plan 50-15: drop the denylist rule (c) and replace it with an allowlist, where the store module may use a namespace only in the exact shapes it uses today, and anything else fails. A larger redesign, with its own plan check and review rounds, inside Phase 50."

**Option selected (verbatim):** "Execute 50-15 now; carry this to 51 (Recommended)"

**Free-text notes (verbatim):** none

Asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-07.

## R50-28, header "R3 findings"

**Question as asked:** Round-3 review of 50-15 (50-REVIEW-R3.md, 00c6504ab1) found 0 Criticals: the revert is exactly P0 plus the R5-IN42-03 guard and the class-body rule, and a 300-shape fuzz found no new fail-open. Two warnings remain. CR50R3-W1: no test checks that the class-body rule stays quiet where it should, so a mutant that also fires inside methods passes all tests; that would refuse legal code, which fails closed. CR50R3-W2: 50-SC5-RECONFIRM-CHECK.py.txt:156 ignores git diff's exit code, so a failed diff would make the check pass vacuously (a fail-open in a record check). I1-I3 are info. How should they be handled?

**Options offered, in order:**

- `Fix W2 in a tiny plan; carry W1, I1-I3 (Recommended)` -- "Recommended because W2 is the only fail-open, and its fix is a planning-file change with no code edit, so no test re-run is needed. A small gap plan 50-16 makes the check refuse on a non-zero git exit, with a self-test case s10, and commits it. W1 and I1-I3 go to the Phase 51 debt list."
- `Carry all five to Phase 51` -- "No more Phase 50 plans. All five are listed as Phase 51 debt, W2 marked as a fail-open in a record check."
- `Fix W1 and W2 in 50-16` -- "Also add a must-not-fire test for the class-body rule (the method and function shapes), which changes store_gates and needs a re-run of it, its importers and the walkers."

**Option selected (verbatim):** "Fix W2 in a tiny plan; carry W1, I1-I3 (Recommended)"

**Free-text notes (verbatim):** none

## R50-29, header "HTST-04"

**Question as asked:** Verification round 2 (8bedd97216) is human_needed 4/5: every requirement is satisfied except HTST-04, recorded 'not fully closed' as R50-27 ruled (the self-key escape, which predates Phase 50, is carried to Phase 51). R50-27 did not name the requirement tick or the phase close. How should HTST-04 and Phase 50 be recorded?

**Options offered, in order:**

- `Leave HTST-04 unticked; close Phase 50 (Recommended)` -- "Recommended because the box then states the truth. The other seven Phase 50 requirements are ticked by hand, with the derivation written. HTST-04 stays [ ], with a note citing R50-27 and the Phase 51 carry, and Phase 50 is marked Complete with that one requirement open."
- `Tick HTST-04 with the carry noted` -- "All eight are ticked. HTST-04's line notes that the self-key escape is carried open to Phase 51 under R50-27."
- `Keep Phase 50 open` -- "Phase 50 is not marked Complete until HTST-04 closes, so the self-key fix would need another Phase 50 plan before Phase 51."

**Option selected (verbatim):** "Leave HTST-04 unticked; close Phase 50 (Recommended)"

**Free-text notes (verbatim):** none

## R50-30, header "Scratch rows"

**Question as asked:** Verification round 2 also flagged that three 50-15 threat rows (T-50-114, T-50-115, T-50-122) name as their enforcing check scripts that exist only in the session scratchpad, not in the repository. They were run and their outputs are quoted in the SUMMARY, but a later reader cannot re-run them. 50-13 and 50-14 used the same pattern for some rows. CLAUDE.md asks for 'a specific command a reader can run'. How should this be handled?

**Options offered, in order:**

- `Record it as Phase 51 governance debt (Recommended)` -- "Recommended because the checks did run and their outputs are recorded, so nothing is unverified. It is listed as a CLAUDE.md compliance finding for the Phase 51 gate, with the row ids, and future dispatch prompts ask planners to commit any script a mitigate row relies on."
- `Commit the scripts now` -- "A small docs commit copies the named scratch scripts into the phase directory as .py.txt, and the rows are pointed at them. The scripts are not re-run."

**Option selected (verbatim):** "Record it as Phase 51 governance debt (Recommended)"

**Free-text notes (verbatim):** none

All three were asked in one AskUserQuestion call by the orchestrator in the main session, on 2026-11-07.
