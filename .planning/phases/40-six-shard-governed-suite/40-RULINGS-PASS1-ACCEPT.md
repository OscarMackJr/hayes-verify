# Phase 40 — Developer rulings on the fourth pass-1 attempt (plan 40-07)

Asked 2026-10-15 and 2026-10-16 by the orchestrator's own AskUserQuestion in the main session, one
question per call; every selection is an offered label. One typed developer statement is quoted as
written. This record does not edit, re-rule or re-verify `40-CHECKPOINT-SHARD-EDITS.md` (R40
`c9efeddc27`) or the earlier Phase 40 ruling records (`40-RULINGS-PASS1-VOID.md`,
`40-RULINGS-PASS1-VOID-3.md`, `40-RULING-PLAN-GATES-DECODE.md`, `40-RULING-D3-WORDING.md`).

## Developer statement (typed, verbatim)

After `40-RULINGS-PASS1-VOID-3.md` and its addendum were committed: "start the fresh pass 1 now"

## Q1, header "Keep awake" (verbatim)

The laptop is on battery (80%, ~133 min) and the Balanced plan sleeps after 3 min idle on battery and 60 min idle on mains. How should I keep it awake for the 5-6 hour pass? (Plugging in is needed either way.)

Options offered: "Keep-awake process (Recommended)"; "Change power plan"; "I'll handle it".

**Selection (verbatim):** "Keep-awake process (Recommended)"

## The run, as measured (orchestrator's record; outputs outside the repository)

- Frozen commit F `6b75962fe6d59a9bb4b34ca8ba8e6df8e940830f`, N0 266, run order shard-6, shard-3,
  shard-1, shard-5, shard-2, shard-4. Mains power; a background process held
  `SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)` from before the run gate until the
  pass ended; the EMS session (ems-71) confirmed it held commits in the EMS checkout for the pass.
- Collect-only: whole 7225; shards 46, 1491, 1151, 1497, 1305, 1735; collect-check `PROBLEMS 0`.
- Summary lines, in run order:
  - shard-6 `2 failed, 1732 passed, 1 skipped in 3458.57s (0:57:38)`: expected ids only.
  - shard-3 `6 failed, 1145 passed in 3293.75s (0:54:53)`: expected ids only.
  - shard-1 `46 passed in 2929.38s (0:48:49)`.
  - shard-5 `1 failed, 1304 passed in 2995.95s (0:49:55)`: expected ids only.
  - shard-2 `2 failed, 1489 passed in 2921.04s (0:48:41)`: two failures not on the expected list
    (`tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`,
    `::test_every_provenance_entry_resolves_to_the_emitted_value`; mismatches `ems_commit`,
    `EXTERNAL_REPOSITORIES_MODIFIED`), the same two as in the third attempt.
  - shard-4 `2 failed, 1495 passed in 2991.00s (0:49:51)`: expected ids only.
- union-check: `whole 7225 runs [46, 1491, 1151, 1497, 1305, 1735] failed 13`, `PROBLEMS 1`.
- Route command `pass-1`: `PASS pass-1 OVER [] M2 True D4 Every case TYPED False SINGLE False SECOND_PASS False EXIT 3`, `EXIT=3`.
- Task 2 verify: first half exit 1 (one problem); output-hash assertion `(19, [], [], 0)` exit 0.
- At every pre-flight and after the sixth shard, HEAD was F and porcelain was 266; `STATE.md` and
  `40-CHECKPOINT-SHARD-EDITS.md` matched HEAD.

## Q2, header "Shard-2" (verbatim)

Shard-2 ended '2 failed, 1489 passed in 2921.04s' with the same two unexpected test_demo0_summary provenance failures as last time ('ems_commit' and 'EXTERNAL_REPOSITORIES_MODIFIED' differ). ems-71 has held commits during this pass, so the EMS checkout probably moved before the pass started, on 2026-10-15. If so, these two failures will now occur in every pass until the committed DEMO-0 summary or the plan's expected list changes, and union-check will report PROBLEMS 1. Shards 6, 3, 1 and 5 were clean, and HEAD and porcelain 266 have not changed. Only shard-4 is left (about 50 min). How should I proceed?

Options offered: "Run shard-4, decide at end (Recommended)"; "Stop now".

**Selection (verbatim):** "Run shard-4, decide at end (Recommended)"

## Q3, header "Pass 1" (verbatim)

