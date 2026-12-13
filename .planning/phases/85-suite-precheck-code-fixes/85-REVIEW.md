---
phase: 85-suite-precheck-code-fixes
reviewed: 2026-12-13T02:42:11Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
  - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
  - scripts/demo5_real_render.py
  - scripts/suite_dangling_walk.py
  - scripts/suite_precheck.py
  - src/hayes_verify/demo5_read_model.py
  - tests/suite_estimates.json
  - tests/suite_shards.json
  - tests/test_demo5_read_model.py
  - tests/test_demo5_real_render_driver.py
  - tests/test_planning_record_frontmatter.py
  - tests/test_suite_precheck_scripts.py
  - tests/test_v67_consumption_record.py
findings:
  critical: 0
  warning: 4
  info: 8
  total: 12
status: issues_found
---

# Phase 85: Code Review Report

**Reviewed:** 2026-12-13T02:42:11Z
**Depth:** standard
**Files Reviewed:** 13
**Status:** issues_found

## Summary

Scope is the diff `a973cad7bf..HEAD` over the 13 files named by the orchestrator. Rulings R85-E1 (WR-02 regex on
every frontmatter line) and R85-E2 (rehearsal by outcome lines) are not re-litigated.

The new precheck's own-pid exclusion works on this host. The scratch script `C:/temp/v72-p85/review/r1.py` ran
`venv_python_count` over a live `ps -W`. The only venv line was the launcher, at WINPID == `os.getppid()`, and it was
excluded, so the count was 0. The shard manifest is consistent. The shard totals sum to 10060, which equals
`unsharded_collected`. `--collect-only` over the four shard-1 files gives 26 + 8 + 5 + 5 = 44, which matches
321 -> 365. The one v67 test matches 3684 -> 3685. The read-model shape checks run before every key read they guard.
The CR84G2-WR-01 bound instants no longer raise: `is_midnight` and `parse_instant` were reproduced at
`0001-01-01T00:00:00+05:00` and `9999-12-31T23:00:00-05:00`.

No Critical was found. The precheck ignores the git return code at two checks, and each can pass when the input is
degenerate. One driver path still escapes as a traceback. The CDFIX-02 per-plant test does not pin which detail each
plant gets.

Reproduction scripts are in `C:/temp/v72-p85/review/` (`r1.py`, `r2.py`, `r3.py`).

## Warnings

### CR85-WR-01: The porcelain check ignores `git status`'s exit code (reproduced)

**File:** `scripts/suite_precheck.py:107-111`
**Issue:** `porcelain_text = runner([...])[1]` throws away the return code. If `git status --porcelain` fails, its stdout
is empty, so the line count is 0. The check then passes whenever N0 is 0. The `head` check has the same flaw
(WR-02). Only `diff` and `ps` look at the return code.
**Failure scenario:** `r3.py` used a runner where rev-parse is good and `git status` returns `(128, "")`. Called as
`main([sha, "0"])`, it printed `CHECK porcelain 0` ... `PRECHECK_OK` and exited 0. A fatal git error (an index lock,
a corrupt index, `safe.directory` refusing the repository) is reported as a clean tree. In this worktree N0 is about
250, so the realistic exposure is a clean clone or a fixture. Even so, the gate's verdict does not depend on git
having actually answered.
**Fix:**
```python
status_code, porcelain_text = runner(["git", "status", "--porcelain"])
if status_code != 0:
    return _fail("porcelain")
```
Add a FakeRunner leg: `porcelain=(128, "")` with N0=0 must end in `PRECHECK_FAIL porcelain`.

### CR85-WR-02: The head check ignores rev-parse's exit code and accepts an empty frozen sha (reproduced)

**File:** `scripts/suite_precheck.py:84-93`
**Issue:** The argument check validates only N0. The frozen sha can be `""` or any string, and the return code of
`git rev-parse HEAD` is discarded. When rev-parse fails (not a repository, `safe.directory`, git missing from PATH but
stubbed), `head` is `""`. Then `head != frozen` is False for `frozen == ""`.
**Failure scenario:** `r1.py` ran `main(["", "0"], runner=broken)`, where both git calls return `(128, "")`. It
printed `CHECK head ` (empty) and then `PRECHECK_OK`, exit 0. Two fail-opens compose here, this one and WR-01. An
empty shell variable passed as `$FROZEN` (`suite_precheck.py "$F" 0` with `F` unset) is enough to supply the empty
sha.
**Fix:** Require `re.fullmatch(r"[0-9a-f]{40}", arguments[0])` in the usage check, which returns 2. Also fail `head` when
the rev-parse return code is non-zero. Add a FakeRunner leg for `head=(128, "")`.

