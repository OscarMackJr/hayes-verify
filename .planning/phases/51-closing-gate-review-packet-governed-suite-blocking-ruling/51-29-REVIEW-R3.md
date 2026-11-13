---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-12T00:00:00Z
plan: 51-39
round: R3
base: bf6e8261b40bf1145e00aba3ab99b255dbef7d4b
head: c13e8be979a66bf8efec282514fcd168a8a6e9f1
depth: deep
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/demo0_summary.py
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-44-AMEND-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
findings:
  critical: 0
  warning: 1
  info: 6
  total: 7
status: issues_found
---

# Phase 51: Code Review Report (plan 51-39, round R3 of the 51-29 loop)

**Reviewed:** 2026-11-12. The diff is bf6e8261b4..c13e8be979, limited to the eight paths R51-154
fixes. I read each path with `git diff B H -- <path>` and at HEAD. The git-diff fallback was not
used. `51-RED-OBSERVATIONS.md` (R51-130), the SUMMARYs, plans 51-41..51-44,
`51-38-AMEND-CHECK.py.txt` and the tests are out of scope. I read them only for context.
**Depth:** deep
**Files Reviewed:** 8
**Status:** issues_found

## Summary

I found no Critical defect. Each fix does what its ruling names: R51-144 and R51-145 (51-41),
R51-146, R51-137 and R51-150 (51-42), R51-138, R51-139 and R51-150 (51-43), and R51-140, R51-143,
R51-147, R51-148 and R51-151 (51-44). As the tree stands today, none of the findings below would
make a 51-30, 51-40, 51-09, 51-10 or 51-11 step fail. The one Warning is about a reachable path:
if any later round reports a Critical, 51-30 precondition (b), as amended under R51-143, can never
pass again. The developer disposes of each finding, and none is marked as recommended. I did not
re-file R51-152 (the remaining "newest" selections at 51-30 :251, 51-39 :181 and 51-40 :102-103)
or R51-153 (51-40 :32, :96 and :229).

Read-only measurements I ran (interpreter `./.venv/Scripts/python.exe`; no pytest, no real build,
no real rehearsal):

- `51-28-REHEARSAL.py.txt --self-test` printed `SELF-TEST 72/72` and exited 0.
- `51-31-BUILD-CHECK.py.txt --self-test` printed `SELF-TEST 23 passed` and exited 0.
- `51-44-AMEND-CHECK.py.txt --self-test` printed `SELF-TEST 10/10` and exited 0.
- `51-44-AMEND-CHECK.py.txt --base bf6e8261b4...` printed `AMEND CHECK True [('51-10-PLAN.md', 230,
  [129]), ('51-29-PLAN.md', 200, [95]), ('51-30-PLAN.md', 260, [134, 136, 137, 167, 208]),
  ('51-40-PLAN.md', 232, [64, 107, 109, 120])]` and exited 0.
- `git diff --numstat` shows 1/1, 1/1, 5/5 and 4/4 for the four plans, and their line counts are
  unchanged (230, 200, 260, 232).
- `git diff --quiet 8d8c7e9992... HEAD -- 51-28-REHEARSAL.py.txt` exits 0. 8d8c7e9992 is an
  ancestor of HEAD, and it is the last commit to touch the driver.
- Both existing round files (`51-29-REVIEW.md`, `51-29-REVIEW-R2.md`) print `1` and `1` for the
  two greps in precondition (b).
- Porcelain is 268 before this report is written. It is 269 while this report is uncommitted.

Checks that held, so no finding was filed for them:

- **51-41 / R51-144, R51-145 (`src/hayes_verify/demo0_summary.py:1309-1330`).** The
  `_walk_memo_key` docstring is now true. Every key entry is compared by `==`: a function by
  identity, and an int by value, so `WALK_GIT_TIMEOUT_ATTEMPTS = 3.0` keeps the key because
  `3.0 == 3` and `hash(3.0) == hash(3)`. An unhashable rebinding raises `TypeError` at
  `key in _WALK_MEMO` (`:1368`), before any walk. The `_copy_walk` docstring is also true.
  `tuple()` copies one level only. It turns a str into its characters and a dict into its keys.
  The real `walk_milestone_commits` (`:1285-1289`) returns three sorted tuples of str, and for
  those `tuple(v)` returns the same immutable tuple, so no mutable container is shared. No code
  changed.
