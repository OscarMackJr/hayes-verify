---
phase: 57-nyquist-validation-of-phases-52-53-55
round: 2
reviewed: 2026-11-19T00:00:00Z
depth: standard
diff: 52c752144f..HEAD (3e9295fb6c)
files_reviewed: 3
files_reviewed_list:
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NA-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt
findings:
  critical: 0
  warning: 4
  info: 8
  total: 12
status: issues_found
---

# Phase 57: Code Review Report, round 2 (gap closure 57-07 and 57-08)

**Reviewed:** 2026-11-19
**Depth:** standard (fail-open focus, scoped to `git diff 52c752144f HEAD` over the three checks)
**Files Reviewed:** 3
**Status:** issues_found

## Summary

At HEAD, all of the following hold: NYQUIST default `PROBLEMS 0` and `SELF-TEST 29/29`; CP `--require-performed` `STATUS PERFORMED` / `PROBLEMS 0` and `SELF-TEST 17/17`; NA `SELF-TEST 14/14`.

**The rule logic of each fix closes its round-1 finding.** I found no bypass in the rules themselves:

- **CR57-01, rule E3: closed.** These were tried in memory over `_tail_world`:
  - Delete then re-add with a FAILED line: fires.
  - Edit `RUN_LONG`: fires.
  - Delete `RECORD_RUNS`: fires.
  - Delete then re-add with identical bytes: silent, which is correct.
  - Edit then revert: silent, which is correct.
  - EV absent at `--end` is still E1. `run_check` returns before `CHECK_ORDER` runs, so E3 never sees a `None` EV.
- **CR57-02, rule T6: closed.** Each of these raises T6:
  - `no tests ran in 0.01s`
  - `1 error`
  - `N passed, 1 error`
  - `1 rerun`
  - a trailing space

  `deselected` and `warnings` pass, which is harmless; see IN57R2-02. The real `(0:12:39)` form parses.
- **CR57-03, guard MW: closed at run time.** A sentinel at a redirected `ROOT` is kept, and `run_map` exits 1.
- **CR57-04, `render_guard` and the `xb` open: closed at run time.** Relative and absolute paths both reach `Path.exists()`, so they behave the same. The HEAD leg refuses whatever `out_path` is. `xb` is O_EXCL.
- **CR57-05, `--require-performed`: the logic is closed.**
  - A record Status that disagrees with the derived outcomes is a `status_rule` PROBLEM.
  - Duplicate calls are refused by `answers_problems` and `record_problems`.
  - `PERFORMED` requires all 16 answers to be labels.
  - A typed answer equal to a label remains the inherent limit; see IN57R2-03.
- **CR57-06, s24-s27, and CR57-07, m10-m13: closed.** I removed the four NA legs in memory, and `SELF-TEST 10/14` gave `m10..m13 FAIL armed`. So m10-m13 can go red.

**What remains is wiring, and the wiring is exactly where the round-1 fail-opens lived.** The new self-test cases s28, c16 and c17 test the helper functions (`map_guard`, `render_guard`, `performed_problems`) in isolation. They never test the call sites (`run_map`, `run_render`, `require_performed_lines`, `main`). I removed each call site's protection in memory and every self-test stayed fully green; in each case the original fail-open came back. In addition, no gate document calls `--require-performed`, so CR57-05 is closed in the tool but not in the gate.

**How this was reproduced.** Each check's source was compiled in memory with its real `__file__`, with one line changed. Write targets were pointed into the scratchpad. Script: `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/review57r2/repro_r2.py` (modes `nyq_mw`, `nyq_total`, `cp_render`, `cp_rp`, `t6`, `e3`, `na_legs`). Afterwards the repository was unchanged: porcelain 268, and `git diff --quiet HEAD -- <phase dir>` exits 0.

## Warnings

### CR57R2-01: s28 cannot go red when the MW guard is removed from `run_map`, so a regression to the CR57-03 overwrite is invisible

**File:** `57-NYQUIST-CHECK.py.txt:1071-1076` (the call site), `:1397-1400` (s28)
**Issue:** s28 calls `RULES["MW"]` directly over three `DictLoader` worlds. Nothing in `self_test` calls `run_map`, so the guard can be removed from `run_map` while every case stays green. When it is removed, the CR57-03 overwrite returns.
**Reproduction** (`repro_r2.py nyq_mw`): line 1071 was replaced with `mw = []` in memory.
- `self_test()` prints `SELF-TEST 29/29` and exits 0.
- `run_map(GitLoader(), BASE, "462e94c2b4")`, with `ROOT` pointed at a scratch tree holding a sentinel at `MAP_PATH`, prints `WROTE .../57-NYQUIST-MAP.md` and exits 0. The sentinel is overwritten (`sentinel kept? False`).
- The unmutated source gives exit 1, `NOTHING WRITTEN`, `sentinel kept? True`.

