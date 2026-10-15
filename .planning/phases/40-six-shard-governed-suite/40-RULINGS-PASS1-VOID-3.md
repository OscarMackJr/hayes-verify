# Phase 40 — Developer rulings on the third pass-1 attempt (plan 40-07)

Asked 2026-10-15 by the orchestrator's own AskUserQuestion in the main session, one question per
call; every selection is an offered label. Two typed developer statements are quoted as written.
This record does not edit, re-rule or re-verify `40-CHECKPOINT-SHARD-EDITS.md` (R40 `c9efeddc27`)
or the earlier Phase 40 ruling records (`40-RULINGS-PASS1-VOID.md`, `40-RULING-PLAN-GATES-DECODE.md`).

## The run, as measured (orchestrator's record; outputs outside the repository)

- Frozen commit F `9ec381cbf8613a33e6d4684c841d591d94a1c947`, N0 266. The run gate printed
  `MISSING [] [] MANIFEST ['shard-1', 'shard-2', 'shard-3', 'shard-4', 'shard-5', 'shard-6'] False (True, True, True)`.
  Collect-only: whole 7225; shards 46, 1491, 1151, 1497, 1305, 1735; collect-check `PROBLEMS 0`.
- Summary lines, in run order:
  - shard-6 `3 failed, 1731 passed, 1 skipped in 5053.97s (1:24:13)`: one failure not on the
    expected list (`tests/test_demo1a_phase28_governance.py::test_no_phase_twenty_eight_commit_touches_the_ems_request_register`,
    2416.56 s, then a 30 s `git cat-file tree` timeout).
  - shard-3 `6 failed, 1145 passed in 2875.12s (0:47:55)`: expected ids only.
  - shard-1 `46 passed in 16864.95s (4:41:04)`.
  - shard-5 `1 failed, 1304 passed in 2761.76s (0:46:01)`: expected ids only.
  - shard-2 `2 failed, 1489 passed in 2673.93s (0:44:33)`: two failures not on the expected list
    (`tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`,
    `::test_every_provenance_entry_resolves_to_the_emitted_value`; mismatches `ems_commit`,
    `EXTERNAL_REPOSITORIES_MODIFIED`).
  - shard-4 `2 failed, 1495 passed in 4655.14s (1:17:35)`: expected ids only; one test at 1415.90 s,
    cause not established.
- union-check: `whole 7225 runs [46, 1491, 1151, 1497, 1305, 1735] failed 14`, `PROBLEMS 1`.
- Route command `pass-1`: `PASS pass-1 OVER ['shard-1', 'shard-4', 'shard-6'] M2 True D4 Every case TYPED False SINGLE False SECOND_PASS True EXIT 0`, `EXIT=0`.
  It was run and recorded as the plan requires; union-check's `PROBLEMS 1` is a stop for the
  developer, so its result was not acted on.
- Task 2 verify: first half exit 1 (one problem); output-hash assertion `(19, [], [], 0)` exit 0.
- At every pre-flight and after the sixth shard, HEAD was F and porcelain was 266.

## Orchestrator's readings (not rulings)

- Shard-2's two failures read the live HEAD of the sibling EMS checkout
  (`demo0_summary.measure_repository_identities`). The EMS session (ems-bc) reported committing
  there on 2026-10-15. The guard denies commands that touch the EMS checkout, so this was not
  confirmed from here.
- Git Bash crashed at start-up (exit 5, `add_item`) on every attempt this session, so every command
  ran through PowerShell. pytest was launched with `cmd /c` redirection (byte-exact), and
  `preflight.ps1` stood in for the bash pre-flight. The six per-shard collect-only runs ran one
  after another in one foreground call.
- The outputs directory `pass-1` was renamed `pass-1-void-suspend`. Every file's sha256 was
  identical before and after (23 files; `void3-before.sha`, `void3-after.sha` beside it).

## Q1, header "Pass 1" (verbatim)

Should I start the new 40-07 pass 1 now? It would run at F = 9ec381cbf8 into a fresh pass-1 directory: the run gate, 7 collect-only runs, the 6 shards in the registered order (6,3,1,5,2,4; about 50–60 min each, so roughly 5–6 hours), then union-check and the route command. Free virtual memory is 22.9 of 43.7 GB, the reaper is off and no test process is running. I'll stop after any shard that has failures beyond the expected ids.

