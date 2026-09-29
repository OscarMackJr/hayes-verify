---
phase: 30-live-transport-proven-offline
plan: 02
subsystem: infra
tags: [governance, ast, import-confinement, sec-23-01, tdd, netblock]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline
    plan: 01
    provides: src/hayes_verify/demo1b_github_transport.py (the one sanctioned urllib call site),
      the six-file demo1b test surface it lands alongside, the SEC-23-01 pin at 37
provides:
  - D30-07's demo1b-scoped network-import confinement gate, additive to (never editing)
    tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined
  - A generalised, row-driven per-module exact import allowlist checker (the Phase 29 CR-02
    fix, ported from a single hard-coded allowlist to a table every later Phase 30 plan adds
    one row to)
  - An environment/log/print ban proven against every src/hayes_verify/demo1b_*.py module
    (the environment half of TRANSPORT-04: the credential is read only in Phase 31's run
    command)
  - A per-test-file netblock-reproduction-line check (Pitfall 5) and a pinned
    sibling-test-helper-import map (visibility into a transitive reach through a test helper)
affects: [30-03, 30-04, 30-05, 30-06, 30-07, 30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Row-driven _module_import_problems(source, row): each landed Phase 30 module gets one
      row in _PHASE_30_MODULE_IMPORTS (plain imports, from imports, hayes_verify submodule ->
      allowed-attribute map); later plans add a row rather than a new checker function."
    - "Offender-vs-sanctioned set-equality gate, copied by pattern from
      tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined:
      the demo1b surface is derived from the tree twice, independently (glob and iterdir), and
      compared for equality before being swept for offenders."
    - "Two always-offending AST markers (<relative>, <unparseable>) folded into the same
      offender set as the eleven network-capable module names, so a relative import or a
      SyntaxError can never pass the gate by accident."

key-files:
  created:
    - tests/test_demo1b_phase30_governance.py
  modified:
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions:
  - "D30-07 implemented exactly as the plan's own § Pre-registered design and § The eight
    tests specify: no design choice was left to this executor's discretion."
  - "pytest was not imported despite being listed among the design's allowed imports: no test
    in this file raises through pytest.raises or needs a custom fixture, and an unused import
    would have failed the P30-H4 ruff gate (F401). The file's actual imports are exactly
    __future__, ast, pathlib and typing -- a subset of the design's ceiling, not a superset."

patterns-established:
  - "The four 'checker' functions (_offending_targets, _module_import_problems,
    _environment_or_log_problems, _docstring_names_the_netblock_flag) are the single points
    later Phase 30 plans extend (a new module's import row, a new test file's docstring) --
    no later plan should need a fifth checker function for this class of governance."

requirements-completed: [TRANSPORT-07, TRANSPORT-04]

# Metrics
duration: ~35min
completed: 2026-09-28
---

# Phase 30 Plan 02: Live Transport, Proven Offline Summary

**D30-07's demo1b network-import confinement gate plus a generalised Phase-29-CR-02-class
per-module import allowlist, an environment/log/print ban, and a netblock-docstring check --
8 named tests, RED genuinely observed against vacuously-stubbed checkers before GREEN.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-28
- **Tasks:** 2/2
- **Files modified:** 2 (1 created, 1 edited)

## Accomplishments

