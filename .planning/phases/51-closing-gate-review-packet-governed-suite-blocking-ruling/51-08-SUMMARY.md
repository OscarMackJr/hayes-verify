---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 08
subsystem: closing-gate
tags: [htst-04, freeze-facts, targeted-pass, pre-registration, d51-03, d51-04]
requires: ["51-07", "51-23", "51-24"]
provides:
  - "HTST-04 ticked by hand, committed alone (415664df73)"
  - "freeze facts verified in the packet (FIG htst_04_tick_commit, FIG newest_review_round_open_c)"
  - "51-TARGETED-CHECK.py.txt and a targeted pass within the 13"
  - "pre-registered collected count 8895 and run order shard-1..shard-6"
affects: [51-09]
tech-stack:
  added: []
  patterns: ["hand tracking edit committed alone", "-rA output judged against a pinned id set"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-TARGETED-CHECK.py.txt
  modified:
    - .planning/REQUIREMENTS.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
    - tests/suite_estimates.json
decisions:
  - "HTST-04 traceability status written as `Complete (2026-11-10, by hand, D51-03): ...`, matching the other Complete rows"
  - "Estimate summary lines carry no (h:mm:ss) suffix (HTST-05)"
metrics:
  completed: 2026-11-10
  tasks: 3
  commits: 3
---

# Phase 51 Plan 08: Ready to freeze Summary

HTST-04 was ticked by hand in its own commit after the review closed at 0 Critical. The packet
quotes that tick and the review close as FIG lines checked against git. The rehearsal and
wave-merge runs are green, and the two estimate rows are refreshed. A targeted pass judged by
the new check shows only failures already among the 13 known ids. The collected count (8895)
and the run order are pre-registered before F.

The plan was amended by R51-81 and R51-87 (Task 1) and by R51-91 (Task 2). It was interrupted
once, by the stop that R51-88 resolved: gap plan 51-24 renamed the FIG.

## Review files and newest critical line

- **Review files:** `51-REVIEW.md` and `51-REVIEW-R2.md` to `51-REVIEW-R8.md`; `51-REVIEW-FIX.md`.
- **Newest round:** `NEWEST` is `51-REVIEW-R8.md`. `grep -c '^  critical: '` printed `1` and
  `grep -cx '  critical: 0'` printed `1`.
- **Fix check:** `51-REVIEW-FIX-CHECK.py.txt` printed 7 PAIR lines, `CRITICALS 7`, `UNFIXED 26`
  and `PROBLEMS 0`, exit 0.
- **Round 8 ids (R51-87 (b)):** the `Accepted from round 8 on:` line count printed `1`, and all
  eight `CR51R8-` ids were FOUND on it.
- **51-24 review (R51-91, CR5124-W1):** `critical: 0` once, the `^  critical: ` count `1`, the
  `Accepted from the 51-24 review:` line present, and all four `CR5124-` ids FOUND on it.

## Tick commit and derivation

`415664df7357a97b68dbcd73304b3af6741784ed` changes `.planning/REQUIREMENTS.md` only:

- **Diff:** numstat `2	2`. The CRLF/LF counts printed `0 0 167 167`.
- **sha256:** 6c711148... before, 61de5460... after.
- **Checkbox:** now `- [x] **HTST-04**`.
- **Status cell:** `Complete (2026-11-10, by hand, D51-03)`. It names:
  - the 51-01 commit 3e187430b5ef230ca0c6f200f2c168e829721bc5;
  - the four allowlist test names;
  - `51-REVIEW-R8.md` at `critical: 0`;
  - R50-27/R50-29, R51-81 and R51-87.
- **Before the edit:** the four 51-01 node ids gave `4 passed in 0.51s`, the store-gates file
  `125 passed in 28.22s`, and the items check `PROBLEMS 0` in its default, `--packet-table` and
  `--packet` modes.
- **Not tracked through gsd-sdk:** no helper was called.
- **T-51-62:** the tick may stale an earlier phase's verification digest; it is disclosed here
  for a later verifier run.

## Run lines

| Run | Final line |
|---|---|
| Rehearsal `-k` (resumed) | `11 passed, 27 deselected in 11.65s` |
| Wave-merge set, 10 files (resumed) | `401 passed in 475.45s (0:07:55)` |
| `tests/test_v61_closing_gate.py` alone | `38 passed in 15.89s` |
| `tests/test_v61_closing_packet.py` alone | `39 passed in 160.37s (0:02:40)` |
| Three shard test files after the estimate change | `53 passed in 21.90s` |
| Task 2 verify (packet and gate files) | `77 passed in 186.08s (0:03:06)` |
| Targeted pass (`-rA`) | `4 failed, 2824 passed in 7880.78s (2:11:20)` |
| Collect-only at e230b42a67 | `8895 tests collected in 23.59s` |

Before the stop, the first wave-merge run printed
`1 failed, 400 passed in 467.96s (0:07:47)`. The failure was the FIG name `critical` caught by
the sweep; R51-88 and gap plan 51-24 resolved it.

## Packet

- `write_packet()` reproduced the committed packet byte for byte: sha256
  `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae`, unchanged.
  `git diff --quiet` exited 0.
- After the Task 3 commit, `render == committed` and `freeze_fact_problems()` printed `True []`.

## Estimate rows

`tests/suite_estimates.json`, `seconds` and `summary_line` only, numstat 4/4:

| File | Before | After |
|---|---|---|
| `tests/test_v61_closing_gate.py` | 2.7 / `6 passed in 2.70s` | 15.89 / `38 passed in 15.89s` |
| `tests/test_v61_closing_packet.py` | 1.29 / `4 passed in 1.29s` | 160.37 / `39 passed in 160.37s` |

This closes CR51-I1, which R51-25 deferred to this plan.

## Targeted check and verdict

- **The check:** `51-TARGETED-CHECK.py.txt`, sha256 0cd9a089....
- **Self-test:** `--self-test` printed `SELF-TEST 9/9`.
- **Verdict:** `UNEXPECTED []`, `ERRORS []`, `KNOWN FAILED 4`,
  `SUMMARY 4 failed, 2824 passed in 7880.78s (2:11:20)`, `PROBLEMS 0`.
- **The four known failures:** the two `test_demo0_summary` provenance ids and the two
  `test_demo0_terminal_determinism` S13 ids, all among the 13.

## Pre-registered figures

- `**Pre-registered collected at F:** 8895`
- `**Registered run order:** shard-1,shard-2,shard-3,shard-4,shard-5,shard-6`

## Commits

- `415664df73` docs(51-08): HTST-04 ticked by hand after the allowlist fix and review at 0 Critical (D51-03)
- `e230b42a67` docs(51-08): freeze facts in the packet; rehearsal and wave-merge set green (D51-03, D51-04)
- `a272daa2a5` docs(51-08): targeted pass within the 13; collected count and run order registered before F (D51-04)

The orchestrator committed the Task 1 ledger section, with both freeze-fact lines, at
`dc89834497` under R51-88.

## Deviations from Plan

1. **Task 1 amended (R51-81, R51-87).** The unfixed-id precondition used the fix check (rounds
   1-7) and the round-8 accepted line, not COVERS.
2. **Freeze-fact lines committed by the orchestrator (R51-88).** The Task 1 ledger section and
   its two freeze-fact lines were committed at dc89834497 rather than in the Task 2 commit.
   Under R51-91 they were not added again.
3. **Task 2 commit has no packet.** The commit lists the ledger and `tests/suite_estimates.json`,
   not the packet, because the packet render was unchanged (R51-91, CR5124-I3).
4. **Second process during a run.** Before the stop, I briefly started a second interpreter
   (`-c "print(1)"`) while the store-gates run was alive. That run was unaffected.
5. **Task 1 edit script retried.** The first run stopped at an ASCII check because REQUIREMENTS.md
   already contains non-ASCII text. Nothing was written. I re-ran it with a UTF-8 check on the
   file and an ASCII check on the new row.
6. **Tabs replaced in the ledger.** The tab-separated git outputs are written with `<TAB>`
   markers.
7. **Check file parked during Task 2.** `51-TARGETED-CHECK.py.txt` was drafted before the stop
   and kept in the scratchpad so the Task 2 porcelain count stayed N0. It was written to `$PH`
   unchanged, byte-identical to the draft, before Task 3.
8. **Rehearsal launch skipped once.** The first resumed launch printed nothing: the process count
   read non-zero at that instant, so the guarded launch did not start. There was no guard
   denial. The count then read 0 and the relaunch ran.
9. **Extra shard-test run.** After changing the estimate rows I ran the three shard test files
   (`53 passed`). The plan does not ask for this run.
10. **Sleep-chain refusal.** The harness refused one `sleep`-chained wait command as a sleep
    pattern. This was not the guard hook, and later waits used bounded until-loops.

## Known Stubs

None.

## Self-Check: PASSED

- 51-TARGETED-CHECK.py.txt: FOUND, committed at a272daa2a5.
- Commits 415664df73, e230b42a67 and a272daa2a5: FOUND in `git log`.
- Ledger: `Pre-registered collected at F`, `Registered run order`, `HTST-04 tick commit` and
  `Newest review round` each appear exactly once.
- Porcelain after the Task 3 commit: 268 (N0).
- S7 held after each task.
