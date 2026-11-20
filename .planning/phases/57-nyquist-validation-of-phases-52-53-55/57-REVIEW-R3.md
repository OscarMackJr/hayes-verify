---
phase: 57-nyquist-validation-of-phases-52-53-55
round: 3
reviewed: 2026-11-19T00:00:00Z
depth: standard
diff: fc251a7a29..3b72a54431
files_reviewed: 3
files_reviewed_list:
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-SC3-GATE-RECORD.md
findings:
  critical: 0
  warning: 1
  info: 4
  total: 5
status: issues_found
---

# Phase 57: Code Review Report, round 3 (gap closure 57-09)

**Reviewed:** 2026-11-19
**Depth:** standard (fail-open focus, scoped to `git diff fc251a7a29 3b72a54431`)
**Files Reviewed:** 3
**Status:** issues_found

## Summary

**Scope.** I reviewed the round-3 diff, which closes CR57R2-01..04 under R57E-01. It contains:
- s29 in `57-NYQUIST-CHECK.py.txt`
- c18, c19 and c20 in `57-CHECKPOINT-NYQ-CHECK.py.txt`
- the new `57-SC3-GATE-RECORD.md`

**Method.** I compiled each check in memory with one source substitution, using the real `__file__`, and ran `self_test()`. `tempfile.tempdir` was redirected into the scratchpad. Script: `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/review57r3/repro_r3.py`, with modes `nyq`, `cp`, `cp_failopen` and `leftovers`.

**Q1. Do the new cases drive the call sites? Yes, for every protection named in round 2.** Each mutant below turns the self-test red.

| Mutant | Self-test | Red cases |
|---|---|---|
| Unmutated NYQUIST | 30/30 | none |
| `map_guard` loses its working-tree leg | 28/30 | s28, s29 |
| `run_map` passes `present=False` | 29/30 | s29 |
| `run_map` guards `end` instead of `HEAD` | 29/30 | s29 |
| `run_map` sets `mw = []` (the round-2 mutant) | 29/30 | s29 |
| Unmutated CP | 20/20 | none |
| `render_guard` drops the out-path leg ("returns [] for any path other than the record") | 18/20 | c17, c18 |
| `run_render` passes `out_exists=False` | 19/20 | c18 |
| `run_render` guards `end` instead of `HEAD` | 19/20 | c18 |
| `"xb"` changed to `"wb"` | 19/20 | c18 (leg B) |
| The guard line is deleted | 19/20 | c18 |
| `require_performed_lines` drops `rp` (the round-2 mutant) | 18/20 | c19, c20 |
| `main --require-performed` falls through to `check_lines` | 19/20 | c20 |
| `main --require-performed` always returns 0 | 19/20 | c20 |

**The one gap.** Neither c19 nor c20 has a world in which the default check reports a problem. So `require_performed_lines` can stop carrying the default-mode problem count, and the self-test stays green. That is CR57R3-01.

**Q2. Writes, temp dirs and rebound globals: clean.**
- s29 and c18 write only under `tempfile.mkdtemp()`. Each first refuses a temp dir that sits at or under `ROOT`, and fails closed if it does.
- Both remove the temp dir in `finally`, and both assert afterwards that it is gone.
- `ROOT` (s29), `render_guard` (c18 leg B) and `GitLoader` (c20) are each restored in a `finally`. Each is asserted with `is` afterwards.
- After the full sweep, which is 16 self-test runs, the redirected temp dir is empty, and `C:/Users/OMack/AppData/Local/Temp/p57-*` has 0 entries.
- The repository is unchanged: porcelain is 268, and `git diff --quiet HEAD -- <phase dir>` exits 0.

**Q3. The gate record: correct.** I ran the named command fresh at HEAD `f43eb54cad`. It exits 0 with 19 lines, and its LF-normalised output is byte-equal to the record's block. The last two lines are `STATUS PERFORMED` and `PROBLEMS 0`. The record says it was measured at `5a0b5953d6`, which is the parent of the commit that added it (`3b72a54431`). The record holds no CR.

**Q4. Regressions: none found.**
- The NYQUIST default mode is unaffected.
- The CP total is pinned at 20, and the unmutated sources give 30/30 and 20/20.

## Warnings

### CR57R3-01: c19/c20 never exercise a non-zero default count, so `require_performed_lines` can drop `n0` and the gate passes a record that the default check rejects