- **51-42 / R51-146, R51-137 (`51-28-REHEARSAL.py.txt`).**
  - `porcelain_snapshot` (`:607`) keeps the sorted non-empty lines.
    `n0 = len(start)` (`:884`) is measured. `check_porcelain` appends a count problem and a
    lines problem independently, so a swap at an equal count now fails the run.
  - The probe returns `list(g.ITEM_IDS)` as `consts[3]`. Every REHEARSAL_DATE / DATE_WINDOW mark
    in `tests/v61_closing_gate.py:1819-1826` is formatted from `ITEM_IDS`, so the membership rule
    cannot reject a real mark.
  - `classify` raises `ValueError` on three consts. `main` catches it per leg (`LEG ... ERROR`),
    which fails closed. `run_leg` always passes the probe's four values.
  - The self-test's `run_main` restores `refusal`, `git`, `run_leg` and `Path.mkdir` in a
    `finally`. It stubs every git and leg call, and it creates no directory.
  - The 51-40 predictions about `PORCELAIN ... 268` still match the driver's count-only print.
- **51-43 / R51-138, R51-139 (`51-31-BUILD-CHECK.py.txt`).**
  - `distinct_problem` resolves paths before comparing them. Both modes refuse duplicates before
    any child starts or any file is read.
  - `build_once` prints `IMPORT ROOT` and refuses before `main`, so `--build`'s last line is still
    `BUILD ...`, which is the line `mode_independent` prints (`:232`).
  - The four disarm legs restore through `namespace = globals()`.
- **51-44 (R51-140, R51-143, R51-147, R51-148, R51-151).** All eleven edits are mid-line and
  line-neutral. The 51-10 :129 command matches that task's verify interpreter and plugin. 51-29
  :95 now matches the `51-3[1-5]` glob at :92. 51-40 :107 names a commit that resolves and equals
  the driver at HEAD. 51-40 :64, :109 and :120 match the measured `SELF-TEST 72/72`.

## Warnings

### CR5129R3-W1: precondition (b) now checks every round, so one Critical round makes the gap set unclosable

**File:** `51-30-PLAN.md:136-137` (R51-143), set against `51-29-PLAN.md:126`, `:135`, `:159`,
`:166`, `:194` (T-51-119) and 51-39 :171, :240 (T-51-353; 51-39 is out of scope and is cited for
context only)
**Issue:** The review loop in 51-29 Task 2 and 51-39 Task 2 is built so that a round may report a
Critical. That Critical goes to `Fix before F`, a further round follows, and "the loop ends when
the newest round reports `critical: 0`" (`51-29-PLAN.md:126`; acceptance `:135`). Round files are
never edited (`:166`, "no earlier review file changed"). After R51-143, 51-30 precondition (b)
requires `grep -cx '  critical: 0'` to print `1` in *every* `51-29-REVIEW*.md`. So once any round
reports `critical: 1` or more, (b) fails at every later attempt, even after the Critical is fixed
and a later round reads 0. The loop's documented exit and 51-30's entry condition then disagree.
T-51-119 (`51-29-PLAN.md:194`) still says the newest-round check is "re-checked as 51-30 Task 2's
precondition", but that is no longer what (b) checks. The R51-143 question quoted the every-round
wording, so the edit matches the ruling. The interaction with a Critical in an earlier round was
not part of that question (memory: a ruling covers only what its question named).
**Failure scenario:** A future round, R3 or later, reports `critical: 1`. The developer rules
`Fix before F`, the fix lands, and round R(n+1) reports `critical: 0`. 51-30 Task 2 precondition
(b) prints `0` for `grep -cx '  critical: 0'` on round n and stops. No plan text says how to
continue, because the round file cannot be edited.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None today. R1 and R2 each hold exactly one
`  critical: 0` line, and this report holds one too. It becomes a hard stop at 51-30 Task 2
precondition (b) only if some later round reports a Critical. 51-40 check 3 and 51-29 :135 still
select one "newest" file (R51-152), so they would not stop in that scenario.
**Fix:** Options for the developer:
(1) Leave as ruled, and record that a Critical in any round blocks 51-30 until a further ruling.
(2) Line-neutral edit of (b): the condition becomes "every round file holds exactly one
`  critical: ` line, and the highest-numbered round holds `  critical: 0`", with the earlier
rounds' Criticals required to appear in recorded `Fix before F` rulings.
(3) Keep every-round, and add an explicit exception for a Critical id named in a recorded
`Fix before F` ruling whose fix plan has a committed SUMMARY.

