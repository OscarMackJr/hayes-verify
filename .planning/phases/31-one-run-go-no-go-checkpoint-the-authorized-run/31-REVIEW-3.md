---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-10-01T03:30:00Z
depth: deep
round: 3 (confirmation review of the 31-REVIEW-2.md fix round)
head: eae3acb0f9
scope: "git diff 1da8877ca8 HEAD -- src tests (round-2 fix commits ac3d6bbcc1..b5c35eb7f9), plus 31-REVIEW-2.md, 31-REVIEW-FIX-2.md and 31-GO-NO-GO-PACKET.md § Command and § STARTED"
finding_prefix: P31R3-
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1b_run.py
  - tests/test_demo1b_run.py
  - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md
findings:
  critical: 0
  warning: 1
  info: 4
  total: 5
status: issues_found
---

# Phase 31: Code Review Report, Round 3 (confirmation)

**Reviewed:** 2026-10-01T03:30:00Z
**Depth:** deep. Called code was read for every path that the round-2 changes touch:
`run_live_assessment` up to its first fetch, `_run_root_is_available`, `RetainingFetch`,
`write_live_package`/`_confined_target`, `demo1a_git_reader._run_git`/`resolve_head_commit`, the
Phase 21 and Phase 23 profile gates, and `read_repository`.
**Files Reviewed:** 3
**Status:** issues_found

This file replaces neither `31-REVIEW.md` nor `31-REVIEW-2.md`. Round-2 IDs (`P31R2-`) appear only
in their verdicts. New findings use the `P31R3-` prefix.

## Summary

No Critical. The round-2 fixes do what they claim on every path I could exercise:

- **The scratch pre-check never touches the real run directory or `evidence/`.** Mutants N01, N06
  and N07 are killed: one uses the real root, one writes the marker into the real directory, one
  never removes the scratch.
- **The pre-check cannot leave the record written.** `pre_request_refusal` never references the
  record. Any exception it raises, including from the temporary directory, propagates out of
  `main` before `consume_before_any_request`. Probe Q4 confirms this.
- **No refusal after the record goes beyond the disclosed twice-run window.**
- **The exit-25 detail cannot carry the token.** N11, N12, N13, N14 and N17 are all killed.

One defect remains, a partial closure:

- **P31R2-WR-02 is still half-fixed.** A git read that *times out* raises
  `subprocess.TimeoutExpired`. That is not a `RuntimeError`, `OSError` or `ValueError`, so it
  still escapes `main` as a traceback with empty stdout (probes Q1 and Q2).
- **R14 is therefore not equivalent.** It turns that same timeout into exit 25 (probe Q3). The fix
  report says R14 is equivalent; that is refuted.
- **R15 and M45 are confirmed equivalent.**

The packet additions are accurate apart from three small misstatements (IN-02 and IN-03). The
packet still expresses no preference between the two started points.

Safety: after every probe and mutant, the real record, both real markers and `evidence/demo1a_runs`
were absent. The only porcelain change is this file (265 → 266). The module was never run as a
command, and `main` was called only under `redirected_run_paths`. One process ran at a time, with
no `--basetemp` argument. Two batches of stray `demo1b-pre-check-*` directories were left in
`%TEMP%` by my own probe Q7 (first version) and by mutant N07. All of them were identified by
timestamp and removed; the count is now 0.

## Round-2 verdicts

