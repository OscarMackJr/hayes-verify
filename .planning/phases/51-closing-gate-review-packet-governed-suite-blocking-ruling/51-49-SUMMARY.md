---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 49
subsystem: planning / closing-gate precondition (b)
tags: [gap-closure, CR5129R4, precondition-b, harness, git-bash]
requires: ["51-48"]
provides:
  - "51-30 :137 precondition (b): every-round heading count, Fix-before-F disposition records, frontmatter-only critical lines, stray-name refusal"
  - "51-49-PRECONDITION-B-CHECK.py.txt: 23 counted cases, one Git Bash run plus one Git Bash mutant run, LIVE lines outside the total"
affects: ["51-50", "51-30", "51-40"]
tech-stack:
  added: []
  patterns: ["in-memory disarm legs", "named Git Bash executable", "live result printed apart from the counted total"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-49-PRECONDITION-B-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
decisions:
  - "Harness is a new file (R51-186 planner choice); 51-47-PRECONDITION-B-CHECK.py.txt left as committed, its pins stale and disclosed"
  - "R51-183 read as at least one Fix-before-F disposition section per earlier Critical id (kept by R51-193); T-51-433 stays accept"
requirements: [HGATE-02]
metrics:
  completed: 2026-11-13
  tasks: 2
  files: 2
---

# Phase 51 Plan 49: precondition (b) every-round count, Fix-before-F records, frontmatter and stray refusal Summary

51-30 :137 now carries the 1393-byte (b) code. It counts `### <id>:` Critical headings against
`critical:` in every round, the highest one included (R51-182). It accepts an earlier Critical only
through a `## R51-<nnn>, <id> disposition (` section ruled `"Fix before F (gap plan)"` (R51-183). It
reads `  critical: ` only inside the frontmatter, and a stray `51-29-REVIEW*.md` name makes it print
`PRECONDITION B False`, with the file named and no traceback (R51-185). A new committed harness
checks all of this with 23 counted cases. It runs the extracted command through the named Git Bash
and prints the live phase on two lines outside its total (R51-186, R51-190).

Precondition-B code: 1393 8308e2840d02573ba3cb847b7975875c114e32b6d906f4503999d4500b5470d9
Precondition-B check: PRECONDITION B CHECK 23/23

## Anchors

- P0 (HEAD at dispatch): `4d949298c1e3e4fe98ebc80fc012bee682cda67f`. 51-48's SUMMARY commit
  `acf60a211f` is its ancestor.
- N0 (porcelain at start): 268.
- Task commit (harness + 51-30): `bce4e256cf811e7161743c69800e0ed3436d0701`.
- SUMMARY commit: this file's own commit, the one after `bce4e256cf`.
- `C:\Program Files\Git\bin\bash.exe` exists (`ls -l`: 47008 bytes).
- S1: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. No venv
  python process was running at start (count 0). No pytest was run.

## RED (Task 1, before the :137 edit), `$SP/r51-49-red.txt`, exit 1

```
case ok: 51-30 :137 holds exactly one (b) command
case FAIL: the (b) code is the pinned 1393 bytes
case ok: the (b) code passes through bash double quotes unchanged
case ok: the extracted (b) command run once through Git Bash with PH set to a synthetic phase prints what the direct run prints
case ok: a Fix-before-F ruled earlier Critical with later rounds reading 0 passes
case ok: an earlier Critical with no disposition section fails
case ok: a Critical in the highest round fails
case ok: an earlier round with fewer Critical ids than its count fails
case FAIL: a highest round with a Critical heading and critical: 0 fails
case FAIL: an earlier Critical whose disposition section is not Fix before F fails
case FAIL: an earlier Critical named only outside a disposition heading fails
case FAIL: a critical line quoted in a round's body is not counted
case FAIL: a stray 51-29-REVIEW*.md name fails without a traceback, naming the file
case FAIL: a round whose only critical line is outside its frontmatter fails
case ok: unruled rule disarmed lets an earlier Critical with no section pass
case FAIL: highest-round rule disarmed lets a Critical in the highest round pass
case FAIL: count-match rule disarmed lets a miscounted round pass
case FAIL: count match over earlier rounds only lets the highest round's uncounted Critical pass
case FAIL: option-line rule disarmed lets a Not ruling now Critical pass
case FAIL: heading rule disarmed lets a Critical named in another section pass
case FAIL: frontmatter rule disarmed lets a body-only critical line pass
case FAIL: stray rule disarmed lets a phase with a stray name pass
case ok: the Git Bash comparison catches a code that bash quoting alters (in-memory backslash mutant)
LIVE ROUNDS [1, 2, 3, 4] CRITICAL LINES [1, 1, 1, 1] HIGHEST ['0'] EARLIER CRITICAL IDS [[], [], []] UNRULED []
LIVE PRECONDITION B True (exit 0)
PRECONDITION B CHECK 9/23
```

- With CR stripped, the `case FAIL` indices are exactly `[2, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19,
  20, 21, 22]`, the fourteen the plan pre-registered. `Traceback` count in the file: 0.
- `LIVE PRECONDITION B True (exit 0)` sits beside a total of 9/23, so the live result is outside the
  counted cases.

## GREEN (Task 2, after the :137 edit), `$SP/r51-49-green.txt`, exit 0

```
case ok: 51-30 :137 holds exactly one (b) command
case ok: the (b) code is the pinned 1393 bytes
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
LIVE ROUNDS [1, 2, 3, 4] STRAY [] CRITICAL LINES [1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], []] UNRULED []
LIVE PRECONDITION B True (exit 0)
PRECONDITION B CHECK 23/23
```

The harness was re-run after the task commit `bce4e256cf`. It printed the same three closing lines,
ending `PRECONDITION B CHECK 23/23`, and exited 0. Each run took well under a minute.

## Byte and grep values

The apply script `$SP/p51-49-apply.py` asserted these values before it wrote anything, and they all
held:
- B_CODE: 1393 bytes, sha256 `8308e284...70d9`.
- REPL: 2087 bytes, sha256 `bb47a39b...dde05`.
- NEEDLE: 1318 bytes, sha256 `b32a3514...6e13`, found once in line 137.
- Result: sha256 `c6c3d10d...f0d3`.

It wrote a temp file and then called `os.replace`, and printed
`APPLIED 2130 c6c3d10d18d51ca4e344d448001f84619a291ce49626aa33c4e6c5a4edc7f0d3`, so line 137 is now
2130 bytes.

- Backup `$SP/p51-49-51-30.bak` sha256: `c928bbaacfbf62591a11a31d92379f7c89e8e4f935c31d9bf72cd98b462948d0`,
  which matches the pre-registered value.
- Byte check: `LINES 260 260 CR 0 CHANGED [137] SHA c6c3d10d18d51ca4e344d448001f84619a291ce49626aa33c4e6c5a4edc7f0d3`.
- In 51-30, `grep -c` gives:
  - `PRECONDITION B True`: `1`;
  - `over its frontmatter only (R51-185)`: `1`;
  - `'STRAY', s`: `1`;
  - `EARLIER CRITICAL IDS`: `0`.
- `sed -n 5,6p` on 51-30: `wave: 36` / `depends_on: ["51-40"]`, unchanged.
- In the harness:
  - `grep -c 'B_SHA256 = "8308e284...70d9"'` (full hash): `1`;
  - `grep -c 'Program Files'`: `1`;
  - `grep -c 'py[t]est'`: `0`;
  - bare-shell regex: `BARE 0`;
  - `CR 0`, no non-ASCII byte, no tab, longest line 99 columns;
  - ruff: `All checks passed!`.
- `git show --name-status --format= bce4e256cf`: `M $PH/51-30-PLAN.md`,
  `A $PH/51-49-PRECONDITION-B-CHECK.py.txt`.
- After the task commit, porcelain was 268, and `git diff --quiet -- pyproject.toml src schemas
  contracts .gitignore` gave EXIT=0. Before the commit, `git diff --quiet HEAD -- .planning/STATE.md`
  gave EXIT=0.
- Porcelain: 268 at start, 269 after Task 1 (N0+1, the new harness), 270 before the commit (harness
  plus 51-30), and 268 after it.
- S7 at the end of Task 1:
  - `sha256sum CLAUDE.md` gave `0555b210...3ee2`;
  - CLAUDE.md and `tests/demo3_run_request_draft.py` were both ` M`;
  - `git show HEAD:CLAUDE.md | sha256sum` gave `615e609a...a9cb1`;
  - the check gave `SC4=0`.

## Stale 51-47 harness output (disclosure), `$SP/r51-49-stale47.txt`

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

This matches the planning prediction: 7/11, EXIT=1, and the same four `case FAIL` labels. Under
R51-186 the harness moved to a new file, so 51-47's pins went stale, and its results stand in
51-47-SUMMARY.md. That file was not edited.

## Reading taken of R51-183 (kept by R51-193)

The code accepts an earlier Critical id when at least one `## R51-<nnn>, <id> disposition (` section
of `51-RULINGS-EXECUTE.md` carries the exact line `**Option selected (verbatim):** "Fix before F
(gap plan)"`. It does not test other sections headed by the same id, because requiring every such
section to read Fix before F would be an assertion R51-183 does not name. R51-193 `At least one
section` keeps this reading, and T-51-433 stays `accept`.

## Deviations from Plan

**1. [Rule 3 - Blocking] ruff ISC004 on the first draft of the harness.** The first draft failed
ruff with four `ISC004 Unparenthesized implicit string concatenation in collection` findings:
- the `option` DISARM needle;
- the labels of cases 4, 18 and 23.

Each concatenation was wrapped in parentheses. This does not change behavior: the bytes and strings
are identical. RED was then re-run, with the same output (9/23, exit 1, the same fourteen FAILs, no
Traceback), and ruff printed `All checks passed!`. Both fixes came before any commit. `--fix` was
never used.

Nothing else deviated from the plan. No disarm leg or mutant wrote a file: they are all in-memory
byte replacements, and the synthetic phases live in a `tempfile.TemporaryDirectory(prefix="r51-49-")`.
The runtime denied nothing. No Q8 stop fired, and every pinned sha256 matched.

## Known Stubs

None.
