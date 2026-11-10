---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 24
subsystem: v6.1 closing review packet
tags: [gap-closure, fig-rename, R51-88, R51-89]
requires: ["51-23", "51-08 Task 1 (415664df73, dc89834497)"]
provides: ["FIG newest_review_round_open_c; committed packet equals its post-fact render"]
affects: ["51-08 Task 2 (resumes next)"]
key-files:
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-10
  tasks: 1
  files: 4
---

# Phase 51 Plan 24: FIG rename (R51-88) Summary

Renamed the packet's second freeze FIG from `newest_review_round_critical` to
`newest_review_round_open_c`. Two code lines changed: the module line and its one authorized pin.
The packet was re-rendered by `write_packet()` and committed with the rename. The whole packet test
file now reads `39 passed`.

## Commit

- `ddb0fd6800` `fix(51-24): FIG newest_review_round_critical renamed newest_review_round_open_c; packet re-rendered (R51-88)`.
  `git show --name-status --format= HEAD` lists exactly the four plan paths, each `M`.

## Starting state

- P0 `54808bf96dc6741d6d561a4c6446c423de3416e1`. The plan measured at dc89834497. Since then HEAD
  has moved only by the plan commit 34bd6ca057 and the R51-89 commit 54808bf96d. N0 `268`.
- Process check before the first render: `ps -W | grep -ic "pytho[n]"` printed `0` (R51-89).
- Six authority lines: `1 1 1 1 1 1`.
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: CLAUDE.md `0555b210...a7d3ee2`; HEAD blob `615e609a...0e433da9cb1`; `SC4=0`; both
  developer paths ` M`.
- Starting-condition checks:
  - tick label `1`;
  - review label `1`;
  - packet HEAD blob and disk both `b8a71f56...619a0`;
  - `EXIT=0`.
- Files at P0: every sha256, line count and anchor line matched § Files at P0.
- Occurrence check: exactly `tests/test_v61_closing_packet.py:994` and
  `tests/v61_closing_packet.py:1732`. `$PH/*.py.txt` count `0`. The new name occurred in `0` files.

## RED

- Render with the committed module (12.3 s):
  - `freeze_fact_problems []`;
  - 3757 lines;
  - sha256 `484af3e4cda2d5285f673de880bee73b9f126e6b2afc84eff0f40149cfea6e26`;
  - packet problems `['assessment: assessment word: critical']`;
  - numstat `2 1`, hunk `@@ -361 +361,2 @@`;
  - line 362 `FIG newest_review_round_critical = 0 | source: ...51-REVIEW-R8.md@2fa2c3ea29 | ...`.
- `test_the_committed_packet_passes_every_sweep`: `1 failed in 54.74s`.
  - It failed at `tests\test_v61_closing_packet.py:811`,
    `assert list(_whole_sweep(_packet_text())) == []`.
  - Message: `Left contains one more item: 'assessment: assessment word: critical'`.
  - This is a named assertion failing for its own reason, not an import or collection error.

## Changed lines

| File | Line | Old | New | numstat | hunk | sha256 |
|---|---|---|---|---|---|---|
| `tests/v61_closing_packet.py` | 1732 | `f"FIG newest_review_round_critical = 0 \| source: ...` | `f"FIG newest_review_round_open_c = 0 \| source: ...` | 1/1 | `@@ -1732 +1732 @@` | `92d7995085cfbd6992ebda693b6a3c69196b1121f114f865236b161ee86618a7` (planned) |
| `tests/test_v61_closing_packet.py` | 994 | `"htst_04_tick_commit", "newest_review_round_critical"` | `"htst_04_tick_commit", "newest_review_round_open_c"` | 1/1 | `@@ -994 +994 @@` | `ea96fe54219590001ca8b56c2f165a755be402ec7669919bad5187e5bd458d21` (planned) |
| `$PH/51-REVIEW-PACKET.md` | 361 | pending line | two FIG lines | 2/1 | `@@ -361 +361,2 @@` | `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae` (planned) |
| `$PH/51-RED-OBSERVATIONS.md` | append | - | `## 51-24 Task 1 -- FIG rename (R51-88)` | 46/0 | `@@ -3065,0 +3066,46 @@` | `37509c235ddc863f0c8ccac37a773084b469ac5adfe3e7350f3e98f83c7af9dc` (not pre-registered) |

All four files have 0 CR, checked in Python on raw bytes. Both Python files and the ledger are
ASCII. The packet holds non-ASCII text, but that comes from the renderer and predates this plan.

## GREEN