**Fix:** Add a case that drives `run_map` itself, with `ROOT` redirected to a temporary directory and the loader a `DictLoader` with `HEAD` resolvable (alias `HEAD` to the last commit). Disarm `map_guard` through the `RULES["MW"]` slot that `run_map` reads. For example:
```python
def _run_map_refuses(tmp):
    w = map_world(); w.order.append("HEAD"); w.trees["HEAD"] = w.trees[MAP_LABEL]; w.changed["HEAD"] = set()
    g = globals(); saved = g["ROOT"]; g["ROOT"] = tmp
    try:
        (tmp / MAP_PATH).parent.mkdir(parents=True, exist_ok=True); (tmp / MAP_PATH).write_bytes(b"S")
        rc = run_map(w, BASE, EV_LABEL)
        return rc == 1 and (tmp / MAP_PATH).read_bytes() == b"S"
    finally:
        g["ROOT"] = saved
```
Also open the map with `"xb"` (see IN57R2-04).

### CR57R2-02: c17 cannot go red when `render_guard` is unwired from `run_render` and `"xb"` is reverted

**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:1335`, `:1350-1351` (the call site and the open), `:1072-1080` (c17)
**Issue:** c17 tests `render_guard` as a pure function. `run_render` is never executed by the self-test, so both defences can be removed while everything stays green:
- the line `problems += render_guard(...)`
- the `"xb"` mode

**Reproduction** (`repro_r2.py cp_render`): line 1335 was deleted and `"xb"` changed to `"wb"` in memory.
- `self_test()` prints `SELF-TEST 17/17` and exits 0.
- `run_render(GitLoader(), answers_carry.json, <scratch copy of the committed record>, "2d57fe136b")` prints `WROTE` and exits 0. The copy no longer equals the committed record. This is the CR57-04 overwrite, back.
- The unmutated source gives exit 1, `NOTHING WRITTEN`, and the copy unchanged.

(With only the guard removed and `"xb"` kept, an existing file raises `FileExistsError` instead. The two defences are independent, and neither has a case.)

**Fix:** Add a case c18 that runs `run_render` over a `DictLoader` with `HEAD` aliased to a commit holding the record, writing to an existing scratch file. Assert exit 1, `NOTHING WRITTEN`, and unchanged bytes. Disarm by stubbing `render_guard`. Add a second leg with the record absent at `HEAD` and the output file present, which proves that `"xb"` refuses on its own (expect `FileExistsError`, or catch it and return 1).

### CR57R2-03: c16 cannot go red when `require_performed_lines` drops its problems or `main` loses the `--require-performed` branch

**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:858-869`, `:1391-1394` (wiring), `:1046-1069` (c16)
**Issue:** c16 exercises `performed_problems` only. The function that the mode actually prints, `require_performed_lines`, and the `main` branch are untested. If `rp` is dropped from the output, the mode prints `PROBLEMS 0` and exits 0 for a NOT PERFORMED record, which is the CR57-05 fail-open, while the self-test stays at 17/17.
**Reproduction** (`repro_r2.py cp_rp`):
- The return of `require_performed_lines` was changed in memory to `lines[:-1] + [f"STATUS {status}"] + [f"PROBLEMS {n0}"]`. Then `self_test()` prints `SELF-TEST 17/17`, exit 0. Over a zero-call record world (`_world([rec0])`), the mode's last lines are `STATUS NOT PERFORMED | PROBLEMS 0`.
- The unmutated source gives `PROBLEMS 3` for the same world.
- Renaming the `main` branch flag (`--require-performed-X`) also leaves `SELF-TEST 17/17`.

**Fix:** In c16, or in a new c19, assert `require_performed_lines(w0, BASE, rec0[0])[-1] != "PROBLEMS 0"` and `require_performed_lines(wA, BASE, recA[0])[-2:] == ["STATUS PERFORMED", "PROBLEMS 0"]`. Add a `main(["--require-performed", "--base", BASE, "--end", ...])` leg over an injected loader. This needs `main` to accept a loader parameter, or the case can patch `GitLoader` in globals.

### CR57R2-04: No gate invokes `--require-performed`, so CR57-05 is closed in the tool but not at the gate

