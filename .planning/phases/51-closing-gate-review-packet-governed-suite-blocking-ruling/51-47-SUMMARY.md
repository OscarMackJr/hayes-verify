---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 47
subsystem: closing-gate planning amendments
tags: [gap-closure, CR5129R3-W1, CR5129R3-I5, CR5129R3-I6, amend-check, precondition-b, tdd]
requires: [51-46]
provides: [51-47-AMEND-CHECK.py.txt with driver run, committed 51-47-PRECONDITION-B-CHECK.py.txt, 51-30 (a)/(b) amended, 51-40 driver pins on 51-46]
affects: [51-39, 51-40, 51-30]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-AMEND-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-PRECONDITION-B-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
decisions:
  - "D = 59e1c67ca55453c97e608095c2daa1a60dde118e and T = SELF-TEST 87/87, the planned values; no difference to record (R51-168)"
  - "B_CODE used exactly as pinned (957 bytes, sha256 ad8f4402...), count match kept (R51-172); the (b) harness committed (R51-173); driver_total_problems keeps the exit and tree conditions (R51-174)"
metrics:
  completed: 2026-11-12
  tasks: 2
  files: 4
---

# Phase 51 Plan 47: 51-30 (b) by the highest round, 51-40 pins on the 51-46 driver, new amend check that runs the driver Summary

51-30 precondition (b) now runs one pinned 957-byte command that requires one `  critical: ` line
per round file, `  critical: 0` in the highest-numbered round and every earlier-round Critical id
ruled (in the count its round states); (a) names 51-41..51-44 and 51-45..51-47. 51-40 names the
51-46 driver commit and `SELF-TEST 87/87`, and check 5 covers any review round. The new
`51-47-AMEND-CHECK.py.txt` checks the nine line-middle edits on raw bytes and runs the driver's
`--self-test` to compare its last line with the pin; the committed
`51-47-PRECONDITION-B-CHECK.py.txt` proves the (b) code on this phase and four synthetic phases.

P0: `b4546c28791e884389e1d7d9ddd965224568973a` (51-46 done). N0: 268.

## Commits

| Task | Name | Commit | Files |
| ---- | ---- | ------ | ----- |
| 1 | New amend check that runs the driver (CR5129R3-I5, R51-167) | 5afc9ce37be849dc49a0f9d23c4d97766a4dee52 (committed with Task 2, as planned) | A 51-47-AMEND-CHECK.py.txt |
| 2 | Committed (b) check; nine line-middle edits (CR5129R3-W1, I6, R51-168) | 5afc9ce37be849dc49a0f9d23c4d97766a4dee52 | A 51-47-PRECONDITION-B-CHECK.py.txt, M 51-30-PLAN.md, M 51-40-PLAN.md |

This SUMMARY is committed alone after it.

## D and T (R51-168), measured before writing

- `git log -1 --format=%H -- $PH/51-28-REHEARSAL.py.txt` -> `59e1c67ca55453c97e608095c2daa1a60dde118e` (D)
- `git log -1 --format=%s D` -> `fix(51-46): rehearsal driver also keeps the all-files porcelain entries and content digests from start, and its N0 literal pattern sees an indented lowercase binding (R51-165, R51-166, R51-170)`
- `git show --name-status --format= D` -> `M .../51-28-REHEARSAL.py.txt`, `M .../51-RED-OBSERVATIONS.md`
- `grep -cx "Driver commit: D" $PH/51-46-SUMMARY.md` -> `1`
- `git rev-list HEAD | grep -cx D` -> `1`
- `git diff --quiet D HEAD -- $PH/51-28-REHEARSAL.py.txt; echo EXIT=$?` -> `EXIT=0`
- Driver `--self-test` (exit 0, 0 `case FAIL` lines) last line -> `SELF-TEST 87/87` (T, fully matches `SELF-TEST (\d+)/\1`)
- `grep -cx "Driver self-test: SELF-TEST 87/87" $PH/51-46-SUMMARY.md` -> `1`

T is the planned value; no other total was accepted.

## Amend check (51-47-AMEND-CHECK.py.txt)

RED (driver-run functions absent), `--self-test`, exit 1, no Traceback:

```
case ok: a middle edit on each of two adjacent lines passes
case ok: byte-identical lines edited by line number pass
case ok: an edit on an unlisted line fails
case ok: a CR byte fails
case ok: a changed line count fails
case ok: a twice-edited line checked against the pre-first-edit base fails
case ok: a needle occurring twice in its line fails
case ok: a wrong EDITS row reports False
case ok: a driver commit pin that is not the driver's last commit is reported
case ok: a driver total that is not a full pass is reported
case FAIL: a pinned total that differs from the driver's printed total is reported
case FAIL: a driver self-test that exits non-zero or prints no SELF-TEST line is reported
case FAIL: a work-tree driver that differs from HEAD is reported
case FAIL: the base mode runs the driver and compares its last line with the pin
SELF-TEST 10/14
```

GREEN, exit 0: cases 1-14 `case ok`, plus `case ok: driver-total rule disarmed lets a wrong pin
through`, then `SELF-TEST 15/15`.