- Re-render (11.0 s):
  - `freeze_fact_problems []`;
  - 3757 lines;
  - sha256 `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae`;
  - packet problems `[]`;
  - numstat `2 1`, hunk `@@ -361 +361,2 @@`;
  - line 362 `FIG newest_review_round_open_c = 0 | source: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md@2fa2c3ea29 | command: git show HEAD:...51-REVIEW-R8.md`.
- The five verify node ids gave `5 passed in 73.16s (0:01:13)`.
- `ruff check` on the two edited files printed `All checks passed!`.

## Post-commit runs (one process at a time)

1. Byte check: `True []`. `git show HEAD:$PH/51-REVIEW-PACKET.md | sha256sum` printed
   `d46766034996...16ae`.
2. `tests/test_v61_closing_packet.py`: `39 passed in 177.14s (0:02:57)`. T = 177 s.
3. `tests/test_v61_closing_gate.py`: `38 passed in 17.30s`.
4. `tests/test_lint_line_length_regression.py`: `8 passed in 2.92s`.
5. Shard floor probe: exactly the seven pre-registered lines (shard-3 `margin 361`, shard-6
   `margin 7`, `['shard-6']`). Exit 0.
6. Items check: default, `--packet-table` and `--packet` each printed `PROBLEMS 0`, exit 0.
7. Fix check: exactly the ten pre-registered lines (`CRITICALS 7`, `UNFIXED 26`, `PROBLEMS 0`),
   exit 0.
8. B2 printed the two `ok` lines and `SELF-CHECK OK`, exit 0. B3 printed the three `ok` lines and
   `SELF-CHECK OK`, exit 0.
9. Rehearsals 51-19, 51-20, 51-21 and 51-22 each matched their `51-23-PLAN.md` blocks exactly, by
   `diff --strip-trailing-cr`. Each ended `REHEARSAL OK`, exit 0. This includes:
   - `LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []`;
   - `PREFIX changed [] lost []`;
   - `LIMIT head [False, False] re-rendered [True, True]`;
   - every GROWN split `{'selection': 19, 'named': 8, 'unbound': 18} problems []`.
10. Counts:
    - `def test_` reads `39` in the packet test file and `38` in the gate test file;
    - the old name is in `0` `.py` files, the new name in `2`, and the old name in `0` `$PH/*.py.txt`;
    - the historical records still hold the old name `1 / 1 / 3`;
    - each freeze-fact label starts exactly one ledger line;
    - the unchanged-path `git diff --quiet P0 HEAD -- ...` printed `EXIT=0`;
    - porcelain was `268` after the commit, and S7 holds.

## Deviations

1. **P0 is 54808bf96d, not dc89834497.** The plan's starting HEAD was dc89834497. Two planning
   commits came after it: the plan itself (34bd6ca057) and R51-89 (54808bf96d). Every pinned figure
   still reproduced exactly.
2. **The ledger records P0 as 54808bf96d** and says why.
3. **R51-89 replaced the plan's wait discipline** (plan lines 199-209). No guard denial happened, so
   no wait was needed and no retry was made.
4. **Another session's Python processes appeared.** After B3, `ps -W | grep -ic "pytho[n]"` printed
   `5`. These were another session's processes (`...\2d52c22421ab403a\...\venv-cedar\...` and the
   system Python 3.12), not this repository's.
   - The plan's own launch check (`grep -i "hayes-verify"`) printed `0`.
   - R51-89 forbids waiting on another session's process, so I ran the rehearsals without waiting.
   - All four rehearsals matched exactly.
   - This is reported here, not ruled on.
5. **CRLF in the rehearsal output.** Windows stdout wrote CRLF into the rehearsal output files, so I
   compared them with `--strip-trailing-cr`. The text is identical.
6. **pytest's own output gave the test-state counts** (INFO-2). Measured: RED node `1 failed`,
   GREEN `5 passed`, packet file `39 passed`, gate file `38 passed`, line-length test `8 passed`.

No assertion other than line 994 changed. No constant, sweep or gate-module line changed, and no
historical record changed. Nothing was killed.

## Known limits (for the code review R51-88 names)

- The committed packet is now the post-fact render. 51-08 Task 2's `write_packet()` will reproduce
  it byte for byte (sha256 `d4676603...16ae`). Its Task 2 commit will therefore carry no packet
  change.
- The new name drops the word for the quantity it measures. That meaning lives in
  `FREEZE_CONDITION_LINE` and in the FIG's `source` and `command` fields (T-51-312, accept).
- Review file list: the four `files_modified` paths only, never the git-diff fallback.
- 51-08 resumes at Task 2. None of its work was done here.

## Self-Check: PASSED

- Commit `ddb0fd6800` exists, and all four files carry their planned content.
- This SUMMARY is written and not committed. The orchestrator commits it.
