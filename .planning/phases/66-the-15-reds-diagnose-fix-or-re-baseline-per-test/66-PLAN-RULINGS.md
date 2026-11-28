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