### CR85-WR-03: The driver's output-dir emptiness check still escapes as a traceback (reproduced)

**File:** `scripts/demo5_real_render.py:554`
**Issue:** CDFIX-03 wrapped resolve, listing, build_inputs and the manifest. The output-dir probe
`output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir()))` runs unguarded between the two
guarded resolve calls. `iterdir()` raises `PermissionError` on a directory that exists but cannot be listed. The
traceback also prints the absolute path, which D82-02 forbids ("a hit, never a traceback").
**Failure scenario:** `r2.py` called `main(["--output-dir", "C:/System Volume Information"])` and got
`ESCAPED PermissionError [WinError 5] Access is denied: 'C:\\System Volume Information'`. No exit code was returned.
**Fix:** Wrap the probe:
```python
try:
    occupied = output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir()))
except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
    return _fail("resolve", error, 7)
if occupied:
    print("refusal: OUTPUT_DIR_NOT_EMPTY")
    return 5
```
Add a leg that patches `Path.iterdir` to raise `PermissionError(str(tmp_path))`.

### CR85-WR-04: The CDFIX-02 missing-key plants do not pin which detail each plant gets (code inspection, not reproduced as a mutant)

**File:** `tests/test_demo5_read_model.py:1766-1777` (`test_a_missing_run_record_key_refuses_with_a_code`)
**Issue:** Each of the five plants asserts three things: the code is `READ_RECORDS_UNREADABLE`, the message has the
prefix, and the detail is *some* string literal in the module source (`in _source_strings()`). No plant checks its
own detail. D85-08 says "each missing key gets its own fixed detail", but no test enforces that.
**Failure scenario:** A later edit could reorder or merge the checks, for example by folding the five `if` lines into one
`return "the terminal record lacks manifest_sha256"` for any missing key. Or the `package_controls` check could start
returning the accounting-row detail. All five legs would stay green, and the refusal would name the wrong key to an
operator.
**Fix:** Add an expected-detail map and assert equality per plant:
```python
EXPECTED_DETAIL = {
    "terminal_no_manifest_sha256": "the terminal record lacks manifest_sha256",
    "terminal_no_package_sha256": "the terminal record lacks package_sha256",
    "terminal_no_terminal_state": "the terminal record lacks terminal_state",
    "accounting_row_no_control_id": "an accounting row lacks control_id",
    "package_control_no_control_id": "a package control lacks control_id",
}
assert message[len(UNREADABLE_PREFIX):] == EXPECTED_DETAIL[plant], message
```
This is an assertion addition, not a change. Under D85-01/T-84-58, check whether it needs a ruling.

## Info

### CR85-IN-01: A missing `git` escapes the precheck as a traceback (reproduced)

**File:** `scripts/suite_precheck.py:91, 107, 113`
**Issue:** Only the `ps` call is wrapped in `except OSError`. `run()` raises `FileNotFoundError` when `git` is not on
PATH, and the head, porcelain and diff calls let it escape. `r1.py`'s `nogit` runner gave `ESCAPED2 FileNotFoundError`.
The run still fails, but it ends without a `PRECHECK_FAIL <what>` line.
**Fix:** Catch `OSError` around each runner call and `return _fail("<check>")`, or do it once inside `run()`.

### CR85-IN-02: `isdigit()` accepts digits that `int()` rejects (reproduced)

**File:** `scripts/suite_precheck.py:84-87`
**Issue:** `"\u00b2".isdigit()` is True, but `int("\u00b2")` raises `ValueError`. `r1.py` gave
`ESCAPED ValueError invalid literal for int()`.
**Fix:** Use `arguments[1].isascii() and arguments[1].isdigit()`, or `re.fullmatch(r"[0-9]+", ...)`.

### CR85-IN-03: The precheck "load-bearing" stand-ins never disarm a single guard