| Round-2 ID | Verdict | Basis |
|---|---|---|
| P31R2-CR-01 twice-run checks at "Before any request" | **CLOSED (disclosure)** | Accurate and complete in substance: `main`'s docstring (`demo1b_run.py:571-581`), the step-7 comment (`:633-638`), packet line 118, line 153 and the § STARTED "Before any request" bullet all state the second execution, that it comes after the record, and that the authorization is consumed with zero requests. `test_a_check_failing_only_in_the_run_consumes_with_no_request` pins it. Two small inaccuracies are in P31R3-IN-02. |
| P31R2-WR-01 package-writing pre-check refusal | **CLOSED** | The scratch root is used (N01 killed). A real run directory that appears after step 3 is refused with exit 8 and left untouched (N02, N06 and N16 killed). A pre-check refusal reports `package: none` (N05 and N15 killed). The scratch root is removed (N07 killed). The "At first request" residual is disclosed in packet step 7, the exit-24 row and § STARTED. Residuals are in P31R3-IN-01 and IN-04. |
| P31R2-WR-02 `GitReadError` on the profile route | **PARTIAL** | `GitReadError` is classified (N08 killed). A git timeout is not: P31R3-WR-01. |
| P31R2-WR-03 marker and record re-check at both consumption points | **CLOSED** | The new test plants each of the three files after step 1, at both points. R09 and R10 are killed (`fix31b/mut/mutant_results.txt`). The test body was read; the mutants were not re-run here. |
| P31R2-WR-04 pre-check catches only its own stop | **CLOSED** | R06 is killed by `test_an_interrupt_during_the_pre_check_propagates_with_no_record` (fixer's run). |
| P31R2-IN-01 exit-25 detail | **CLOSED** | Every `RunInputRefusedError` detail is pinned by AST to a constant, a `type(x).__name__` or the profile handler's f-string. `ProfileApprovalRefusedError.code` is always a module constant (the gate's `REFUSAL_CODES`/`_APPROVAL_CHECKS`). `build_run_inputs` never receives the token, and `_refused` prints only the code and the detail. On stderr, a propagating traceback carries no locals and no message built from the token. N11, N12, N13, N14 and N17 are killed. |
| P31R2-IN-02 record-line symlink branch | **CLOSED** | R17 is killed (fixer's run). |
| P31R2-IN-03 exit 6 in the list | **CLOSED** | Packet lines 126 and 153 now say "6, 7, 8, 10, 12 or 14". |
| P31R2-IN-04 non-refusal exception at "At first request" | **CLOSED (disclosure)** | This is accurate: the first fetch happens inside `require_resolved_live_target`, `read_repository` does not catch the exception, and the run's `except Exception` (`demo1b_evidence_acquisition.py:1064`) gives exit 14 with a package. One clause is wrong: P31R3-IN-03. |

## Attention points: answers

**1. The scratch-run-root pre-check (WR-01).**
- *Creation.* `TemporaryDirectory()` resolves through `tempfile.gettempdir()`, which uses
  TMPDIR, TEMP or TMP, then the platform directories, and finally the current working directory.
  If creating the directory or writing the marker raises, the exception escapes `main` unclassified,
  before the record (probe Q4: `PermissionError`, stdout `''`, no record, no request, no run
  directory). This fails closed. See P31R3-IN-01.
- *Cleanup.* `ignore_cleanup_errors=True` behaves as documented. With a file held open in the
  scratch root (probe Q7), the pre-check's `None` stands and the scratch directory is left behind
  in `%TEMP%`. Nothing token-bearing can be in it: no request was made. Whether that clause is
  needed is untested (N04 survives, P31R3-IN-04).
- *The "make the scratch root non-empty" logic.* It is correct, and stricter than the run's own
  check. An *empty* real run directory that appears after step 3 is now refused with 8; under the
  round-2 code the run would have proceeded into it. The packet states this change. The
  `is_symlink()` half of the condition is untested (N03 survives). With a dangling symlink in place,
  the pre-check would pass, the record would be written, and the run's `_confined_target` would
  refuse retention only after request 1. Step 3 already refuses a symlink, so this is only a
  TOCTOU gap.
- *Writes into the real run directory or `evidence/`.* None (N01 and N06 killed). The only way to
  reach the repository is through the environment-controlled temp location (P31R3-IN-01).
- *A record left written, or a refusal after the record beyond the disclosed window.* No. The
  pre-check's checks and the run's own checks differ only in `run_root`. At the pre-GET stage the
  run uses `run_root` only for `_run_root_is_available`, and `RetainingFetch.__init__` does no I/O.
  The real directory's availability is first tested by the run after the record. That falls inside
  the disclosed "something changed between the two" window.
- *Exit codes.* No pre-check refusal's exit code depends on the root. The only `run_root`-dependent
  refusal before the first GET is `RUN_ROOT_NOT_EMPTY` (8). A package-write failure in the scratch
  root is reported beside the stage's code, never instead of it. The one change from round 2 is the
  empty-directory case above, and the packet documents it at step 7.

**2. `except RuntimeError` on the profile route (WR-02).**
- *Scope.* It covers only the `try` in `build_run_inputs` (step 6), which is entirely before the
  record. So it cannot mask anything after the record.
- *What it also catches.* `RecursionError`, `NotImplementedError` and the `RuntimeError`
  subclasses of other modules. These are now visible as `detail: <TypeName>`, so they are not
  silent.
- *Too narrow, not too wide.* `_run_git` calls `subprocess.run(..., timeout=30)`
  (`demo1a_git_reader.py:275-290`). The resulting `TimeoutExpired` is a `SubprocessError`, which is
  outside all three caught families (P31R3-WR-01).

**3. The exit-25 detail (IN-01).** The token cannot reach stdout or stderr through this path:
- the detail's sources are closed: an AST-pinned constant, a type name, or a constant gate code;
- `exc.code` and `exc.detail` are the only exception attributes printed;
- the chained `__cause__` is never printed, because `main` returns instead of re-raising.

The `token not in exc.detail` backstop is sound for a non-empty `str` token, which step 4 has
already guaranteed.

## Warnings

### P31R3-WR-01: A git read that times out on the step-6 profile route still escapes `main` as a traceback (P31R2-WR-02 is partial; R14 is not equivalent)

**File:** `src/hayes_verify/demo1b_run.py:416-424, 430-451`;
`src/hayes_verify/demo1a_git_reader.py:275-290`

**Issue:** `build_run_inputs`' docstring now says that "a failed git read anywhere on the profile
route" is `RunInputRefusedError`. Every git call on that route goes through `_run_git`:
- the HEAD read;
- `ruling_commit_is_recorded`'s merge-base;
- `blob_at_commit`;
- `read_blob_bytes`.

`_run_git` passes `timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS` (30), so a slow or hung git raises
`subprocess.TimeoutExpired`. That type is neither `RuntimeError`, `OSError` nor `ValueError`, and
nothing between `_run_git` and `main` catches it.

What the probes showed (`scratchpad/review31c/test_r3_probe.py`):
- **Q1** (HEAD read times out) and **Q2** (`read_blob_bytes` times out), at both started points:
  `main` raised `TimeoutExpired`, stdout was `''`, and there was no record and no request.

This fails closed, because it happens before the record. But it is the same "traceback instead of
exit 25" defect that P31-WR-02 and P31R2-WR-02 reported. A git timeout is a realistic transient
failure on a Windows workstation (antivirus or lock contention), which is more likely than the
`GitReadError` that was fixed.

The same gap is why R14 survives, and why the fix report's claim that it is "equivalent, as the
reviewer found" is wrong:
- **Q3** applied R14's `_head_commit` (`except Exception`) to the same timeout and got exit 25 with
  `detail: TimeoutExpired`.
- The behaviour is observable, and no test distinguishes it.
- N10 (`build_run_inputs`' `except RuntimeError` widened to `except Exception`) survives for the
  same reason.

**Fix:** Close the class at step 6. This runs before any record, needs no import, and the
re-raise above it keeps `RunInputRefusedError` unchanged:
```python
    except RuntimeError as exc:
        raise RunInputRefusedError(type(exc).__name__) from exc
    except Exception as exc:  # noqa: BLE001 -- step 6 precedes any record; e.g. subprocess.TimeoutExpired
        raise RunInputRefusedError(type(exc).__name__) from exc
```
Then:
- Add a parametrized test that makes `git_reader.resolve_head_commit` and
  `profile_gate.reader.read_blob_bytes` raise `subprocess.TimeoutExpired`, at both points. Expect
  exit 25, `detail: TimeoutExpired`, no record and no request. This kills R14 and N10, or makes them
  equivalent.
- Reword the docstring so it claims only what the test proves.
- If the import row matters, `except subprocess.SubprocessError` is narrower but widens the row.

## Info

### P31R3-IN-01: The scratch root's location and creation are environment-dependent, and a creation failure is unclassified

**File:** `src/hayes_verify/demo1b_run.py:499-505`; packet line 126 ("a fresh directory under the
system temporary directory that is removed afterwards")

**Issue:** There are three gaps between what the packet says and what the code does:

- **Location.** `TemporaryDirectory()` follows `tempfile.gettempdir()`: TMPDIR, then TEMP, then
  TMP, then the platform directories, then the cwd as a last resort. When the developer starts the
  command from the repository root, that last resort is the repository root. Probe Q5 pointed
  `tempfile.tempdir` elsewhere, and the scratch root (and its exit-7 refusal package) followed it.
  So "under the system temporary directory" holds only for a normal environment.
- **Creation failure.** A failure to create the directory or write the marker raises out of `main`
  with no `exit_code:` line (Q4). It fails closed and nothing is consumed, but the packet's exit
  list does not account for it.
- **Cleanup.** "Removed afterwards" is best effort. With `ignore_cleanup_errors=True`, a locked file
  leaves the directory behind (Q7).

**Fix:** Do one of the following:

- **Pin the scratch location.** Pass an explicit `dir=` outside the repository and outside
  `evidence/`, and classify a creation failure. For example, wrap the `with` in
  `except OSError: raise RunInputRefusedError(...)` from `main`'s step 7, or give it its own
  pre-record exit.
- **Narrow the packet's wording instead.** For example: "under the directory `tempfile` resolves
  (TMPDIR/TEMP/TMP), removed afterwards on a best-effort basis; if it cannot be made, the command
  stops with a traceback before any record".

### P31R3-IN-02: The packet's twice-run paragraph names an impossible cause and an outdated window

**File:** packet line 118

**Issue:**
- **"the profile changing" is not a possible cause.** The profile is loaded once, at step 6
  (`build_run_inputs` → `load_approved_profile`). That one in-memory dict is passed to both
  executions. The round-2 probe P1 showed that the pre-check does not mutate it. The gates read
  only immutable git objects and reachability from HEAD, so an on-disk profile edit between step 7
  and step 8 cannot make the second execution refuse. The valid examples are HEAD moving (the cited
  commit becoming unreachable), `../ems` changing, and transient git or filesystem failures.
- **The window is outdated.** "3.8 s and 5.1 s" was measured on the pre-WR-01 code. On HEAD, the
  pre-check measured 4.29 s and 6.01 s (probe Q6), now including the temporary-directory work.

**Fix:** Drop "or the profile changing". Then either cite the figures as approximate, "about 4-6 s
measured", or add the HEAD measurement.

### P31R3-IN-03: Packet step 5 says "every later start is refused with exit 24" even when the record exists

**File:** packet line 124

**Issue:** The IN-04 disclosure says that a non-refusal exception during the "At first request"
record write gives exit 14 and a package, "so every later start is refused with exit 24; whether
the record exists then depends on ...". When the exception comes *after* the record write, the
record exists. Step 1 then refuses every later start with 21 (`CONSUMPTION_RECORD_ALREADY_EXISTS`)
before step 3 can refuse with 24.

**Fix:** Change the clause to: "so every later start is refused, with 21 if the record was written
and otherwise with 24 while the run directory exists".

### P31R3-IN-04: Two branches of the WR-01 pre-check are untested (N03, N04 survive)

**File:** `src/hayes_verify/demo1b_run.py:500-505`

**Issue:**
- **N03.** Dropping `or real_run_root.is_symlink()` survives the full Phase 31 test files. A
  dangling symlink at the run-directory path that appears after step 3 would then pass the
  pre-check, and retention would refuse it only after request 1.
- **N04.** `ignore_cleanup_errors=False` survives too. Nothing pins the docstring's "a cleanup
  failure is ignored, never masking the result".

Both are correct as written today.

**Fix:**
- For N03, add a case to `test_a_run_directory_appearing_after_step_3_...` in which the path is
  made to read as a dangling symlink (reuse `_reads_as_a_dangling_symlink`), expecting 8 and no
  record.
- For N04, add a pre-check test that holds a file open in the scratch root after `assess` returns,
  as probe Q7 does, and asserts the result stands. Remove the directory afterwards.

## Equivalence of R14, R15 and M45

| Mutant | Verdict | Reason |
|---|---|---|
| R14 (`_head_commit` catches `Exception`) | **NOT equivalent** | For an exception outside `RuntimeError`, `OSError` and `ValueError` from the HEAD read, such as `subprocess.TimeoutExpired`, R14 gives exit 25 and HEAD gives a traceback (Q1 vs Q3). It survives only because no test injects one (P31R3-WR-01). |
| R15 (HEAD read not wrapped) | **Equivalent** | `_head_commit()` is called only inside `build_run_inputs`' `try`. A `RuntimeError` it raises unwrapped reaches `except RuntimeError` there, and `RunInputRefusedError(type(exc).__name__)` gives the same detail from the same `exc`. `OSError` and `ValueError` take the same handler either way. Only `__cause__` differs, and it is never printed. |
| M45 (`_head_commit` catches `KeyError`) | **Equivalent** | `resolve_head_commit` never raises `KeyError`, so M45 amounts to R15. |

Corollary: `_head_commit` is now dead weight. Removing it, together with the WR-01 fix, would leave
one classification point.

## Mutant table (round 3)

Harness: `scratchpad/review31c/` (`make_mutants.py`, `mutplugin.py` copied from review31b,
`run_targeted.sh`, `run_mutants.sh`). It execs the module in memory under the real `__file__`, so
the tracked source is never written. All runs used `-x -p tests.aa4_suite_netblock`, one process at
a time.

- **First pass.** Each mutant ran against `tests/test_demo1b_run.py -k "pre_check or pre_request or
  run_input or input_refusal or profile_blob or head_read or failing_only or execute_twice or
  appearing or interrupt or prints_exactly or changed_target_contract or present_run_directory or
  build_run_inputs or detail"` (45 of 116 tests).
- **Survivor re-run.** N03, N04 and N10 were re-run against the full
  `tests/test_demo1b_consumption_record.py` plus `tests/test_demo1b_run.py`.
- **Not re-run here.** R14, R15 and M45 were not re-run on the full files: the fixer's full-file
  run already has them surviving.

| ID | Mutation | Result | First killing test |
|---|---|---|---|
| N01 | pre-check uses the real `run_root` | KILLED | `test_a_pre_check_refusal_leaves_the_run_directory_absent_and_the_next_start_runs` |
| N02 | no marker when the real run directory appears | KILLED | `test_a_failing_pre_request_check_...[run-root-not-empty-before-any-request]` |
| N03 | marker condition drops `is_symlink()` | **SURVIVED** | (P31R3-IN-04) |
| N04 | `ignore_cleanup_errors=False` | **SURVIVED** | (P31R3-IN-04) |
| N05 | `refused_in_pre_check = False` | KILLED | `test_a_pre_check_refusal_leaves_...` |
| N06 | marker written into the real run directory | KILLED | `test_a_failing_pre_request_check_...[run-root-not-empty-before-any-request]` |
| N07 | scratch never removed (`delete=False`) | KILLED | `test_a_pre_check_refusal_leaves_...` |
| N08 | WR-02 `except RuntimeError` → `KeyError` | KILLED | `test_a_failed_profile_blob_read_is_refused_...[before-any-request]` |
| N09 | `except RunInputRefusedError: raise` removed | KILLED | `test_the_input_refusal_prints_its_detail_and_never_the_token[contract-bytes]` |
| N10 | WR-02 `except RuntimeError` → `except Exception` | **SURVIVED** (behaviour-distinguishable) | (P31R3-WR-01) |
| N11 | detail never printed | KILLED | `test_the_input_refusal_prints_...[contract-bytes]` |
| N12 | token filter removed | KILLED | `test_an_input_refusal_detail_carrying_the_token_is_not_printed` |
| N13 | detail line after the exit line | KILLED | `test_the_input_refusal_prints_...[contract-bytes]` |
| N14 | profile detail carries `str(exc)` | KILLED | `test_the_input_refusal_prints_...[profile-refused]` |
| N15 | `written` ignores the pre-check flag | KILLED | `test_a_pre_check_refusal_leaves_...` |
| N16 | marker always written | KILLED | `test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path` |
| N17 | token filter inverted | KILLED | `test_the_input_refusal_prints_...[contract-bytes]` |
| R14 | `_head_commit` catches `Exception` | **SURVIVED** (not equivalent) | (P31R3-WR-01) |
| R15 | HEAD read not wrapped | SURVIVED (equivalent) | n/a |
| M45 | `_head_commit` catches `KeyError` | SURVIVED (equivalent) | n/a |

The result is 14 killed and 6 survived. Two of the survivors are equivalent (R15, M45). Two point
at the one Warning (R14, N10), and two at an Info (N03, N04).

## Probes (scratchpad/review31c/test_r3_probe.py)

| Probe | What it established |
|---|---|
| Q1 | A `TimeoutExpired` from the step-6 HEAD read escapes `main` at both points: stdout `''`, no record, no request. |
| Q2 | The same for a `TimeoutExpired` from the profile gate's `read_blob_bytes`, at both points. |
| Q3 | R14's `_head_commit` turns the same timeout into exit 25 with `detail: TimeoutExpired`, so R14 is not equivalent. |
| Q4 | A `mkdtemp` `PermissionError` at point A escapes `main`: stdout `''`, no record, no request, no run directory. |
| Q5 | The scratch root follows `tempfile.tempdir`, and is removed after an exit-7 refusal. |
| Q6 | The pre-check took 4.288 s and 6.007 s on HEAD. |
| Q7 | A file held open in the scratch root: the pre-check's `None` stands and the directory is left in `%TEMP%`. The probe then removed it. |

---

_Reviewed: 2026-10-01T03:30:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 3_
_Depth: deep_