The fourth pass 1 at F 6b75962fe6 has finished, with no suspension and the tree unchanged throughout. All six shards ran under 3600 s (2929, 2921, 3294, 2991, 2996, 3459 s). The route command printed 'OVER [] ... SECOND_PASS False EXIT 3', which by itself would complete the measurement. But union-check gives PROBLEMS 1: 13 failed instead of 11, the extra two being shard-2's test_demo0_summary provenance ids, which read the EMS checkout's live HEAD. The plan requires PROBLEMS 0, so this is a stop. The hash check passed (19, [], [], 0). ems-71 is still holding EMS commits. What next?

Options offered:
1. "Accept as measured pass (Recommended)": Rule this as the measured pass even though union-check reports PROBLEMS 1. The two extra failures are disclosed as caused by the EMS checkout moving, not by Hayes. I record your ruling, write 40-07-SUMMARY.md, release ems-71, stop the keep-awake process and go on to 40-08. A deviation from the plan's PROBLEMS 0 criterion, made only on your word.
2. "Fix the input, re-run later": Keep this pass as it stands, then plan a change (refresh the committed DEMO-0 summary, or add the two ids to the expected list) and run a fifth pass 1 at the new HEAD, about 5 hours.
3. "Stop for now": Record the outcome, release ems-71, stop the keep-awake process and leave the phase waiting for your instruction.

**Selection (verbatim):** "Accept as measured pass (Recommended)"

## What it routes to (orchestrator's reading; the selections above are the authority)

- The fourth attempt, `C:/temp/standars/hayes-verify-run40-outputs/pass-1`, is the measured pass of
  plan 40-07. Its route line ended `EXIT 3` with `EXIT=3`, so no second pass is run.
- The plan's acceptance criterion "`$RUN/union-check.txt` ends with `PROBLEMS 0` and its `failed`
  count is 11" is **not met**; it ends `PROBLEMS 1` with 13 failed. It is superseded for this pass by
  the Q3 selection, and only for the two `test_demo0_summary` provenance ids named above. Task 2's
  verify first half (exit 1) is likewise not met. Threat T-40-49's enforcing check fired as
  designed; the developer accepted its finding.
- The cause of those two failures is the orchestrator's reading, not confirmed: the guard denies
  commands that touch the EMS checkout, so its HEAD was not read from here.
- The ruling does not add the two ids to the expected-failure list, does not refresh the DEMO-0
  summary, and does not decide how plan 40-08 treats them. If 40-08 needs a further decision
  because of them, it goes to the developer.

## Addendum, 2026-10-16 (after 6997bfda85)

### Q4, header "40-08" (verbatim)

I've recorded your 'Accept as measured pass' ruling (54ea270226) and written 40-07-SUMMARY.md (6997bfda85). One thing I should have checked before asking: plan 40-08 cannot use this pass as written. Its measure-record command refuses on any union-check problem (suite_shard_tools.py:693-695), and its tests require exactly the eleven expected failed ids. Getting past this means changing either the input or 40-08 and its tool. How should 40-08 proceed?

Options offered:
1. "Fix input, fifth pass (Recommended)": Plan a small change so the two test_demo0_summary tests pass against today's EMS HEAD (for example, refresh the committed DEMO-0 summary; I haven't yet checked whether that is safe to regenerate, and will report before editing). Then run a fifth pass 1 (about 5 h, kept awake, EMS held) for PROBLEMS 0, and run 40-08 unchanged.
2. "Amend 40-08 and the tool": Change measure-record and 40-08's tests to accept these two named ids for this pass. That touches signed and approved code, so it needs your rulings and review rounds.
3. "Stop for now": Phase 40 waits at 40-08 for your instruction. Nothing else changes.

**Selection (verbatim):** "Fix input, fifth pass (Recommended)"

Orchestrator's reading: the Q4 selection supersedes "go on to 40-08" in the Q3 reading above, which
is left as written. A fifth pass 1, at a new frozen commit after the input fix, becomes the measured
pass if it reaches `PROBLEMS 0` and the route reads `EXIT 3`; the fourth attempt's outputs are kept
unchanged. The fix itself is reported to the developer before any edit.

## Addendum 2, 2026-10-16 (after c3c752ecc7)

Before any edit, the orchestrator found that `generated/demo/demo_0_summary.json` is pinned by blob
id `6c4c2632006453179efa759059e4c3ffc5946275` in `tests/test_demo1a_demo0_byte_unchanged.py`
(RECON-04), and that it records `ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc` and
`EXTERNAL_REPOSITORIES_MODIFIED` 0.

