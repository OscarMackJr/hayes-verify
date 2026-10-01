---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-10-01T12:18:00Z
depth: deep
round: 4 (confirmation review of the 31-REVIEW-3.md fix round)
head: c5a72fa38c
scope: "git diff 006c829d96 dd23147d12 -- src tests (round-3 fix commits 394af2b161, b769940fbf, dd23147d12), plus the packet edits in 9965490609, af87e61fd2 and b769940fbf, read against 31-REVIEW-3.md and 31-REVIEW-FIX-3.md"
finding_prefix: P31R4-
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1b_run.py
  - tests/test_demo1b_run.py
  - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md
findings:
  critical: 0
  warning: 1
  info: 5
  total: 6
status: issues_found
---

# Phase 31: Code Review Report, Round 4 (confirmation)

**Reviewed:** 2026-10-01T12:18:00Z
**Depth:** deep. I read the called code on every path the round-3 changes touch:
- `run_live_assessment` up to its first fetch;
- `_run_root_is_available`;
- the Phase 21 and Phase 23 gates (`profile_consumption_refusal`, `ruling_commit_is_recorded`, `blob_at_commit`, `_ruling_record_text`, `load_approved_profile`);
- `tempfile.TemporaryDirectory._rmtree` (CPython 3.12.10);
- the repository's CI workflows.

**Files Reviewed:** 3
**Status:** issues_found

This file replaces none of `31-REVIEW.md`, `31-REVIEW-2.md` or `31-REVIEW-3.md`. Round-3 IDs
(`P31R3-`) appear only in their verdicts. New findings use the `P31R4-` prefix.

HEAD moved during the review, from `c5a72fa38c` to `01d03b403c`. The new commit is
`chore(planning): remove stale phase 15 and 19 .continue-here.md pause carriers`. It deletes two
planning files and touches nothing in scope.

The developer's "Accept 5 -> 7" ruling on the AST call-count assertion is not reopened here.

## Summary

No Critical. Every P31R3 finding is closed. The question this round was asked to settle has a
clean answer.

**The new broad `except Exception` in `build_run_inputs` (`demo1b_run.py:457-461`) is safe:**
- **It always runs before the consumption record.** `build_run_inputs` is step 6 at both started
  points.
  - At "Before any request", the record is written at step 7, after it.
  - At "At first request", the record is written only inside the first call of the wrapped
    `fetch`. `build_run_inputs` only stores that `fetch`. Nothing in the `try` (the contract load,
    `_head_commit`, `load_approved_profile`) receives or calls it.
- **It cannot swallow a stop that must propagate.** `KeyboardInterrupt` and `SystemExit` are not
  `Exception`s. Probe S1 raises each from the step-6 HEAD read at both points: it propagates out of
  `main` with empty stdout, no record and no request (4 of 4 cases). `_StoppedAtFirstFetch` and
  `_FirstRequestRefused` are `BaseException`s that are raised only after step 6.
- **It hides no refusal that had a more specific exit code.** `main` has no other handler around
  step 6. Before round 3, every exception outside the four caught families escaped as a traceback,
  with no exit code at all. The gate's own refusal (`ProfileApprovalRefusedError`, which keeps its
  code in the detail) and the `RunInputRefusedError` pass-through still sit above the new clause.
  `ProfileConsumptionPreconditionError` and `MalformedObjectNameError` are `ValueError`s, which the
  existing clause already caught.

What the clause does change is the label. A programming error inside the gate is now reported as an
input refusal (probe S2: an `AssertionError` gives exit 25 and `detail: AssertionError`). The
docstring states this; the packet does not (IN-04).

**The `except OSError` around the scratch root's constructor and the `except RunInputRefusedError`
at step 7 are correct.** Both come before the record. Ctrl-C during the pre-check still propagates,
because `test_an_interrupt_during_the_pre_check_propagates_with_no_record` stays green. The token
backstop at step 7 is tested in both directions (D10 and D11 are killed).

**One new defect, inside the round-3 fix, as expected.** The N04 test added for P31R3-IN-04 depends
on Windows file-locking semantics. It fails by construction on POSIX, and the repository's own CI
runs `pytest -q` on `ubuntu-latest`. The test file's own anti-skip gate forbids marking it skipped
(WR-01).

## Round-3 verdicts

