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
