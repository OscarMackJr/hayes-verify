---
phase: 27-certification-the-closing-review-gate
plan: 01
subsystem: testing
tags: [pytest, git-hash-object, core.autocrlf, demo1a, reconciliation]

# Dependency graph
requires:
  - phase: 26-assessment-package-orchestration-entry-point
    provides: the Phase 26 close run naming DI-25-01 (x2) and DI-25-02 among its 8 failures
provides:
  - DI-25-01 (both cases) and DI-25-02 closed within the rules (D27-10), via a pinned
    `-c core.autocrlf=true` on every test-code `git hash-object` read
  - The D27-12 judgement ("pinned read, not a weakening") written into the Phase 27 ledger
  - The Phase 27 append-only RED ledger, opened
affects: [27-02, 27-03, 27-04, 27-05, 27-06]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Explicit `-c core.autocrlf=<value>` on every test-code `git hash-object` invocation,
      never relying on the ambient/local `.git/config` value"
    - "RED-phase stub (`raise NotImplementedError`) for a not-yet-implemented helper, used only
      when leaving the name entirely undefined would trip the repository's own `F821` ruff gate"

key-files:
  created:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1a_demo0_byte_unchanged.py
    - tests/test_demo1a_reconciliation.py

key-decisions:
  - "D27-12 implemented by design decision 2: the pinned-clean-filter read is judged not a
    weakening (every assertion keeps its operands and literal; the CRLF-sensitive leg is
    unchanged; new controls prove the pin is load-bearing), and is used instead of a Python
    rederivation (judged a weakening: it would remove git as the independent second party the
    Python-leg test exists to check against)."
  - "DI-25-02 is re-attributed, by measurement, to the same core.autocrlf drift as DI-25-01, not
    to Wave 2D content (48 of 48 untracked rows agree under the pin; 24 of 48 disagree ambient)."

patterns-established:
  - "Pinned git reads in test code: `-c core.autocrlf=true` named as a module-level constant
    (`_PINNED_CLEAN_FILTER`), spelled out fully in the subprocess argv rather than interpolated,
    so a later reader can grep the literal flag."

requirements-completed: [CERTIFY-03]

# Metrics
duration: 25min
completed: 2026-09-25
---

# Phase 27 Plan 01: DI-25-01/02 pinned-read gap closure Summary

**Closed both DI-25-01 failures and DI-25-02 by pinning `-c core.autocrlf=true` on every
test-code `git hash-object` read in the two affected files, judged not a weakening (D27-12), and
opened Phase 27's append-only RED ledger with the RED and GREEN runner lines.**

## Performance

- **Duration:** ~25 min
- **Started:** 2026-09-25T16:47:00Z (approx., first baseline measurement)
- **Completed:** 2026-09-25T17:12:00Z
- **Tasks:** 2 (RED, GREEN)
- **Files modified:** 3 (2 test files modified, 1 ledger created)

## Accomplishments

- DI-25-01 (both `test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob`
  and `test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact`) and DI-25-02
  (`test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row`) all pass
  again, through a pinned `hash-object` read rather than any DEMO-0/Wave 2D file edit or
  `.git/config` write.
- Five new RED controls prove the pin is load-bearing (a CRLF copy/twin reads as the committed
  blob only when pinned `true`, disagreeing when pinned `false`) and still detects a genuine
  content change (a one-byte XOR flip fails through the pinned read), and pin the two call sites
  so a later edit reverting to the ambient read is caught (`test_every_hash_object_read_in_this_
  file_pins_the_clean_filter`, both files).
- `test_no_untracked_twin_content_or_digest_enters_the_record`'s forbidden-digest leg keeps its
  original ambient read and additionally grows to include the pinned digest, per design
  decision 3 -- never swapped.
- The Phase 27 append-only RED ledger (`27-RED-OBSERVATIONS.md`) opened, recording both tasks'
  baselines, the D27-12 judgement verbatim in substance, and both runner summary lines.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED - pinned-read controls, ledger opened** - `82e5c15bf4` (test)
2. **Task 2: GREEN - every hash-object read pins the clean filter** - `05fbf662d2` (fix)
3. **Correction: column-0 DISPOSITION lines** (deviation, Rule 1) - `c6590298a6` (docs)

**Plan metadata:** this commit (docs: complete plan) - see final commit below.

## Files Created/Modified

- `tests/test_demo1a_demo0_byte_unchanged.py` - `_PINNED_CLEAN_FILTER`, `_pinned_hash_object`,
  real `_hash_object_of_bytes`; both `hash-object` call sites now pinned; module docstring's
  `core.autocrlf` paragraph rewritten as a dated, measured statement; five new tests
- `tests/test_demo1a_reconciliation.py` - the same `_PINNED_CLEAN_FILTER` (defined again, not
  imported), `_pinned_hash_objects`, real `_hash_object_of_bytes`; the untracked-row cross-check
  now pinned; the forbidden-digest leg grows to include the pinned digest; two new tests
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - created;
  Phase 27's append-only RED ledger, holding this plan's RED and GREEN sections, the D27-12
  judgement, and the three `DISPOSITION` lines 27-05 will transcribe

