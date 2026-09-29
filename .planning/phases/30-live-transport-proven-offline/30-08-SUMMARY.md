---
phase: 30-live-transport-proven-offline
plan: 08
subsystem: testing
tags: [regression-sampling, github-api, live-transport, offline-replay, netblock, phase-end]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline (30-01 through 30-07)
    provides: all seven pre-registered demo1b modules on disk (demo1b_github_transport.py,
      demo1b_live_target_resolution.py, demo1b_live_repository_evidence_provider.py,
      demo1b_live_platform_evidence_provider.py, demo1b_retained_response_writer.py,
      demo1b_retained_response_replay_provider.py, demo1b_evidence_acquisition.py's
      run_live_assessment), the D30-06 SEC-23-01 pin at 43, and the D30-11 routing exemption at 9
provides:
  - The phase-end regression ledger section proving TRANSPORT-07 across the whole Phase 30
    surface and proving the seven new modules changed nothing certified or governed
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Phase 15 lesson (P30-H13) applied at phase end: the full tests/test_demo0_*.py discovery
      set runs only once every module for the phase is on disk, never per-plan"

key-files:
  created: []
  modified:
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions: []

requirements-completed: [TRANSPORT-07, TRANSPORT-01, TRANSPORT-02, TRANSPORT-03, TRANSPORT-04, TRANSPORT-05, TRANSPORT-06]

# Metrics
duration: not precisely tracked (single continuous session); the DEMO-0 background run alone
  took 3939.34s (1:05:39)
completed: 2026-09-29
---

# Phase 30 Plan 08: Phase-End Regression Sampling Summary

**Every certified and governed pin (DEMO-0's 31-file discovery set, DEMO-1A certification and
governance, the aa4 network gate, and all 275 demo1b tests) runs green with all seven Phase 30
modules on disk, proving TRANSPORT-07 holds across the whole phase and that no new module
reclassifies a DEMO-0 component or drifts a frozen byte.**

## Performance

- **Tasks:** 1/1 completed
- **Files modified:** 1 (`.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`)
- **No source or test file was changed by this plan** (by design: D30-08)

## Accomplishments

- Ran the full `tests/test_demo0_*.py` discovery set (31 files) against all seven landed Phase 30
  modules for the first time: `1119 passed in 3939.34s (1:05:39)`, 0 failed, 0 errors. No module
  reclassifies a DEMO-0 component (the Phase 15 lesson holds).
- Ran `tests/test_demo1a_certification.py`: `17 passed in 7.50s`, 0 failed, 0 errors.
- Ran `tests/test_demo1a_phase_governance.py`, `tests/test_demo1a_adoption_manifest.py` and
  `tests/test_demo1a_profile_boundaries.py` in one invocation: `66 passed in 77.36s (0:01:17)`,
  0 failed, 0 errors (module count stays 19; profile boundaries holds 23, nine routing exemptions).
- Ran `tests/test_aa4_suite_offline.py` (the unedited aa4 network gate): `28 passed in 0.83s`,
  0 failed, 0 errors -- D30-07 is additive.
- Ran every `tests/test_demo1b_*.py` file in one invocation: `275 passed in 132.94s (0:02:12)`,
  matching the pre-registered prediction exactly (the 128 Phase 30 tests plus the five Phase 29
  files' 147, collected at `40f3ae0819`). The first attempt hit the known transient Git Bash shell
  error (`fatal error - add_item ... errno 1`, exit `5`); it was re-run once per the documented
  procedure and produced the summary line above.
- Ran `tests/test_lint_line_length_regression.py`: `8 passed in 2.41s`, 0 failed.
- Ran the four P30-H9 frozen-bytes commands: all four print their pre-registered output
  (`EXIT=0`, `tests/test_demo1a_profile_boundaries.py`, `EXIT=0`, `EXIT=0`). Ran the
  `git diff --numstat` command against `tests/test_demo1a_profile_boundaries.py`
  (`38  7  tests/test_demo1a_profile_boundaries.py`) and the SEC-23-01/module-name one-liner,
  which printed `43` and the eight pre-registered `demo1b_*.py` names.
- Ran the plan's own `<verify>` (`tests/test_demo1a_phase_governance.py
  tests/test_demo1a_profile_boundaries.py`): `31 passed in 3.72s` (8 + 23), 0 failed, 0 errors.
- Appended `## 30-08 Task 1 -- phase-end regression` to the RED/GREEN ledger, holding every final
  summary line and command output verbatim, and committed the ledger alone with its explicit path.

## Final SEC-23-01 Figures

`len(outside)` reads **43**; the eight `src/hayes_verify/demo1b_*.py` names are:
`demo1b_contracts.py`, `demo1b_evidence_acquisition.py`, `demo1b_github_transport.py`,
`demo1b_live_platform_evidence_provider.py`, `demo1b_live_repository_evidence_provider.py`,
`demo1b_live_target_resolution.py`, `demo1b_retained_response_replay_provider.py`,
`demo1b_retained_response_writer.py` -- the seven pre-registered P30-H15 modules plus
`demo1b_contracts.py`. The legacy floor stays 35; the D30-11 routing-exemption set (a separate
pinned constant in the same file) stays 9, unchanged from 30-07. Both figures are frozen at the
close of Phase 30, pending a fresh developer ruling.

## Test Names and Summary Lines (verbatim, in run order)

1. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py`
   -- `1119 passed in 3939.34s (1:05:39)`
2. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py`
   -- `17 passed in 7.50s`
3. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_adoption_manifest.py tests/test_demo1a_profile_boundaries.py`
   -- `66 passed in 77.36s (0:01:17)`
4. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_offline.py`
   -- `28 passed in 0.83s`
5. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`
   -- first attempt: transient shell error, exit `5` (no pytest output produced); re-run --
   `275 passed in 132.94s (0:02:12)`
6. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`
   -- `8 passed in 2.41s`
7. The four P30-H9 commands -- `EXIT=0`, `tests/test_demo1a_profile_boundaries.py`, `EXIT=0`,
   `EXIT=0`; numstat -- `38  7  tests/test_demo1a_profile_boundaries.py`; the one-liner -- `43`
   and the eight names above.
8. This task's own `<verify>` -- `31 passed in 3.72s`

Full detail (including the transient-error output, the exact one-liner command text, and every
verbatim command) is in
`.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` under
`## 30-08 Task 1 -- phase-end regression`.

## Task Commits

Each task was committed atomically:

1. **Task 1: Phase-end regression sampling, one process at a time, recorded verbatim** --
   `57f2e81fdc` (docs)

## Files Created/Modified

- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` -- appended
  `## 30-08 Task 1 -- phase-end regression`, the phase-end regression ledger

## Decisions Made

None -- plan executed exactly as written.

## Deviations from Plan

None. The `tests/test_demo1b_*.py` full-glob run hit the known transient Git Bash shell error
(`fatal error - add_item ... errno 1`, exit `5`) on its first attempt -- the identical failure
mode 30-07 Task 2 recorded for the same command. This is a documented, pre-registered transient
condition (P30-H notes), not a deviation: it was re-run once per the documented procedure and
produced the pre-registered `275 passed` result. No fix was applied and no source or test file
was touched, per this plan's own scope boundary (D30-08).

## Issues Encountered

- The `tests/test_demo1b_*.py` glob run's first attempt failed at the shell level (exit `5`,
  Git Bash `add_item` fatal error) before any pytest process started -- resolved by a single
  re-run, as documented above and in the RED/GREEN ledger.

