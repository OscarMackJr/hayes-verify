---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixed_at: 2026-09-30T23:40:00Z
review_path: .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW.md
iteration: 1
findings_in_scope: 11
fixed: 11
skipped: 0
status: all_fixed
---

# Phase 31: Code Review Fix Report

**Fixed at:** 2026-09-30T23:40:00Z
**Source review:** .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW.md (P31- findings)
**Base:** HEAD `885bf46451`. **Final HEAD:** `cb2a7e2336`.
**Iteration:** 1

**Summary:**
- Findings in scope: 11 (2 Critical, 5 Warning, 4 Info; scope `all`, as the brief directed)
- Fixed: 11 (the directory-fsync half of P31-IN-01 is disclosed, not fixed)
- Skipped: 0

**How this round was run.** The work was done in the main working tree, not in an isolated git
worktree. The reason is CLAUDE.md § Environment invariants: the venv's editable install resolves
`hayes_verify` to this tree's `src`, so tests run from a worktree would test the main tree
(T-1-28). The brief also pinned porcelain at 265 and banned `git checkout --`, so rollback was by
hand only.

Every commit names explicit paths. Porcelain was 265 after each of the 15 commits. The same
steps ran for every finding:

- Per-check RED for each new test is appended to `31-RED-OBSERVATIONS.md`. Each disarm was an
  exact byte swap, then a pytest run, then a byte-equal restore. No RED is an ImportError.
- `ruff check` ran on the edited files only.
- No gsd-sdk helper was used. STATE, ROADMAP and REQUIREMENTS were not touched.
- `STARTED_POINT` is still `None`.
- No Phase 30 file and no governance pin was edited.

**Existing assertions.** `git diff 885bf46451 HEAD -- tests` removes zero lines, so no existing
assertion was changed or deleted. No pinned count in any test changed. The collected test count
for `tests/test_demo1b_*.py` went from 395 to 454 (59 new tests). The only pinned figure this
touches is historical: the 31-04 ledger entry pre-registered 395 for its own run. That entry is
unchanged.

## Fixed Issues

