# Phase 40 — Developer rulings on the fifth pass-1 attempt (plan 40-09 Task 5 step 5)

Asked 2026-10-16 and 2026-10-17 by the orchestrator's own AskUserQuestion in the main session.
Every selection is an offered label, quoted verbatim from the scratch note kept at the time of
asking, and written here after the sixth shard, as 40-09 Task 5 step 5 requires. No question was
asked between the first collect-only run and the end of the sixth shard. This record does not
edit, re-rule or re-verify `40-CHECKPOINT-SHARD-EDITS.md` (R40 `c9efeddc27`),
`40-RULINGS-EXPECTED-IDS.md` (`76c8e683f3`), `40-RULINGS-PASS1-ACCEPT.md` or any earlier Phase 40
ruling record.

## The conditions (one call, three questions), asked 2026-10-16 ~23:57 local

### Q "Keep awake" (verbatim)

The fifth pass 1 takes about 5-6 hours (seven collect-only runs and six shards of ~50 min). The laptop is on mains power (80%). How should it be kept awake? Last time a keep-awake process (SetThreadExecutionState) held the machine awake, and every shard ran 49-58 min.

Options offered: "Keep-awake process" (Start the same background keep-awake process before the pre-check and stop it when the pass ends. No system setting changes. It doesn't stop a lid close.); "I'll handle it" (You keep the machine awake yourself; I start no keep-awake process.)

**Selection (verbatim):** "Keep-awake process"

### Q "EMS state" (verbatim)

For the two DEMO-0 ids to fail as expected, the EMS checkout (C:\temp\standars\ems) should be back on its branch with stash@{0} restored, as before the 62a8955 checkout. Its commits should also be held from the pre-check to the end of the sixth shard. I can't touch it. Is it set up that way?

Options offered: "Restored and held" (EMS is back on its branch with the stash restored, and the EMS session holds commits until I say the pass has ended.); "Not yet" (Wait. I start nothing until you tell me EMS is restored and held.)

**Selection (verbatim):** "Restored and held"

### Q "Over 3600 s" (verbatim)

Review R8's one Warning (CR40R8-01): 40-08-PLAN.md:18 now names the fifth pass 1 as the measured pass. But if a shard runs 3600 s or more, 40-07's route exits 0 and starts an automatic pass 2, and your Q6 ruling covers only the clean case (EXIT 3). The predictions put every shard near 50-58 min, so this is unlikely. If it happens, what should I do?

Options offered: "Stop for my ruling" (If the fifth pass's route exits 0, run no pass 2. Record the figures and stop for your ruling.); "Run pass 2 per 40-07" (Follow 40-07's automatic pass 2 as written. 40-08's line 18 would then conflict, and that conflict comes to you before 40-08.)

**Selection (verbatim):** "Stop for my ruling"

## Q "Launch", asked 2026-10-17 (verbatim)

The EMS session (ems-71) then reported that EMS was not restored: detached at 62a8955, stash@{0}
not popped. A peer message is not the developer's approval, so the go-ahead was asked directly:

ems-71 relays that you told it to launch the pass, with EMS left detached at 62a8955 and the stash not popped. The pre-check in that state passed (exactly the two ids failed). I take go-aheads only from you directly. Shall I rename pass-1 to pass-1-fourth-ems-drift (with a sha256 check) and run the fifth pass now, recording that EMS was not restored?

Options offered: "Launch with EMS as is" (Rename pass-1 aside, then run the fifth pass at the current HEAD with EMS detached at 62a8955. This is recorded in the run's ruling record.); "Not yet" (Do nothing; wait for your next instruction.)

**Selection (verbatim):** "Launch with EMS as is"

So the "EMS state" selection's condition ("back on its branch with the stash restored") did not
hold for this pass; the pass ran under the "Launch" selection, with EMS detached at 62a8955 and
ems-71 holding commits.

## The run, as measured (orchestrator's record; outputs outside the repository)

- DEMO-0 pre-check (EMS detached at 62a8955): `2 failed, 42 passed in 1552.63s (0:25:52)`; the
  pre-check assertion printed 2 and the two ids, `[]` errors, exit 0.
- Frozen commit F `0ea7d9c5b20864fd8ddee73b753c400d2562c287`, N0 266, run order shard-6, shard-3,
  shard-1, shard-5, shard-2, shard-4. Mains power; the keep-awake process ran from before the
  pre-check until after the sixth shard, then was stopped; ems-71 was told the pass had ended.
- Collect-only: whole 7227; shards 46, 1493, 1151, 1497, 1305, 1735; collect-check `PROBLEMS 0`.
- Every shard under 3600 s (slowest shard-4, 3586.83 s); union-check `failed 13`, `PROBLEMS 0`;
  route `EXIT 3`, so the "Over 3600 s" selection did not come into play. Full figures are in
  `40-07-SUMMARY.md` § The fifth attempt (plan 40-09).