**File:** `tests/test_suite_precheck_scripts.py:300-324`
**Issue:** Most negative controls replace the whole `main` with `_main_always_ok`, which prints `PRECHECK_OK`. That
proves each checker is not tautological. It does not show that a given guard line (`if porcelain != expected`) is
what turns the leg red. Only `venv-own` (`_main_without_own_pids`) disarms a real input. The behaviour legs themselves
are sound, because removing a guard would turn its behaviour leg red. The negative-control table therefore adds less
than its name suggests.
**Fix:** Keep the table, or rename it to "checker is not vacuous". For per-guard proof, add in-memory variants that call
the real `main` with one input neutralised, as `venv-own` does.

### CR85-IN-04: The dangling walk descends into live junctions and swallows scandir errors (unreproduced)

**File:** `scripts/suite_dangling_walk.py:32`
**Issue:** `os.walk(top)` with the default `onerror=None` silently skips any directory it cannot list, so dangling links
under it go uncounted (fail-open). On Python 3.12 Windows, `os.walk` also follows *live* junctions (only `islink`
is tested), so a basetemp junction that points back into the repository walks and counts outside `.pytest-temp`. The
original `83-dangling.py` behaves the same way, so this is a faithful port and not a regression.
**Fix:** Pass `onerror=` to a collector and print `DANGLING ?` / exit non-zero when it fires. Prune live junctions from
`dir_names` before descending.

### CR85-IN-05: The parent-pid exclusion trusts whatever process launched the precheck (unreproduced)

**File:** `scripts/suite_precheck.py:88`
**Issue:** `os.getppid()` is always excluded. That is right for the venv launcher, which was verified live. But if the
precheck is started by another venv python, such as a pytest or a wrapper script running in the venv, that parent is
silently excluded from the count. The documented invocation is from bash through `./.venv/Scripts/python.exe`, so this
only matters if a later phase wraps it.
**Fix:** Exclude the parent only when its `ps -W` command line is the venv launcher *and* its PPID column is not
itself a venv python. Alternatively, document the bash-only invocation in the module docstring.

### CR85-IN-06: DEBT72 `judge_file(..., rev=...)` crashes when `sitting` is None and does not guard a leading `-`

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:452-454`
**Issue:** `for path in (record, sitting): rel = path.replace(...)` raises `AttributeError` if `sitting is None`. `main`
cannot reach that today, so the bug is latent. SIT84 refuses `rev.startswith("-")`, but DEBT72 does not, so the two
sibling checkers are inconsistent. Git still rejects the option-shaped argument, so this fails closed.
**Fix:** Skip `None` paths and add the same `rev.startswith("-")` refusal.

### CR85-IN-07: The broadened `CITED_TOKEN` now treats 7+ digit decimal numbers as candidate commits (unreproduced)

**File:** `tests/test_planning_record_frontmatter.py:82`
**Issue:** `[0-9a-fA-F]{7,40}` matches plain numbers of 7 or more digits, such as a byte count or a PID like `1051303`,
and 7-letter hex words such as `effaced` and `defaced`. Any of these that uniquely prefixes a commit is treated as a
citation by inst_c. The many vendored commits in this repository raise the odds. The failure mode is a spurious
"reviewed earlier than cited commit" problem, which fails closed.
**Fix:** Require at least one `a-f` letter in tokens shorter than 10 characters. Alternatively, keep 7-9 character tokens
only when they appear in backticks or in a `commit`/sha context.

### CR85-IN-08: Every dangling-link leg skips silently when the OS refuses symlinks

**File:** `tests/test_suite_precheck_scripts.py:110-121`; `tests/test_v67_consumption_record.py` (new D85-11 test)
**Issue:** `_dangling_link` calls `pytest.skip` on `OSError`. On a host without symlink privilege, the walk-planted,
walk-main and dangling legs skip, and so do their `pytest.raises(AssertionError)` controls, because `Skipped` is not an
`AssertionError`. The CDFIX-01 guard would then have no executing test, and the run would still report green.
**Fix:** Count the skips in the shard summary, or fail rather than skip when the run is the governed suite (for example,
when an env flag set by the shard driver is present).

---

_Reviewed: 2026-12-13T02:42:11Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
