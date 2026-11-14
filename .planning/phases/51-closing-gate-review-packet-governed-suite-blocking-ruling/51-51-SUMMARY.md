---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 51
subsystem: planning / closing-gate precondition (b)
tags: [gap-closure, CR5129R5-W1, CR5129R5-W2, precondition-b, harness]
requires: ["51-50"]
provides:
  - "51-30 :137 (b) code with round-prefix and per-round uniqueness terms (B_CODE 1566 bytes)"
  - "51-51-PRECONDITION-B-CHECK.py.txt, 31 counted cases"
affects: ["51-52", "51-30", "51-40"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-51-PRECONDITION-B-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
decisions:
  - "R51-200 Prefix + unique in code; R51-201 New harness file; R51-205 Within the rulings; R51-206 Code + prose clause"
metrics:
  completed: 2026-11-14
  tasks: 2
  files: 2
---

# Phase 51 Plan 51: precondition (b) round prefix and uniqueness Summary

51-30 :137 precondition (b) now refuses a Critical id that lacks its own round's prefix
(`CR5129-C` for round 1, `CR5129R<n>-C` after) or repeats within a round. A new committed harness
proves each new rule, plus the CR5129R5-W2 same-section requirement (phase k12 and the `two_any`
leg), with 31 counted cases.

## Commits

- P0 (= B51, the base 51-52's amend check uses): `1fb50789bd0d736b708ec894dda25a8b2c5e55b4`
- N0: `268`
- Task 1 + Task 2 (one commit, per the plan): `6e664dd646081725f94366bbcd3b628731b7d920`
  `docs(51-51): 51-30 precondition (b) requires each round's Critical ids ...`
  - `M .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
  - `A .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-51-PRECONDITION-B-CHECK.py.txt`
- This SUMMARY, committed alone after it.

Precondition-B code: 1566 55a6df238d306d22c408a0af0d929a3d52c5ace18c40b13bdf81cd220d432080
Precondition-B check: PRECONDITION B CHECK 31/31

## Preconditions measured

- `C:\Program Files\Git\bin\bash.exe` exists (`ls -la`: 47008 bytes).
- `51-RULINGS-EXECUTE.md` holds `## R51-206,` once, option `"Code + prose clause"`.
- S1: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Venv process line: `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` at dispatch
  (`ps -W | grep -i venv` printed nothing). The orchestrator had noted PID 948, an interpreter of the
  sibling EMS repository's own venv, as the cause of an expected `1`; it was not seen at this
  measurement. No process from this repository's `.venv` was running. This plan runs no pytest.
- S7 at each task end: `sha256sum CLAUDE.md` `0555b210...3ee2`; both developer paths ` M`;
  `git show HEAD:CLAUDE.md | sha256sum` `615e609a...9cb1`; `SC4=0`.
- Carried baseline, `51-49-PRECONDITION-B-CHECK.py.txt` before the edit: `PRECONDITION B CHECK
  23/23`, exit 0.

## Task 1: harness, RED

`51-51-PRECONDITION-B-CHECK.py.txt`: 337 lines, widest 99 columns, ASCII, LF, CR 0, ruff
`All checks passed!` (this file only, no `--fix`). It is 51-49's text with the `<behavior>`
changes: new docstring, `B_SHA256`/`B_LEN = 1566`, constants `HEADING`, `OPTION`, `PREFIX`,
`UNIQUE`, DISARM keys `two_any`, `prefix`, `unique`, phases k12..k16, case 2's label, prefix
`r51-51-`, `range(1, 17)`, cases 24-31, exit rule `== 31`.

RED output (exit 1), before the :137 edit:

```
case ok: 51-30 :137 holds exactly one (b) command
case FAIL: the (b) code is the pinned 1566 bytes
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
case ok: an earlier Critical whose own section is not Fix before F fails while another id's section is
case FAIL: an earlier-round id re-filed in a later round fails
case FAIL: a Critical id repeated within a round fails
case FAIL: a Critical id carrying another round's prefix fails
case ok: distinct ids carrying their own round's prefix pass, round 1 included
case ok: heading and option tested in separate sections lets a Critical ruled only through another id's section pass
case FAIL: prefix rule disarmed lets a re-filed id and a wrong-round prefix pass
case FAIL: uniqueness rule disarmed lets a repeated id pass
LIVE ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], []] UNRULED []
LIVE PRECONDITION B True (exit 0)
PRECONDITION B CHECK 25/31
```

Task 1 acceptance values:
- RED index check: `FAIL [2, 25, 26, 27, 30, 31] TB 0`.
- Carried labels: `CARRIED 23 NEW TOTAL 31 DIFF [2] the (b) code is the pinned 1566 bytes`.
- `grep -c 'B_SHA256 = "55a6df23...2080"'`: `1`. `grep -c '"two_any"'`: `1` (see Deviations).
  `grep -c 'Program Files'`: `1`. `grep -c 'py[t]est'`: `0`. `BARE 0`. `CR 0`. ruff
  `All checks passed!`.
- `git diff --quiet HEAD -- 51-49-PRECONDITION-B-CHECK.py.txt 51-30-PLAN.md`: `EXIT=0`.
- Porcelain `269` (N0+1, the new harness untracked).

## Task 2: the :137 edit, GREEN

Backup `$SP/p51-51-51-30.bak`, sha256 `e4bd82315c7714314c5bd5c1f6437f63095dcbe67ddafb92f3a5a511fa31a0cc`
(matches the pin). The scratchpad apply script asserted every pin of § Exact bytes (OLD_B_CODE 1393
`8308e284...70d9`, CODE_NEEDLE 34, CODE_REPL 207, B_CODE 1566 with no forbidden byte, NEEDLE_CMD
1432 and REPL_CMD 1605 at their sha256, PROSE_NEEDLE 16 once on :137, PROSE_REPL 161, line 137 2448
bytes `46562be2...e55a`, file `646ca341...83bd`) before writing temp + `os.replace`. It printed
`APPLIED 2448 646ca341cbacfbd4a405c93d8c2e486609dd6953744765fed60ab0c757b983bd`.

GREEN output (exit 0):

```
case ok: 51-30 :137 holds exactly one (b) command
case ok: the (b) code is the pinned 1566 bytes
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
case ok: an earlier Critical whose own section is not Fix before F fails while another id's section is
case ok: an earlier-round id re-filed in a later round fails
case ok: a Critical id repeated within a round fails
case ok: a Critical id carrying another round's prefix fails
case ok: distinct ids carrying their own round's prefix pass, round 1 included
case ok: heading and option tested in separate sections lets a Critical ruled only through another id's section pass
case ok: prefix rule disarmed lets a re-filed id and a wrong-round prefix pass
case ok: uniqueness rule disarmed lets a repeated id pass
LIVE ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], []] UNRULED []
LIVE PRECONDITION B True (exit 0)
PRECONDITION B CHECK 31/31
```

After the code commit the harness was run again: `PRECONDITION B CHECK 31/31`.

Task 2 acceptance values:
- Byte check: `LINES 260 260 CR 0 CHANGED [137] SHA 646ca341cbacfbd4a405c93d8c2e486609dd6953744765fed60ab0c757b983bd`.
- Character check: `CODES 1 LEN 1566 SHA 55a6df238d306d22c408a0af0d929a3d52c5ace18c40b13bdf81cd220d432080 FORBIDDEN []`.
- `grep -c 'PRECONDITION B True'`: `1`. `grep -c '(R51-200); run'`: `1`. `grep -c 'for i in
  ids\[k\]) and all(len(set(x)) == len(x) for x in ids) and not u;'`: `1`.
- Frontmatter: `51-30-PLAN.md [b'wave: 36', b'depends_on: ["51-40"]']`.
- Code commit name-status: `M 51-30-PLAN.md`, `A 51-51-PRECONDITION-B-CHECK.py.txt`; porcelain
  `268` after it; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` `EXIT=0`;
  STATE.md unchanged against HEAD before the commit (`EXIT=0`).

## Stale disclosures (measured once, read-only, not repaired)

Under R51-201 and R51-203 the 51-49 harness and the 51-50 amend check were superseded by new files,
so their pins went stale, and their results stand in 51-49-SUMMARY.md and 51-50-SUMMARY.md.

`51-49-PRECONDITION-B-CHECK.py.txt` after the edit (as predicted): cases 1 and 3-23 `case ok`, one
`case FAIL: the (b) code is the pinned 1393 bytes`, then
`LIVE ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], []] UNRULED []`,
`LIVE PRECONDITION B True (exit 0)`, `PRECONDITION B CHECK 22/23`, `EXIT=1`.

`51-50-AMEND-CHECK.py.txt --base e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49` after the edit (as
predicted):

```
PROBLEM 51-30-PLAN.md: disk bytes differ from the expected bytes
AMEND CHECK False [('51-30-PLAN.md', 260, [135, 137]), ('51-40-PLAN.md', 232, [138])]
EXIT=1
```

## Readings taken

- R51-200's "distinct within a round" is `all(len(set(x)) == len(x) for x in ids)`; across rounds,
  ids are distinct through the prefix term with the existing `len(set(n)) == len(n)`.
- A round file named `51-29-REVIEW-R1.md` parses as round 1, so its prefix is `CR5129-C`.
- Case 2's label names the new length (`1566`); it is the only change to the 23 carried cases.
- One positive phase, k16, shows the new terms do not refuse a legitimate id set.
- The PROSE row on :137 (`... (R51-200); run `) is authorized by R51-206 `Code + prose clause`
  (bc761f6a42), and it is the only prose added.

## Deviations from Plan

**1. [Rule 3 - acceptance literal] Case 29's disarm call uses single quotes.** The first harness
draft called `disarm(code, "two_any")`, so `grep -c '"two_any"'` printed `2` against the
acceptance's `1` (the DISARM key plus the call). The call was changed to `disarm(code, 'two_any')`,
leaving the DISARM key as the one double-quoted occurrence. Behaviour is identical; RED was re-run
after the change and gave the same `25/31`, `FAIL [2, 25, 26, 27, 30, 31] TB 0`, and ruff stayed
clean. No other harness change was made after the first RED run.

No runtime denial occurred. Every disarm leg and mutant changes bytes in memory only; no Q8 stop
was hit; every pinned sha256 matched.

## Porcelain

- Before: `268` (P0). After Task 1: `269` (new harness untracked). After the code commit: `268`.
  After this SUMMARY's commit: expected `268`.