### P31-CR-01: A malformed token uses up the one-run authorization with zero requests

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`
**Commit:** 752710b304
**Status:** fixed: requires human verification (a refusal-path logic change)

**Applied fix:**
- At step 4, `main` checks `token_provider()` against `_token_is_well_formed` before anything is
  consumed. A malformed token refuses with the new `CREDENTIAL_MALFORMED` / `EXIT_CREDENTIAL_MALFORMED = 27`.
  This is disjoint from 20..26 and from every run code, and it is not the absent-credential code.
- The token is never echoed: the check returns a bool.
- **The rule is mirrored, not imported.** Calling `demo1b_github_transport._require_valid_token`
  would widen the pinned `demo1b_run` import row in `test_demo1b_phase30_governance.py` by a
  private name. `test_the_entry_token_rule_is_the_transport_token_rule` runs both functions over
  the same 2,318 inputs and requires zero disagreements. The inputs are every code point
  U+0000..U+02FF, both alone and with the token on either side, plus the malformed suffixes,
  U+2028, U+3000, U+FEFF, `None`, bytes, an int and the empty string.
- **Tests:**
  - `test_a_malformed_credential_is_refused_before_any_record_or_request` covers a trailing
    space, `\r`, `\n`, `\r\n`, a tab and U+00E9 (built at runtime), at both started points. Each
    case asserts exit 27, the refusal line, no record, zero fetches and no run directory. The
    token appears in neither stdout nor stderr.
  - A disjointness test for exit 27.
- Validating the provider's output is also what kills mutant M36.

### P31-CR-02: At "Before any request", the run's own pre-GET refusals came after the record

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`
**Commit:** bbcc0a7b3f
**Status:** fixed: requires human verification (design differs from the brief's suggestion; see below)

**Applied fix:**
- `pre_request_refusal(run_inputs)` runs `assess` over the real run inputs, with a fetch that
  raises `_StoppedAtFirstFetch`, a `BaseException` subclass, at its first call.
  `run_live_assessment`'s handlers are all `except Exception`, so the stop comes straight back.
  Nothing has been fetched, retained or written at that point, because `RetainingFetch` retains
  only after its fetch returns.
- The code that runs is exactly the run's own pre-GET code, in the run's own order: the start
  clock, `live_target_contract_errors`, `_run_root_is_available`, `resolve_head_commit`,
  `require_approved_profile`, the `LiveRepositoryEvidenceSource` constructor and
  `_resolve_profiled_applicability`.
- `main` calls it at the "Before any request" point, before step 7's record write. A refusal is
  reported through the normal report with the run's own exit code (7, 8, 10, 12 or 14), and
  nothing is consumed.
- At "At first request" these checks already come before the record, which is written inside the
  first fetch, so no pre-check is added there.

**Why this design and not direct calls.** The brief asked `main` to call those functions
directly. That would add `demo1b_contracts`, `demo1b_live_repository_evidence_provider` and new
names (including the private `_resolve_profiled_applicability`, `_run_root_is_available` and
`_valid_instant`) to the pinned `demo1b_run` import row. That is exactly the gate the brief said
to STOP at.

This route edits no Phase 30 file, calls no private helper from `demo1b_run`, and changes no pin.
`run_live_assessment` is still referenced only in `assess`, and `main` still calls `assess` once.

**Why the run's own exit code.** It keeps the existing
`test_a_first_request_start_is_not_consumed_by_a_pre_request_refusal` assertion (`exit_code ==
10`) unchanged, and it gives the same code at both started points.

**Tests:**
- `test_a_failing_pre_request_check_is_refused_before_any_record_or_request` has 8 checks × 2
  points. The checks are a raising and a malformed start clock, contract errors, a non-empty run
  root, a HEAD read that fails on the run's own call, a profile refusal on the run's own call, a
  duplicate acquisition path, and a missing EMS root. Each case asserts the run's exit code, no
  record and zero fetches.
- `test_a_missing_ems_root_is_refused_before_any_record_or_request` is the reviewer's probe.

**Residuals, for human judgement:**
- **Profile refusal still writes a package.** `run_live_assessment` treats a
  `ProfileApprovalRefusedError` as a stage refusal and writes a governed package, not an
  immediate refusal. So if the pre-check reaches that branch, it writes a package into the run
  directory, consumes nothing, and a later start would be refused with 24. This is identical to
  the run's own behaviour at "At first request". It is reachable only if `require_approved_profile`
  fails on the same arguments that `build_run_inputs` → `load_approved_profile` passed moments
  earlier, which means HEAD or the profile record changed in between.
- **The checks run twice at "Before any request".** They run once in the pre-check and once in
  the run, so a change in between (for example, `../ems` disappearing) could still refuse after
  the record. This is a TOCTOU window of well under a second.

### P31-WR-01: A first-request consumption refusal was swallowed into exit 14

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`
**Commits:** 97f1408bcc, cb2a7e2336 (follow-up, see M16 below)
**Status:** fixed: requires human verification

**Applied fix:**
- At the first-request point, `consuming_fetch` is wrapped by `_stopping_on_refusal`. That
  wrapper records a `ConsumptionRefusedError` in `main`'s `first_request_refusals` list (the side
  channel the brief described), then raises `_FirstRequestRefused`, a `BaseException` subclass.
- `main` catches that around `assess` and returns `_refused(code, 20/21/26)`.
- A side channel checked after `assess` returns would not be enough on its own.
  `run_live_assessment`'s catch-all would already have written a governed package, and the next
  start would be refused with 24. Stopping the run is what keeps the run directory empty.
- **Tests:**
  - `test_a_first_request_record_write_failure_exits_26_and_leaves_the_authorization_unconsumed`
    patches `os.link` to raise and expects exit 26, no record, no request and no run directory.
    It then restores `os.link` and starts again, expecting exit 0 and not 24.
  - `test_a_first_request_refusal_after_the_entry_checks_is_classified_not_swallowed` covers a
    record planted during the run (21) and a marker planted during the run (20).
- **Follow-up (cb2a7e2336).** The mutation re-run showed that M16 (step 1 removed) now survived,
  because this fix and P31-CR-02 made the backstops classify 20/21 too.
  `test_the_authorization_checks_come_before_every_other_entry_check` plants the marker or the
  record and removes the credential, so step 1 must answer before step 4. M16 is now killed.

### P31-WR-02: `GitReadError` escaped `main` unclassified

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`
**Commit:** 5c10a49faf
**Status:** fixed: requires human verification

**Applied fix:**
- `build_run_inputs` reads HEAD through `_head_commit`, which converts a `RuntimeError` into
  `RunInputRefusedError`. `GitReadError` subclasses `RuntimeError`, and the catch is scoped to
  that one call. The result is exit 25, which already means a run input was refused.
- The catch names `RuntimeError`, not `GitReadError`, so the pinned import row does not widen.
- **Test:** `test_a_failed_head_read_is_refused_as_a_run_input_before_any_record_or_request`, at
  both points.

### P31-WR-03: The v4.1 expiry marker was a single root path

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`, `tests/test_demo1b_consumption_record.py`
**Commit:** 22c9e6561f
**Status:** fixed: requires human verification

**Applied fix:**
- Added `V41_ARCHIVED_CLOSE_MARKER_PATH`, `.planning/milestones/v4.1-MILESTONE-AUDIT.md`.
- `require_authorization_unconsumed`, `consume_before_any_request` and `consuming_fetch` take
  `archived_close_marker_paths` (default `()`). `main` passes the archived path at step 1 and at
  both started points, and the markers are checked before the record.
- **Tests:**
  - `test_the_archived_close_marker_path_is_pinned` pins the new path. The root path stays pinned
    by the unchanged `test_the_record_and_marker_paths_are_pinned`.
  - The either-marker refusal is tested at the unit level and from `main` at both points.
- All three redirect fixtures and both real-path guards now cover the archived path.
- The reviewer's third option, a `v4.1-CLOSE-RULINGS.md` marker, was not added. The brief named
  two paths.

### P31-WR-04: Surviving mutants on the consumption checks (M03, M38)

**Files modified:** `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_run.py`
**Commit:** c3cb14ddd7
**Applied fix:**
- **Dangling-symlink tests.** The marker (root and archived) and the record are each made to read
  as a dangling symlink by patching `Path.is_symlink` for that one path. No real symlink is made,
  so no privilege and no skip is needed.
- **Marker-before-record tests.** Both files are planted, and the tests expect
  `AUTHORIZATION_EXPIRED` from the unit functions and exit 20 from `main` at both points.
- M03 and M38 are killed.

### P31-WR-05: The preflight's "without consuming" assertion was vacuous

**Files modified:** `tests/test_demo1b_run.py`
**Commits:** 90b5c936ff, 3130306571 (rename)
**Applied fix:**
- Added `test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record`, at both
  points. It drives `main` itself, through the real `make_fetch`/`github_get` over the recorded
  opener under `redirected_run_paths`, with netblock on. It asserts:
  - exit 0, a valid package, 21 UNSUPPORTED and NO_CONTROL_RESOLVED;
  - 13 requests, each carrying the synthetic token;
  - the record is at the redirected path, and was present at the first request;
  - the real consumption record is unchanged and absent.
- The existing preflight test is unchanged.
- **The rename.** The test was first named `..._preflight_pipeline_...`, which raised the
  packet's `-k preflight` selection from 12 to 14. It was renamed so that `-k preflight` selects
  exactly 12 again.

### P31-IN-01: fsync unproven (M06)

**Files modified:** `tests/test_demo1b_consumption_record.py`
**Commit:** 782fb36c0b
**Applied fix:**
- `test_the_record_is_fsynced_before_it_is_published` spies on `os.fsync` and `os.link`. It
  asserts that fsync runs on the temporary file's descriptor before `os.link` publishes the exact
  record bytes. M06 is killed.
- **Disclosed, not fixed:** the parent directory is still not fsynced after `os.link`. Windows has
  no portable directory fsync, so durability of the link itself still rests on NTFS metadata
  journaling.

### P31-IN-02: `.planning/.consumption-*.tmp` not gitignored

**Files modified:** `.gitignore`
**Commit:** 3440472770
**Applied fix:**
- Added `.planning/.consumption-*.tmp`.
- `git check-ignore -v` confirms that the pattern matches a temporary file and does not match the
  consumption record itself or `31-REVIEW.md`. The porcelain count is unchanged.

### P31-IN-03: The report's record line reported existence, not authorship

**Files modified:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`
**Commit:** 1194737cff
**Applied fix:**
- `_record_line(written_by_this_run=...)` prints one of three states:
  - `(written)` only when this run's own write succeeded. At point A that is after
    `consume_before_any_request` returns. At point B it is signalled by the new optional
    `on_recorded` callback on `consuming_fetch`.
  - `(present, not written by this run)` when the record exists but this run did not write it.
  - `(not written)` otherwise.
- **Tests:** a pre-existing record, and a record planted during a run refused before its first
  request. Both expect the "present" state. A both-points test expects `(written)`.
- **Not done:** the reviewer's `try/finally`, which would print the record line on an unexpected
  exception. The brief did not ask for it.

### P31-IN-04: The real-path guard did not cover `RUN_DIRECTORY`

**Files modified:** `tests/test_demo1b_run.py`, `tests/test_demo1b_consumption_record.py`
**Commit:** a573caf388
**Applied fix:**
- Both autouse guards snapshot the real `RUN_DIRECTORY` tree (entries and bytes, or `None` when
  absent) and compare it at teardown.
- **RED:** the guard's captured path was pointed at the pytest basetemp, and the teardown assertion
  fired in both files.
- The fail-at-setup variant was not added.

## Packet (31-GO-NO-GO-PACKET.md)

Commit `4efe446c25`. There are 13 exact-string edits, and only to facts the fixes changed:

- **§ Command:**
  - the Close marker bullet now includes the archived path;
  - refusal-order steps 1, 4, 5, 6 and 7 are updated;
  - the exit table's 20 and 25 rows are updated, and a new row 27 `CREDENTIAL_MALFORMED` is added;
  - a sentence says exits 7/8/10/12/14 can also come from the run's own pre-request checks, which
    come before any record or request at either point;
  - the record-line states are updated.
- **§ Token:** a new **Shape** bullet describes the malformed-token refusal and exit 27.
- **§ STARTED ("Before any request" bullet):** the parenthetical list of local checks now names
  both marker paths, the credential's shape, the HEAD read and the run's own pre-request checks.

Every `PACKET_REQUIRED_STATEMENTS` and `PACKET_FRAGMENT_STATEMENTS` string is unchanged.
`tests/test_demo1b_go_no_go_gate_record.py` gives 19 passed. Both `NOT YET RUN BY THE
ORCHESTRATOR` slots are untouched, and the grep count is 2. No pinned statement became false.

## Verification

- **Final requested set** (background run, before the last 4-test commit):
  - Files: `tests/test_demo1b_*.py`, `tests/test_demo1a_profile_boundaries.py`,
    `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_offline.py`,
    `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_lint.py`.
  - Result: `550 passed in 614.72s`. That is 450 + 23 + 69 + 8.
- **After cb2a7e2336:**
  - The Phase 31 files, governance and the lint gates: `165 passed in 206.77s`.
  - The credential sweep, offline and profile boundaries: `80 passed in 62.31s`.
  - `ruff check` on the three edited Python files: clean.
- **Mutation re-run** (the reviewer's plugin, unchanged; runner and mutants under scratchpad
  `fix31/`):
  - 45 mutants: the reviewer's 40, plus M41-M45 over the new checks. Eleven of the 40 were
    re-anchored to the moved text, with the same mutation: M01, M03, M10, M11, M14, M15, M16, M22,
    M24, M26 and M38.
  - **Result: 45/45 killed** at final HEAD. The four original survivors are all killed now:
    - M03 by `test_a_dangling_symlink_close_marker_is_refused[root-marker]`;
    - M06 by `test_the_record_is_fsynced_before_it_is_published`;
    - M36 by `test_a_malformed_credential_is_refused_before_any_record_or_request[trailing-space-before-any-request]`;
    - M38 by `test_the_close_marker_is_checked_before_the_record_when_both_exist`.
  - M16 survived the first re-run (`132 passed`) and was killed after cb2a7e2336.
  - After every mutant, the real record, both real markers and `evidence/demo1a_runs` were absent.
- **Real paths:**
  - `.planning/v4.1-DEMO1B-` + `CONSUMPTION.json`, both close markers and `evidence/` do not
    exist.
  - The module was never run as a command.
  - `main` was called only under `redirected_run_paths`.

---

_Fixed: 2026-09-30T23:40:00Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_

## Post-script, 2026-10-01: P31-IN-02 reverted, and reopened as disclosed debt

The orchestrator's K-step full suite at `0eaa3d950a` (`7 failed, 4864 passed, 1 skipped in
5554.15s (1:32:34)`) had one failure beyond the six known ones (DI-26-01, DI-26-02 and
DI-28-SUITE-01's four):
`tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit`,
`AssertionError: .gitignore`. The cause is this report's P31-IN-02 commit `3440472770`. It moved
`.gitignore`, a DEMO-1A reconciliation population path, from the measured blob `131669fb` to
`08e0cc87`. Under D31-06 the orchestrator stopped before K and put the repair to the developer.

The question, verbatim: "The K-step full suite at 0eaa3d950a gave 7 failed, 4864 passed, 1
skipped. Six of the failures are the known ones. The seventh is new:
test_no_tracked_population_path_has_moved_since_the_measurement_commit fails on .gitignore.
Round-1 fix P31-IN-02 (3440472770) added two lines ignoring `.planning/.consumption-*.tmp`, and
that moved a DEMO-1A reconciliation population path. Under D31-06 I have stopped before K. No test
depends on the new ignore rule. How should I repair it?" The options offered, in order:
"Revert the 2 lines (Recommended)"; "Dated supersession record"; "Stop here". The developer's
selection, verbatim, at the orchestrator's own AskUserQuestion:

> Revert the 2 lines (Recommended)

Applied in `37ff956ca3`, which removes exactly the two added lines; `HEAD:.gitignore` is
`131669fb90330a0a79080b8f201b6f47a0888d10` again. This is the same remedy as `8df89da751`. **P31-IN-02
is reopened as disclosed debt:** a `.planning/.consumption-*.tmp` left by a killed run would show
as untracked, though it would never be committed. The ruling covers only this revert.
