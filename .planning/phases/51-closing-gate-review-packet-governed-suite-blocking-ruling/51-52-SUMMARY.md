---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 52
subsystem: planning / closing-gate preconditions and 51-40 warning
tags: [gap-closure, CR5129R5-I3, CR5129R5-I4, amend-check, R51-191, R51-202, R51-203, R51-205]
requires: ["51-51"]
provides:
  - "51-30 :135 precondition (a) names 51-51..51-52 (R51-203)"
  - "51-40 :138 warning also binds the orchestrator (R51-202)"
  - "51-52-AMEND-CHECK.py.txt, SELF-TEST 23/23, pins the R5 edits, B_CODE, the 51-40 pin lines and the driver"
affects: ["51-39", "51-40", "51-30"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-52-AMEND-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
decisions:
  - "R51-202 Edit :138 only; R51-203 (a) + new amend check; R51-191 No pin-line edit; R51-205 Within the rulings"
metrics:
  completed: 2026-11-14
  tasks: 2
  files: 3
---

# Phase 51 Plan 52: R5 amend check, 51-30 (a) and the 51-40 orchestrator clause Summary

51-30 :135 precondition (a) now names 51-51..51-52, and 51-40 :138's warning now binds the
orchestrator too: it starts the run at low context use and calls no gsd-sdk or state-family helper
until the run ends. A new committed amend check pins those edits, 51-51's :137 rows, B_CODE and the
old code, the unchanged 51-40 pin lines and the driver's commit and printed total, with 23
self-test cases.

## Commits

- P0: `9ba2f749e7209d16aa388e5e7e40e29dc5a3404e` (the 51-51 tracking commit). N0: `268`.
- Task 1 + Task 2 (one commit, per the plan): `71bdad969f2091800c1fbb08a63b95b0126f8b00`
  `docs(51-52): 51-30 (a) names 51-51..51-52; 51-40 warning also binds the orchestrator during the
  re-run; new amend check pins ...`
  - `M .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
  - `M .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md`
  - `A .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-52-AMEND-CHECK.py.txt`
- This SUMMARY, committed alone after it.

## B51 and its checks

- B51 = `1fb50789bd0d736b708ec894dda25a8b2c5e55b4`, the `P0` recorded in 51-51-SUMMARY.md.
- `git rev-parse "$(git log --diff-filter=A -1 --format=%H -- $PH/51-51-PRECONDITION-B-CHECK.py.txt)~1"`
  printed `1fb50789bd0d736b708ec894dda25a8b2c5e55b4` (agrees).
- `git rev-list HEAD | grep -cx 1fb50789bd0d736b708ec894dda25a8b2c5e55b4` printed `1`.

## Driver pins (R51-191)

- `git log -1 --format=%H -- $PH/51-28-REHEARSAL.py.txt`: `59e1c67ca55453c97e608095c2daa1a60dde118e`.
- Its subject: `fix(51-46): rehearsal driver also keeps the all-files porcelain entries and content
  digests from start, and its N0 literal pattern sees an indented lowercase binding (R51-165,
  R51-166, R51-170)` (starts `fix(51-46):`).
- `--self-test` last line: `SELF-TEST 87/87`, exit 0 (0.17 s).

## Preconditions measured

- S1: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- `ps -W | grep -i venv` printed nothing; `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`.
  No process from this repository's `.venv` was running (PID 948 of the sibling repository's venv
  was not seen). This plan runs no pytest.
- S7 at dispatch and before the commit: `sha256sum CLAUDE.md` `0555b210...3ee2`; both developer
  paths ` M`; `git show HEAD:CLAUDE.md | sha256sum` `615e609a...9cb1`; `SC4=0`.
- `git diff --quiet HEAD -- .planning/STATE.md` before the commit: `EXIT=0`.

## Task 1: the new amend check, RED

`51-52-AMEND-CHECK.py.txt`: 596 lines, widest 100 columns, ASCII, LF, CR 0, tab 0,
`grep -c 'py[t]est'` `0`, ruff `All checks passed!` (this file only, no `--fix`). It is 51-50's text
with the `<behavior>` changes; the fragments were generated from the bytes (51-50's `B_CODE` and the
code on 51-30 :137), never retyped: `OLD_B_CODE` in 80-byte fragments, `B_CODE` in 84-byte
fragments, `CODE_REPL` in 80-byte fragments, none ending in a backslash.

Self-test (`$SP/r51-52-self.txt`), exit 0:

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
case ok: the :137 needle rebuilt from the 51-49 code is the pinned bytes
case ok: a changed pin line is reported
case ok: a pin line that no longer holds its pinned value is reported
case ok: the per-file check reports a changed 51-40 pin line
case ok: pin-line rule disarmed lets a changed pin line through
case ok: B_CODE is the 51-49 code with only the R51-200 terms added and stays bash-safe
case ok: the :135, :137 prose and :138 replacements are the pinned bytes
SELF-TEST 23/23
```

Carried baseline: `51-50-AMEND-CHECK.py.txt --self-test` printed `SELF-TEST 21/21`, exit 0.
Carried labels: `CARRIED 21 NEW TOTAL 23 DIFF [17] ADDED [22, 23]`.

Constants: `1566 55a6df238d306d22c408a0af0d929a3d52c5ace18c40b13bdf81cd220d432080 1393
8308e2840d02573ba3cb847b7975875c114e32b6d906f4503999d4500b5470d9 1605
1907ce0247b31c9b07c9b11ccd5da73bd0e5be5c33538c73cfbfcebdc8a46619 1432
82487bb866b7f9efbdc238a41e9ada986d569acee8c09364e6e20118f5d1975a 161
76baa9eebffd7f4df311282883a5a66d0a7c6629dd6aac78c819bd7d02698baf 84
43c39f1fe7ab8ddd1ec50d4353667fabd8bb2dd9e7e3ce549b42780658a5db43 285
cf1142e23a9e9430fb36b98276ce03a5060e7e0e9eaff4bddf917caa91ac5b71 4` (as pinned).

RED negative control on the real files before the planning edits
(`--base 1fb50789bd0d736b708ec894dda25a8b2c5e55b4; echo EXIT=$?`, `$SP/r51-52-red.txt`, no
`Traceback`, no driver-pin or pin-line problem):

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-30-PLAN.md: changed lines [137] != [135, 137]
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: changed lines [] != [138]
AMEND CHECK False [('51-30-PLAN.md', 260, [137]), ('51-40-PLAN.md', 232, [])]
EXIT=1
```

`git diff --quiet HEAD -- 51-50-AMEND-CHECK.py.txt 51-30-PLAN.md 51-40-PLAN.md`: `EXIT=0`.
Porcelain `269` (N0+1, the new check untracked).

## Task 2: the :135 and :138 edits, GREEN

Backups: `$SP/p51-52-51-30.bak` `646ca341cbacfbd4a405c93d8c2e486609dd6953744765fed60ab0c757b983bd`,
`$SP/p51-52-51-40.bak` `a60c7341ed4dd3e4893027189bb76dcb66ba8cc5489196fde94efd075e4686d3` (both
match the pins). `$SP/p51-52-apply.py` loaded `EDITS` and `apply_rows` from the check, read B51's
bytes through `git show` (GIT_* removed, never decoded), asserted the pre-edit sha256, the expected
sha256, and that disk and expected differ on exactly [135] / [138], then wrote through a temp file
and `os.replace`:

```
APPLIED 51-30-PLAN.md 260 0 a5230428ef78bfbf41f5ac353eea1bb9a515f994600e74f1fd05b465a50ccde5
APPLIED 51-40-PLAN.md 232 0 9ee1cf5262ef1be299256ed292781e554109b83102350862a5e8ab0f5f6644ff
```

GREEN, before and again after the code commit (exit 0 both times, no `PROBLEM` line):

```
AMEND CHECK True [('51-30-PLAN.md', 260, [135, 137]), ('51-40-PLAN.md', 232, [138])]
```

`51-51-PRECONDITION-B-CHECK.py.txt`: 31 `case ok`, 0 `case FAIL`, then
`LIVE ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], []] UNRULED []`,
`LIVE PRECONDITION B True (exit 0)`, `PRECONDITION B CHECK 31/31`, exit 0.

Byte and grep values:
- Byte check: `51-30-PLAN.md 260 0 a5230428ef78bfbf41f5ac353eea1bb9a515f994600e74f1fd05b465a50ccde5`,
  `51-40-PLAN.md 232 0 9ee1cf5262ef1be299256ed292781e554109b83102350862a5e8ab0f5f6644ff`.
  51-30 :135 is 230 bytes; 51-40 :138 is 794 bytes.
- `grep -c '51-48\.\.51-50 and 51-51\.\.51-52)'` 51-30: `1`.
- 51-40: `(R51-202). Compare` `1`; `binds the orchestrator too` `1`; `SELF-TEST 87/87` `3`;
  `59e1c67ca55453c97e608095c2daa1a60dde118e` `1`; `On REHEARSAL FAIL, REFUSED` `2`.
- Frontmatter: `51-30-PLAN.md [b'wave: 36', b'depends_on: ["51-40"]']`,
  `51-40-PLAN.md [b'wave: 35', b'depends_on: ["51-39"]']`.
- After the code commit: porcelain `268`; `git diff --quiet -- pyproject.toml src schemas contracts
  .gitignore` `EXIT=0`.

## Stale disclosures (measured once, read-only, not repaired)

Under R51-203 and R51-201 the 51-50 amend check and the 51-49 harness were superseded by new files,
so their pins went stale, and their results stand in 51-50-SUMMARY.md and 51-49-SUMMARY.md.

`51-50-AMEND-CHECK.py.txt --base e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49; echo EXIT=$?` (as
predicted):

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
PROBLEM 51-40-PLAN.md: disk bytes differ from the expected bytes
AMEND CHECK False [('51-30-PLAN.md', 260, [135, 137]), ('51-40-PLAN.md', 232, [138])]
EXIT=1
```

