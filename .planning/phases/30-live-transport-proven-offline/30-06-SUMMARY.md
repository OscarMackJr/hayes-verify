---
phase: 30-live-transport-proven-offline
plan: 06
subsystem: infra
tags: [github-api, evidence-acquisition, offline-replay, tdd, live-transport]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline (30-01, 30-03, 30-04, 30-05)
    provides: demo1b_github_transport.py, demo1b_live_target_resolution.py,
      demo1b_live_repository_evidence_provider.py, demo1b_live_platform_evidence_provider.py,
      demo1b_retained_response_writer.py, demo1b_retained_response_replay_provider.py,
      tests/demo1b_recorded_github.py's RecordedFetch/RecordedOpener
provides:
  - acquire_live_evidence (src/hayes_verify/demo1b_evidence_acquisition.py) -- D30-09's live
    acquisition chain, the live counterpart of
    demo1a_evidence_acquisition.acquire_repository_evidence: the same ten-position,
    first-match-wins chain and fourteen-key result shape, with a live marker check
    (EVIDENCE_RECORD_NOT_LIVE_MARKED) at position 7 in place of the fixture orchestrator's own
    marker check
  - SEC-23-01 pin at 43, with demo1b_evidence_acquisition.py added to new_since_phase_23 (now
    eight names) and to PHASE_30_MODULES_LANDED / _PHASE_30_MODULE_IMPORTS -- the seven
    pre-registered demo1b modules (P30-H15) are now all landed
affects: [30-07, 30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Copy-by-pattern, never import: the chain, seams, _call_seam and assembly helpers of
      demo1a_evidence_acquisition.py are reproduced verbatim in demo1b_evidence_acquisition.py
      rather than imported, so the fixture and live orchestrators can diverge at exactly one
      position (the marker check) without either importing the other's capability-free claim
      into question"
    - "Weaken/restore RED evidence over all ten chain positions plus the shared TRANSPORT-05
      read-error test: each predicate was disarmed one at a time with a single `if True: return
      True` inserted at its top, its own named test (or tests) run to a genuine failure, then
      restored by hand with the Edit tool before the next disarm -- satisfying the plan's HARD
      ACCEPTANCE CONDITION that a module-absent ImportError or a vacuously-green first run is not
      acceptable RED evidence"
    - "The live acquisition test file reaches the approved profile only through
      test_demo1a_evidence_acquisition._approved_profile (the Phase 23 gate route), never by
      reading a profile file -- the module under test never touches the profile document"

key-files:
  created:
    - src/hayes_verify/demo1b_evidence_acquisition.py
    - tests/test_demo1b_evidence_acquisition.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions:
  - "CAPABILITY_CONTROL_GATES names three capabilities (acquire_live_evidence,
    LIVE_SOURCE_PREFIX, ACQUISITION_REFUSAL_CODES) each paired with a real top-level test in
    tests/test_demo1b_evidence_acquisition.py, following the same ast-checked convention every
    other Phase 30 module uses"
  - "All ten chain positions (not only the plan's named minimum of position 7 and the read-error
    stop) were individually disarmed and restored for RED evidence, matching the rigor 30-05
    applied to its five refusal codes and two integrity checks"

requirements-completed: [TRANSPORT-05, TRANSPORT-01, TRANSPORT-02]

# Metrics
duration: not tracked (single continuous session)
completed: 2026-09-29
---

# Phase 30 Plan 06: Live Evidence-Acquisition Chain Summary

**`acquire_live_evidence` runs the four live seams through demo1a's own ten-position acquisition
chain and fourteen-key result shape, refusing any record not carrying `live_github_api:` at
position 7, turning every provider read error into a governed stop (TRANSPORT-05), and handing
the demo1a per-control collectors a result they consume unchanged; SEC-23-01 pin 42 -> 43,
completing the seven-module set.**

## Performance

- **Tasks:** 2/2 completed
- **Files created:** 2 (source module, test file)
- **Files modified:** 3 (SEC-23-01 pin, governance rows, RED/GREEN ledger)
- **Tests added:** 20 collected (11 functions, one parametrized with 10 cases)

## Accomplishments

- `acquire_live_evidence` reproduces `demo1a_evidence_acquisition.acquire_repository_evidence`'s
  chain, seams, `_call_seam` and assembly helpers by pattern (never by importing that module),
  differing at exactly one position: chain position 7 checks
  `EVIDENCE_RECORD_NOT_LIVE_MARKED` (every record's `source` starts with `live_github_api:` and
  carries at least one character past it) instead of the fixture marker.
- A provider `read_error` -- from either live seam -- is a governed stop
  (`EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE` / `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE`), never
  treated as an empty-but-successful answer: driven end to end with a `RecordedFetch` override of
  403/`X-RateLimit-Remaining: 0` on the README blob (TRANSPORT-05, orchestrator side).