### Q5, header "Input fix" (verbatim)

I checked before editing, as promised. Refreshing the DEMO-0 summary is not a small change. generated/demo/demo_0_summary.json is pinned by blob id in tests/test_demo1a_demo0_byte_unchanged.py (RECON-04: DEMO-0 artifacts must stay byte-identical to v3.0, 'never a reason to move a pin'), and other tests read it too. The summary records ems_commit 62a8955dc2, which is the EMS commit Hayes is pinned to today. The two tests fail because the EMS checkout's HEAD is no longer 62a8955. How should the input be fixed?

Options offered:
1. "EMS at 62a8955 for the pass (Recommended)": No Hayes change. You (or the EMS session, on your word) put C:\temp\standars\ems on 62a8955dc2 with a clean tree for the fifth pass, then restore it afterwards. I can't touch the EMS checkout myself (the guard denies it). Before the pass I run tests/test_demo0_summary.py on its own and expect 0 failed.
2. "Change the Hayes test": Plan an edit to tests/test_demo0_summary.py so its provenance check doesn't depend on the live EMS HEAD. This weakens a provenance check, so it needs a plan, a review round and a new frozen commit before the fifth pass.
3. "Amend 40-08 instead": Go back to changing measure-record and 40-08's tests to accept these two named ids. This needs signed-code rulings and review rounds.
4. "Stop for now": Phase 40 waits for your instruction.

**Selection (verbatim):** "EMS at 62a8955 for the pass (Recommended)"

Orchestrator's reading: no Hayes file changes for the input fix, so the fifth pass's frozen commit
is HEAD when it starts. The orchestrator does not move the EMS checkout and does not ask the EMS
session to; the developer does that, or tells the EMS session to. The fifth pass 1 starts only after
`tests/test_demo0_summary.py` run alone reads 0 failed, and on the developer's word.

## Addendum 3, 2026-10-16 (after 7bfb0c6aa1)

The EMS session reported the EMS checkout detached at `62a8955dc28d9458cd1167fad314926e057c31fc`
with three modified tracked files stashed and 115 untracked entries, set up on the developer's
direct instruction. The orchestrator's pre-check of the two ids alone read `2 failed in 751.16s
(0:12:31)`, with mismatches now `ems_branch` and `EXTERNAL_REPOSITORIES_MODIFIED`. The committed
authority record's `ems` block reads branch `feature/ems-aa3-archive-applicability-authority`, tag
`ems-v0.6.0-wave2c`, `dirty_path_count_raw` 116, `dirty_path_count_filtered` 108 (pattern `.pytest*`).
No pass was launched.

### Q6, header "DEMO-0 ids" (verbatim)

With EMS at 62a8955 the commit now matches, but both tests still fail (2 failed in 751 s), now on 'ems_branch' and 'EXTERNAL_REPOSITORIES_MODIFIED'. The DEMO-0 record expects EMS on branch feature/ems-aa3-archive-applicability-authority (not detached) at 62a8955, tag ems-v0.6.0-wave2c, and exactly 116 untracked entries (108 not .pytest*). That branch now points at a5d25f5, and ems-71 counts 115 untracked. Matching would mean moving an EMS branch and reproducing an exact untracked-file count, which is staging EMS to fit the test. I don't recommend that. The pass has not started. How should this go?

Options offered:
1. "List them as known failures (Recommended)": Treat these two ids as known failures caused by real EMS drift, alongside the eleven: a governed change to EXPECTED_FAILED_IDS and 40-08's expected count. This needs your rulings on the signed items and a review round, then a new frozen commit and the fifth pass. EMS goes back to its branch and the stash is restored first.
2. "Recreate the recorded EMS state": You set EMS so its branch name points at 62a8955 and the untracked counts are exactly 116 and 108. Then I re-check and run the pass. This is fiddly, and it shapes the input to fit the test.
3. "Change the Hayes test": Plan an edit so the provenance check doesn't depend on the live EMS identity. This weakens AUTH-01 drift detection, and needs a plan and a review round.
4. "Stop for now": No pass and no change. EMS goes back to its branch on your word, and Phase 40 waits.

**Selection (verbatim):** "List them as known failures (Recommended)"

Orchestrator's reading: Q6 supersedes the Q5 route (EMS at 62a8955 for the pass). The change to
`EXPECTED_FAILED_IDS` and to 40-08's expected count is not made until its scope is reported and the
developer rules on the signed items it touches; nothing in this addendum is that ruling.
