---
phase: 27-certification-the-closing-review-gate
plan: 06
subsystem: testing
tags: [pytest, certification, replay, demo1a, governance-ledger]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    provides: "27-05's DEMO_1A_CERTIFICATION.json (the certifying commit f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc) and its close_run_failures/suite_bar"
provides:
  - "The one-time certifying full-suite run, read and classified verbatim (3 failed, 3980 passed, 1 skipped)"
  - "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json: full_suite, failure_classification, timeout_rerun (null), v3_0_bar, replay proof, tests_modified_since_phase_start, record_states"
  - "The D27-15 fresh replay's own sealed-file sha256s, recorded before their removal from evidence/"
affects: [milestone-close, aa4-d8-certification]

# Tech tracking
tech-stack:
  added: []
  patterns: ["measurement-record-written-by-scratch-script-never-hand-typed", "sealed-file-removal-by-exact-path-with-os.remove/os.rmdir-only"]

key-files:
  created: [docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json]
  modified: [.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md]

key-decisions:
  - "No divergence: all three failed node ids (DI-26-01, DI-26-02, DI-25-03b) matched the certification's non-fixed close_run_failures exactly; the plan did not stop at ## CERTIFYING RUN DIVERGED"
  - "No DI-26-06 TimeoutExpired appeared (grep -c TimeoutExpired == 0); D27-13's rerun does not apply, timeout_rerun is null"
  - "v3.0 bar: passed_not_smaller true (3980 >= 2481); failures_only_the_two_d2_residuals false, with DI-25-03b as the one extra, already-disclosed UNFIXED_WITHIN_RULES residual"
  - "The replay's all_reproduce read true; the record was written as a success, not ## CERTIFYING REPLAY DID NOT REPRODUCE"

patterns-established:
  - "A certifying-measurement record is built by a bound-interpreter scratch script that reads every verbatim field from files already on disk (the full-suite output, the replay's own stdout), asserting them present rather than retyping them"

requirements-completed: [CERTIFY-03, CERTIFY-01]

# Metrics
duration: 55min
completed: 2026-09-25
---

# Phase 27 Plan 06: Certifying Measurement and Fresh Replay Summary

**One certifying full-suite run (3 failed, 3980 passed, 1 skipped), every failure attributed to the
certification's own disclosed residuals, plus a fresh D27-15 replay (all_reproduce: true) recorded
in `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, with `evidence/` returned to absent.**

## Performance

- **Duration (this dispatch, Tasks 2-3):** ~55 min. Task 1 (preconditions) was committed in a prior
  dispatch at `7f676ac5c1`; the certifying full-suite run itself ran 1:07:43 (4063.47s) in the
  background, launched by the orchestrator per Task 1's own recorded deviation.
- **Started:** 2026-09-25T19:49:19Z (UTC, the full-suite run's own start time).
- **Completed:** 2026-09-25T21:08:34Z (UTC).
- **Tasks:** 2 (Tasks 2 and 3; Task 1 completed and committed in a prior dispatch).
- **Files modified:** 2 (`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` created,
  `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` appended,
  across two commits).

## Accomplishments

- Read the certifying full-suite run's own summary line (`3 failed, 3980 passed, 1 skipped in
  4063.47s (1:07:43)`) and `EXIT=1` line verbatim from the output file, and classified all three
  failed node ids against `docs/demo1a/DEMO_1A_CERTIFICATION.json`'s `close_run_failures` -- every
  one resolved to a disclosed non-`FIXED_IN_PHASE_27` disposition, so the plan did not diverge.
- Confirmed no `DI-26-06` `TimeoutExpired` failure appeared; recorded `timeout_rerun: null`.
- Computed the v3.0 bar comparison honestly from the recorded counts: `passed_not_smaller: true`,
  `failures_only_the_two_d2_residuals: false` (the one extra residual, `DI-25-03b`, already
  `UNFIXED_WITHIN_RULES` since 27-02).
- Ran the D27-15 fresh replay once against the real run root (`EXIT=0`, `all_reproduce: true`),
  computed each sealed file's sha256 before removal, then removed exactly those three files and
  their now-empty parent directories up to and including `evidence/` with a Write-tool scratch
  script using only `os.remove`/`os.rmdir`.
- Wrote `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, the certifying measurement record, with
  every verbatim field copied programmatically from the run's own output files.

## Task Commits

1. **Task 2: certifying run, result** - `af76aff770` (docs)
2. **Task 3: fresh replay and measurement record** - `92176e20b2` (docs)

_Task 1 (preconditions) was committed in a prior dispatch at `7f676ac5c1` and is not repeated here._

## Files Created/Modified