- The composed happy path over the recorded synthetic corpus acquires both evidence-source
  classes: `EV-0001` (repository, README.md; `docs/SECURITY.md` reported in `missing_paths`),
  `EV-1001` (platform, repository metadata) and `EV-1002` (platform, the one workflow blob),
  matching the pre-registered figures exactly.
- Every one of the ten declared refusal codes is proven load-bearing by its own driving case
  (`test_each_refusal_code_is_load_bearing`, parametrized with the ten pre-registered ids), plus
  a dedicated test for the live-marker's two edge shapes (a `fixture:`-marked record and a record
  whose source is exactly the bare `live_github_api:` prefix).
- The result's fourteen keys and both state tokens (`ACQUISITION_STATE_ACQUIRED`/`_REFUSED`),
  `ACQUIRED_EVIDENCE_SOURCE_CLASSES` and `EVIDENCE_RECORD_REQUIRED_FIELDS` are asserted equal to
  `demo1a_evidence_acquisition`'s own values, and every one of `demo1a_control_collectors`'s 21
  collector functions consumes the live result with `binding_problem is None`, the
  repository-class bundles carrying exactly `EV-0001` and the platform-class bundles carrying
  exactly `EV-1001`/`EV-1002`.
- SEC-23-01: the module lands in the same commit as the pin bump to 43 (from 42), with governance
  rows (`_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED`) and a
  `_SANCTIONED_TEST_HELPER_IMPORTS` entry for the new test file -- the seven pre-registered demo1b
  modules (P30-H15) are now all landed.

## Test Names and Counts

`tests/test_demo1b_evidence_acquisition.py` -- 11 functions, 20 collected, 20 passed:
`test_recorded_live_seams_acquire_both_classes`,
`test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain`,
`test_each_refusal_code_is_load_bearing` (10 parametrized cases: `target_not_resolved`,
`profile_unusable`, `repository_provider_unavailable`, `platform_provider_unavailable`,
`repository_commit_mismatch`, `nothing_acquired`, `record_not_live_marked`, `record_malformed`,
`record_class_out_of_scope`, `record_id_not_unique`),
`test_a_fixture_marked_record_is_refused_as_not_live_marked`,
`test_the_seams_are_each_called_exactly_once`, `test_no_seam_exception_or_non_dict_answer_escapes`,
`test_a_provider_read_error_is_a_governed_stop_never_absence`,
`test_the_result_keys_and_state_tokens_match_the_demo1a_consumers`,
`test_the_demo1a_collectors_consume_the_live_result_unchanged`,
`test_every_acquisition_seam_call_signature_is_zero_argument`,
`test_every_declared_capability_control_names_a_gate_that_exists`.

## RED and GREEN Lines

Full detail, including all ten disarm/restore cycles, is in
`.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` under
`## 30-06 Task 1 -- RED`/`GREEN` and `## 30-06 Task 2 -- wave 6 sampling`. Condensed:

- **Task 1 first-draft run:** `28 passed in 18.58s` (20 + 8) -- fully green, no organic bug. Per
  the plan's HARD ACCEPTANCE CONDITION, each of the ten chain positions was then disarmed one at a
  time and its own named test (or tests) run to a genuine failure, then restored:
  1. `EVIDENCE_TARGET_NOT_RESOLVED` -- `1 failed in 0.90s`
  2. `EVIDENCE_PROFILE_UNUSABLE` -- `1 failed in 0.58s`
  3. `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE` (run together with the TRANSPORT-05 read-error
     test, since both exercise the same predicate) -- `2 failed in 1.55s`
  4. `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE` -- `1 failed in 0.93s`
  5. `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` -- `1 failed in 1.01s`
  6. `EVIDENCE_NOTHING_ACQUIRED` -- `1 failed in 0.90s`
  7. `EVIDENCE_RECORD_NOT_LIVE_MARKED` (the plan's minimum-required position, run together with
     its own dedicated test) -- `2 failed in 1.44s`
  8. `EVIDENCE_RECORD_MALFORMED` -- `1 failed in 0.88s`
  9. `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE` -- `1 failed in 1.05s`
  10. `EVIDENCE_RECORD_ID_NOT_UNIQUE` -- `1 failed in 0.85s`
  Restored GREEN: `28 passed in 19.73s`.
- **Full Task 1 verification set:** `tests/test_demo1a_profile_boundaries.py` -- `23 passed in
  2.31s` (pin now 43). Lint (`src/hayes_verify/demo1b_evidence_acquisition.py`,
  `tests/test_demo1b_evidence_acquisition.py`, `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_demo1b_phase30_governance.py`) -- `All checks passed!` on the first pass, no
  findings. Line-length regression: `8 passed in 2.34s`.
- **Task 2 wave-6 sampling** (all `tests/test_demo1b_*.py` in one invocation): `113 passed in
  20.33s` (93 + 20). Every P30-H9 frozen-bytes command printed its pre-registered output
  (`EXIT=0`, `tests/test_demo1a_profile_boundaries.py`, `EXIT=0`, `EXIT=0`).