**File:** `57-VALIDATION.md:50`; `57-06-PLAN.md:155`, `:177`; the mode is at `57-CHECKPOINT-NYQ-CHECK.py.txt:1391`
**Issue:** Round 1's fix was "use it in the phase-end and Phase 58 gates". 57-08-SUMMARY says only that the commands "should now use `--require-performed`". Every command recorded for the checkpoint gate still runs the default mode (`-> PROBLEMS 0`), and that mode exits 0 for a NOT PERFORMED record, as round 1 showed (R4). Under CLAUDE.md § Threat models, a mitigation must name the executable check that enforces it. The check now exists, but nothing names or runs it.
**Reproduction:** `grep -rln "require-performed" .planning/` lists only `57-08-PLAN.md`, `57-08-SUMMARY.md`, `57-CHECKPOINT-NYQ-CHECK.py.txt` and `57-REVIEW.md`. `57-VALIDATION.md:50` names `57-CHECKPOINT-NYQ-CHECK.py.txt -> PROBLEMS 0`, and `57-06-PLAN.md:177` runs the default mode (`CP_EXIT`).
**Fix:** Change the SC3 row of `57-VALIDATION.md` to `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d481... --end HEAD -> STATUS PERFORMED, PROBLEMS 0`. Name the same command in the Phase 57 verification and in the Phase 58 audit gate. Edit the planning documents line-neutrally (MEMORY: plan tasks pin RESEARCH line numbers).

## Info

### IN57R2-01: The NYQUIST self-test total is not pinned; deleting s24-s28 still exits 0
**File:** `57-NYQUIST-CHECK.py.txt:1404-1410`. `self_test` prints `SELF-TEST {ok}/{len(results)}` and exits 0 whenever all registered cases pass. With the s24-s28 block unregistered in memory (`repro_r2.py nyq_total`), it prints `SELF-TEST 24/24`, exit 0. NA now pins `SELF_TEST_TOTAL = 14`, and CP pins `total = 17`; NYQUIST alone does not. A gate that only checks the exit code would miss a dropped case. Pin `SELF_TEST_TOTAL = 29` and compare it.

### IN57R2-02: T6 does not reconcile `deselected` or `warning(s)`, and accepts both `warning` and `warnings` in one line
**File:** `57-NYQUIST-CHECK.py.txt:661-662`, `:697-702`. `N passed, 3 deselected`, `N passed, 2 warnings` and `N passed, 1 warning, 1 warnings` all give no T6 (`repro_r2.py t6`). This is harmless for verdicts, because a deselected node has no PASSED line and falls to "not run", so its row turns GAP and TOT fires. Consider refusing `deselected` outright in a node-ID run.

### IN57R2-03: `--require-performed` counts a typed answer equal to an option label as a ruling
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:571-575`, `:837-855`. This is carried from IN57-07. A record whose selections are typed text identical to `Accept as ruled residual` reads `PERFORMED`, `TYPED 0`. The free-text notes are also never read, so a notes field carrying a qualification ("only for part X") does not reduce the ruling. Every notes field in the committed record reads `none`, so this does not bite at HEAD. Record it as a known limit of the AskUserQuestion result shape.

### IN57R2-04: `run_map` still writes with `write_bytes`, not an exclusive create
**File:** `57-NYQUIST-CHECK.py.txt:1082`. MW checks `exists()` and then writes non-exclusively, which leaves a check-then-write window. CP now opens with `"xb"`; the map writer should match: `with open(ROOT / MAP_PATH, "xb") as fh: fh.write(data)`.

### IN57R2-05: NA B1 still has untested pinned entries, and E1's UTF-8 leg has no mutant
**File:** `57-NA-CHECK.py.txt:59-68`, `:205-208`. m10 mutates only line 301. The pinned lines 289, 293, 303, 433, 445, 449 and 461 (the R54_01 and R54_02 `Ratify` lines among them) can be deleted from `PINNED` with `14/14` intact, because no mutant touches them. This was established by reading: the mutants touch only index 300. `E1 ... is not UTF-8` has no mutant either; m9 covers only the CR leg.

### IN57R2-06: `--require-performed` is missing from the usage string
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:1403-1405`. The plan chose to leave the usage string unchanged. An operator who mistypes the flag gets a usage line that does not name the mode.

### IN57R2-07: `--map` and `--render` are now permanently refused in this tree
**File:** `57-NYQUIST-CHECK.py.txt:1071`; `57-CHECKPOINT-NYQ-CHECK.py.txt:1335`. Both guards read `HEAD`, where the map and the record are committed. This is intended, but any legitimate regeneration (for example after a superseding run) now needs a code edit. That consequence is not stated in either docstring.

### IN57R2-08: Prior Info items IN57-01..09 are unchanged
These are outside the gap plans' scope, as 57-07 and 57-08 state. Not re-reproduced.

---

_Reviewed: 2026-11-19_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
