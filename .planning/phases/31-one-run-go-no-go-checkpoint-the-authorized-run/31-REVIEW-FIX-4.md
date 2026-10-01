---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixed_at: 2026-10-01T00:00:00Z
review_path: .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW-4.md
iteration: 4
findings_in_scope: 4
fixed: 4
skipped: 0
status: all_fixed
---

# Phase 31: Code Review Fix Report, Round 4

**Fixed at:** 2026-10-01
**Source review:** `31-REVIEW-4.md` (P31R4- findings)
**Iteration:** 4

This file replaces none of `31-REVIEW-FIX.md`, `31-REVIEW-FIX-2.md` or `31-REVIEW-FIX-3.md`.

**Summary:**
- Findings in scope: 4 (1 Warning, 3 Info): P31R4-WR-01, P31R4-IN-02, P31R4-IN-03, P31R4-IN-04
- Fixed: 4
- Skipped: 0
- Out of scope, as instructed: P31R4-IN-05 (stays disclosed; the three redundant handlers are
  kept) and P31R4-IN-01 (the orchestrator removed the 20 stray `demo1b-pre-check-*` directories
  before this round; not re-touched here).

| Finding | Commit | Files |
|---|---|---|
| P31R4-WR-01 | `18b9a0e579` | `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md` |
| P31R4-IN-02 | `95a6ccafc0` | `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md` |
| P31R4-IN-03 | `bcd5888668` | `tests/test_demo1b_run.py`, `31-RED-OBSERVATIONS.md` |
| P31R4-IN-04 | `ee8c9a47dc` | `31-GO-NO-GO-PACKET.md` |

`src/hayes_verify/demo1b_run.py` was not changed this round. Its SHA-256 is
`e9ece7b2...1292` at the start, after every disarm and at the end. Porcelain was 265 before the
round and after every commit. This report is left uncommitted (266 while it is).

## Existing assertions

None was changed or deleted.

- **WR-01** rewrites the setup of
  `test_a_scratch_root_that_cannot_be_removed_leaves_the_pre_check_result_standing` (the held-open
  file is gone) and its docstring. Every assertion stays as it was, `left_behind == [True]`
  included. One assertion is added.
- **IN-02 and IN-03** add new tests. The review suggested parametrizing the existing interrupt test
  and the existing timeout test. Both of those tests pin a fixed value (call 2; `detail:
  TimeoutExpired`), so new tests were added beside them instead, and they are unchanged.
- The AST call-count pin (`len(calls) == 7`) is unchanged, because no source call was added.

## Fixed Issues

### P31R4-WR-01: The N04 test is Windows-only by construction

**Commit:** `18b9a0e579`
**Applied fix:** the review's suggested fix, adapted in two ways.

- **How the failure is planted.** The held-open file is dropped. The `rmtree` that
  `TemporaryDirectory._rmtree` calls is patched as `tempfile._shutil.rmtree`. The test file
  imports neither `shutil` nor `errno` nor `os`, so its import row does not widen (the
  Phase 30 governance pin on this file covers only sibling test modules, and it is unchanged).
- **What the patch does.** For the scratch root only, it reports `OSError(16, "planted")` (EBUSY,
  which is not a `PermissionError` or a `FileNotFoundError`) through the cleanup's own `onexc`.
  It does this from inside an `except OSError` block. That is the adaptation:
  - `_rmtree`'s `onexc` re-raises with a bare `raise`.
  - Called outside an active exception, the mutant would raise `RuntimeError: No active exception
    to reraise` instead of the planted error.
- **Cleanup.** The patch is restored in the `finally`, before the test removes the directory by
  hand. The scratch root is under `tmp_path` (`tempfile.tempdir` is redirected), never in
  `%TEMP%`.

**Assertions:** every existing one is kept. Added: `assert failed == [str(roots[0])]`, so the test
cannot pass unless the planted route fired.

The patch only intercepts the `onexc=` call that CPython 3.12+ `_rmtree` makes. CI and the venv
are both on 3.12. `pyproject.toml` allows `>=3.11`, and 3.11's `_rmtree` passes `onerror=`
instead, so `onexc` would be `None` there. On 3.11 the test would therefore fail on
`failed == [...]`. It would not pass vacuously. This is disclosed, not treated.