- `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` - the certifying measurement record: full-suite
  result, failure classification, `timeout_rerun: null`, v3.0 bar comparison, the fresh replay's
  output/sha256s/removed paths, `tests_modified_since_phase_start`, `record_states`.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - appended
  `## 27-06 Task 2 -- certifying run, result` and `## 27-06 Task 3 -- fresh replay and measurement
  record` (append-only, 0 deletions in either commit).

## Decisions Made

- **No divergence.** All three failed node ids (DI-26-01, DI-26-02, DI-25-03b) matched the
  certification's own non-`FIXED_IN_PHASE_27` `close_run_failures` set exactly, matching design
  decision 1's pre-registered prediction. The plan proceeded through Task 3 rather than stopping at
  `## CERTIFYING RUN DIVERGED`.
- **The replay reproduced.** `all_reproduce: true` for all three scenarios, so the record was
  written as a normal success, not `## CERTIFYING REPLAY DID NOT REPRODUCE`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] The full-suite output file is not entirely UTF-8**
- **Found during:** Task 3 (writing the measurement record)
- **Issue:** `full_suite_bytes.decode("utf-8")` raised `UnicodeDecodeError` at byte offset 11437 --
  one stray `\xa7` (cp1252 section-mark) byte embedded in a quoted docstring inside the suite's own
  printed failure text. Upstream test output, not something this task writes.
- **Fix:** Decoded with `errors="replace"` only to locate the summary and `FAILED` lines by text.
  `output_sha256` is computed on the file's raw bytes, never on the decoded form, so the recorded
  digest is unaffected. Both `summary_line` and `exit_line` are plain ASCII and were asserted equal
  to the literal already recorded in Task 2's own ledger section.
- **Files modified:** none tracked (scratch script only, `$S/p2706_build.py`).
- **Verification:** the record's `full_suite.output_sha256` matches an independent, direct sha256
  read of the raw output file.
- **Committed in:** `92176e20b2` (Task 3 commit; the record itself, not the fix).

**2. [Rule 1 - Bug] Two `tests_modified_since_phase_start` citation sentences originally read "GREEN"**
- **Found during:** Task 3 (pre-commit acceptance check)
- **Issue:** A first draft cited two ledger section headings verbatim, including the word "GREEN".
  `grep -ci "green" docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` printed `2` against the plan's
  own acceptance criterion of `0` -- the record must describe results only by the runner's own
  words and counts.
- **Fix:** Re-cited the same two ledger sections by task number only ("27-01 Task 2", "27-02 Task 2
  -- DI-25-03a reflowed"), dropping "GREEN" without changing which section is cited or the
  substance of either statement.
- **Files modified:** `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` (caught and fixed before
  the record was written to its final form; no separate commit needed).
- **Verification:** `grep -ci "green" docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` -> `0`.
- **Committed in:** `92176e20b2` (Task 3 commit).

**3. [Rule 3 - Blocking, per project overrides] Task 1's certifying run was launched and read by the orchestrator, not this executor**
- **Found during:** dispatch context (already disclosed by Task 1's own committed deviation)
- **Issue:** An executor session cannot safely remain live for a 1-8 hour background run.
- **Fix:** The orchestrator launched the exact plan command once, and a fresh executor (this one)
  was dispatched to perform Tasks 2 and 3 after the run's own `EXIT=` line appeared. This is a
  procedural substitution of who issues/reads the command, not a change to the command, plugin,
  redirection target or `EXIT=$?` capture.
- **Files modified:** none (procedural).
- **Committed in:** already recorded in Task 1's own ledger section (`7f676ac5c1`); re-noted here
  for completeness since it shapes this dispatch's own start time.

---

**Total deviations:** 3 auto-fixed (2 blocking/procedural, 1 bug caught pre-commit).
**Impact on plan:** None changed the certifying result, the replay's own output, or any digested
path. No scope creep; each fix was procedural or textual only.

## Issues Encountered

None beyond the deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

CERTIFY-03's certifying measurement and D27-15's fresh replay are on the written record. The
certifying commit (`f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`) remains unstale: no digested path
moved (`git diff --quiet f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc HEAD -- <25 digested paths>`
prints `EXIT=0` as of this plan's own final commit). One disclosed residual remains outside the
v3.0 bar (`DI-25-03b`, `UNFIXED_WITHIN_RULES`, unchanged since 27-02) plus the two v3.0-accepted D2
residuals (DI-26-01, DI-26-02) -- all three already carried in the certification's own debt
register and known limitations. Per the objective's explicit instruction, this dispatch does not
update STATE.md, ROADMAP.md or REQUIREMENTS.md, and calls no `gsd-sdk`/`gsd-tools` `state.*`,
`roadmap.*`, `requirements.*` or `phase.*` helper -- those updates, and the milestone-close
decision given three disclosed but unfixed residuals, are for the orchestrator.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*