## Decisions Made

- **D27-12, implemented by design decision 2** (from `27-01-PLAN.md`, itself implementing the
  developer's verbatim ruling "Research, then planner picks"): pin the clean filter rather than
  rederive in Python or change the environment. Recorded verbatim in substance in the ledger's
  Task 1 section.
- No new developer ruling was needed or sought; this plan implements planner decisions the
  developer already authorized under D27-10/D27-12, not a decision requiring its own gate.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] RED-phase stub added for `_hash_object_of_bytes`, contradicting "do not
add the helpers yet" on its face**
- **Found during:** Task 1
- **Issue:** The plan's Task 1 action says "Do not add the helpers yet," and its acceptance
  criteria separately require "ruff is clean on both test files (H5)." Calling
  `_hash_object_of_bytes` (three call sites across both files) with no definition anywhere in the
  module produces a genuine `F821 Undefined name` finding under this repository's actual ruff
  configuration -- measured directly: six `F821` errors before any stub existed. `_pinned_hash_
  object`/`_pinned_hash_objects` needed no stub, since Task 1's tests only check for their names
  as source-text substrings inside already-existing functions, never call them.
- **Fix:** Declared a minimal `_hash_object_of_bytes(data, *, path, autocrlf)` stub in each file
  that immediately `raise`s `NotImplementedError`, carrying none of Task 2's real behavior (no git
  invocation, no clean-filter logic, no `ValueError` validation). This satisfied ruff while
  keeping every caller's RED genuine (each of the three new tests fails via that exception, not a
  missing symbol). Task 2 then replaced the stub with the real implementation, as originally
  planned.
- **Files modified:** `tests/test_demo1a_demo0_byte_unchanged.py`,
  `tests/test_demo1a_reconciliation.py`
- **Verification:** `ruff check` on both files read `All checks passed!` at both Task 1 and
  Task 2; the RED run still read `9 failed, 178 passed`, matching the plan's pre-registered
  figure exactly.
- **Committed in:** `82e5c15bf4` (Task 1), replaced in `05fbf662d2` (Task 2)

**2. [Rule 1 - Bug] `DISPOSITION` lines committed indented, failing the plan's own grep gate**
- **Found during:** post-Task-2 acceptance verification
- **Issue:** The three `DISPOSITION` lines were authored inside a 4-space markdown code fence in
  the ledger, so each carried 4 leading spaces and did not start at column 0. `grep -c
  "^DISPOSITION DI-2[56]-" 27-RED-OBSERVATIONS.md` read `0`, not the plan's required `3`.
- **Fix:** Per H8 (ledger is append-only; never edit an already-committed section), the indented
  section was left as written and a short correction was appended with identical content at
  column 0.
- **Files modified:**
  `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
- **Verification:** `grep -c "^DISPOSITION DI-2[56]-" 27-RED-OBSERVATIONS.md` now reads `3`;
  `git diff --numstat HEAD~1 HEAD -- 27-RED-OBSERVATIONS.md` read `14  0`, 0 deletions.
- **Committed in:** `c6590298a6`

---

**Total deviations:** 2 auto-fixed (1 blocking/Rule 3, 1 bug/Rule 1)
**Impact on plan:** Both auto-fixes were necessary to satisfy the plan's own stated acceptance
criteria (ruff-clean, and the grep-countable disposition gate); neither touched an existing
assertion's operand or literal, and neither weakened anything CERTIFY-03 cares about.

## Issues Encountered

- The repository's `sweep.py` PostToolUse hook fired on every `Edit` call to both test files,
  reporting "banned discovery token" for strings (`live_evaluat`, `applicability_state`, etc.)
  that were already present in each file **before** this plan touched it -- `aa4_live_evaluator.py`
  is a legitimate, tested path constant (`EXPECTED_COUNTERPART_PATHS`) in the DEMO-0 file, and the
  Phase 15 collision tokens are a deliberate test fixture tuple (`_PHASE_FIFTEEN_TOKENS`) in the
  reconciliation file. This is a pre-existing condition unrelated to any edit in this plan; the
  hook re-scans the whole file's bytes on every edit regardless of diff. No action was taken
  (out of scope: H6 forbids touching either constant), and it is noted here for the record.
- A first attempt to background the RED pytest run nested an extra `&` inside a command already
  passed with `run_in_background: true`, so the tool reported "completed" immediately while
  pytest kept running detached. Caught by checking `tasklist` for a live `python.exe` process
  after the "completed" notification, and resolved by polling the output file for the `EXIT=`
  marker before reading results. No test outcome was affected.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- DI-25-01 (x2) and DI-25-02 are closed and will read green in 27-06's certifying full-suite run.
- The three `DISPOSITION` lines are in the ledger at column 0 and grep-countable, ready for 27-05
  to transcribe into the certification's debt register.
- `tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_
  measurement_commit` (DI-26-04) is unchanged and still failing, as expected -- it is 27-03's own
  remedy (D27-11), not this plan's.
- The environment (`.git/config`, `core.autocrlf=false`) and every DEMO-0/Wave 2D file are
  byte-unchanged; no blocker for 27-02 onward.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*