| Round-3 ID | Verdict | Basis |
|---|---|---|
| P31R3-WR-01 git timeout on the step-6 route | **CLOSED** | `test_a_git_read_timing_out_on_the_profile_route_is_refused_as_a_run_input` covers the HEAD read and the gate's `reader.read_blob_bytes` at both points. Probe S6 confirms that the blob-read route reaches the new final clause, with `TimeoutExpired` as `__cause__`. D01 (clause removed) and D03 (detail from `str(exc)`) are killed. The safety questions are answered in § Summary. The fix report's equivalence arguments for R14 and N10 are correct; D17 (= N08) confirms N08. Residuals: IN-02, IN-03, IN-05. |
| P31R3-IN-01 scratch root location, creation and cleanup | **CLOSED** (creation by code; location, cleanup and marker write by disclosure) | An `OSError` from the constructor gives exit 25 before the record (D05, D07, D08, D09, D12 and D14 killed). The packet's new step-7 text is accurate, and both untreated residuals behave as disclosed. A marker-write failure is a traceback with stdout `''`, no record and no request (probe S3). A non-`OSError` from the constructor is also a traceback (probe S4); `mkdtemp` raises only `OSError` in practice, and the docstring claims only `OSError`. |
| P31R3-IN-02 impossible profile cause; outdated window | **CLOSED** | Verified against the code. `main` loads the profile once (`build_run_inputs` → `load_approved_profile`) and both executions receive that dict. The second execution's `require_approved_profile` reads only git objects at the cited commit, plus reachability from the new HEAD. So an on-disk profile edit cannot make it refuse, and "HEAD moving so that the profile's ruling commit is no longer reachable" can. I did not re-measure the 3.26 s and 3.44 s figures; they are labelled as the fixer's. |
| P31R3-IN-03 later start after a post-record exception | **CLOSED** | Packet line 124 now separates the two cases: 21 at step 1 if the record exists, otherwise 24 at step 3. Step 1 checks the close markers first, so after the v4.1 close either case would be 20. That is outside the sentence's window and is not a finding. |
| P31R3-IN-04 N03 and N04 untested | **CLOSED on Windows** | D15 (= N03) is killed by `test_a_run_directory_symlink_appearing_after_step_3_...`, and D16 (= N04) by `test_a_scratch_root_that_cannot_be_removed_...`. The N04 test is not portable: P31R4-WR-01. |

## Warnings

### P31R4-WR-01: The N04 test is Windows-only by construction, so it fails on the repository's own CI runner and cannot be skipped there

**File:** `tests/test_demo1b_run.py:2431-2476` (the assertion is at `:2473`, `assert left_behind == [True]`);
`.github/workflows/ci.yml:10,18`; `.github/workflows/validate.yml:14,35`; `tests/test_demo1b_run.py:950`

**Issue:** `test_a_scratch_root_that_cannot_be_removed_leaves_the_pre_check_result_standing`
relies on a file held open inside the scratch root to make `TemporaryDirectory`'s cleanup fail.
- **That only happens on Windows.** On POSIX, `shutil.rmtree` unlinks an open file and removes the
  directory without error.
- **On POSIX the test would fail.** There, `left_behind` is `[False]` and the non-vacuity assertion
  fails. The cleanup path the test exists to prove (`ignore_cleanup_errors=True`) is never
  exercised, so N04 cannot be killed there either.
- **The test's own docstring says so** ("blocks its removal on Windows").
- **Probe S5 records the dependency.** On this host (`os.name == 'nt'`), a held-open file blocks
  `rmtree`. The probe asserts `blocked == (os.name == "nt")`.

**Why it matters:**
- **CI runs on POSIX.** Both workflows run the whole suite on `ubuntu-latest` (`ci.yml`: `pytest -q`;
  `validate.yml`: `python -m pytest -q`).
- **It cannot be skipped there.** The file bans every skip form anywhere in it
  (`_BANNED_SKIP_NAMES = {"skip", "skipif", "xfail", "importorskip"}`, line 950), so
  `@pytest.mark.skipif(os.name != "nt")` is not available.
- **It is the only Windows-bound test.** No other `tests/test_demo1b_*.py` test depends on the
  platform.

Nothing runs CI in this milestone, because no push is authorized. The failure is latent, but it is
deterministic, and it lands on the first PR or push to `main`.

