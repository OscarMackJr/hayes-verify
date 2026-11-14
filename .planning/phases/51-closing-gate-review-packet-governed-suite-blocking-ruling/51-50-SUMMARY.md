---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 50
subsystem: planning / closing-gate amend check
tags: [gap-closure, CR5129R4, amend-check, driver-pins, warning]
requires: ["51-49"]
provides:
  - "51-30 :135 precondition (a) names 51-48..51-50 (R51-181)"
  - "51-40 :138 warns the developer off the worktree during the run; FAIL branch unchanged (R51-184, R51-192)"
  - "51-50-AMEND-CHECK.py.txt: 21 cases; pins B_CODE, the R4 edits, the unchanged 51-40 pin lines and the driver (R51-188, R51-191)"
affects: ["51-39", "51-40", "51-30"]
tech-stack:
  added: []
  patterns: ["line-scoped byte edits", "in-memory disarm legs", "pin lines checked against the base's bytes"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-50-AMEND-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
decisions:
  - "New amend check (R51-188); 51-47-AMEND-CHECK.py.txt and 51-47-PRECONDITION-B-CHECK.py.txt left as committed, their stale outputs disclosed below"
  - "51-40 pin lines :62, :64, :107, :109, :120 not edited; re-pinned by pin_line_problems against B48 (R51-191)"
requirements: [HGATE-02]
metrics:
  duration: "about 5 min (2026-11-14T05:03:33Z to 05:07:53Z)"
  completed: 2026-11-14
  tasks: 2
  files: 3
---

# Phase 51 Plan 50: 51-30 (a) names the R4 set, 51-40 warning, new amend check Summary

51-30 :135 precondition (a) now names 51-48..51-50 (R51-181). 51-40 :138 tells the developer,
before the run, not to open the worktree in an IDE or edit tracked or untracked files until it ends,
and that a content FAIL is re-run, while the FAIL branch is unchanged (R51-184, R51-192 `Warning
only`). The new `51-50-AMEND-CHECK.py.txt` checks these edits and 51-49's :137 edit against B48. It
also checks that 51-40's five driver-pin lines are byte-identical to B48 and each hold their value
once (R51-191). It checks the driver commit and subject, and runs the driver's `--self-test` against
`SELF-TEST 87/87` (R51-188). It was RED 17/20 at assertion level, then GREEN 21/21 (R51-190).

## Base and commits

- P0 (HEAD at dispatch, the 51-49 tracking commit): `9f8e3adc4fcfcb71e7e8c643dfcbe7bf0587943a`
- N0: `268`
- B48 (51-48-SUMMARY.md `P0`): `e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49`
  - `git rev-parse "$(git log -1 --format=%H -- $PH/51-31-BUILD-CHECK.py.txt)~1"` printed
    `e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49` (agrees)
  - `git rev-list HEAD | grep -cx e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49` printed `1`
- Task commit: `35d8ba480f230d80bd52be6a540ed4033c6f74bd`. It holds `M 51-30-PLAN.md`, `M 51-40-PLAN.md` and
  `A 51-50-AMEND-CHECK.py.txt`.
- SUMMARY commit: this file alone.

## Driver pins (R51-191), measured before any edit

- `git log -1 --format=%H -- $PH/51-28-REHEARSAL.py.txt` printed `59e1c67ca55453c97e608095c2daa1a60dde118e`
- its `%s`: `fix(51-46): rehearsal driver also keeps the all-files porcelain entries and content digests from start, and its N0 literal pattern sees an indented lowercase binding (R51-165, R51-166, R51-170)`. It starts with `fix(51-46):`.
- `./.venv/Scripts/python.exe -B $PH/51-28-REHEARSAL.py.txt --self-test` last line: `SELF-TEST 87/87`

## Pre-edit pins

- 51-30: `260 0 c6c3d10d18d51ca4e344d448001f84619a291ce49626aa33c4e6c5a4edc7f0d3` (lines, CR, sha256)
- 51-40: `232 0 a390f0d55c079d9cf25bb5870c1bb3b11df85abb413607f8cde31a3be09580f3`
- I backed up both to the scratchpad as `p51-50-51-30.bak` and `p51-50-51-40.bak`. The backups have the same sha256 values.

## RED (`$SP/r51-50-red.txt`, exit 1, no Traceback)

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
case ok: a pinned total that differs from the driver's printed total is reported
case ok: a driver self-test that exits non-zero or prints no SELF-TEST line is reported
case ok: a work-tree driver that differs from HEAD is reported
case ok: the base mode runs the driver and compares its last line with the pin
case ok: driver-total rule disarmed lets a wrong pin through
case ok: B_CODE and the :137 replacement are the pinned bytes
case ok: the :137 needle rebuilt from the 51-47 code is the pinned bytes
case FAIL: a changed pin line is reported
case FAIL: a pin line that no longer holds its pinned value is reported
case FAIL: the per-file check reports a changed 51-40 pin line
SELF-TEST 17/20
```

`grep -c Traceback` printed `0`. The FAIL labels are exactly cases 18-20. Each fails at assertion
level: `globals().get(..., False)` returns False when the function is absent.

## GREEN (`$SP/r51-50-green.txt`, exit 0)

The first twenty lines are the RED lines with cases 18-20 reading `case ok`. Then:

```
case ok: the per-file check reports a changed 51-40 pin line
case ok: pin-line rule disarmed lets a changed pin line through
SELF-TEST 21/21
```

Twenty-one `case ok:` lines. Case 21 is the in-memory disarm leg (`RULES_ARMED["pin_lines"] = False`,
restored in `finally`). It writes no file. Nothing was denied.

## Constants one-liner

`1393 8308e2840d02573ba3cb847b7975875c114e32b6d906f4503999d4500b5470d9 1318 b32a3514aa1815be5703d51767b5ed762068b8a4e6644b2326a2ef14896a6e13 2087 bb47a39b80754f04aa3a0ebba3158282e362f75f7b0c80fe9a350fed783dde05 459 6a704fa4db135d19d576eb4b478be6fb0cfad98b4eb64733b865d231dcc9a1c8`

## Negative control, `--base B48` before the planning edits (exit 1)

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-30-PLAN.md: changed lines [137] != [135, 137]
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: changed lines [] != [138]
AMEND CHECK False [('51-30-PLAN.md', 260, [137]), ('51-40-PLAN.md', 232, [])]
EXIT=1
```

It printed no `PROBLEM driver pin:` line and no `pin line` problem.

## Check file format

- widest line: 99 columns
- CR: 0; non-ASCII: 0; tab: 0
- `grep -c 'py[t]est'`: `0`
- ruff (this file only, no `--fix`): `All checks passed!`

## Edits and after-edit checks

The apply script (`p51-50-apply.py` in the scratchpad) printed:

```
OK 51-30-PLAN.md e4bd82315c7714314c5bd5c1f6437f63095dcbe67ddafb92f3a5a511fa31a0cc differs on [135] len 216
OK 51-40-PLAN.md a60c7341ed4dd3e4893027189bb76dcb66ba8cc5489196fde94efd075e4686d3 differs on [138] len 536
WROTE 51-30-PLAN.md e4bd82315c7714314c5bd5c1f6437f63095dcbe67ddafb92f3a5a511fa31a0cc
WROTE 51-40-PLAN.md a60c7341ed4dd3e4893027189bb76dcb66ba8cc5489196fde94efd075e4686d3
```

- `--base B48` after the edits, and again after the task commit:
  `AMEND CHECK True [('51-30-PLAN.md', 260, [135, 137]), ('51-40-PLAN.md', 232, [138])]`. It printed no
  `PROBLEM` line and exited 0.
- `51-49-PRECONDITION-B-CHECK.py.txt`: `PRECONDITION B CHECK 23/23`, exit 0. It also printed
  `LIVE ROUNDS [1, 2, 3, 4] STRAY [] CRITICAL LINES [1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], []] UNRULED []` and
  `LIVE PRECONDITION B True (exit 0)`.
- Byte check:
  - `51-30-PLAN.md 260 0 e4bd82315c7714314c5bd5c1f6437f63095dcbe67ddafb92f3a5a511fa31a0cc`
  - `51-40-PLAN.md 232 0 a60c7341ed4dd3e4893027189bb76dcb66ba8cc5489196fde94efd075e4686d3`
- Changed lines against the pre-edit backups: 51-30 `[135]`, 51-40 `[138]`. Line counts are unchanged.
- Greps:
  - `51-45\.\.51-47 and 51-48\.\.51-50)` in 51-30: `1`
  - `R51-184, R51-192). Compare` in 51-40: `1`
  - `SELF-TEST 87/87` in 51-40: `3`
  - `59e1c67ca55453c97e608095c2daa1a60dde118e` in 51-40: `1`
  - `On REHEARSAL FAIL, REFUSED` in 51-40: `2`, so the FAIL branch is unchanged
- `sed -n 5,6p`: 51-30 `wave: 36` / `depends_on: ["51-40"]`, 51-40 `wave: 35` / `depends_on: ["51-39"]`
- `git diff --quiet P0 HEAD -- src tests scripts` plus the 51-09/10/11/29/39 plans, the driver, the build
  check and the 51-38/44/47 amend checks and the 51-47/49 (b) harnesses: `EXIT=0`
- S7: `sha256sum CLAUDE.md` printed `0555b210...7d3ee2`. Both developer paths show ` M`.
  `git show HEAD:CLAUDE.md | sha256sum` printed `615e609a...a9cb1`. `SC4=0`.
- `git diff --quiet HEAD -- .planning/STATE.md` before the commit: `0`. After the commit,
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`: `EXIT=0`.

## Porcelain

- 268 at the start (N0)
- 269 after the new check was written (N0+1)
- 271 after the edits (N0+1 plus the two modified plans)
- 268 after the task commit
- 269 after this SUMMARY is written, then 268 after it is committed

## Stale closed checks (disclosure; read-only, not repaired)

`./.venv/Scripts/python.exe -B $PH/51-47-AMEND-CHECK.py.txt --base b4546c28791e884389e1d7d9ddd965224568973a; echo EXIT=$?`:

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: changed lines [62, 64, 105, 107, 109, 120, 138] != [62, 64, 105, 107, 109, 120]
AMEND CHECK False [('51-30-PLAN.md', 260, [135, 136, 137]), ('51-40-PLAN.md', 232, [62, 64, 105, 107, 109, 120, 138])]
EXIT=1
```

`./.venv/Scripts/python.exe -B $PH/51-47-PRECONDITION-B-CHECK.py.txt; echo EXIT=$?`:

```
case ok: 51-30 :137 holds exactly one (b) command
case FAIL: the (b) code is the pinned 957 bytes
case ok: the (b) code passes through bash double quotes unchanged
case ok: this phase's rounds pass (b)
case FAIL: a ruled earlier Critical with a later round reading 0 passes
case ok: an unruled earlier Critical fails
case ok: a Critical in the highest round fails
case ok: an earlier round with fewer Critical ids than its count fails
case ok: unruled rule disarmed lets the unruled Critical pass
case FAIL: highest-round rule disarmed lets a Critical in the highest round pass
case FAIL: count-match rule disarmed lets a miscounted round pass
ROUNDS [1, 2, 3, 4] STRAY [] CRITICAL LINES [1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], []] UNRULED []
PRECONDITION B CHECK 7/11
EXIT=1
```

Both outputs match the plan's predictions. Under R51-188 and R51-186, new files superseded the
51-47 amend check and (b) harness. Their pins went stale, and their results stand in
51-47-SUMMARY.md.

## Deviations from Plan

None. The plan executed exactly as written.

- The `OLD_B_CODE` fragments were copied unchanged from 51-47's `B_CODE`.
- The `B_CODE`, `PROSE_A`, `PROSE_B` and `WARN_138` fragments were generated from the source bytes by a
  scratchpad script (`p51-50-gen.py`). The pinned lengths and sha256 values reproduced before
  the check was written.
- In the RED draft, one comment held a non-ASCII section sign. I replaced it with the word
  "section" before GREEN. It is a comment only; RED was unaffected.

## Known Stubs

None.

## R5 review surface (R51-175..R51-193; for 51-39 Task 2's loop)

- Report: `$PH/51-29-REVIEW-R5.md`, with frontmatter `plan: 51-39`, `round: R5`, ids `CR5129R5-C/W/I<n>`.
- No glob, no git-diff fallback.
- Base B: B48, `e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49` (51-48's P0, which holds plans 51-48..51-50).
- Head H: HEAD after this SUMMARY's commit.
- Fixed list, the union of the `files_modified` of 51-48..51-50 (five paths):
  1. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt`
  2. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-49-PRECONDITION-B-CHECK.py.txt`
  3. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
  4. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md`
  5. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-50-AMEND-CHECK.py.txt`
- Excluded: the SUMMARYs and the plan files 51-48-PLAN.md..51-50-PLAN.md.
- The reviewer must not write `51-29-REVIEW.md`, `-R2.md`, `-R3.md`, `-R4.md`, `51-REVIEW*.md` or
  `51-24-REVIEW.md`.
- The R5 file is a round file. It needs frontmatter, exactly one `  critical: ` line in that
  frontmatter, and no other `51-29-REVIEW*.md` name may exist (R51-185).

## Ruled hand-offs

- **R51-191.** The 51-40 pins are unchanged. If R5 leads to a driver change,
  `51-50-AMEND-CHECK.py.txt --base` reports it as `PROBLEM driver pin:`.
- **R51-192.** 51-40's warning promises a re-run on a content FAIL, but the FAIL branch is unchanged.
  On a FAIL at 51-40, the orchestrator asks the developer how the re-run handles its clones path
  and ledger.
- **R51-153.** 51-40 :32, :96 and :229 are not edited. 51-40's dispatch prompt states, as ruled, that they
  describe the superseded 51-37 driver and that :107, :109 and :120 rule. (R51-191 pins :62 and :64.)
- **R51-152.** 51-30 :251, 51-39 :181 and 51-40 :102-103 still say "newest". That agrees with (b) while
  every round reads 0.

## Self-Check: PASSED

- FOUND: `51-50-AMEND-CHECK.py.txt`, `51-30-PLAN.md`, `51-40-PLAN.md` at their pinned bytes
- FOUND: commit `35d8ba480f230d80bd52be6a540ed4033c6f74bd`
