---
phase: 85-suite-precheck-code-fixes
reviewed: 2026-12-13T14:34:57Z
depth: standard
files_reviewed: 6
files_reviewed_list:
  - scripts/suite_precheck.py
  - tests/test_suite_precheck_scripts.py
  - scripts/demo5_real_render.py
  - tests/test_demo5_real_render_driver.py
  - tests/test_demo5_read_model.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 0
  info: 6
  total: 6
status: issues_found
---

# Phase 85: Gap-Closure Code Review Report (85-09, 85-10)

**Reviewed:** 2026-12-13T14:34:57Z
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

Scope is the diff `965e08731c..HEAD` (HEAD 6fa6906005) over the six files the orchestrator named. No git-log
fallback was used. R85-E3 and the disclosed picks are not re-litigated: head keeps print-then-compare order, a
non-zero `git status` fails before any `CHECK porcelain` line, WR-03 uses stage `resolve` with code 7, and the
`chdir|^cd ` grep is a plan defect. CR85-IN-03..08 are not re-raised. IN-04 below extends the IN-03 pattern into
new code and is reported only for that new row.

**Each fix against its finding's failure scenario:**

- **CR85-WR-01 is closed.** `scripts/suite_precheck.py:122-127` now fails porcelain on a non-zero `git status`
  return code before it counts lines. The `porcelain=(128, "")` / N0 0 leg ends `PRECHECK_FAIL porcelain`, and
  `git diff` is never called.
- **CR85-WR-02 is closed.** `FROZEN_SHA.fullmatch` refuses `""`, short, uppercase, non-hex, 41-char and 39-char
  shas with exit 2 before any command runs, and `head_code != 0` fails head (`:91-109`). `fullmatch` has no
  trailing-newline quirk.
- **CR85-WR-03 is closed.** The output-dir probe is wrapped (`scripts/demo5_real_render.py:554-557`). The review's
  own scenario, `C:/System Volume Information`, now returns `7` with `['error resolve: PermissionError']` and
  prints no path (`r2.py`). The `try` covers only `exists()`, `is_dir()` and `iterdir()`. It swallows nothing
  past the probe, and the `occupied` refusal (5) is unchanged.
- **CR85-WR-04 is closed.** `EXPECTED_MISSING_KEY_DETAIL` matches the five literals at
  `src/hayes_verify/demo5_read_model.py:198-206`. The equality assertion is the only one added.
- **CR85-IN-01 is closed for its stated case.** A missing git (`OSError`) fails head, porcelain or diff. IN-01
  below covers a second traceback path the fix does not reach.
- **CR85-IN-02 is closed for its stated case.** `\u00b2` and `\u0663` are now usage errors. IN-02 below covers
  one residual input that still escapes.

**Do the tests fail on their defects, and are the disarms real?**

- **Precheck.** `porcelain-rc`, `head-rc`, `frozen-usage` and `n0-ascii` each neutralise one input and call the
  real `main`. Each is a genuine disarm, confirmed by the 85-09 disarm transcript and by reading the stand-ins.
  `git-missing` is the exception: its disarm replaces the whole `main` (IN-04).
- **Driver.** The behaviour leg was RED as `'PermissionError' == 7` against the unguarded probe. Its
  `Path.iterdir` stand-in fires only for `out`. `_outcome` cannot raise, so `monkeypatch.undo()` always runs, and
  fixture teardown is a second backstop. The patch does not leak, and `driver_case` is built from
  `tmp_path_factory`, so the early `undo()` takes nothing from it.
- **Read model.** The merged-check mutant goes through the module-global `_records_shape_problem`. It survived
  all five plants before the assertion and survives only the control plant after it, so it is a real disarm of
  the new assertion. `_missing_key_plant` deep-copies, so the ten direct calls on the shared `plain` do not
  accumulate state.

**Regressions.** None functional. The order of CHECK lines and the exit codes (0 / 1 / 2) are as ruled. The
existing 13 behaviour legs and 13 load-bearing ids pass unchanged. One cosmetic byte change was made to a line
outside the fix (IN-03).

**Manifest.** 377 + 1534 + 1667 + 1498 + 1311 + 3685 = 10072 = `unsharded_collected`. All three changed test
files are shard-1 members. The gap adds 10 + 1 + 1 = 12 nodes, and 365 + 12 = 377. A pytest run over the three
files (`g-run.txt`) gave `120 passed`, which is 36 + 21 + 63, matching the 85-10 collect figures.

There is no Critical and no Warning. The six Info items are two residual traceback paths in the precheck, one
formatter regression, and three test-quality nits.

**Reproduction.** Scratch files are in `C:/temp/v72-p85/review-gaps/`: `r1.py`/`r1.txt`, `r2.py`/`r2.txt`,
`r3.txt`, and `g-run.txt` (exit 0, `120 passed in 9.25s`). The repository porcelain count was 266 after all of
them.

## Info

### CR85G-IN-01: The precheck's real `run()` turns undecodable output into `stdout=None`, which escapes as an AttributeError traceback (reproduced)

**File:** `scripts/suite_precheck.py:54-57` (and the consumers at `:106`, `:117`, `:128`)
**Issue:** `run()` uses `text=True` with no `encoding`. On this host that decodes as cp1252 (`r1.txt`:
`encoding cp1252 utf8_mode 0`). On Windows, `subprocess` decodes in a reader thread. A byte undefined in cp1252
(0x81, 0x8D, 0x8F, 0x90, 0x9D) kills that thread. The thread's traceback goes to stderr, and `run()` returns
`(0, None)`. `r1.txt` shows exactly this: `RUN (0, None)`, preceded by the thread's `UnicodeDecodeError`. `main`
then calls `None.strip()` / `None.splitlines()`, and `r2.txt` shows `NONE-STDOUT head ESCAPED AttributeError` and
`NONE-STDOUT porcelain ESCAPED AttributeError`.