**Fix:** Make the cleanup failure portable instead of relying on file locking. Patch the `rmtree`
that `TemporaryDirectory._rmtree` calls so that it reports a non-`PermissionError` `OSError` through
`onexc`. `_rmtree` swallows that only when `ignore_errors` is true. Then restore the patch and
remove the directory by hand:

```python
import errno, shutil

real_rmtree = shutil.rmtree
failed: list[str] = []

def _rmtree_reporting_busy(path, *args, onexc=None, **kwargs):
    if onexc is not None and Path(path) in roots:
        failed.append(str(path))
        onexc(os.rmdir, path, OSError(errno.EBUSY, "planted"))  # raises unless ignore_errors
        return None
    return real_rmtree(path, *args, onexc=onexc, **kwargs)

monkeypatch.setattr(tempfile._shutil, "rmtree", _rmtree_reporting_busy)
```

Then:
- Keep `assert result is None` and `left_behind == [True]`, and add `failed == [str(roots[0])]`.
- Drop the held-open file.

N04 is then killed on every platform: with `ignore_cleanup_errors=False`, `onexc` re-raises
`OSError(EBUSY)` out of `pre_request_refusal`. `tempfile._shutil` is the module object `shutil`, so
patching `shutil.rmtree` works too. No new import row beyond the stdlib `errno`/`shutil`, which the
pinned test-import row must be checked for first. If that row cannot widen, reach `shutil` through
`tempfile._shutil`.

## Info

### P31R4-IN-01: The fix report's "No `demo1b-pre-check-*` entry remains in `%TEMP%`, N07 included" is false: 20 directories from N07 remain

**File:** `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW-FIX-3.md`
(§ Verification, "Safety" bullet)

**Issue:** Before running anything, I found 20 `demo1b-pre-check-*` directories in
`C:\Users\OMack\AppData\Local\Temp`.
- **They come from the fixer's N07 run.** Their mtimes run from 00:15:48 to 00:19:15 (-0400) on
  2026-10-01. That is exactly the fixer's N07 window: the N06 log closed at 00:15:42 and the N07
  log at 00:19:15 (`…/78b666b5-…/scratchpad/fix31c/`). N07 is the `delete=False` mutant.
- **Not from round 3.** The round-3 reviewer removed its own strays before 23:29.
- **What they hold.** Most are empty. One holds a `run-directory-present` marker
  (`demo1b-pre-check-b0czrqxn`). One holds a governed refusal `package.json`
  (`demo1b-pre-check-dy85d210`).
- **What they cannot hold.** No request was made under the mutants, so no token-bearing content
  can be in them.

The finding is the inaccurate safety statement in a governance record, not the clutter. My own runs
added none: the count was 20 before and 20 after.

**Fix:** Ask the human to remove them, or have the orchestrator remove exactly the 20 paths listed
by `ls -d "$TEMP"/demo1b-pre-check-*` with those mtimes. Correct the fix report's sentence in an
additive note rather than by rewriting it.

### P31R4-IN-02: The docstring's "a `BaseException` that is not an `Exception` propagates" is unpinned at step 6 (D02 survives)

**File:** `src/hayes_verify/demo1b_run.py:437-438, 457`; `tests/test_demo1b_run.py:2087-2097`

**Issue:** Mutant D02 widens the final clause to `except BaseException`. It survives the full
`test_demo1b_consumption_record.py` and `test_demo1b_run.py`. Under D02, Ctrl-C or `SystemExit`
during step 6 becomes exit 25 `detail: KeyboardInterrupt`. At HEAD it propagates (probe S1).

The existing interrupt test fires on the *second* `resolve_head_commit` call, which is the
pre-check's (`_fail_on_call(..., 2, KeyboardInterrupt())`), so step 6 is never interrupted.

The behaviour is harmless either way, because both happen before the record. But this is the exact
claim the round-3 docstring added.

**Fix:** Parametrize the interrupt test over call number 1 (step 6) and 2 (pre-check), and over both
started points for call 1. Probe S1 is the shape.

### P31R4-IN-03: The final clause's type-name derivation is pinned by one exception type (D04 survives)

**File:** `src/hayes_verify/demo1b_run.py:461`; `tests/test_demo1b_run.py:2287-2321`

**Issue:** Mutant D04 hard-codes `RunInputRefusedError("TimeoutExpired")` in the final clause. It
survives both full files, for two reasons:
- `TimeoutExpired` is the only exception that test drives through the clause;
- the AST detail test admits any string constant.