Before the edits, `--base HEAD` (negative control on real files), `EXIT=1`, no `PROBLEM driver pin:`:

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-30-PLAN.md: changed lines [] != [135, 136, 137]
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: changed lines [] != [62, 64, 105, 107, 109, 120]
AMEND CHECK False [('51-30-PLAN.md', 260, []), ('51-40-PLAN.md', 232, [])]
```

After the edits, `--base HEAD` (before commit) and `--base HEAD~1` (after commit), each exit 0, no
`PROBLEM` line, the driver run included:

```
AMEND CHECK True [('51-30-PLAN.md', 260, [135, 136, 137]), ('51-40-PLAN.md', 232, [62, 64, 105, 107, 109, 120])]
```

- B_CODE loader one-liner -> `B_CODE 957 ad8f44020be0df8b84d8b6863a77b979e2ff579b422cbe4139a37f96a668a81c`
- `grep -c 'DRIVER_COMMIT = "59e1c67ca55453c97e608095c2daa1a60dde118e"'` -> `1`; `grep -c 'DRIVER_TOTAL = "SELF-TEST 87/87"'` -> `1`
- `grep -c 'py[t]est'` -> `0`; `CR 0`; ruff (this file only) -> `All checks passed!`
- Porcelain after Task 1 -> 269 (N0+1)

## Precondition (b) check (51-47-PRECONDITION-B-CHECK.py.txt, R51-173)

RED, before the edits, exit 1, no Traceback:

```
case FAIL: 51-30 :137 holds exactly one (b) command
case FAIL: the (b) code is the pinned 957 bytes
case FAIL: the (b) code passes through bash double quotes unchanged
case FAIL: this phase's rounds pass (b)
case FAIL: a ruled earlier Critical with a later round reading 0 passes
case FAIL: an unruled earlier Critical fails
case FAIL: a Critical in the highest round fails
case FAIL: an earlier round with fewer Critical ids than its count fails
case FAIL: unruled rule disarmed lets the unruled Critical pass
case FAIL: highest-round rule disarmed lets a Critical in the highest round pass
case FAIL: count-match rule disarmed lets a miscounted round pass
ROUNDS (no (b) command was run over this phase)
PRECONDITION B CHECK 0/11
```

GREEN, after the edits (and again after the commit), exit 0:

```
case ok: 51-30 :137 holds exactly one (b) command
case ok: the (b) code is the pinned 957 bytes
case ok: the (b) code passes through bash double quotes unchanged
case ok: this phase's rounds pass (b)
case ok: a ruled earlier Critical with a later round reading 0 passes
case ok: an unruled earlier Critical fails
case ok: a Critical in the highest round fails
case ok: an earlier round with fewer Critical ids than its count fails
case ok: unruled rule disarmed lets the unruled Critical pass
case ok: highest-round rule disarmed lets a Critical in the highest round pass
case ok: count-match rule disarmed lets a miscounted round pass
ROUNDS [1, 2, 3] CRITICAL LINES [1, 1, 1] HIGHEST ['0'] EARLIER CRITICAL IDS [[], []] UNRULED []
PRECONDITION B CHECK 11/11
```

The disarm legs change only the code string in memory. `B_SHA256` grep -> `1`; `py[t]est` -> `0`;
`CR 0`; ruff (this file only) -> `All checks passed!`.

The (b) command extracted byte-exact from 51-30 :137 and run through bash with `$PH` set (exit 0):

```
ROUNDS [1, 2, 3] CRITICAL LINES [1, 1, 1] HIGHEST ['0'] EARLIER CRITICAL IDS [[], []] UNRULED []
PRECONDITION B True
```

## Byte and grep values after the edits

- 51-30: sha256 `c928bbaacfbf62591a11a31d92379f7c89e8e4f935c31d9bf72cd98b462948d0` (the pre-registered value), 260 LF, 0 CR; :135 202 bytes, :136 113, :137 1361.
- 51-40: sha256 `a390f0d55c079d9cf25bb5870c1bb3b11df85abb413607f8cde31a3be09580f3`, 232 LF, 0 CR.
- 51-30 greps: `for each of 51-36\.\.51-38, 51-41\.\.51-44 and 51-45\.\.51-47)` 1; `(every round, R51-162)` 1; `none is selected as newest` 0; `PRECONDITION B True` 1.
- 51-40 greps: `SELF-TEST 72/72` 0; `SELF-TEST 87/87` (-F) 3; `SELF-TEST 59/59` 1 (only :229); `8d8c7e9992` 0; `git diff --quiet 59e1c67ca55453c97e608095c2daa1a60dde118e HEAD -- $PH/51-28-REHEARSAL.py.txt` (-F) 1; `and the 51-46 driver)` 1; `of any review round (every` 1; `round R2 is open` 0.
- Amended 51-40 check 6: `git diff --quiet 59e1c67ca55453c97e608095c2daa1a60dde118e HEAD -- $PH/51-28-REHEARSAL.py.txt; echo EXIT=$?` -> `EXIT=0`.
- `sed -n 5,6p`: 51-30 `wave: 36`, `depends_on: ["51-40"]`; 51-40 `wave: 35`, `depends_on: ["51-39"]`.
- `git diff --quiet P0 HEAD -- 51-09, 51-10, 51-11, 51-29, 51-39 plans, 51-38 and 51-44 amend checks, the driver, the build check, src tests scripts` -> `EXIT=0`.
- `git show --name-status --format= 5afc9ce37b` -> `M 51-30-PLAN.md`, `M 51-40-PLAN.md`, `A 51-47-AMEND-CHECK.py.txt`, `A 51-47-PRECONDITION-B-CHECK.py.txt`.
- Porcelain 268 after the edit commit.

## Disclosure: 51-44's amend check, now stale (R51-167, measured once, read-only)

`./.venv/Scripts/python.exe -B $PH/51-44-AMEND-CHECK.py.txt --base 746d01ab0fa5c4c192d149b1ed57211decb86fde~1; echo EXIT=$?`:

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-30-PLAN.md: changed lines [134, 135, 136, 137, 167, 208] != [134, 136, 137, 167, 208]
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: changed lines [62, 64, 105, 107, 109, 120] != [64, 107, 109, 120]
PROBLEM driver pin: pinned commit 8d8c7e9992dbe5c060e24ca7b6b06f790796521c != driver's last commit 59e1c67ca55453c97e608095c2daa1a60dde118e
PROBLEM driver pin: driver's last commit subject 'fix(51-46): rehearsal driver also keeps the all-files porcelain entries and content digests from start, and its N0 literal pattern sees an indented lowercase binding (R51-165, R51-166, R51-170)' does not start fix(51-42):
AMEND CHECK False [('51-10-PLAN.md', 230, [129]), ('51-29-PLAN.md', 200, [95]), ('51-30-PLAN.md', 260, [134, 135, 136, 137, 167, 208]), ('51-40-PLAN.md', 232, [62, 64, 105, 107, 109, 120])]
EXIT=1
```

Its `--self-test` still prints `SELF-TEST 10/10`. Its pins went stale under R51-167 because 51-46
and this plan moved the driver and re-edited the lines it checked; the file is not edited, and its
results stand in 51-44-SUMMARY.md.

## Deviations from Plan

None - plan executed exactly as written. The RED of both new scripts was assertion-level (`case
FAIL` lines, no Traceback). Scratch helpers (apply script, B_CODE fragment builder, command
extractor) lived in the executor's scratchpad with the `p51-47-` / `r51-47-` prefixes.

## Known Stubs

None.

## R4 review surface (R51-155..R51-170; for 51-39 Task 2's loop)

Write the report to `$PH/51-29-REVIEW-R4.md`, frontmatter `plan: 51-39`, `round: R4`, ids
`CR5129R4-C/W/I<n>`. Do not use a glob or the git-diff fallback. Base B is 51-45's P0,
`f90482c592087b5d11f40dcbe6fe9537c402bdff` (recorded in 51-45-SUMMARY.md). Head H is HEAD after
this SUMMARY's commit. The fixed list is the union of the `files_modified` of 51-45..51-47, less
`51-RED-OBSERVATIONS.md` (the R51-130 precedent); six paths:

1. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt`
2. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt`
3. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-AMEND-CHECK.py.txt`
4. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-PRECONDITION-B-CHECK.py.txt` (R51-173)
5. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
6. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md` (R51-168)

The SUMMARYs and the new plan files are excluded. The reviewer must not write `51-29-REVIEW.md`,
`51-29-REVIEW-R2.md`, `51-29-REVIEW-R3.md`, `51-REVIEW*.md` or `51-24-REVIEW.md`.

**Ruled hand-offs.**
- R51-168: 51-40 now names D and T. If R4 leads to a further driver change, 51-40's pins go stale
  again, and `51-47-AMEND-CHECK.py.txt --base` reports it as `PROBLEM driver pin:`.
- R51-152: 51-30 :251, 51-39 :181 and 51-40 :102-103 still say "newest", and the orchestrator's
  by-hand check at 51-39's close and at 51-40 check 3 still requires `  critical: 0` in every round
  file. While every round reads 0 that agrees with the amended (b). If a later round ever reports a
  Critical, the two disagree, and the by-hand check stops: ask the developer then.
- R51-153: 51-40 :32, :96 and :229 are not edited; they describe superseded drivers (51-37, and
  `SELF-TEST 59/59` at :229), and :62, :64, :107, :109 and :120 rule. The orchestrator notes this in
  51-40's dispatch prompt, with 51-46's hand-off note about writers idle during the re-run.
- R51-167: `51-44-AMEND-CHECK.py.txt` is not edited; its stale output is in this SUMMARY.

Next (R51-169): the orchestrator runs R4 inside 51-39 Task 2's loop on the list above; 51-39's
SUMMARY follows that loop; only then `--gaps-only` runs 51-40 and then 51-30.

## Self-Check: PASSED

- FOUND: 51-47-AMEND-CHECK.py.txt, 51-47-PRECONDITION-B-CHECK.py.txt (committed in 5afc9ce37b)
- FOUND: commit 5afc9ce37be849dc49a0f9d23c4d97766a4dee52 on HEAD