The realistic trigger is `ps -W` listing a process whose Windows path holds a character such as `Á`, `Í` or `Ð`,
or one of many CJK characters, in UTF-8. Another trigger is `git status --porcelain` under `core.quotePath=false`.
The failure is closed (non-zero exit), but it ends without a `PRECHECK_FAIL <what>` line. That is the same
contract IN-01 was fixed to keep, and the new docstring (`:20-21`) implies every git failure now fails its own
check.
**Fix:** Decode deterministically and treat a missing stdout as a failure:
```python
done = subprocess.run(list(argv), cwd=REPO_ROOT, capture_output=True, check=False)
return done.returncode, done.stdout.decode("utf-8", errors="replace")
```
Alternatively, keep `text=True`, add `encoding="utf-8", errors="replace"`, and have `main` fail the check when
the text is not a `str`.

### CR85G-IN-02: An N0 of 4301 or more ASCII digits passes the new usage regex and then escapes from `int()` (reproduced)

**File:** `scripts/suite_precheck.py:51, 98`
**Issue:** `ASCII_DIGITS = re.compile(r"[0-9]+")` has no length bound. Python 3.12's `int()` refuses strings
longer than `sys.get_int_max_str_digits()` (4300). `r3.txt`: `main(["a"*40, "1"*4301])` gave `ESCAPED ValueError:
Exceeds the limit (4300 digits)` and printed nothing. This is the IN-02 class ("the guard accepts what `int()`
rejects") with a different input. It is not reachable from any realistic invocation, so it is Info.
**Fix:** `ASCII_DIGITS = re.compile(r"[0-9]{1,9}")`. Add `"1" * 4301` to `_check_n0_ascii`'s list.

### CR85G-IN-03: The 85-09 fix commit dropped a space on a line it did not need to touch; `ruff format --check` now flags the file

**File:** `scripts/suite_precheck.py:128`
**Issue:** `porcelain = len(...)` became `porcelain =len(...)` in 28dfcb427b. `git show 28dfcb427b` shows the
line removed and re-added with only the space lost. `ruff check` stays clean because E225 is not selected (the
config is `extend-select = ["E501"]`), which is why the summary's `All checks passed!` did not catch it. The
read-only `ruff format --check --diff scripts/suite_precheck.py` reports `1 file would be reformatted` with
exactly this hunk. The 85-09 summary calls the change additive, but this byte is a non-additive edit to a
pre-existing line.
**Fix:** Restore `porcelain = len([line for line in porcelain_text.splitlines() if line.strip()])`.

### CR85G-IN-04: The `git-missing` load-bearing row disarms the whole `main`, and its `traced` condition can never fire

**File:** `tests/test_suite_precheck_scripts.py:397-404, 459`
**Issue:** There are two problems.
1. The other four gap rows neutralise one input and call the real `main`. `git-missing` uses `_main_always_ok`
   (`r1.txt`: `GAP-ROW git-missing _main_always_ok`), the stand-in CR85-IN-03 criticised, so the row proves only
   that the checker is not vacuous. 85-09-SUMMARY's pattern line ("disarmed stand-ins neutralise one input ...
   and call the real main") is therefore inaccurate for this row.
2. `traced = "Traceback" in "\n".join(lines) + err` is vacuous. `_guarded` catches the exception without
   printing it, so neither `lines` nor `err` can ever contain `Traceback`. `r1.txt` shows `GUARDED
   FileNotFoundError [] ''`.

The behaviour leg is still sound, because an un-caught `OSError` arrives as `code == "FileNotFoundError" != 1`.
The defect is only that the test states two guarantees it does not deliver.
**Fix:** Drop `traced`, or document that `code != 1` is what catches an escape. For the load-bearing row, use a
stand-in that calls the real `main` with a runner that converts the planted `OSError` into a successful answer
(`(0, FROZEN + "\n")` / `(0, " M one\n?? two\n")` / `(0, "")`), so that the row fails because that input was
neutralised.

### CR85G-IN-05: `control_raised` in the WR-04 mutant leg is named the inverse of what it holds, and its assertion duplicates the next one

**File:** `tests/test_demo5_read_model.py:1613-1624`
**Issue:** `control_raised` starts `True` and becomes `False` when the control plant *survives*, that is, when it
did not raise. `assert not control_raised` therefore asserts "the control plant survived", which the name says
the opposite of. The following `assert survived == [control_plant]` already implies it. The logic is correct, but
a maintainer who "fixes" the apparent double negative would invert the control.
**Fix:** Rename it to `control_survived = False` / `= True` on survival with `assert control_survived`, or drop it
in favour of the `survived` equality.

### CR85G-IN-06: The precheck usage line does not say why a frozen sha was refused

**File:** `scripts/suite_precheck.py:49, 96`
**Issue:** Since 85-09, an abbreviated sha (`git rev-parse --short HEAD`) or an uppercase sha gets the same bare
`usage: suite_precheck.py <frozen sha> <N0>` as a wrong argument count. Only the module docstring states the
40-lowercase-hex rule. An operator at the Phase 86 launch would be refused without being told why. The verdict
is not affected.
**Fix:** `USAGE = "usage: suite_precheck.py <40-hex frozen sha> <N0 digits>"`. That changes the pinned
`PRECHECK["USAGE"]` comparisons only through the constant, so no test text changes.

---

_Reviewed: 2026-12-13T14:34:57Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
