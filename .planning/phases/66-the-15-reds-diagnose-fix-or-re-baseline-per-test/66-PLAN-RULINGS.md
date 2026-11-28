# Phase 66 -- plan-time rulings

**Source.** The developer's selections in the main session's own `AskUserQuestion` during `/gsd-plan-phase 66` on
2026-11-27, after research (`66-RESEARCH.md`, f91acb73ab).
- The options were agent-prepared, and "(Recommended)" marks the orchestrator's recommendation.
- The developer gave no free-text notes.
- Before asking, the orchestrator re-ran the researcher's in-memory seam probe (`66-research/seam_probe.py`):
  - **Real rule:** `PLANS 13`, `PROBLEMS 0`, `SELF-TEST 57/57`.
  - **With a candidate Phase 66 seam:** the default run was still `PROBLEMS 0`, and `check_rule` returned `[]`. But
    `SELF-TEST 56/57`, with `CASE rule appended Phase 66 seam -> no problem FAIL`.

**Not asked here.** Research open questions 4 (#13's durability under F13a) and 5 (#4 against #5/#6) are per-test
dispositions. They are deferred to the 66 per-test checkpoint (D66-04), where each is asked with its test.

### R66-01 -- Phase 66 seam timing

**Question (verbatim):** "Phase 66 seam timing (R66-01). The v6.6 rule (D65-07) wants a phase's seam in place before its first plan, but which of the 15 get fixed is only known after the per-test checkpoint (D66-04). Research gives the maximal set of files any rehearsed fix could touch:
- existing: `tests/suite_shards.json`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_v62_closing_packet.py`, `tests/v62_closing_packet.py`, `tests/test_demo1a_certification_gate_record.py`
- new: `tests/test_v66_ruled_reds.py` (the registry test)
Options are agent-prepared. How should the seam be set?"

**Options offered, in order:** `Maximal seam now (Recommended)`; `Minimal now, amend later`; `Seam after the checkpoint`.

**Selected (verbatim):** "Maximal seam now (Recommended)"

**Effect:**
- Plan 66-01 appends the maximal seam above before any other plan runs.
- Each fix plan lists only the files its ruled fix needs.
- A seam file that no fix uses stays unedited.
- Every edit inside the seam still needs its checkpoint ruling (D66-04/05).

### R66-02 -- CHECK66 self-test change

**Question (verbatim):** "CHECK66 self-test change (R66-02). I re-ran the researcher's probe myself. With a real Phase 66 seam, `--self-test` drops to 56/57: case 'rule appended Phase 66 seam -> no problem' fails with 'seam heading appears twice', and that never-edited case would then pass for the wrong reason. This is the same trap as R65-E5 (case 416), and Phases 67-69 will hit it again. Options are agent-prepared. How should the self-test be changed?"

**Options offered, in order:** `Computed free phase id (Recommended)`; `Fixed unused id 69.9`.

**Selected (verbatim):** "Computed free phase id (Recommended)"

**Effect:**
- The self-test cases that append a seam choose, at run time, a phase id that the rule file does not contain.
- One duplicate-heading control is added.
- The planner rehearses the result in memory with and without the Phase 66 seam. It also rehearses a stand-in later
  seam, to show the change survives the Phase 67-69 seams.
- Nothing else in the check changes.

### R66-03 -- Shard placement of `tests/test_v66_ruled_reds.py`

**Question (verbatim):** "Shard placement of the new registry test file `tests/test_v66_ruled_reds.py` (14 nodes). It must get a row in the pinned `tests/suite_shards.json`, or the partition test turns red. That row is a per-file ruled edit. Options are agent-prepared. Where should it go?"

**Options offered, in order:** `Shard-6, no estimates entry (Recommended)`; `Shard-3, no estimates entry`.

**Selected (verbatim):** "Shard-6, no estimates entry (Recommended)"

**Effect:**
- The file gets one row, at its sorted place in shard-6 of `tests/suite_shards.json`.
- `tests/suite_estimates.json` is not edited.
- If the developer also rules F13a (re-recording the counts) at the checkpoint, the row and the counts are made in
  one manifest edit.

### R66-04 -- self-test case label under R66-02 (planner-raised, optional)

**Source.** The same session, after the planner wrote 66-01..03 (uncommitted at the time; 66-01-PLAN.md sha256
a715254b52c2361a7fbfe975d45d2d323c21757d1d219265e6fd66bf69787d91). The question was put in the orchestrator's own
`AskUserQuestion`, in one call with R66-05. No free-text notes were given.

**Question (verbatim):** "R66-04 (optional, raised by the planner): the R66-02 change keeps the self-test case label 'rule appended Phase 66 seam -> no problem' byte-identical, although the case now appends a computed free id such as 69.9. The planner read R66-02's "nothing else in the check changes" as forbidding a rename. Options are agent-prepared. Keep or rename?"

**Options offered, in order:** `Keep the label (Recommended)`; `Rename the label`.

**Selected (verbatim):** "Keep the label (Recommended)"

**Effect:** 66-01 keeps the case label byte-identical. The plan is unchanged.

### R66-05 -- overlay copy of the 16 developer/Wave 2D paths in 66-02's rehearsal (planner-raised, optional)

**Source.** The same `AskUserQuestion` call as R66-04. No free-text notes were given.

**Question (verbatim):** "R66-05 (optional, raised by the planner): 66-02's whole-file rehearsal builds a scratch clone of the repo. To make it match the real tree, it copies in the working-tree bytes of the 16 untracked or modified developer/Wave 2D src/tests paths. The copy is read-only from the worktree, the paths are never staged or edited, and the copy goes only into scratch outside the repo. Without it, the rehearsal is not faithful for #7 (module count) or #13 (shard counts), which depend on those files; a clean-clone figure is measured alongside either way. Options are agent-prepared. Permit the copy?"

**Options offered, in order:** `Permit the overlay copy (Recommended)`; `Clean clone only`.

**Selected (verbatim):** "Permit the overlay copy (Recommended)"

**Effect:**
- 66-02 may read the working-tree bytes of the 16 paths and copy them into its scratch clone outside the repository.
- The 16 paths in the worktree are never staged, edited or removed.
- Both the faithful figures and the clean-clone figures go into the diagnosis.

### R66-06 -- 66-06 pre-commit deselect of the R66-E4 node (planner-raised, post-checkpoint plans)

**Source.** The orchestrator's own `AskUserQuestion` during `/gsd-plan-phase 66` (post-checkpoint plans 66-04..07), 2026-11-28. Options were agent-prepared; "(Recommended)" marks the orchestrator's recommendation. No free-text notes were given.

**Question (verbatim):** "Planning question 1 of 2, about the deselect in plan 66-06. Before its commit C66-G, 66-06's pre-commit run skips tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned. That test fails by design while tests/test_v66_ruled_reds.py is still uncommitted (R66-E4), and it must PASS in the post-commit run. R66-E4's wording only covered the 66-02 clone runs, so this deselect was the planner's own choice. How should it be treated?"

**Options offered, in order:** `Permit the deselect (Recommended)`; `Refuse, replan 66-06`.

**Selected (verbatim):** "Permit the deselect (Recommended)"

**Effect:**
- 66-06's pre-commit run may deselect exactly that one node, and nothing else.
- The post-commit run must show it PASSED, or 66-06 STOPs.

### R66-07 -- existing tests that read the sibling ems clone in 66-04..07 (planner-raised, post-checkpoint plans)

**Source.** The same `AskUserQuestion` call as R66-06. No free-text notes were given.

**Question (verbatim):** "Planning question 2 of 2, about which tests may read the sibling ems clone. 66-07's TARGETED66 run includes #1–#3, which read the sibling ems clone themselves (66-02 deliberately never ran #1). The 66-04 to 66-06 test sets also include tests that read it, for example test_demo3_fixture_run_launcher.py. No command names the clone, and the snapshot checks REFS_SAME and NO_EMS_TOKEN guard it. The planner read D66-06 ('one targeted run covers the 15 nodes') as permitting these runs. Is that reading right?"

**Options offered, in order:** `Permit, as read (Recommended)`; `Narrow it, replan`.

**Selected (verbatim):** "Permit, as read (Recommended)"

**Effect:**
- The 66-04..07 runs, including #1-#3 in TARGETED66, may include existing tests that read the sibling clone read-only.
- No agent command names or touches the clone (D66-03 stands). REFS_SAME and NO_EMS_TOKEN still apply.

### R66-08 -- 66-08 length pins in the gate's load-bearing test (gap plan, R66-E6)

**Source.** The orchestrator's own `AskUserQuestion` during `/gsd-plan-phase 66 --gaps`, on 2026-11-28. Options were agent-prepared, and "(Recommended)" marks the orchestrator's recommendation. No free-text notes were given.

**Question (verbatim):** "Planning 66-08 (R66-E6), question 1 of 2. Adding tests/test_demo1a_profile_boundaries.py to READER_NAMERS_TESTS (5 -> 6 paths) breaks a second test in the same file: test_the_test_side_not_wired_walk_is_load_bearing plants one file per admitted path in tmp_path and pins the scanned counts as literals (`scanned == 6` at line 296, `scanned == 5` at lines 300 and 305). With 6 admitted paths those become 7, 6 and 6. R66-E6 said 'nothing else in the gate changes' and that any length pin must be asked again. I found no other reader: test_ems_v2_run_records_purity.py imports the module but does not use READER_NAMERS_TESTS, and neither file is in 64-WOUT-EDITS.json. Options are agent-prepared. How should those three pins move?"

**Options offered, in order:** `Bump literals 7/6/6 (Recommended)`; `Derive from len()`; `Stop, rethink admission`.

**Selected (verbatim):** "Bump literals 7/6/6 (Recommended)"

**Effect:**
- 66-08 changes exactly three literals in `tests/test_ems_v2_decision_reader_purity.py`:
  - line 296 `assert scanned == 6, scanned` becomes `== 7`;
  - lines 300 and 305 `assert scanned == 5, scanned` become `== 6`.
- Apart from these and the one `READER_NAMERS_TESTS` entry of R66-E6, the file is byte-unchanged.
- The `dropped = READER_NAMERS_TESTS[2]` line stays as it is.

### R66-09 -- 66-07 amended in place for the re-run (gap plan, R66-E6)

**Source.** The same `AskUserQuestion` call as R66-08. No free-text notes were given.

**Question (verbatim):** "Planning 66-08, question 2 of 2, about re-running 66-07 afterwards. R66-E6 lets 66-07 be re-planned only where needed: its commit-chain precondition admits the 66-08 commit, and its pre-registered compare result (CHANGED 5, NEW 45, GONE 0, 10 failed / 2335 passed, COMPARE_OK/EXPECT_OK) stays fixed. The plan also pins the CHECK66 gate output 'PLANS 20' (66-07-PLAN.md line 593), which 66-08 makes 'PLANS 21', and the plan's own sha256 changes with any edit. The purity file's nodes are already in the TARGETED66 set and keep their ids, so the node counts do not move. Options are agent-prepared. How should 66-07 be amended?"

**Options offered, in order:** `Amend in place (Recommended)`; `New plan 66-09`.

**Selected (verbatim):** "Amend in place (Recommended)"

**Effect:**
- 66-07-PLAN.md is edited line-neutrally, and only in two places:
  - the gate's `PLANS 20` becomes `PLANS 21`;
  - the commit-chain precondition admits the 66-08 commit.
- The compare pre-registration is byte-unchanged.
- 66-07 depends on 66-08 and runs after it.
- The plan-checker re-checks the amended 66-07.

### R66-10 -- the purity file enters the Phase 66 seam (gap plan 66-08, planner PLANNING BLOCKED 1)

**Measured by the planner, read-only, with no write:**
- `tests/test_ems_v2_decision_reader_purity.py` is in BASE `fdd84a4be9`. It is not in the `## Seam -- Phase 66` line of `.planning/v6.6-DISPATCH-RULE.md` (line 240).
- The real `check_plan`, run in memory on a stand-in 66-08 plan, returned `D.seam`: `existing tests/test_ems_v2_decision_reader_purity.py is not in the Phase 66 seam`.
- The orchestrator re-read lines 239-241 and found the same.

**Source.** The orchestrator's own `AskUserQuestion` during `/gsd-plan-phase 66 --gaps`, 2026-11-28. Options were agent-prepared, and "(Recommended)" marks the orchestrator's recommendation. No free-text notes were given.

**Question (verbatim):** "Gap plan 66-08 is blocked, question 1 of 2. The file it must edit under R66-E6/R66-08, tests/test_ems_v2_decision_reader_purity.py, is outside the Phase 66 seam. I checked: .planning/v6.6-DISPATCH-RULE.md:240 lists only suite_shards.json, test_demo1a_profile_boundaries.py, test_v62_closing_packet.py, v62_closing_packet.py and test_demo1a_certification_gate_record.py. CHECK66 then flags 66-08 as D.seam (PROBLEMS 1), and both 66-08's gate and the re-run 66-07 gate fail. None of R66-E6/08/09 authorizes a seam change. Precedent: for Phase 65.1 the ledger test was added by an in-place edit of the seam line plus an amendment paragraph (rule lines 212-220, R65.1-02). Options are agent-prepared. How should the purity file enter the Phase 66 seam?"

**Options offered, in order:** `In-place line + amendment (Recommended)`; `Amendment paragraph only`; `Stop, revisit R66-E6`.

**Selected (verbatim):** "In-place line + amendment (Recommended)"

**Effect:**
- **Task 0 of 66-08.** It does two things to `.planning/v6.6-DISPATCH-RULE.md`, following the R65.1-02 precedent:
  - appends `` `tests/test_ems_v2_decision_reader_purity.py` `` to the Phase 66 `- existing:` line in place;
  - adds a dated amendment paragraph that cites R66-E6 and R66-10.
- Task 0 commits that alone, before the purity-file edit.
- **Rehearse in memory first.** The planner rehearses three things in memory before writing the plan:
  - the CHECK66 `--self-test` digest `7d023d67...c091` and its pass count are unchanged, or any change is reported;
  - the pinned prefix and the "Phase 65 seam parses as pinned" case still hold;
  - CHECK66 gives `PROBLEMS 0` with 66-08 present.
- If any of these fails, the planner STOPs and the matter is asked again.
- **Scope.** No other byte of the rule file changes, and no other path enters the seam.

### R66-11 -- 66-07 gate-output block gains the 66-08 line (amends R66-09, planner PLANNING BLOCKED 2)

**Source.** The same `AskUserQuestion` call as R66-10. No free-text notes were given.

**Question (verbatim):** "Question 2 of 2, about amending 66-07 under R66-09 ('line-neutral, two places'). 66-07 compares CHECK66's whole stdout with its EXACT gate-output block (lines 572-595). CHECK66 prints one 'PLAN <path> OK' line per plan, so once 66-08 exists the block also gains 'PLAN .../66-08-PLAN.md OK' before 'PLANS 21'. That is a third change, and it adds a line. The commit chain is pinned in two places (lines 639-640 and 673), and the wave prose at line 618 says 'the last Phase 66 plan'. No digest covers these lines; the compare pre-registration stays byte-unchanged. Options are agent-prepared. How should this be handled?"

**Options offered, in order:** `Add line, drop blank 596 (Recommended)`; `Let the plan grow a line`.

**Selected (verbatim):** "Add line, drop blank 596 (Recommended)"

**Effect.** This widens R66-09. 66-07-PLAN.md is edited as follows:
- In the gate-output block:
  - `PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md OK` is added in sorted position;
  - `PLANS 20` becomes `PLANS 21`;
  - if the rehearsed CHECK66 output differs in any other line, that is asked again.
- The blank line 596 after the block's closing fence is removed, so every line from 597 on keeps its number.
- Both commit-chain pins (lines 639-640 and 673) admit the 66-08 commit.
- The line-618 wave prose and the frontmatter wave/depends_on reflect that 66-07 runs after 66-08.
- Nothing else changes. The compare pre-registration is byte-unchanged.
