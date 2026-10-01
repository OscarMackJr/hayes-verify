---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixed_at: 2026-10-01T00:00:00Z
review_path: .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW-3.md
iteration: 3
findings_in_scope: 5
fixed: 5
skipped: 0
status: all_fixed
---

# Phase 31: Code Review Fix Report, Round 3

**Fixed at:** 2026-09-30
**Source review:** `31-REVIEW-3.md` (P31R3- findings)
**Iteration:** 3 (final, narrow)

This file replaces neither `31-REVIEW-FIX.md` nor `31-REVIEW-FIX-2.md`.

**Summary:**
- Findings in scope: 5 (1 Warning, 4 Info)
- Fixed: 5
- Skipped: 0

| Finding | Commit | Files |
|---|---|---|
| P31R3-WR-01 | `394af2b161` | `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md` |
| P31R3-IN-01 | `b769940fbf` | `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md`, `31-GO-NO-GO-PACKET.md` |
| P31R3-IN-02 | `9965490609` | `31-GO-NO-GO-PACKET.md` |
| P31R3-IN-03 | `af87e61fd2` | `31-GO-NO-GO-PACKET.md` |
| P31R3-IN-04 | `dd23147d12` | `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md` |

Porcelain was 265 before the round and after every commit. This report is left uncommitted
(266 while it is).

## The one existing assertion that changed

`tests/test_demo1b_run.py::test_every_input_refusal_detail_is_a_sentence_a_type_name_or_a_code`
counts the module's `RunInputRefusedError(...)` calls before checking each one's argument. Each
of the two classification points this round was told to add is such a call, so the count could not
stay:

- before: `assert len(calls) == 5, [call.lineno for call in calls]`
- after WR-01 (`394af2b161`): `assert len(calls) == 6, ...`
- after IN-01 (`b769940fbf`): `assert len(calls) == 7, ...`

The per-call checks are unchanged, and both new calls pass them as `type(exc).__name__`. No other
existing assertion was changed or deleted. The count could have been kept only by routing the new
classifications around the name the AST test inventories, which would have hidden them from it.
This is listed here so the orchestrator can put it to the developer if the rule is to be read
strictly.

**Developer ruling (2026-10-01, at the orchestrator's own AskUserQuestion during
/gsd-resume-work).** Question, verbatim: "Round 3 changed one existing assertion.
test_every_input_refusal_detail_is_a_sentence_a_type_name_or_a_code went from `len(calls) == 5` to
`== 7`, because the two new RunInputRefusedError classification points (WR-01, IN-01) are each one
more call. The per-call checks did not change. Do you accept that change?" Options offered, in
order: "Accept 5 -> 7"; "Reject; fix another way"; "Decide later". Developer selection, verbatim:

> Accept 5 -> 7

This ruling covers only that one assertion change. It does not rule on anything else in this
report or on any Phase 31 checkpoint item.

## Fixed Issues

### P31R3-WR-01: A git read that times out on the step-6 profile route escapes `main`

**Commit:** `394af2b161`
**Applied fix:** `build_run_inputs` gains a final `except Exception` after its `RuntimeError`
clause (still before the record), raising `RunInputRefusedError(type(exc).__name__)`. No import
was added; the source needs none. The new test
`test_a_git_read_timing_out_on_the_profile_route_is_refused_as_a_run_input` (route HEAD read or
profile blob read × both started points) reaches the class as `git_reader.subprocess.TimeoutExpired`,
so the test file imports no network-capable module and its pinned import row is unchanged. It
asserts exit 25, the exact four lines with `detail: TimeoutExpired`, no record, zero requests and
no run directory. RED: the clause removed gives
`subprocess.TimeoutExpired: Command '['git']' timed out after 30 seconds` raised out of `main`
(4 failed).

**R14 and N10 are now equivalent:**