Options offered: "Restart pass 1 now"; "Not yet".

**Selection (verbatim):** "Restart pass 1 now"

## Q2, header "Shard-6" (verbatim)

Pass 1 shard-6 at F 9ec381cbf8 ended '3 failed, 1731 passed, 1 skipped in 5053.97s'. The total matches, but one failure is unexpected: test_no_phase_twenty_eight_commit_touches_the_ems_request_register spent 2416 s (vs 125 s last time) and then hit a 30 s timeout on `git cat-file tree`. Union-check will report this id as a problem, so as it stands pass 1 cannot be the measured pass. How should I proceed?

Options offered: "Run the rest, decide at end (Recommended)"; "Void pass, restart later";
"Re-run shard-6 at the end"; "Stop for now".

**Selection (verbatim):** "Run the rest, decide at end (Recommended)"

## Developer statements (typed, verbatim)

While shard-1 ran, after the orchestrator reported its slow progress: "it was suspended... the timing was expected to be off"

Asked whether the machine was also suspended during shard-6 (09:32 to about 10:57): "yes"

## Q3, header "Shard-2" (verbatim)

Shard-2 ended '2 failed, 1489 passed in 2673.93s'. Both failures are unexpected: test_demo0_summary.py's provenance check finds 'ems_commit' and 'EXTERNAL_REPOSITORIES_MODIFIED' no longer match. They read the live HEAD of the sibling EMS checkout, which the EMS session committed to today, so this is an outside input changing, not a Hayes defect. The guard stops me reading the EMS checkout to confirm. Only shard-4 remains. How should I proceed?

Options offered: "Run shard-4, decide at end (Recommended)"; "Stop now".

**Selection (verbatim):** "Run shard-4, decide at end (Recommended)"

## Q4, header "Pass 1" (verbatim)

Pass 1 at F 9ec381cbf8 is complete and is a stop under the plan. Union-check gives PROBLEMS 1: 14 failed instead of 11, the extra three being shard-6's git timeout during suspension and shard-2's two EMS-provenance tests. The route command printed 'OVER [shard-1, shard-4, shard-6] ... SECOND_PASS True EXIT 0', but shard-1 and shard-6 include suspended time. Shard-4 took 4655 s with one test at 1416 s, cause unknown (was the machine suspended between 18:13 and 19:30?). The hash check passed and the tree never moved. What next?

Options offered:
1. "Void it, fresh pass later (Recommended)": Record this third attempt as void (suspension and EMS commit), keep the outputs, rename pass-1 to pass-1-void-suspend with a sha256 check, and commit the ruling record and notes. Later, on your word, run a fresh pass 1 with the machine kept awake and EMS commits held for the ~5 hours.
2. "Follow the route: pass 2": Do what the route command's exit 0 says: re-assign six shards from these timings and run pass 2. Not advised, because the timings for shards 1 and 6 include suspended hours, so the re-assignment would be built on false weights.
3. "Stop for now": Leave pass-1 as is; the phase waits for your instruction.

**Selection (verbatim):** "Void it, fresh pass later (Recommended)"

The question asked whether the machine was suspended during shard-4. It was not answered, so
shard-4's 4655.14 s has no recorded cause.

## What it routes to (orchestrator's reading; the selections above are the authority)

- The third attempt is void and is not a measured pass. Its outputs are kept, byte-identical, under
  `C:/temp/standars/hayes-verify-run40-outputs/pass-1-void-suspend`. They are never edited, and
  `40-07-SUMMARY.md` will disclose them.
- No second pass is run on this pass's route line.
- A fresh pass 1 starts only on the developer's word, with the machine kept awake and EMS commits
  held for the run. Its frozen commit is the HEAD at that time.

## Addendum, 2026-10-15 (after 6af8f8a908)

Asked in the orchestrator's report whether the machine was suspended during shard-4 (18:13 to
19:30), the developer typed (verbatim): "yes, shard-4 was suspended too"

Shard-4's 4655.14 s therefore includes suspended time, as do shard-1's and shard-6's. The sentence
above saying shard-4 has no recorded cause is left as written; this addendum supersedes it.