## SEC-23-01 Figures

- `len(outside)` was 42 before this plan, is **43** after
  (`demo1b_evidence_acquisition.py` added to `new_since_phase_23`, now eight names).
- `len(outside - new_since_phase_23)` stays `35` (the legacy floor, unchanged).
- `PHASE_30_MODULES_LANDED` (governance) now reads all seven pre-registered modules:
  `demo1b_github_transport.py`, `demo1b_live_target_resolution.py`,
  `demo1b_live_repository_evidence_provider.py`, `demo1b_live_platform_evidence_provider.py`,
  `demo1b_retained_response_writer.py`, `demo1b_retained_response_replay_provider.py`,
  `demo1b_evidence_acquisition.py` -- P30-H15's table is now complete.

## Measured Rows (governance)

`_PHASE_30_MODULE_IMPORTS` addition:

```
"demo1b_evidence_acquisition.py": {
    "plain": frozenset(),
    "from": frozenset({"__future__", "typing"}),
    "hayes": {},
},
```

`_SANCTIONED_TEST_HELPER_IMPORTS` addition: `tests/test_demo1b_evidence_acquisition.py` maps to
`frozenset({"demo1b_recorded_github", "test_demo1a_evidence_acquisition"})`.

## Task Commits

Each task was committed atomically:

1. **Task 1: The live acquisition chain, 20 collected tests, the SEC-23-01 pin at 43 and its
   governance row, one commit** -- `0b79c05b39` (test)
2. **Task 2: Wave-6 frozen-bytes sampling** -- `16e6af1691` (docs)

## Files Created/Modified

- `src/hayes_verify/demo1b_evidence_acquisition.py` -- `acquire_live_evidence`, the four seam
  `Protocol`s, `_call_seam`, the ten-position chain and its predicates, the assembly helpers,
  `CAPABILITY_CONTROL_GATES`
- `tests/test_demo1b_evidence_acquisition.py` -- 20 collected tests
- `tests/test_demo1a_profile_boundaries.py` -- D30-06 pin 42 -> 43, eight-name
  `new_since_phase_23`
- `tests/test_demo1b_phase30_governance.py` -- `PHASE_30_MODULES_LANDED`,
  `_PHASE_30_MODULE_IMPORTS`, `_SANCTIONED_TEST_HELPER_IMPORTS` rows for the new module and test
  file
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` -- RED/GREEN ledger
  for both tasks

## Decisions Made

- `CAPABILITY_CONTROL_GATES` names three capabilities rather than mirroring every other module's
  count, chosen to cover the entry point, the live marker constant, and the derived refusal-code
  tuple -- the three surfaces a reader is most likely to need a starting test for.
- All ten chain positions were individually weakened and restored for RED evidence rather than
  only the plan's named minimum (position 7 and the read-error stop), matching the rigor 30-05
  applied to its own five refusal codes and two integrity checks, so every declared code in this
  module's docstring claim is backed by an observed failure, not an inference from a sibling
  module's proof.

## Deviations from Plan

None -- plan executed exactly as written. The first-draft implementation and tests were correct
together on the first real run (no organic bug caught), so genuine RED evidence was produced by
the weaken/restore protocol the plan's HARD ACCEPTANCE CONDITION requires, exactly as 30-05
recorded when its own first-draft run came up clean.

## Issues Encountered

None.

## Known Stubs

None. The module is fully wired: `acquire_live_evidence` composes four real, capability-bearing
live seams (or, in the parametrized refusal-code tests, degraded stand-ins built from the same
seam shapes) and is proven end to end over the byte-pinned synthetic corpus; no hardcoded empty
value, placeholder text, or unwired data source was introduced.

## User Setup Required

None -- no external service configuration required. This plan builds only offline, recorded-corpus
code; no live GitHub credential or network access is used or required by anything committed here.

## Next Phase Readiness

- `acquire_live_evidence` is available for 30-07's run composition (the go/no-go gate, the
  credential-reading entry command, and the write of the live assessment package) to compose
  against, and for 30-07's `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` addition under D30-11 -- neither
  touched here, per this plan's scope boundary.
- SEC-23-01 sits at 43 with the legacy floor unchanged at 35; the seven pre-registered demo1b
  modules (P30-H15) are now all landed, and no further module addition is pre-registered without
  a fresh developer ruling (D30-08).
- No blockers. Nothing under `evidence/` was touched; no live run, live evidence acquisition, or
  network access occurred at any point in this plan, consistent with CLAUDE.md's Scope section.

## Threat Flags

None. Every new module's network surface (none -- the module imports only `__future__` and
`typing`), the live-marker check, and the read-error governed-stop behaviour are exactly what
this plan's `<threat_model>` (T-30-55 through T-30-62) already names and mitigates; no new
endpoint, auth path, file-access pattern, or schema-adjacent trust boundary was introduced beyond
what those rows cover.

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-29*