Under D04, every other `Exception` on the route would be labelled `TimeoutExpired`. Probe S2
(`AssertionError` from the gate) would print `detail: TimeoutExpired`.

**Fix:** Add a second, non-timeout type to the WR-01 test's parametrization, for example an
`AssertionError` or `TypeError` raised from `profile_gate.approved_profile_refusal`, as probe S2
does. Expect `detail: <that type's name>`.

### P31R4-IN-04: Packet row 25 and step 6 understate what exit 25 now covers

**File:** `31-GO-NO-GO-PACKET.md:125` (step 6) and `:139` (row 25)

**Issue:** Since `394af2b161`, every `Exception` raised while step 6 loads the contract or the
profile is exit 25. That includes a programming error inside the gate (`AssertionError`,
`TypeError`, `KeyError`; probe S2). The docstring says so (`demo1b_run.py:432-438`).

The packet still says "were refused or unreadable", and step 6 says only that "the pinned inputs
load". A developer seeing `exit_code: 25` with `detail: TypeError` would read it as a bad input, not
as a defect in the gate.

This fails closed and consumes nothing.

**Fix:** Append to row 25: "…or any other exception raised while they load (for example a git
read timing out, or a defect in the gate); `detail:` names its type". Optionally add the same
clause to step 6.

### P31R4-IN-05: Three handlers in the step-6 chain are now behaviourally dead and yield permanent equivalent mutants

