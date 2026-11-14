---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-14T00:00:00Z
plan: 51-39
round: R6
base: 1fb50789bd0d736b708ec894dda25a8b2c5e55b4
head: 873927f36f6022f58de7f9ea8430f7ce9cefd54e
depth: deep
files_reviewed: 4
files_reviewed_list:
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-51-PRECONDITION-B-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-52-AMEND-CHECK.py.txt
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
---

# Phase 51: Code Review Report (plan 51-39, round R6 of the 51-29 loop)

**Reviewed:** 2026-11-14. The diff is 1fb50789bd..873927f36f, limited to the four paths that the
CR5129R5 fixes (51-51, 51-52) touch or create. I read each path with `git diff B H -- <path>` and
at HEAD. The git-diff fallback was not used. For context only, I read the 51-51 and 51-52 plans
(including their threat registers), `51-RULINGS-EXECUTE.md` R51-194..R51-206,
`51-29-REVIEW-R5.md` and `51-49-PRECONDITION-B-CHECK.py.txt`, which I diffed against the new
harness.
**Depth:** deep
**Files Reviewed:** 4
**Status:** issues_found

## Summary

I found no Critical defect. Each fix does what its route ruling names:

- 51-51 does what R51-200, R51-201, R51-205 and R51-206 name. The `:137` code adds the
  round-prefix term and the within-round uniqueness term, and nothing else (`OLD_B_CODE` with one
  insertion equals `B_CODE`, 1566 bytes). The new harness keeps 51-49's 23 cases in order with
  unchanged bodies. Only the docstring, the length/sha pins and case 2's label differ (I diffed
  the two files). It adds k12 with its two-any leg (CR5129R5-W2), plus k13..k16 with the prefix and
  unique legs (CR5129R5-W1).
- 51-52 does what R51-202 and R51-203 name. `:135` names 51-51..51-52. `:138` gains the
  orchestrator clause after the Run line, so `:136` and `:137` are untouched. A new amend check
  re-pins the R5 edits, the 51-40 pin lines and the driver. 51-49's harness and 51-50's amend check
  were not edited.

As the tree stands, none of the findings below would make a 51-30, 51-40, 51-09, 51-10 or 51-11
step fail, or let one pass wrongly.

- **W1** is the R5-W2 pattern applied to the new terms. T-51-445 names the harness as the
  mitigation for a wrong-round prefix. But the harness ties the prefix term only to round 2, at
  position 2. Three in-memory mutants of the prefix term pass all sixteen synthetic phases. One
  reads the round from the list position, and two drop the `-C[0-9]+` anchor.
- **I1:** (b) has no rule that round numbers are contiguous.
- **I2:** this is the recurring (a)-staleness pattern.

Read-only measurements. The interpreter was `./.venv/Scripts/python.exe`. I ran no pytest. Porcelain
was 268 before and after each probe. It is 269 while this report is uncommitted. Each probe ran
in-memory mutants of the extracted `:137` code over synthetic phases in temporary directories, using
the 51-51 harness's own `make_phase` and `run_code`, which it loaded into memory:

- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f60cb570-54e7-4296-9e3b-94d20484cdea\scratchpad\v51-r6-probe.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f60cb570-54e7-4296-9e3b-94d20484cdea\scratchpad\v51-r6-probe2.py`

Check outputs:

- `51-51-PRECONDITION-B-CHECK.py.txt` (no args) printed 31 `case ok` lines. It then printed `LIVE
  ROUNDS [1, 2, 3, 4, 5] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[],
  [], [], [], []] UNRULED []`, `LIVE PRECONDITION B True (exit 0)` and `PRECONDITION B CHECK
  31/31`, and exited 0 (about 17 s). I ran it before this report existed.
- `51-52-AMEND-CHECK.py.txt --self-test` printed 23 `case ok` lines and `SELF-TEST 23/23`, and
  exited 0.
- `51-52-AMEND-CHECK.py.txt --base 1fb50789bd` printed `AMEND CHECK True [('51-30-PLAN.md', 260,
  [135, 137]), ('51-40-PLAN.md', 232, [138])]` and exited 0. That run includes the driver's real
  `--self-test`.
- `git log -1 -- 51-28-REHEARSAL.py.txt` is `59e1c67ca5... fix(51-46): ...`. This equals
  `DRIVER_COMMIT` and the 51-40 :107 pin.
- The 51-51 commit `6e664dd646` has parent `1fb50789bd`, as the 51-52 docstring says.

Checks that held, so no finding was filed for them:

- **The R5-W1 scenarios now fail closed.** The cases are k13 (round 2 re-files `CR5129-C1`), k14
  (`CR5129R2-C1` twice) and k15 (`CR5129R7-C1` in round 2). Probe: real verdicts are k1 T, k8 T,
  k16 T, every other phase F.
- **The live round files carry the prefix the new rule demands.** `51-29-REVIEW.md` uses
  `CR5129-`, and `-R2`..`-R5` use `CR5129R2-`..`CR5129R5-`, so the rule cannot refuse the real
  history. A `-R06.md` name parses as round 6 and accepts `CR5129R6-C1` (probe G3, True).
- **The k12 / two_any pair closes CR5129R5-W2.** Case 24 runs k12 against the real code, so any
  future `B_CODE` that splits the test fails it. If the two_any needle stops occurring, `disarm`
  returns None and case 29 fails closed. T-51-447 holds as written.
- **Equivalent mutants were not filed.** One limits the prefix term to `range(len(t) - 1)`.
  Another limits uniqueness to `ids[:-1]`. Both pass all sixteen phases, and both are equivalent:
  the `h == ['0']` and count terms already force the highest round to hold no canonical id.
- **R5-I1 and R5-I2 behaviour is unchanged.** The new terms come after `int(v[k][0])` in the `and`
  chain and use the same `ids` pattern. Neither widens nor narrows the accepted heading shapes or
  the traceback path.
- **The 51-52 amend check is bound to its base.** Over HEAD's own bytes, `file_problems` reports
  `line 135: needle occurs 0 times`, `line 137: needle occurs 0 times` and `changed lines [] !=
  [138]`, so a wrong `--base` fails. `A.B_CODE` equals the code extracted from `:137`, and both
  files carry the same `B_SHA256`.
- **51-30 :137** is 2448 bytes, with 34 backticks (balanced), and holds exactly one `COMMAND_RE`
  match (case 1). The prose clause before `run` is exactly R51-206's. **51-40 :138** is 794 bytes,
  and the FAIL branch is unchanged (R51-192, R51-202).
- None of 51-09, 51-10, 51-11, 51-30 or 51-40 runs `51-51-PRECONDITION-B-CHECK.py.txt` or
  `51-52-AMEND-CHECK.py.txt` (grep). 51-30 runs the `:137` code itself.
- **This file parses under (b).** It has one `critical:` frontmatter line, reading 0, and no
  Critical heading. Its round number 6 parses from the `-R6` suffix.

## Warnings

### CR5129R6-W1: the harness ties the round-prefix term only to round 2 at position 2; three in-memory mutants of that term pass all sixteen synthetic phases

**File:** `51-51-PRECONDITION-B-CHECK.py.txt:179-231` (`make_phase` k13..k16) and `:62-63`, `:77`
(the `PREFIX` needle and its `prefix` leg). The code is at `51-30-PLAN.md:137` (the term
`re.fullmatch(('CR5129' if n[k] == 1 else 'CR5129R' + str(n[k])) + '-C[0-9]+', i)`). T-51-445 in
`51-51-PLAN.md` names this harness as the mitigation for "carrying a wrong-round prefix".

**Issue:** Every synthetic phase has rounds 1, 2, 3 and 10.

- Every wrong-prefix case puts the id in round 2, which sits at list position 1 (k13 and k15).
- No phase puts a wrong prefix in round 1.
- No earlier round sits at a position that differs from its number minus one.
- No wrong id shares round n's prefix as a string prefix.

The harness therefore cannot tell the rule R51-200 names (the round's own number, the full
`-C<n>` id) from several weaker rules. CLAUDE.md asks that the named test fail if someone changes
the structure. CR5129R5-W2 was filed as a Warning for the same reason, and R51-195 ruled it Fix.

**Failure scenarios (measured):** each mutant changes only the code bytes in memory. Each passed
all sixteen harness phases (`killed by phases []`).

- `positional`: `if n[k] == 1 else 'CR5129R' + str(n[k])` becomes
  `if k == 0 else 'CR5129R' + str(k + 1)`. Probe G1 uses rounds 1, 3 and 5, with round 3 holding
  `CR5129R2-C1` ruled Fix before F. The real code printed `PRECONDITION B False`. The mutant
  printed `PRECONDITION B True`.
- `wildcard_tail`: `+ '-C[0-9]+'` becomes `+ '.*'`. Probe W1 has round 1 holding `CR5129R2-C1`
  with a Fix section. Probe W2 has round 2 holding `CR5129R21-C1` with a Fix section. The real code
  prints False on both. The mutant prints True on both.
- `match_not_fullmatch_no_tail`: `re.match` with an empty tail, i.e. startswith semantics. Same as
  `wildcard_tail`: W1 and W2 both print True.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11 today:** None. The committed `:137` code is the
correct form, and its sha256 is pinned twice: by the harness case 2 and by
`51-52-AMEND-CHECK.py.txt`. Round 1 is closed with no Critical. Rounds 1..5 are contiguous, so
`k + 1 == n[k]` on the live data. The gap matters only when a later round re-pins `B_CODE`. Then
the harness is the only check that would notice, as in CR5129R5-W2. 51-40 runs no (b) code. 51-09,
51-10 and 51-11 do not reach it.

**Fix options:**

1. A new harness file (as R51-201) adds three phases, each expected to fail, and two in-memory
   legs:
   - k17: rounds 1, 3, 5 and 10, with round 3 holding `CR5129R2-C1` ruled Fix before F.
   - k18: round 1 holding `CR5129R2-C1` ruled Fix before F.
   - k19: round 2 holding `CR5129R21-C1` ruled Fix before F.
   - A `positional` leg that rewrites `n[k]` to the list position. It must let k17 pass.
   - A `tail` leg that rewrites `'-C[0-9]+'` to `'.*'`. It must let k18 and k19 pass.

   No `B_CODE` change is needed.
2. Accept, recorded. T-51-445 then gets a note that the harness proves the prefix term only
   for round 2 at position 2, and that the sha256 pin is the only guard against the weaker forms
   until the next re-pin.

## Info

### CR5129R6-I1: (b) does not require round numbers to be contiguous, so a missing round file is invisible

**File:** `51-30-PLAN.md:137`. `n` is built from whatever names match, and the `ok` chain tests
only `len(set(n)) == len(n)`.

**Issue:** R51-162 makes (b) read "every round". Nothing checks that every round from 1 to the
highest has a file. Probe G2 used rounds 1, 2 and 4 with no `-R3.md`. It printed `ROUNDS [1, 2,
4] ... PRECONDITION B True`. Suppose a round's report is never written under its fixed path, for
example when a guard refuses the write and the text is returned to the orchestrator, and the
next round is then written under the next number. That round's Criticals, and the R51-183 test on
them, would then be skipped silently. Since R51-200 ties ids to the file number, a gap is also the
only condition under which W1's `positional` mutant differs from the real code.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11 today:** None. The live rounds are `[1, 2, 3, 4,
5]`, and this file makes them `[1..6]`. It needs a lost round file. If one is lost, (b) passes rather than
fails closed.

**Fix options:**

1. None required.
2. If wanted, a later `B_CODE` change could add `n == list(range(1, len(n) + 1))` to `ok`. It holds
   no `$`, backtick, `"` or `!`. That would need a new harness phase, a disarm leg and a new amend
   check, as under R51-188 and R51-203.
3. Alternatively, the 51-39 loop's own record could list every round's file and commit, which it
   effectively does today.

### CR5129R6-I2: 51-30 (a) now names 51-51..51-52, so any R6 Fix-before-F ruling makes it stale again

**File:** `51-30-PLAN.md:135`. The pin is `51-52-AMEND-CHECK.py.txt:126-129`.

**Issue:** This is the same pattern as CR5129R5-I4, CR5129R4-I6 and CR5129R3-I6. 51-52-PLAN
T-51-466 records it as `accept`. (a) names the fix plans up to 51-52 and none from 51-53 onward.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11 today:** None while R51-204's order is followed.
51-30 cannot run before a later fix plan's SUMMARY is committed. If W1 or I1 is ruled Fix, (a)
needs another line-neutral amendment. Any further 51-30 or 51-40 edit then shows as changed lines
under `51-52-AMEND-CHECK.py.txt --base 1fb50789bd`, which is the safe direction. The 51-40 driver
pins are unaffected, because no fix in either option touches the driver.

**Fix options:**

1. None required.
2. If R6 fixes are ruled, the routes question can name (a) and the amend-check pins, as R51-181,
   R51-188 and R51-203 did.

---

_Reviewed: 2026-11-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