`51-49-PRECONDITION-B-CHECK.py.txt; echo EXIT=$?` (as predicted):

```
case ok: 51-30 :137 holds exactly one (b) command
case FAIL: the (b) code is the pinned 1393 bytes
case ok: the (b) code passes through bash double quotes unchanged
case ok: the extracted (b) command run once through Git Bash with PH set to a synthetic phase prints what the direct run prints
case ok: a Fix-before-F ruled earlier Critical with later rounds reading 0 passes
case ok: an earlier Critical with no disposition section fails
case ok: a Critical in the highest round fails
case ok: an earlier round with fewer Critical ids than its count fails
case ok: a highest round with a Critical heading and critical: 0 fails
case ok: an earlier Critical whose disposition section is not Fix before F fails
case ok: an earlier Critical named only outside a disposition heading fails
case ok: a critical line quoted in a round's body is not counted
case ok: a stray 51-29-REVIEW*.md name fails without a traceback, naming the file
case ok: a round whose only critical line is outside its frontmatter fails
case ok: unruled rule disarmed lets an earlier Critical with no section pass
case ok: highest-round rule disarmed lets a Critical in the highest round pass
case ok: count-match rule disarmed lets a miscounted round pass
case ok: count match over earlier rounds only lets the highest round's uncounted Critical pass
case ok: option-line rule disarmed lets a Not ruling now Critical pass
case ok: heading rule disarmed lets a Critical named in another section pass
case ok: frontmatter rule disarmed lets a body-only critical line pass
case ok: stray rule disarmed lets a phase with a stray name pass
case ok: the Git Bash comparison catches a code that bash quoting alters (in-memory backslash mutant)
LIVE ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], []] UNRULED []
LIVE PRECONDITION B True (exit 0)
PRECONDITION B CHECK 22/23
EXIT=1
```