## Info

### CR5129R3-I1: the silent-child refusal is defeated by an output file left from an earlier run

**File:** `51-31-BUILD-CHECK.py.txt:113-115`, `:209-240`
**Issue:** `missing_outputs` only tests `Path(out).is_file()` after both children exit 0.
`mode_independent` does not remove, or refuse, an output path that already exists before the
children start. If a file from an earlier invocation is still at `<out2>`, a child that exits 0
without writing passes the R51-138 check. `INDEPENDENT EQUAL` then compares a fresh build with a
stale one.
**Failure scenario:** `--independent <SP>\a.json <SP>\b.json` is run twice at different HEADs with
the same paths. On the second run, child 2 exits 0 but writes nothing. The run compares the new
`a.json` with the old `b.json`, and it can print `INDEPENDENT EQUAL True` when only one build ran
at this HEAD.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. None of those plans runs the build check.
**Fix:** Before the first child starts, refuse any output path that already exists (or unlink
it), and add a self-test case with a pre-existing `<out2>` plus its disarm leg (under R51-150's
pattern, if ruled).

### CR5129R3-I2: the import-root check guards builds only, and `--independent` drops the children's `IMPORT ROOT` line

**File:** `51-31-BUILD-CHECK.py.txt:143-144`, `:232-233`
**Issue:** `compare_records` imports `hayes_verify.demo0_summary.strip_volatile_fields`, whose
result depends on `VOLATILE_FIELD_POINTERS`, with no import-root check. `--compare` and the
`--independent` parent therefore compare under whichever `hayes_verify` they resolve. The module
docstring scopes the check to "every build", so the docstring is accurate. Separately,
`mode_independent` prints only the child's last stdout line (`CHILD <n> EXIT <rc> BUILD ...`), so
the child's `IMPORT ROOT` line never reaches the record. A child refusal still shows as a non-zero
exit.
**Failure scenario:** With a `PYTHONPATH` that points at the sibling worktree (T-1-28), each
`--independent` child refuses (good). But `--compare a b` silently strips volatile fields using the
sibling's pointer set.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. None of those plans runs the build check.
**Fix:** Call `import_root_problem(demo0_summary.__file__)` in `compare_records`, or once in
`main` for every mode. In `mode_independent`, print each child's `IMPORT ROOT` line as well as its
last line.

### CR5129R3-I3: the porcelain-lines guard sees status lines, not contents

**File:** `51-28-REHEARSAL.py.txt:282-300`, `:607-609`
**Issue:** The R51-146 guard compares sorted `git status --porcelain` lines. Two kinds of change
leave every line the same:
- a content change to a path that is already listed (for example a further edit to the ` M`
  `CLAUDE.md`, or a rewrite of an untracked root script);
- a new file inside an untracked directory that porcelain collapses to one line (`?? .gsd/`,
  `?? .vs/`).

