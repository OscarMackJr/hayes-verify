---
phase: 28-w1-diagnosis-blocking-ruling
plan: 03
subsystem: testing
tags: [ast-governance, git-ancestry, digest-pin, ems, demo1b, prediction]

# Dependency graph
requires:
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-01: tests/test_demo1a_w1_diagnosis.py (the D28-06 sweep's other scanned file),
      tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row
      (the D28-06 sweep's scanned function)"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-02: docs/demo1b/DEMO_1B_W1_PREDICTION.json and .md, committed alone at
      bb3c009e3a385d1e6a369ffb99964934f5a84704 (the prediction commit this plan pins)"
provides:
  - "tests/test_demo1a_phase28_governance.py: 31 named tests -- the D28-06 no-write AST sweep
    (20), the D28-07/08/09/10 prediction pins (5 prediction-only), and the D28-09 commit-order
    walker with its pinned pattern set and negative control (6)"
affects: [28-w1-diagnosis-blocking-ruling (28-04..28-06), 29-live-read-only-transport,
  31-go-no-go-checkpoint, 32-demo-1-acceptance-certification]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "AST write-capable-call sweep (D28-06), mirroring tests/test_aa4_launcher_purity.py's
      import_closure/assert_pure shape but scoped to write capability rather than purity:
      forbidden import roots, forbidden call names, a one-positional-argument Path.replace
      special case, and a subprocess-shaped attribute-call special case, each proven to fire on
      a synthetic positive control and pass on the real in-memory-leg shapes."
    - "Commit-order walker composed by copying demo1a_profile_ancestry.declared_path_artifact_commits'
      control flow verbatim (not calling it), with the prediction commit standing in for the
      profile ruling commit and TRANSPORT_LIVE_PATH_PATTERNS standing in for the Phase 24-27
      declared-path predicate -- reads git only through demo1a_git_reader, raises
      demo1a_checkpoint_ancestry.AncestryPreconditionError on an out-of-order head."
    - "Digest/blob-equality pins read through the four-verb reader (walk_blobs, read_blob_bytes,
      read_commit, diff_tree_blobs) rather than shelling out, so the committed-alone and
      never-edited claims are proven against committed objects, not the working tree alone."

key-files:
  created: [tests/test_demo1a_phase28_governance.py]
  modified: []

key-decisions:
  - "_diff_trees (src/hayes_verify/demo1a_git_reader.py) emits the full word 'ADDED' as its
    added-status letter, not git's single-letter 'A' (which is what git's own --name-status CLI
    output uses, and what 28-02-PLAN.md's own acceptance criteria compare against for that
    reason). 28-03-PLAN.md Task 2's action text names this ambiguity itself ('read it; expected
    \"A\"'), read demo1a_git_reader.py's source per the read_first instruction, and wrote the
    assertion against the value the reader module actually emits: 'ADDED'."
  - "All three tasks' additions to tests/test_demo1a_phase28_governance.py were written and
    verified together, then committed in the single commit Task 3's own action text specifies
    ('Commit this file alone with an explicit path'); Task 1's and Task 2's own action text each
    explicitly defer the commit to Task 3, so there is no per-task commit split to preserve here
    (unlike 28-01's two-task file split)."
  - "PHASE_TWENTY_EIGHT_BASE_COMMIT, PREDICTION_COMMIT and PRE_REGISTERED_PREDICTION_SHA256 are
    transcribed verbatim from 28-02-PLAN.md and 28-02-SUMMARY.md, never recomputed by this
    executor, consistent with D28-08/D28-10's pre-registration discipline."

requirements-completed: [DIAG-02, DIAG-03]

# Metrics
duration: ~1h10min (approximate; PLAN_START_TIME not captured at session start)
completed: 2026-09-27
---

# Phase 28 Plan 03: Phase 28 Governance Tests (No-Write Sweep, Prediction Pins, Commit Order) Summary

**31 named tests in `tests/test_demo1a_phase28_governance.py` -- the D28-06 AST no-write sweep
(20), the D28-07/08/09/10 prediction digest/commit/agreement pins (5 prediction-only, 4 more
shared with the commit-order name match), and the D28-09 commit-order walker with its pinned
eleven-pattern set and a proven-firing negative control (6) -- all green against the real
repository and the real confirmed EMS pin; no `src/` file touched.**

## Performance

- **Duration:** ~1h10min (approximate)
- **Tasks:** 3 completed
- **Files modified:** 1 (created)

## Accomplishments

- **Task 1 (D28-06):** the no-write AST sweep (`write_capable_sites`, `scan_source`,
  `scan_declared_surface`) over `PHASE_TWENTY_EIGHT_SCANNED_FILES`
  (`tests/test_demo1a_w1_diagnosis.py`, `tests/test_demo1a_phase28_governance.py` itself) and
  `PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS`
  (`test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row`).
  20 tests: 1 non-vacuous clean-surface assertion, 13 parametrised forbidden-shape positive
  controls (`open`, `write_text`, `write_bytes`, `mkdir`, `unlink`, `rename`, one-argument
  `replace`, `import subprocess`, `from subprocess import run`, `import os`, `import shutil`,
  `__import__`, a `x.subprocess.run(...)` shape), 4 parametrised clean-leg negative controls
  (`str.replace`, `read_bytes`, `copy.deepcopy`, `applicability_refusal`), 1 test that every
  `test_demo1a_w1_*`/`test_demo1a_phase28_*` file on disk is declared, and 1 test that
  `_throwaway_git` refuses the EMS root before `subprocess.run` is ever reached (proven with a
  monkeypatched `subprocess.run` that fails the test if called).
- **Task 2 (D28-07/D28-08/D28-09/D28-10):** the prediction pins. 5 tests:
  1. `test_prediction_digest_is_the_pre_registered_value` -- the working-tree bytes carry no CR
     and hash to `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`; the same
     digest holds for the blob at HEAD, read through `walk_blobs`/`read_blob_bytes`.
  2. `test_prediction_commit_adds_exactly_the_two_prediction_files` -- the prediction commit has
     exactly one parent; `diff_tree_blobs(parent, prediction_commit)` names exactly the JSON and
     prose paths, each with status `"ADDED"` (see Decisions Made).
  3. `test_prediction_files_are_unchanged_since_the_prediction_commit` -- both paths' blob ids at
     HEAD equal their blob ids at the prediction commit.
  4. `test_prediction_agrees_with_the_resolver_at_the_pin` -- the prediction's 21 control ids, in
     order, equal the approved profile's; `ems_pin` equals `CONFIRMED_EMS_PIN`;
     `approved_profile.document_sha256` equals the live profile's `document_sha256`; per control,
     re-resolving at the pin gives the same `code`/`applicability`, and
     `outcome_when_authority_absent` gives the same predicted outcome.
  5. `test_prediction_agrees_with_the_phase26_golden_package` -- per control, the golden
     fixture's `outcome` and `rationale.condition_codes` equal the prediction's; the golden's
     `per_state_counts` and `run_status` equal the prediction's `run` block; the prediction's
     `exit_code` equals `demo1a_run_entrypoint.EXIT_OK`.
- **Task 3 (D28-09):** the commit-order walker. `TRANSPORT_LIVE_PATH_PATTERNS` (the eleven
  regular expressions of 28-02-PLAN.md, verbatim and in order) and
  `transport_path_commits_not_after`, mirroring `demo1a_profile_ancestry.declared_path_artifact_commits`'s
  control flow exactly (own first-parent walk, `AncestryPreconditionError` on out-of-order
  commits, post-prediction commits walked through but never diffed). 6 tests:
  1. `test_commit_order_the_transport_path_patterns_are_pinned` -- length 11; an 11-path
     must-match table and a 9-path must-not-match table (including both prediction paths and
     this governance file itself).
  2. `test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match` -- over
     `walk_blobs` at `PHASE_TWENTY_EIGHT_BASE_COMMIT`.
  3. `test_commit_order_no_transport_path_commit_precedes_the_prediction` -- the live check over
     this repository's real HEAD: `()`.
  4. `test_commit_order_a_transport_path_commit_before_the_prediction_is_reported` -- the
     negative control: a throwaway `B -> X -> P -> Y` history with `X` adding a transport-shaped
     path is reported as exactly `X`.
  5. `test_commit_order_transport_path_commits_after_the_prediction_are_not_reported` -- the same
     path added after the prediction is not reported.
  6. `test_commit_order_a_head_not_descending_from_the_prediction_raises` -- a sibling commit
     built off the base, bypassing the prediction, raises `AncestryPreconditionError`.

## Task Commits

1. **Tasks 1, 2 and 3 (the whole file, per Task 3's own commit instruction)** -- `44268e5c8c`
   (test) -- `tests/test_demo1a_phase28_governance.py` (created, 31 tests). Task 1's and Task 2's
   own action text both explicitly defer committing to Task 3 ("Do not commit yet; Task 2 and
   Task 3 extend this file and Task 3 commits"), so there is exactly one task commit for this
   plan, not three.

**Plan metadata:** this SUMMARY's own commit (see Self-Check below).

## Verify Outputs (verbatim)

**Task 1 (`-k no_write`):**
```
....................                                                     [100%]
20 passed, 11 deselected in 0.61s
```

**Task 2 (`-k prediction`):** run after Task 3's tests already existed in the same file, so this
selector also matches four `test_commit_order_*` names containing the substring `prediction`
(disclosed rather than re-run in isolation, since the plan's own task boundaries were written for
sequential dispatch and this session wrote all three tasks' content before running any of them):
```
.........                                                                [100%]
9 passed, 22 deselected in 76.84s (0:01:16)
```
The 5 `test_prediction_*`-named tests are exactly the 5 Task 2's own acceptance criteria name.

**Task 3 (`-k commit_order`):**
```
......                                                                   [100%]
6 passed, 25 deselected in 8.54s
```

**Whole file:**
```
...............................                                          [100%]
31 passed in 79.63s (0:01:19)
```
(20 + 5 + 6 = 31, matching the parametrised-test counts above exactly.)

**`ruff check` (both before and after committing):**
```
All checks passed!
```

**`git show --name-status --format= HEAD`:**
```
A	tests/test_demo1a_phase28_governance.py
```

**`git diff --quiet -- src; echo EXIT=$?`:**
```
EXIT=0
```

**Wave-merge sampling (28-RESEARCH.md's own list, Task 3's action text):**
- `tests/test_demo1a_phase_governance.py`: `8 passed in 2.20s`.
- `tests/test_demo1a_profile_ancestry.py`: **`1 failed, 24 passed in 272.91s`** -- see § Deviations
  from Plan below. This is a pre-existing failure this executor did not introduce and did not
  fix.
- `tests/test_lint_line_length_regression.py`: `8 passed in 6.09s`.
- (informational, not named in Task 3's acceptance criteria) `tests/test_demo1a_profile_boundaries.py`:
  `23 passed in 2.55s` -- unaffected.

## Files Created/Modified

- `tests/test_demo1a_phase28_governance.py` -- new, 31 tests, 621 lines. No `src/` file touched
  (H9 honoured).
- `.planning/phases/28-w1-diagnosis-blocking-ruling/deferred-items.md` -- new, logs the one
  out-of-scope discovery below (SCOPE BOUNDARY rule); committed alongside this SUMMARY, not
  as a task commit.

## Decisions Made

- **`_diff_trees`'s added-status string is `"ADDED"`, not `"A"`.** 28-03-PLAN.md Task 2's own
  action text flags this as something to confirm by reading rather than assume ("every entry's
  `status` equals the added letter `_diff_trees` emits (read it; expected `\"A\"`)"). Reading
  `src/hayes_verify/demo1a_git_reader.py::_diff_trees` (the `read_first` step) shows it emits the
  full words `"ADDED"`, `"DELETED"` and `"MODIFIED"`, never git's own single-letter
  `--name-status` codes -- those single letters appear only in 28-02-PLAN.md's own acceptance
  criteria, which compare against real `git show --name-status` CLI output, a different code path
  entirely. `test_prediction_commit_adds_exactly_the_two_prediction_files` asserts
  `entry["status"] == "ADDED"`, the value the reader module actually returns, confirmed by the
  test passing.
- **One commit for all three tasks.** Tasks 1 and 2's own action text both explicitly instruct
  "do not commit yet"; only Task 3's action text commits, and its acceptance criteria
  (`git show --name-status --format= HEAD` lists exactly the one file) matches a single
  three-task commit rather than three separate ones. This is consistent with the plan as written,
  not a deviation from it.
- **Pinned values transcribed, never recomputed.** `PRE_REGISTERED_PREDICTION_SHA256`,
  `PREDICTION_COMMIT` and `PHASE_TWENTY_EIGHT_BASE_COMMIT` are copied verbatim from
  28-02-PLAN.md/28-02-SUMMARY.md's own measurements. `PREDICTION_COMMIT` was independently
  re-confirmed this session with `git log --format=%H -- docs/demo1b/DEMO_1B_W1_PREDICTION.json`
  (one line, `bb3c009e3a385d1e6a369ffb99964934f5a84704`, identical) before being written into the
  file, per 28-03-PLAN.md's own context instruction.

## Deviations from Plan

### Discovered, logged, not fixed (out of scope -- SCOPE BOUNDARY rule)

**1. `tests/test_demo1a_profile_ancestry.py::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
fails at this repository's real HEAD.**

- **Found during:** Task 3's required wave-merge sampling run of
  `tests/test_demo1a_profile_ancestry.py` (28-03-PLAN.md Task 3 action text; also named in
  28-RESEARCH.md's own sampling list).
- **Symptom:** `AssertionError: frozenset({'tests/test_demo1a_w1_diagnosis.py'})` -- an "extra
  item" not covered by either `PHASE_TWENTY_THREE_DEMO1A_PATHS` or
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  (`src/hayes_verify/demo1a_profile_ancestry.py`).
- **Root cause:** that test (T-23-52) asserts every `demo1a_`-namespaced path at HEAD, outside
  Phases 20-22, is a member of one of those two sets, both scoped through Phase 27 only. Phase
  28's `tests/test_demo1a_w1_diagnosis.py` (committed by 28-01, `29f47a91e6`) is a
  `demo1a_`-prefixed test file matching neither set, so the completeness assertion -- written
  before Phase 28 existed -- now fails. **This predates 28-03**: 28-01-SUMMARY.md's own listed
  pytest runs never included `tests/test_demo1a_profile_ancestry.py`, so the regression it
  introduced went unobserved until this plan's own, more thorough wave-merge sampling caught it.
  Independently confirmed: `git show 29f47a91e6 --stat` touches only
  `tests/test_demo1a_w1_diagnosis.py` and `tests/test_demo1a_profile_records.py`; neither
  `demo1a_profile_ancestry.py` nor its test file appears in any `files_modified` list across
  28-01 through 28-06.
- **This plan's own new file makes the same failure mode worse once committed.**
  `tests/test_demo1a_phase28_governance.py` also matches the same `demo1a_`-namespace pattern and
  is also outside both declared sets, so after this plan's Task 3 commit the failing assertion's
  extra-items set grows from one path to two. This was not suppressed or worked around; it is
  disclosed here in full.
- **Why not auto-fixed (Rule 4, not Rule 1-3):** two candidate fixes exist, and both carry
  architectural weight and touch files outside this plan's declared scope --
  (a) widening `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is a `src/` change, which
  28-03-PLAN.md's own objective forbids for this plan (H9: "No `src/` change"), and directly
  contradicts 28-RESEARCH.md's own Pitfall 3 against widening that set for a Phase-28-only
  reason; (b) adding a new Phase-28-scoped declared-path set and extending the Phase 23-owned
  completeness test's OR-clause edits a cardinality-pinned test file
  (`tests/test_demo1a_profile_ancestry.py`) named in no plan's `files_modified` list across this
  entire phase (checked directly against 28-03 through 28-06). Neither is a same-file, same-task
  fix; both are genuine design decisions this executor is not authorised to make unilaterally.
- **Disposition:** logged in full, with root cause, both candidate fixes, and a recommended next
  step, in `.planning/phases/28-w1-diagnosis-blocking-ruling/deferred-items.md` (`DI-28-03-01`).
  Not fixed. Not worked around. `tests/test_demo1a_profile_ancestry.py` itself was not modified.
- **Verification commands run, for the record:**
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py`
  -> `1 failed, 24 passed in 272.91s` (background-run; final summary line read, never a piped exit
  code, per H6).

### Auto-fixed Issues

**1. [Rule 3 -- blocking, lint] Three E501 line-length violations in the first draft.**
- **Found during:** Task 1's first `ruff check` run, before any test was executed.
- **Issue:** three lines exceeded the project's 100-column pin
  (`SUBPROCESS_RUN_NAMES` frozenset literal, the `test_no_write_every_phase_twenty_eight_test_file_is_scanned`
  assertion, and the `diff_tree_blobs` call in `test_prediction_commit_adds_exactly_the_two_prediction_files`).
- **Fix:** wrapped each onto multiple lines; no behavior change.
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_phase28_governance.py`
  prints `All checks passed!`; the file's tests still pass afterward.
- **Committed in:** `44268e5c8c` (the only task commit; the fix landed before the first commit,
  so it never appears as a separate diff).

---

**Total deviations:** 1 discovered-and-logged (not fixed, out of scope, Rule 4 territory) and 1
trivial lint auto-fix (Rule 3) applied before the first commit. No scope creep; no `src/` file
touched.

## Issues Encountered

The `tests/test_demo1a_profile_ancestry.py` failure above (`DI-28-03-01`) is the only substantive
issue. Every pytest run in this session (Task 1 `-k no_write` 20 passed, Task 2 `-k prediction` 9
passed, Task 3 `-k commit_order` 6 passed, whole file 31 passed, phase-governance 8 passed,
profile-ancestry 24 passed / 1 failed, profile-boundaries 23 passed, line-length-regression 8
passed) was read from its own log's final summary line; the one run over 60 seconds
(`test_demo1a_profile_ancestry.py`, 272.91s) was backgrounded per H6 and never judged from a
piped exit code. No two pytest processes ran concurrently (H5). No `--basetemp` was used anywhere.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- D28-06, D28-07, D28-08, D28-09 and D28-10 are now backed by named, re-runnable tests, ready for
  28-04's written diagnosis record to cite directly.
- `DI-28-03-01` (§ Deviations above; full detail in `deferred-items.md`) should be picked up as a
  small, explicitly-scoped gap-closure task before this phase's full suite is expected to be
  green end to end -- it is not blocking for 28-04, 28-05 or 28-06 individually (none of those
  plans touches `demo1a_profile_ancestry.py` or its test file either), but it will still be red
  when the phase's own final full-suite gate runs, and the orchestrator should not treat that
  specific failure as new or as caused by a later plan when it appears.
- No blockers to 28-04. `docs/demo1b/DEMO_1B_W1_PREDICTION.json` and `.md` remain byte-unchanged
  since 28-02's commit, confirmed by `test_prediction_files_are_unchanged_since_the_prediction_commit`.

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27*

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_phase28_governance.py`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/deferred-items.md`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-03-SUMMARY.md`
- FOUND: commit `44268e5c8c` (the sole task commit for this plan)