- **N10** (`build_run_inputs`' `except RuntimeError` widened to `except Exception`). The
  `RuntimeError` clause and the new final `Exception` clause have the same body,
  `raise RunInputRefusedError(type(exc).__name__) from exc`. Widening the first clause only makes
  the second unreachable. Every exception reaches the same body with the same `exc`, and
  `RunInputRefusedError` is still re-raised by the clause above both. The output is identical.
- **R14** (`_head_commit` catches `Exception`). Under R14 a non-`RuntimeError` from
  `resolve_head_commit`, such as `TimeoutExpired`, becomes `RunInputRefusedError("TimeoutExpired")`
  inside `_head_commit`, and `build_run_inputs` re-raises it unchanged. At HEAD it escapes
  `_head_commit` and the new final clause produces `RunInputRefusedError("TimeoutExpired")` from
  the same `exc`. The only difference is `__cause__`, which is never printed, because `main`
  returns. The one handler that could distinguish them, the `ProfileApprovalRefusedError` clause,
  cannot fire: `resolve_head_commit` lives in `demo1a_git_reader`, which never raises the gate's
  exception. R14 was not equivalent in round 3 only because no final clause existed.

The new test kills neither, by construction. The table below records them as SURVIVED
(equivalent).

**Docstring, before:** "A refused or unreadable contract or profile, including a failed git read
anywhere on the profile route (P31R2-WR-02), is `RunInputRefusedError`."

**Docstring, after:** "Every `Exception` raised while the contract or the profile loads is
`RunInputRefusedError`, naming the exception's type and never its message: the gate's refusal
(with its refusal code), an `OSError` or `ValueError`, a `RuntimeError` such as
`demo1a_git_reader.GitReadError` (P31R2-WR-02), and any other `Exception`, such as the
`subprocess.TimeoutExpired` of a git read that times out (P31R3-WR-01). A `RunInputRefusedError`
passes through unchanged. A `BaseException` that is not an `Exception` (for example
`KeyboardInterrupt`) propagates."

### P31R3-IN-01: The scratch root's location, creation and cleanup

**Commit:** `b769940fbf`
**Applied fix:**

- `pre_request_refusal` constructs its `TemporaryDirectory` in its own `try`. The constructor
  is what calls `mkdtemp`, and an `OSError` there is `RunInputRefusedError(type(exc).__name__)`.
- `main`'s step 7 catches that error and returns exit 25 (`RUN_INPUT_REFUSED`) with the detail,
  before any record. The detail is dropped if it holds the token, as at step 6.
- No new exit code or constant was added.

The tests:

- `test_a_scratch_root_that_cannot_be_made_is_refused_as_a_run_input` makes `tempfile.mkdtemp`
  raise `PermissionError` and expects:
  - exit 25 and `detail: PermissionError`;
  - step 6 passed, and the run was never reached;
  - no record, no request and no run directory.
- `test_a_scratch_root_refusal_detail_carrying_the_token_is_not_printed` raises an `OSError`
  subclass named by the synthetic token, and expects no `detail:` line.

RED, three disarms:

| Disarm | Failure |
|---|---|
| Pre-check clause → `NotImplementedError` | `PermissionError: [Errno 13] planted` out of `main` |
| Step 7 clause → `KeyError` | `RunInputRefusedError: RUN_INPUT_REFUSED: PermissionError` out of `main` |
| Step 7 filter removed | `detail: github_pat_SYNTHETIC0...` printed |

Not classified, and disclosed in the packet: a failure to *write the marker file* into the scratch
root still stops the command with a traceback. That is also before any record or request, so
nothing is consumed.

Changed text:

| Where | Before | After |
|---|---|---|
| Packet step 7 | "Step 7 runs these checks against a scratch run root, a fresh directory under the system temporary directory that is removed afterwards, and never against the run directory." | "Step 7 runs these checks against a scratch run root, never against the run directory. The scratch run root is a fresh directory that Python's `tempfile` makes in the directory it resolves: TMPDIR, TEMP or TMP, then the platform defaults, and the current directory as a last resort. So it is under the system temporary directory only in a normal environment. Its removal afterwards is best effort: if it cannot be removed (for example because a file in it is held open), the result stands and the directory is left behind. If it cannot be made, step 7 refuses with exit 25 (`RUN_INPUT_REFUSED`, with the exception's type name as its `detail:`), before any record or request (P31R3-IN-01)." |
| Packet step 7 | "If the run directory has appeared since step 3, step 7 refuses with exit 8 (`RUN_ROOT_NOT_EMPTY`) and writes nothing into it." | The same sentence, followed by: "It does this by writing a marker file into the scratch run root; if that write fails, the command stops with a traceback and no exit code line, also before any record or request." |
| Packet exit table, row 25 | "`RUN_INPUT_REFUSED`: the contract bytes, the HEAD read or the gated profile were refused or unreadable" | "`RUN_INPUT_REFUSED`: the contract bytes, the HEAD read or the gated profile were refused or unreadable, or (at "Before any request") step 7's scratch run root could not be made" |
| `pre_request_refusal` docstring | "The run root is a scratch directory, freshly made under the system temporary directory and removed afterwards (a cleanup failure is ignored, never masking the result), so a refusal the run reports with a governed package leaves that package there and never in the real run directory." | "The run root is a scratch directory, freshly made by `tempfile.TemporaryDirectory` in the directory Python's `tempfile` resolves (TMPDIR, TEMP or TMP, then the platform defaults, and the current directory as a last resort), so a refusal the run reports with a governed package leaves that package there and never in the real run directory. Its removal afterwards is best effort: a cleanup failure is ignored, never masking the result, and the directory may then be left behind. P31R3-IN-01: an `OSError` while making it is `RunInputRefusedError` naming its type, raised before any record." The paragraph that follows was split off unchanged. |

### P31R3-IN-02: The twice-run paragraph's cause and window (packet line 118)

**Commit:** `9965490609`
**Window measurement:** the reviewer's probe Q6, re-run at `b769940fbf`, gave 3.263 s and
3.442 s.

Changed text:

| Before | After |
|---|---|
| "because something changed between the two (for example HEAD moving, `../ems` changing or the profile changing) or because of a transient git or filesystem failure, the run stops after the record with no request made, and the authorization is consumed (P31R2-CR-01; `…::test_a_check_failing_only_in_the_run_consumes_with_no_request` reproduces it)." | "because something changed between the two (for example HEAD moving so that the profile's ruling commit is no longer reachable from it, or `../ems` changing) or because of a transient git or filesystem failure, the run stops after the record with no request made, and the authorization is consumed (P31R2-CR-01; `…` reproduces it). A change to the profile file is not such a cause: the profile is loaded once, at step 6, and both executions use that loaded copy (P31R3-IN-02)." |
| "The step 7 execution, which separates the two, took 3.8 s and 5.1 s in the two runs measured by the round-2 review (`31-REVIEW-2.md`, probe P1)." | "The step 7 execution, which separates the two, takes a few seconds, and the time varies. Measured so far: 3.8 s and 5.1 s by the round-2 review, before step 7 used a scratch run root (`31-REVIEW-2.md`, probe P1); 4.29 s and 6.01 s by the round-3 review at `eae3acb0f9`, after that change (`31-REVIEW-3.md`, probe Q6); and 3.26 s and 3.44 s when the round-3 fix re-ran the same probe at `b769940fbf`." |

**Docstring, step-7 comment and test docstring: no change needed.** None of them repeats either
claim:

- `main`'s docstring says "A change, or a transient git or filesystem failure, between those two
  executions refuses after the record". It names no profile and gives no figure.
- The step-7 comment says "a check that fails only then refuses with the record written and no
  request made".
- The test docstring says "as a change or a transient git failure between the pre-check and the
  run would".

### P31R3-IN-03: Packet step 5, the later start's exit code (packet line 124)

**Commit:** `af87e61fd2`

| Before | After |
|---|---|
| "…writes a governed package into the run directory, so every later start is refused with exit 24; whether the record exists then depends on whether the exception came before or after its write." | "…writes a governed package into the run directory, so every later start is refused. If the exception came after the record write, the record exists, and a later start is refused at step 1 with exit 21 (`CONSUMPTION_RECORD_ALREADY_EXISTS`); otherwise it is refused at step 3 with exit 24 while the run directory exists (P31R3-IN-03)." |

### P31R3-IN-04: N03 and N04

**Commit:** `dd23147d12`
**Applied fix:** two new tests. Neither changes an existing test.

- **`test_a_run_directory_symlink_appearing_after_step_3_is_refused_by_the_pre_check`.** After
  step 6, the run-directory path is made to read as a dangling symlink through the existing
  `_reads_as_a_dangling_symlink` helper, so no real symlink is created. The test expects exit 8,
  `package: none`, no record and no request.
  - RED (N03's swap): `assert not True` on `record_path.exists()`. The pre-check passed, the
    record was written, and the run then refused with 8 after it.
- **`test_a_scratch_root_that_cannot_be_removed_leaves_the_pre_check_result_standing`.**
  `tempfile.tempdir` is redirected under `tmp_path`, and a file is held open in the scratch root
  after `assess` returns (probe Q7's method). The test expects:
  - the result `None`;
  - the scratch root left behind, which is the non-vacuity check;
  - nothing consumed.

  The test then removes the directory itself.
  - RED (N04's swap): `PermissionError: [WinError 32] … held-open` raised out of
    `pre_request_refusal`.

## Verification

- **Ruff:** `ruff check` on the two edited source and test files: all checks passed.
  `ruff format --check` was not used as a gate; the test file was unformatted before this round.
- **Per-check RED:** recorded in `31-RED-OBSERVATIONS.md` § "Code review fix round 3". There are
  eight disarms, each restored and compared equal. None was an import removal.
- **Final background run:** `584 passed in 649.21s` (exit 0). The run covered all 17 `tests/test_demo1b_*.py`, plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_offline.py`, `tests/test_aa4_suite_lint.py` and `tests/test_lint_line_length_regression.py`, one process, `-p tests.aa4_suite_netblock`.
- **Mutants:** the 20 round-3 mutants (N01..N17, R14, R15, M45) were run with the reviewer's in-memory harness
  (`fix31c/`, copied from `review31c/`). Each ran on both `test_demo1b_consumption_record.py` and
  `test_demo1b_run.py`, with `-x`. N07 was re-anchored to the new indentation
  (`ignore_cleanup_errors=True
        )`, with the same swap).
  - **15 killed.** N03 and N04 are now killed by the IN-04 tests.
  - **5 survived, all equivalent: N08, N10, R14, R15 and M45.** Reasons:
    - **N10 and R14:** see WR-01 above.
    - **N08 (new):** N08 swaps the `RuntimeError` clause for `KeyError`. A `GitReadError` then
      falls through to the new final `Exception` clause. That clause has the identical body, so
      the output is identical. N08 was killed in round 3 and is equivalent now. The cause is that
      the requested design keeps the `RuntimeError` clause, which the final clause makes
      redundant. Removing the redundant clause would leave one classification point and retire
      both N08 and N10. It was kept, as instructed.
    - **R15 and M45:** unchanged from the round-3 verdict.
  - **Safety:** after every mutant, the real record, both markers and `evidence/demo1a_runs` were
    absent. No `demo1b-pre-check-*` entry remains in `%TEMP%`, N07 included.
  - The first attempt passed no IDs, because the Windows interpreter could not open a `/c/...`
    path, and it ran nothing. It was re-run with the IDs given explicitly.

## Constraints observed

- No Phase 30 edit, no governance pin and no widened import row.
- No `PACKET_REQUIRED_STATEMENTS` string or gate constant changed.
- Both `NOT YET RUN BY THE ORCHESTRATOR` slots are untouched, and `STARTED_POINT` is `None`.
- "Recommended" does not appear in the packet (count 0), and the packet states no preference.
- No STATE, ROADMAP or REQUIREMENTS edit, and no gsd-sdk helper.
- The module was never run as a command, and `main` was called only under
  `redirected_run_paths`.
- The real record, the markers and `evidence/` were never written.
- The packet's line endings stayed LF only (273 LF, 0 CRLF after each edit).
- **No isolated worktree.** The GSD fixer's isolated-worktree step was not used. The caller
  measures porcelain 265 on this tree, and earlier rounds committed here directly. Commits name
  explicit paths and go straight to `planning/aa4-d8-milestone`.

---

_Fixed: 2026-09-30_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 3_