**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:870-872` (`n0 = ...`; `PROBLEMS {n0 + len(rp)}`), `:1133-1145` (c19), `:1152-1180` (c20)

**Issue:** Both c19 worlds (`recA`, `rec0`) and both c20 worlds are committed alone after the packet, so `check_lines` reports `PROBLEMS 0` for every one of them and `n0` is always 0. c19's equality `rA[:-2] == check_lines(...)[:-1]` holds trivially when there are no PROBLEM lines. Two mutants therefore survive with `SELF-TEST 20/20`, exit 0:
- **`rp_count_ignores_n0`:** `PROBLEMS {n0 + len(rp)}` becomes `PROBLEMS {len(rp)}`.
- **`rp_drops_default_problem_lines`:** `lines[:-1]` is filtered to remove `PROBLEM ` lines.

The first mutant is a real fail-open of the SC3 gate. It is the same class as CR57R2-03, one layer down: the fix covered `rp` but not the default count.

**Reproduction** (`repro_r3.py cp_failopen`): a PERFORMED record (form A) is committed together with `57-06-SUMMARY.md`, which is c12's "pair" world. `main(["--require-performed", ...])` is run over it with `GitLoader` injected.
- **Unmutated:** `PROBLEM the record's adding commit ... was not committed alone`, then `STATUS PERFORMED`, then `PROBLEMS 1`, exit 1.
- **`rp_count_ignores_n0`:** the same PROBLEM line, then `STATUS PERFORMED`, then `PROBLEMS 0`, **exit 0**. The gate passes over a record that the default check refuses.

**Fix:** Add a leg to c19, and preferably to c20 as well, over the c12 pair world with a PERFORMED record:
```python
recP = (_sha("c19p"), "docs(57-06): record",
        {RECORD_PATH: tA.encode("utf-8"), PH + "/57-06-SUMMARY.md": b"x\n"})
wP, _, _ = _world([recP])
rP = require_performed_lines(wP, BASE, recP[0])
legP = (rP[-1] == "PROBLEMS 1" and "STATUS PERFORMED" in rP
        and any("was not committed alone" in s for s in rP))
```
In c20, add `rcP, oP = call(wP, [...])` and assert `rcP == 1`. Both surviving mutants then go red.

## Info

### CR57R3-02: The CP docstring still says `cases c1..c17 ... prints SELF-TEST k/17`
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:17-20`

The appended lines say `SELF-TEST k/20`, but the original line 18 still says `k/17`, so the usage text contradicts itself. The section header at `:1000` reads `(c1..c15, in memory)`, which is older and also stale. Reword them as "cases c1..c20; prints SELF-TEST k/20".

### CR57R3-03: The NYQUIST self-test total is still unpinned (IN57R2-01 is carried)
**File:** `57-NYQUIST-CHECK.py.txt:1454-1460`

s29 brings the count to 30, but `self_test` still compares `ok` with `len(results)`. If s29's `EXTRA_CASES +=` block were dropped, the self-test would still exit 0, with `29/29`. This is reasoned from the code and was not separately reproduced, though round 2 reproduced the same mechanism for s24-s28. It is not in R57E-01's scope. Pin `SELF_TEST_TOTAL = 30` the way CP pins 20.

### CR57R3-04: s29 and c18 rely on the write path being `ROOT`- or `out_path`-relative
**File:** `57-NYQUIST-CHECK.py.txt:1083`, `:1418`

s29 keeps the real map safe only by redirecting `ROOT`. A future edit that makes `run_map` write through a path not derived from `ROOT` would have s29's leg 3 write the real `57-NYQUIST-MAP.md` in the working tree when the self-test runs. This is reasoned from the code; I did not run it, because doing so would write into the repository. Opening the map with `"xb"` (IN57R2-04) would turn that into an exception rather than an overwrite.

### CR57R3-05: The SC3 row of `57-VALIDATION.md` still names the default mode
**File:** `57-VALIDATION.md:50`

The row still reads `57-CHECKPOINT-NYQ-CHECK.py.txt -> PROBLEMS 0`. This is expected under R57E-01: the option says the row is updated at validate-phase, and `57-SC3-GATE-RECORD.md` says the same. Until that update happens, a reader of VALIDATION alone sees the fail-open command. Confirm at validate-phase that the row names the command in `57-SC3-GATE-RECORD.md`.

---

_Reviewed: 2026-11-19_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