- `tests/test_demo1b_phase30_governance.py`: the eight pre-registered named tests, exact
  names, no parametrize.
  - `test_demo1b_network_capable_imports_are_confined` (D30-07's gate): the demo1b surface,
    derived from the tree, offends exactly at one sanctioned entry --
    `src/hayes_verify/demo1b_github_transport.py` -> `{urllib}` -- and nowhere else.
  - `test_the_network_import_gate_fires_on_planted_sources`: ten planted families (the seven
    forbidden stdlib modules exercised via `subprocess`/`socket`/`urllib`/`http`/`asyncio`,
    both dynamic-import spellings, a relative import, and unparseable source) each yield
    their exact expected offender set; a clean `import json` yields none.
  - `test_the_demo1b_surface_derivation_is_independent_and_non_vacuous`: the glob-based and
    `iterdir`-based derivations agree exactly, are non-empty, name five known real files, and
    both see a planted file in a `tmp_path` tree.
  - `test_every_phase_30_module_imports_only_its_pinned_allowlist`: the one landed 30-01
    module (`demo1b_github_transport.py`) imports only its measured row; the table's keys
    equal `PHASE_30_MODULES_LANDED`, which equals the on-disk set minus `demo1b_contracts.py`.
  - `test_the_import_allowlist_check_fires_on_planted_reaches`: ten planted reaches (a
    disallowed submodule import, an aliased import, an out-of-allowlist attribute read, a
    `getattr` capability-widening call, a bare reference, a dotted root-package reach, an
    unsanctioned submodule, unparseable source, empty source, and a stale never-read
    declared attribute) are all reported; the one clean, fully-used source is not.
  - `test_no_demo1b_module_reads_the_environment_logs_or_prints`: every
    `src/hayes_verify/demo1b_*.py` module (both `demo1b_contracts.py` and
    `demo1b_github_transport.py`) is clean; the four planted arms (`os` import, `logging`
    import, an `environ`/`getenv`/`putenv` name or attribute, a `print` call) are each
    reported.
  - `test_every_demo1b_test_file_names_the_netblock_flag`: every
    `tests/test_demo1b_*.py` file's docstring names the `-p tests.aa4_suite_netblock`
    reproduction line; a docstring without it, and a file with no docstring, are both refused.
  - `test_the_test_helper_imports_are_pinned`: the eight demo1b test-surface files' bare-name
    sibling-`tests/`-module imports match `_SANCTIONED_TEST_HELPER_IMPORTS` exactly (including
    the two transitive Phase 29 reaches through `test_demo1a_certification_gate_record` and
    through `test_demo1b_live_assessment_package_schema`).
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`: `## 30-02 Task 1
  -- RED` (the file's four checker functions stubbed to a vacuous pass; genuine run: `5 failed,
  3 passed in 0.45s` -- a superset of the plan's named positive controls, since the stubbed
  network-import gate also fails the real-surface test, not only its own positive control),
  `## 30-02 Task 1 -- GREEN` (`8 passed in 0.29s`; the aa4 gate re-run at `1 passed, 27
  deselected`; ruff clean after one `E501` fix; the line-length regression gate at `8 passed`;
  `tests/test_demo1a_profile_boundaries.py` at `23 passed`), and `## 30-02 Task 2 -- wave 2
  sampling` (`tests/test_demo1b_*.py` at `176 passed`; the task's own `<verify>` pair at `29
  passed`; all four P30-H9 frozen-bytes commands at their pre-registered output).

## Task Commits

Each task was committed atomically:

1. **Task 1: The governance file, with every positive control observed RED first** -
   `9ef0ca96a2` (test)
2. **Task 2: Wave-2 frozen-bytes sampling** - `fd963c5d6a` (docs)

This plan's own metadata (this SUMMARY.md) is committed separately, alone, per the objective's
instruction.

## Files Created/Modified
- `tests/test_demo1b_phase30_governance.py` - D30-07's gate, the per-module import allowlist
  table, the environment/log ban, the netblock-docstring check, the landed-module pin.
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` - the RED and
  GREEN evidence for Task 1, and the wave-2 sampling record for Task 2.

## Decisions Made
None beyond the plan's own pre-registered design -- every checker function, constant and test
was built exactly to § Pre-registered design and § The eight tests, with the one documented
exception (omitting the unused `pytest` import) recorded above under key-decisions.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Lint] One `E501` line-too-long on the module docstring**
- **Found during:** Task 1, GREEN verification (`ruff check`)
- **Issue:** The docstring's third paragraph named
  `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` as a
  single unbroken inline-code span, putting the line at 107 columns (P30-H4's 100-column cap).
- **Fix:** Reworded the sentence to break the module path and the function name across two
  clauses, keeping both names exact and inspectable.
- **Files modified:** `tests/test_demo1b_phase30_governance.py`
- **Verification:** Re-ran `ruff check` (`All checks passed!`) and the full governance file
  (`8 passed`, unaffected by the docstring wording).
- **Committed in:** `9ef0ca96a2` (Task 1 commit)

---

**Total deviations:** 1 auto-fixed (a lint-only fix, no behavior change).
**Impact on plan:** None on test names, counts, or any pre-registered figure. No scope creep.

## Issues Encountered
None beyond the one auto-fixed lint issue above. The GREEN implementation passed on its first
real run (no production bug this time, unlike 30-01's two Rule-1 fixes) -- the RED run's `5
failed, 3 passed` was genuinely observed against the vacuous stubs, not hand-computed, and
included one more failing test (`test_demo1b_network_capable_imports_are_confined`, test 1)
than the plan's four named positive controls, since the vacuously-stubbed gate necessarily also
fails the real-surface assertion (`src/hayes_verify/demo1b_github_transport.py` really does
import `urllib`). This is recorded verbatim in the ledger rather than reconciled to the plan's
narrower phrasing.

## User Setup Required
None - no external service configuration required. This plan adds a governance test file only;
no network access, credential, or `evidence/` write occurs anywhere in it.

## Next Phase Readiness
- `_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED` and `_SANCTIONED_TEST_HELPER_IMPORTS`
  are ready for 30-03 (`demo1b_live_target_resolution.py`) to add its own row/entry to, per
  P30-H15's landing order.
- The SEC-23-01 pin stays at 37 (no new `src/hayes_verify` module landed this plan); 30-03 is
  pre-registered to take it to 38.
- The aa4 gate (`tests/test_aa4_suite_offline.py`) is untouched and still green, proving D30-07
  is genuinely additive.
- No blockers. No live network, GitHub App, workflow dispatch, or `evidence/` write occurred in
  this plan, consistent with CLAUDE.md § Scope.

## Known Stubs
None. Every checker function this plan built is exercised, in the same commit, by both a
real-surface assertion and a planted positive control proving it is non-vacuous -- the RED/GREEN
ledger records the genuine failing run before the real implementation existed. No hardcoded
empty return reaches a caller unexercised.

## Threat Flags
None. This plan's threat surface is exactly what its own `<threat_model>` (T-30-17..T-30-25)
already names: the demo1b-scoped import gate, the per-module allowlist, the environment/log
ban, the netblock-docstring check, the test-helper-import pin, and the aa4-gate-untouched
check. No file created or modified introduces a network endpoint, auth path, file-access
pattern, or schema change outside that register.

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-28*

## Self-Check: PASSED
- FOUND: `tests/test_demo1b_phase30_governance.py`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-02-SUMMARY.md`
- FOUND: commit `9ef0ca96a2`
- FOUND: commit `fd963c5d6a`