## Deviations from Plan

None. The new check is 596 lines against the prototype's 588 (the plan pins no line count; the
difference is comment and fragment layout). Its widest line is exactly 100 columns, within the
"at most 100" rule. No runtime denial occurred; the disarm cases 15 and 21 change `RULES_ARMED` in
memory only and no case writes a file; no Q8 stop was hit; every pinned sha256 matched.

## Porcelain

Before: `268` (P0). After Task 1: `269`. Before the code commit: `271` (new check plus the two
edited plans). After the code commit: `268`. After this SUMMARY's commit: expected `268`.

## R6 review surface (R51-194..R51-205; for 51-39 Task 2's loop)

- Write the report to `$PH/51-29-REVIEW-R6.md`, with frontmatter `plan: 51-39`, `round: R6`, and ids
  `CR5129R6-C/W/I<n>`. A Critical heading uses the canonical `### CR5129R6-C<n>:` shape. Under
  R51-200, (b) now refuses any other prefix in round 6.
- Do not use a glob or the git-diff fallback.
- Base B is B51, `1fb50789bd0d736b708ec894dda25a8b2c5e55b4`, 51-51's P0, which holds plans 51-51
  and 51-52.
- Head H is HEAD after 51-52's SUMMARY.
- The fixed list is the union of the `files_modified` of 51-51 and 51-52. It has four paths:
  1. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-51-PRECONDITION-B-CHECK.py.txt`
  2. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
  3. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md`
  4. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-52-AMEND-CHECK.py.txt`
- The SUMMARYs and the plan files 51-51-PLAN.md and 51-52-PLAN.md are excluded.
- The reviewer must not write `51-29-REVIEW.md`, `-R2.md` .. `-R5.md`, `51-REVIEW*.md` or
  `51-24-REVIEW.md`.
- The R6 file is a round file. It must have frontmatter with exactly one `  critical: ` line, and no
  other `51-29-REVIEW*.md` name may exist (R51-185).

**Ruled hand-offs.**
- **R51-191.** The 51-40 pins are unchanged. If R6 leads to a driver change,
  `51-52-AMEND-CHECK.py.txt --base` reports it as `PROBLEM driver pin:`.
- **R51-192 and R51-202.** 51-40's warning now also binds the orchestrator. Its dispatch starts 51-40
  Task 2 at low context use and calls no gsd-sdk tracking helper until the run ends. The FAIL branch
  is unchanged. On a FAIL at 51-40, the orchestrator asks the developer how the re-run handles its
  clones path and ledger.
- **R51-153 and R51-152** stand as 51-50 handed them off.

## Self-Check: PASSED

- `51-52-AMEND-CHECK.py.txt`, `51-30-PLAN.md`, `51-40-PLAN.md` exist at the pinned bytes.
- Commit `71bdad969f2091800c1fbb08a63b95b0126f8b00` is on HEAD's history.