## Known Stubs

None -- this plan writes only ledger prose; no code was created or modified.

## User Setup Required

None -- no external service configuration required. No live GitHub credential or network access
was used or required by anything in this plan; every run was against the offline synthetic corpus
or the repository's own fixture/schema set, under `-p tests.aa4_suite_netblock`.

## Next Phase Readiness

- Phase 30's full surface is proven regression-clean with all seven modules on disk: DEMO-0 (1119
  passed), DEMO-1A certification and governance (17 + 66 passed), the aa4 network gate (28
  passed), and all 275 demo1b tests (matching the pre-registered figure exactly). TRANSPORT-07
  holds across every Phase 30 test; no test opened a network connection.
- SEC-23-01 sits at 43 (eight modules); the D30-11 routing-exemption set sits at 9. Both are
  frozen until a fresh developer ruling.
- No blockers.

## For Phase 31

Phase 31 adds the credential path, the one authorized live run, and the pieces this phase's scope
explicitly excluded (30-07 Next Phase Readiness): the preflight, consumption record, go/no-go
gate, and run command that compose against `run_live_assessment`.

- **Pinned credential variable:** `HAYES_DEMO1B_GITHUB_TOKEN`
  (`src/hayes_verify/demo1b_github_transport.py`'s `CREDENTIAL_ENV_VAR_NAME`). The transport
  module never reads the environment itself; Phase 31's run command is the only place that may
  read this variable and pass it into a `token_provider` callable.
- **Required token permissions:** `("Contents: read", "Metadata: read")`
  (`REQUIRED_TOKEN_PERMISSIONS`, D30-02).
- **The registration's required real repository id:** `LiveTargetRegistration.repository_id`
  must be a real, positive, non-bool `int` -- the numeric GitHub repository id of
  `oscarmackjr-twg/RiskMVP`. Every Phase 30 test uses the synthetic fixture value `999999999`
  (`tests/demo1b_recorded_github.py::REPOSITORY_ID`), which is not the real id. Per T-30-33
  (30-03's threat register, disposition `accept`), the real id is unknown until Phase 31: no agent
  may call the live GitHub API before the go/no-go checkpoint in this milestone, so Phase 31 must
  obtain the real repository id from the developer directly (e.g., during the developer's own
  preflight, as CLAUDE.md's "Scope amendment" § "Who starts it" requires) and construct the real
  `LiveTargetRegistration` from it -- never the synthetic constant.
- **`run_live_assessment`'s signature** (`src/hayes_verify/demo1b_evidence_acquisition.py`):
  `run_live_assessment(*, target_contract, profile, registry, fetch,
  repository_acquisition_paths, run_root, clock, ems_repository_root) -> dict` -- eight
  keyword-only parameters, no token/credential/environment parameter of any kind. Phase 31's run
  command supplies the real `registry` (with the real `repository_id` above), a `fetch` built from
  `demo1b_github_transport.make_fetch(token_provider=..., clock=...)` with the developer-supplied
  token, and the real `target_contract`/`run_root`/`ems_repository_root`.

## Threat Flags

None. This plan changes only planning-ledger prose (`.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`);
no source file, test file, schema, or fixture was created or modified, so no new network endpoint,
auth path, file-access pattern, or schema-adjacent trust boundary was introduced. Every run this
plan performed was read-only regression sampling against already-committed, already-threat-modeled
code, under `-p tests.aa4_suite_netblock`.

## Self-Check: PASSED

- FOUND: `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-08-SUMMARY.md`
- FOUND commit: `57f2e81fdc`

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-29*