**File:** `src/hayes_verify/demo1b_run.py:416-424` (`_head_commit`'s `except RuntimeError`),
`:449-450` (`except (OSError, ValueError)`), `:451-456` (`except RuntimeError` and its comment)

**Issue:** Each of these handlers has the body of the new final clause,
`raise RunInputRefusedError(type(exc).__name__) from exc`, and sits above it, so removing or
narrowing any of them changes no output:
- **D17 (= N08)** survives: equivalent.
- **D18** (the `(OSError, ValueError)` clause removed) is killed only by the AST call-count pin, not
  by any behaviour.
- **R14, R15 and M45** stay equivalent, as the fix report says.

The comment at `:452-455` also gives a rationale that no longer holds. "Caught by its base class,
so the pinned import row does not widen" explains a choice the final clause has made moot.

The fixer kept these clauses deliberately. The finding records the cost: three permanently
untestable handlers, and a count pin that is the only thing distinguishing one of them.

**Fix:** None required. If the chain is ever touched again, collapse it to the
`ProfileApprovalRefusedError` clause, the `RunInputRefusedError` re-raise and one `Exception`
clause, and inline `_head_commit`. The AST count changes again, which would need the developer's
ruling as `5 -> 7` did.

## Mutant table (round 4)

**Harness:** `scratchpad/review31d/` (`make_mutants.py`, `mutplugin.py` copied from `fix31c`,
`run_mutants.sh`). Each mutant is exec'd in memory under the real `__file__`, so the tracked source
was never written: its SHA-256 was `e9ece7b2…1292` before and after, and
`git diff --quiet -- src tests` gives 0.

**Runs:** one process at a time, `-x -p tests.aa4_suite_netblock`, no `--basetemp` argument.
- **Pass 1.** Every mutant ran against `tests/test_demo1b_run.py -k "timing_out or scratch_root or
  symlink_appearing or interrupt or input_refusal or run_input or pre_check or pre_request or
  every_input_refusal_detail or profile_blob or head_read or failing_only or appearing"`. That
  selects 48 of 124 tests, and the unmutated baseline is 48 passed in 50.80 s.
- **Pass 2.** The five survivors were re-run against the full `tests/test_demo1b_consumption_record.py`
  plus `tests/test_demo1b_run.py` (147 tests).

| ID | Mutation | Result | First killing test |
|---|---|---|---|
| D01 | final `except Exception` clause removed | KILLED | AST count (`test_every_input_refusal_detail_...`); the behavioural kill is the fixer's RED |
| D02 | final clause → `except BaseException` | **SURVIVED** (not equivalent) | (P31R4-IN-02) |
| D03 | final clause detail `str(exc)` | KILLED | AST shape test |
| D04 | final clause detail constant `"TimeoutExpired"` | **SURVIVED** (not equivalent) | (P31R4-IN-03) |
| D05 | pre-check `except OSError` disarmed | KILLED | AST count; the behavioural kill is the fixer's RED |
| D06 | pre-check `except OSError` → `except Exception` | **SURVIVED** (not equivalent: a non-`OSError` from the constructor gives 25 instead of a traceback, probe S4) | none; it differs only on a practically unreachable input, so no finding |
| D07 | pre-check detail `str(exc)` | KILLED | AST shape test |
| D08 | step 7 `except RunInputRefusedError` disarmed | KILLED | `test_a_scratch_root_that_cannot_be_made_is_refused_as_a_run_input` |
| D09 | step 7 handler falls through (no `return`) | KILLED | same |
| D10 | step 7 token filter removed | KILLED | `test_a_scratch_root_refusal_detail_carrying_the_token_is_not_printed` |
| D11 | step 7 token filter inverted | KILLED | `test_a_scratch_root_that_cannot_be_made_...` |
| D12 | step 7 exit code 26 instead of 25 | KILLED | same |
| D13 | step 7 `except RunInputRefusedError` → `except Exception` | KILLED (full files only) | `test_an_unexpected_exception_propagates_without_the_token` |
| D14 | step 7 detail always dropped | KILLED | `test_a_scratch_root_that_cannot_be_made_...` |
| D15 | marker condition drops `is_symlink()` (= N03) | KILLED | `test_a_run_directory_symlink_appearing_after_step_3_...` |
| D16 | `ignore_cleanup_errors=False` (= N04) | KILLED (Windows only, P31R4-WR-01) | `test_a_scratch_root_that_cannot_be_removed_...` |
| D17 | `except RuntimeError` → `except KeyError` (= N08) | SURVIVED (equivalent) | n/a |
| D18 | `except (OSError, ValueError)` clause removed | KILLED (only by the AST count; behaviourally equivalent) | AST count |

**Totals:** 18 mutants. **14 killed** and **4 survived**. Of the survivors:
- **1 is equivalent:** D17.
- **3 are not equivalent:** D02 (IN-02), D04 (IN-03) and D06 (no finding: practically
  unreachable input).

**Kill caveats:**
- **D18** is killed only by the count pin, so on behaviour it is a fourth equivalent (IN-05).
- **D01, D03, D05 and D07** stop first on the AST test under `-x`. D03 and D07 would also fail the
  exact `detail:` assertions, because `str(TimeoutExpired)` and `str(PermissionError(13,
  "planted"))` are not type names.

## Probes (`scratchpad/review31d/test_r4_probe.py`, 10 passed in 4.02 s)

| Probe | What it established |
|---|---|
| S1 (4 cases) | `KeyboardInterrupt` and `SystemExit` from the step-6 HEAD read propagate out of `main` at both points: stdout `''`, no record, no request. |
| S2 (2 cases) | An `AssertionError` from `profile_gate.approved_profile_refusal` gives exit 25 with `detail: AssertionError` at both points, with no record and no request. |
| S3 | A marker-write `PermissionError` at step 7 escapes `main`: stdout `''`, no record, no request (disclosed in the packet). |
| S4 | A non-`OSError` from `mkdtemp` escapes `main` before the record, with stdout `''`. |
| S5 | On this host (`nt`), a held-open file blocks `rmtree`. The probe asserts that this holds only on `nt`. |
| S6 | `build_run_inputs` turns the gate's blob-read `TimeoutExpired` into `RunInputRefusedError("TimeoutExpired")` with the timeout as `__cause__`. |

## Safety

- **Untouched paths.** The real consumption record, both close markers and `evidence/demo1a_runs`
  were absent before, after every mutant (the harness checks and stops) and at the end.
- **No live run.** The module was never run as a command. `main` was called only under
  `redirected_run_paths`. Network access was blocked by `tests.aa4_suite_netblock`.
- **Test runs.** One pytest process ran at a time, and none is running now. No `--basetemp`
  argument was passed.
- **Lint.** `ruff check` ran on the two in-scope files only, without `--fix`: all checks passed.
- **Tree state.** `git diff --quiet -- src tests` exits 0. Porcelain was 265 before this file and
  266 with it.
- **`%TEMP%`.** There are 20 `demo1b-pre-check-*` directories before and after. None are mine
  (IN-01).

---

_Reviewed: 2026-10-01T12:18:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 4_
_Depth: deep_