The driver docstring (`:31-36`) says the lines are "required unchanged", which is accurate for
lines. The change is strictly stronger than the count-only guard it replaces. It is a limit, not a
regression.
**Failure scenario:** A leg, or an IDE, writes a new file under `.vs/` during the run. The
porcelain lines and the count are unchanged, and the driver prints `PORCELAIN ... 268` with no
`FAIL PORCELAIN`.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. 51-40's predictions and verify read only
the count lines and `REHEARSAL OK`.
**Fix:** None required. If wanted, record the limit in the driver docstring. A stronger option is
`git status --porcelain --untracked-files=all` plus a content digest of the listed paths, but that
needs a new ruling.

### CR5129R3-I4: the "no N0 literal" source case cannot see the binding it protects

**File:** `51-28-REHEARSAL.py.txt:163`, `:884`, `:1147`, `:1226-1230`
**Issue:** `N0_LITERAL_RE = (?m)^N0\b.*=\s*\d+` (the regex R51-146 named) only matches an
uppercase `N0` at column 0. The real binding is the indented, lowercase `n0 = len(start)` at
`:884`, so a regression to `n0 = 268` there would pass the source case. What actually catches that
regression is the behavioural case "porcelain lines rule disarmed lets a swap through"
(`run_main`, where a hard-coded 268 against a stubbed count of 1 adds `FAIL PORCELAIN`). The
self-test as a whole therefore still kills the mutant. The source-literal case name overstates
what it checks.
**Failure scenario:** None that passes the full self-test. A reader may take the source case as
the guard.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. 51-40 checks 7 and the verify run the full
self-test (72/72).
**Fix:** None required. Optionally widen to `(?mi)^\s*n0\b.*=\s*\d+` in a later ruled change, or
name the behavioural case as the guard in the case label.

### CR5129R3-I5: the amend check pins the self-test total's shape, not its value

**File:** `51-44-AMEND-CHECK.py.txt:44`, `:89-90`
**Issue:** `driver_pin_problems` accepts any `SELF-TEST (\d+)/\1`. It never runs the driver or
compares `DRIVER_TOTAL` with what the driver at `DRIVER_COMMIT` prints. R51-151 asks for "the
driver total 51-42 actually commits", and the amend check does not verify that part. The docstring
(`:19-20`, "DRIVER_TOTAL must be a full pass") is accurate.
**Failure scenario:** If 51-44 had written `SELF-TEST 71/71`, the amend check would still print
`AMEND CHECK True`.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None today. I measured `SELF-TEST 72/72`, which
equals the pin. If the pin were wrong, 51-40 Task 1 check 7 and its verify would stop, which is
the safe direction.
**Fix:** None required. Optionally run `51-28-REHEARSAL.py.txt --self-test` in `run_base` and
compare its last line with `DRIVER_TOTAL`.

### CR5129R3-I6: three in-surface lines still name only the earlier fix plans and rounds (outside R51-152 / R51-153)

**File:** `51-30-PLAN.md:135`; `51-40-PLAN.md:62`, `:105`
**Issue:**
- 51-30 precondition (a) requires committed SUMMARYs for 51-31..51-34 and 51-36..51-38, but not
  for 51-41..51-44.
- 51-40 check 5 says "No recorded `Fix before F` of round R2 is open", which does not cover a
  round-R3 `Fix before F`.
- 51-40's predictions heading (`:62`) still reads "from the 51-35 re-run ... and 51-37", while
  `:64` now cites 51-42.

None of these lines is among those R51-151, R51-152 or R51-153 name.
**Failure scenario:** None passes wrongly as written. R51-149 forbids `--gaps-only` while any fix
plan lacks a SUMMARY. 51-40 check 2 requires 51-39's SUMMARY, which R51-149 commits only when the
loop ends, including any R3 `Fix before F`. The gaps are therefore closed by procedure, not by the
plan text.
**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. No step fails, and no wrong state passes
while R51-149 is followed.
**Fix:** None required. If wanted, mention them in the 51-40 and 51-30 dispatch prompts as
R51-153 does, or make line-neutral edits under a ruling.

---

_Reviewed: 2026-11-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