**RED (N04's swap, `ignore_cleanup_errors=True` -> `False`):** `E OSError: [Errno 16] planted`
raised out of `pre_request_refusal`, `1 failed, 123 deselected in 2.73s`. GREEN: `1 passed`.

### P31R4-IN-02: A `BaseException` at step 6 is unpinned (D02 survives)

**Commit:** `95a6ccafc0`
**Applied fix:** new test `test_an_interrupt_during_step_6_propagates_with_no_record`. It covers
`KeyboardInterrupt` and `SystemExit` raised from call 1 of `resolve_head_commit` (step 6's HEAD
read) at both started points. It expects:
- the stop to propagate out of `main`;
- exactly one HEAD read;
- empty stdout;
- no record, no request and no run directory.

**RED (D02, final clause -> `except BaseException`):** `Failed: DID NOT RAISE <class
'KeyboardInterrupt'>` (x2) and `... 'SystemExit'>` (x2), `4 failed, 1 passed`. The one pass is the
unchanged pre-check interrupt test. GREEN: `-k interrupt` `5 passed`.

### P31R4-IN-03: The final clause's type name is pinned by one type (D04 survives)

**Commit:** `bcd5888668`
**Applied fix:** new test `test_a_defect_inside_the_profile_gate_is_refused_naming_its_type`. It
raises `AssertionError` and `TypeError` from `profile_gate.approved_profile_refusal`, at both
started points. The test asserts that neither type is a `RuntimeError`, `OSError` or
`ValueError`, so each one reaches the final clause. It expects:
- one gate call;
- exit 25 and the exact four lines, with `detail: <type name>`;
- no record, no request and no run directory.

**RED (D04, final clause raises `RunInputRefusedError("TimeoutExpired")`):** `At index 1 diff:
'detail: TimeoutExpired' != 'detail: AssertionError'` (x2) and `... != 'detail: TypeError'` (x2),
`4 failed, 4 passed`. The passes are the existing timeout test, which D04 cannot kill. GREEN:
`8 passed`.

### P31R4-IN-04: Packet row 25 and step 6 understate exit 25

**Commit:** `ee8c9a47dc`

| Where | Before | After |
|---|---|---|
| Packet § Command step 6 | "6. The pinned inputs load: the frozen contract bytes, this repository's HEAD and the gated profile." | The same sentence, followed by: "If any of them is refused or unreadable, or any other exception is raised while they load (for example a git read timing out, or a defect in the profile gate such as an `AssertionError` or a `TypeError`), step 6 refuses with exit 25 (`RUN_INPUT_REFUSED`), its `detail:` naming the exception's type, before any record or request. So `detail: TypeError` can mean a defect in the gate's code, not a bad input (P31R4-IN-04)." |
| Packet exit table, row 25 | "...the gated profile were refused or unreadable, or (at "Before any request") step 7's scratch run root could not be made" | "...the gated profile were refused or unreadable, or any other exception was raised while they loaded (for example a git read timing out, or a defect in the profile gate; `detail:` names its type), or (at "Before any request") step 7's scratch run root could not be made" |

**Packet checks after the edit:**
- 273 LF and 0 CR.
- "Recommended" count 0.
- Both `NOT YET RUN BY THE ORCHESTRATOR` slots untouched (count 2).
- `31-CHECKPOINT-GO-NO-GO-GATE.md` untouched.
- `tests/test_demo1b_go_no_go_gate_record.py`: 19 passed.

The step-7 example "for example because a file in it is held open" was left as it is. It remains
a true real-world cause on Windows. Only the test's way of planting the failure changed.

## Verification

- **Ruff:** `ruff check tests/test_demo1b_run.py` (the only Python file edited): all checks
  passed after each finding. `tests/test_lint_line_length_regression.py`: 8 passed.
- **Per-check RED:** recorded in `31-RED-OBSERVATIONS.md` § "Code review fix round 4". Each
  finding has one disarm:
  - N04 and D02 were made by hand edit;
  - D04 was made by an exact-bytes script that asserts a single occurrence.
  - After each one, the source SHA-256 matched `e9ece7b2...1292` again and
    `git diff --quiet -- src` exited 0.
  - None was an import removal.
- **Final background run:** `260 passed in 275.18s (0:04:35)` (pytest exit 0, captured directly, not through a pipe). One process, with `-p tests.aa4_suite_netblock` and
  no `--basetemp`. It covered:
  - `tests/test_demo1b_run.py`
  - `tests/test_demo1b_consumption_record.py`
  - `tests/test_demo1b_go_no_go_gate_record.py`
  - `tests/test_demo1b_phase30_governance.py`
  - `tests/test_aa4_suite_offline.py`
  - `tests/test_aa4_suite_lint.py`
  - `tests/test_aa4_suite_credential_sweep.py`
  - `tests/test_lint_line_length_regression.py`
- **`%TEMP%`:** 0 `demo1b-pre-check-*` entries before the round, after every run and at the end.

## Constraints observed

- `src/` was not edited. There was no Phase 30 edit, no governance pin change and no widened
  import row.
- No STATE, ROADMAP or REQUIREMENTS edit, and no gsd-sdk helper.
- The module was never run as a command, and `main` was called only under
  `redirected_run_paths`.
- The real record, the markers and `evidence/` were never written. There was no network access and
  no live run.
- One pytest process ran at a time, and the full suite was not run.
- **No isolated worktree.** As in earlier rounds, commits name explicit paths and go straight to
  `planning/aa4-d8-milestone`.

---

_Fixed: 2026-10-01_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 4_
