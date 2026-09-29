---
phase: 30-live-transport-proven-offline
plan: 07
subsystem: infra
tags: [github-api, evidence-acquisition, live-package, offline-replay, tdd, live-transport]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline (30-01, 30-03, 30-04, 30-05, 30-06)
    provides: demo1b_github_transport.py, demo1b_live_target_resolution.py,
      demo1b_live_repository_evidence_provider.py, demo1b_live_platform_evidence_provider.py,
      demo1b_retained_response_writer.py, demo1b_retained_response_replay_provider.py,
      demo1b_evidence_acquisition.py's acquire_live_evidence, tests/demo1b_recorded_github.py's
      RecordedFetch/RecordedOpener
provides:
  - run_live_assessment (src/hayes_verify/demo1b_evidence_acquisition.py) -- D30-09's run
    composition (second half): the live resolver, the Phase 23 profile gate, one RetainingFetch,
    acquire_live_evidence, the demo1a collectors/evaluators, and the retained-response writer,
    proven end to end on recorded responses (retention, byte-identical replay, governed stops,
    full token redaction sweep)
  - the D30-11 SEC-23-01 routing exemption (_OUTSIDE_GLOB_ROUTING_EXEMPTIONS 8 -> 9), earned by
    test_the_run_assigns_no_outcome_of_its_own
affects: [30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Copy-by-pattern, never import: run_live_assessment reproduces demo1a_run_entrypoint.
      _run_pipeline's shape (its private helpers _target_binding_of, _authority_binding_of,
      _run_manifest_of, _evidence_records_of, _per_state_counts_of, _split_conditions,
      _refusal_known_limitation) locally rather than importing them, while importing
      demo1a_run_entrypoint itself only for build_input_digest/build_run_id (D26-05's single
      source of run_id derivation)"
    - "_COLLECTORS_BY_CONTROL: all 21 demo1a_control_collectors.collector_ems_ctrl_NNN functions
      referenced explicitly by name in a literal dict, never through getattr/globals, so the
      governance import-allowlist checker can pin every attribute this module reads"
    - "Weaken/restore RED evidence for all four HARD ACCEPTANCE items (the no-outcome spy test,
      the redaction sweep, byte-identical replay, the package-validity refusal), each disarmed
      one at a time, its own named test run to a genuine failure, then restored by hand before
      the next disarm -- matching the discipline 30-05/30-06 established"

key-files:
  created:
    - tests/test_demo1b_live_assessment_run.py
  modified:
    - src/hayes_verify/demo1b_evidence_acquisition.py
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions:
  - "run_live_assessment's `registry` parameter is type-annotated Mapping[tuple[str, str, str],
    object] rather than naming demo1b_live_target_resolution.LiveTargetRegistration directly --
    that attribute is outside the plan's own pre-registered reach for this module, caught by
    tests/test_demo1b_phase30_governance.py::test_every_phase_30_module_imports_only_its_pinned_
    allowlist before any commit"
  - "The twelve separate 'from hayes_verify import <module>' lines were combined into one
    parenthesised from-import block to satisfy ruff's I001 -- an AST-neutral change: the
    governance checker reads one ast.ImportFrom node's names regardless of how many source
    lines carry it, so the per-module reach pin is unaffected"

requirements-completed: [TRANSPORT-04, TRANSPORT-05, TRANSPORT-06, TRANSPORT-07, TRANSPORT-01, TRANSPORT-02]

# Metrics
duration: not tracked (single continuous session)
completed: 2026-09-29
---

# Phase 30 Plan 07: Live Assessment Run, Proven End to End Summary

**`run_live_assessment` composes the live resolver, the Phase 23 profile gate, one
`RetainingFetch`, `acquire_live_evidence`, the demo1a collectors/evaluators, and the
retained-response writer into D30-09's full transaction, proven on the recorded synthetic
corpus: every one of 10 raw responses retained in pre-registered URL order, the package replays
byte-identically offline, three governed-stop scenarios (target refusal, unavailable transport
read, acquisition failure) each still produce a valid governed package, and both synthetic token
shapes are swept clean from every retained byte, the package, `repr`, stdout/stderr and the log.**

## Performance

- **Tasks:** 2/2 completed
- **Files created:** 1 (`tests/test_demo1b_live_assessment_run.py`)
- **Files modified:** 4 (the run composition, the D30-11 routing exemption, the governance rows,
  the RED/GREEN ledger)
- **Tests added:** 15 collected, 15 passed

## Accomplishments

- `run_live_assessment(*, target_contract, profile, registry, fetch,
  repository_acquisition_paths, run_root, clock, ems_repository_root) -> dict` -- exactly the
  eight pre-registered keyword-only parameters, no token/credential/environment parameter --
  walks the plan's own pre-registered ten-step design: a malformed clock instant, a
  schema-invalid target contract, or a non-empty run root each refuse before any fetch; the live
  target resolver and the Phase 23 profile gate run in one `try`, mapping each refusal
  (`LiveTargetResolutionRefusedError`, `LiveTargetResolutionUnavailableError`,
  `ProfileApprovalRefusedError`, `RetainedWriteRefusedError`) to its own exit code and a
  demo1a-shaped `known_limitations` entry, with collection and evaluation skipped but a governed,
  schema-valid package still assembled and written; otherwise the two live seams run over the
  gated documents and `retaining`, `acquire_live_evidence` runs, all 21 `_COLLECTORS_BY_CONTROL`
  collectors run in `CONTROL_BINDINGS` order, applicability is derived from the gated profile's
  own EMS pin, `evaluate_every_control` runs, and WR-06's incompleteness rule applies.
- The pre-registered recorded run (`repository_acquisition_paths=("README.md",
  "docs/SECURITY.md")`, the frozen live target contract fixture, the approved profile, a fixed
  clock, `RecordedFetch`) retains its 10 raw responses in the pre-registered URL order
  (repository, commit, tree for the resolver; commit, tree, README blob for the repository seam;
  repository, commit, tree, `ci.yml` blob for the platform seam), acquires three evidence
  records (`EV-0001`, `EV-1001`, `EV-1002`), and writes a schema- and semantic-valid package with
  21 control results.
- The package replays byte-identically from its own retained responses alone through
  `RetainedResponseReplay`, with every retained artifact consumed exactly once
  (`unconsumed_artifact_ids() == ()`).
- Three governed-stop scenarios each still produce a valid, written package: a target refusal
  (`TARGET_REPOSITORY_SUBSTITUTED`, exit 6, one retained artifact, `NO_CONTROL_RESOLVED`, all six
  counts 0), an unavailable transport read (a 429 on the repository URL, exit 11,
  `TARGET_RESOLUTION_UNAVAILABLE`), and an acquisition failure (a 403/`X-RateLimit-Remaining: 0`
  on the README blob, `acquisition_primary_reason ==
  "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"`, no `PASS`/`FAIL` result) -- never a silent absence
  (TRANSPORT-05).
- The full redaction sweep, over both `SYNTHETIC_FINE_GRAINED_TOKEN` and
  `SYNTHETIC_CLASSIC_TOKEN` and six scenarios (success; 401; 404; 403/remaining-0; a truncated
  tree; a non-JSON blob body), finds neither token, nor `"Bearer "`, nor a
  `github_pat_.../ghp_...`-shaped match anywhere under the run root, in `repr(result)`, in
  captured stdout/stderr, or in the log text -- with the positive control (the opener's own
  recorded `Authorization` header) proving each run genuinely reached a fetch carrying the token.
- The D30-11 routing exemption (`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` 8 -> 9 in
  `tests/test_demo1a_profile_boundaries.py`) is earned by
  `test_the_run_assigns_no_outcome_of_its_own`, which spies on the real
  `demo1a_control_evaluators.evaluate_every_control` and proves the package's `control_results`,
  `per_state_counts` and every condition are exactly the evaluator's own, unchanged.
- SEC-23-01: `demo1b_evidence_acquisition.py` adds no new module (it was already the seventh
  pre-registered module, landed at 30-06), so `len(outside)` stays `43`. The governance
  import-allowlist row for `demo1b_evidence_acquisition.py` widens to the measured reach: twelve
  first-party submodules, each read only at its pre-registered attributes.

## Test Names and Counts

`tests/test_demo1b_live_assessment_run.py` -- 15 collected, 15 passed:
`test_a_recorded_live_run_writes_a_valid_live_package`,
`test_every_raw_response_of_the_run_is_retained_under_the_run_directory`,
`test_the_live_package_replays_from_retained_responses_alone`,
`test_a_target_refusal_writes_a_governed_package`,
`test_an_unavailable_target_read_is_a_governed_stop`,
`test_an_acquisition_failure_is_a_governed_stop_never_absence`,
`test_an_invalid_live_contract_writes_nothing`, `test_a_malformed_clock_instant_writes_nothing`,
`test_a_non_empty_run_root_is_refused_before_any_fetch`,
`test_the_run_assigns_no_outcome_of_its_own` (the D30-11 earning test),
`test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact`,
`test_the_token_sweep_fires_on_a_planted_token`,
`test_the_collector_table_is_derived_from_the_binding_table`,
`test_the_run_entry_accepts_no_token_or_environment_argument`,
`test_every_declared_run_capability_control_names_a_gate_that_exists`.

## RED and GREEN Lines

Full detail is in `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`
under `## 30-07 Task 1 -- RED`/`GREEN` and `## 30-07 Task 2 -- wave 7 sampling`. Condensed:

- **Task 1 first-draft run:** `15 passed in 104.29s` -- fully green, no organic bug. Per the
  plan's HARD ACCEPTANCE CONDITION, each of the four named items was disarmed in turn and its own
  named test run to a genuine failure, then restored:
  1. The no-outcome-of-its-own spy test -- `1 failed in 6.93s` (`assert 8 == 0`: the forced `PASS`
     outcome broke the assembled package's own evidence-citation rule, itself proof the package is
     checked).
  2. The redaction sweep (the checker itself) -- `1 failed in 0.43s`
     (`AssertionError: assert () != ()` on a planted token).
  3. Byte-identical replay -- `1 failed in 13.00s` (`assert first_bytes == second_bytes` failed at
     the byte offset where the two runs' `run_root` paths diverged).
  4. The package-validity refusal -- `1 failed in 6.83s` (`assert 8 == 0`: a corrupted
     `LIVE_PACKAGE_KIND` made `write_live_package` genuinely refuse).
  Restored GREEN: `15 passed in 105.24s`.
- **Two further genuine defects**, caught by the acceptance verification set before any commit
  (Rule 1/Rule 3): `run_live_assessment`'s `registry` parameter reached
  `demo1b_live_target_resolution.LiveTargetRegistration`, outside the plan's pre-registered reach
  -- fixed by widening the annotation to `object`; the new test file was missing from
  `_SANCTIONED_TEST_HELPER_IMPORTS` -- fixed by adding its entry.
- **Full Task 1 verification set:** governance + acquisition `28 passed in 20.80s`; profile
  boundaries `23 passed in 2.63s` (nine routing exemptions). Lint -- one `I001` (twelve
  `from hayes_verify import` lines combined into one block), two `E501`, one `B023` (a test's
  loop-variable binding), all fixed by hand -- `All checks passed!` on the re-run. Combined
  re-verification: `66 passed in 124.27s` (15 + 28 + 23). Line-length regression: `8 passed in
  2.80s`.
- **Task 2 wave-7 sampling:** the full `tests/test_demo1b_*.py` glob -- `275 passed in 127.84s`
  (the five Phase 29 files' `147` plus the Phase 30 demo1b set's `128`); the explicit
  Phase-30-only nine-file list alone -- `128 passed in 125.92s`, matching the pre-registered
  figure exactly (`113` at 30-06 plus this plan's own `15`). Every P30-H9 frozen-bytes command
  printed its pre-registered output (`EXIT=0`, `tests/test_demo1a_profile_boundaries.py`,
  `EXIT=0`, `EXIT=0`).

## Measured Row (governance)

`_PHASE_30_MODULE_IMPORTS["demo1b_evidence_acquisition.py"]` widened to:

```
"plain": frozenset({"re"}),
"from": frozenset({"__future__", "collections.abc", "pathlib", "typing", "hayes_verify"}),
"hayes": {
    "demo1a_applicability_resolution": frozenset({"resolve_every_control"}),
    "demo1a_contracts": frozenset({"CONTROL_OUTCOMES", "document_sha256"}),
    "demo1a_control_collectors": frozenset({"CONTROL_BINDINGS", <21 collector_ems_ctrl_NNN names>}),
    "demo1a_control_evaluators": frozenset({"evaluate_every_control", "run_status_of"}),
    "demo1a_git_reader": frozenset({"resolve_head_commit"}),
    "demo1a_profile_approval_gate": frozenset({"ProfileApprovalRefusedError", "require_approved_profile"}),
    "demo1a_run_entrypoint": frozenset({"build_input_digest", "build_run_id"}),
    "demo1b_contracts": frozenset({"live_target_contract_errors"}),
    "demo1b_live_target_resolution": frozenset({
        "LiveTargetResolutionRefusedError", "LiveTargetResolutionUnavailableError",
        "require_resolved_live_target",
    }),
    "demo1b_live_repository_evidence_provider": frozenset({"LiveRepositoryEvidenceSource"}),
    "demo1b_live_platform_evidence_provider": frozenset({"LivePlatformEvidenceSource"}),
    "demo1b_retained_response_writer": frozenset({
        "RetainedWriteRefusedError", "RetainingFetch", "write_live_package",
    }),
},
```

`_SANCTIONED_TEST_HELPER_IMPORTS` addition: `tests/test_demo1b_live_assessment_run.py` maps to
`frozenset({"demo1b_recorded_github", "test_demo1a_evidence_acquisition",
"test_demo1a_applicability_resolution"})`.

## D30-11 Citation

`.planning/phases/30-live-transport-proven-offline/30-CONTEXT.md` § "Addendum 2026-09-28 -- ruling
after planning" records the developer's verbatim selection: "**D30-11 The live orchestrator is
added to the routing exemptions, earned by a test** ('Exempt it, proven (Recommended)')." Task 1
step 0 confirmed this on record before any edit
(`grep -c "^- \*\*D30-11" .planning/phases/30-live-transport-proven-offline/30-CONTEXT.md` printed
`1`). Implemented exactly as option A: `demo1b_evidence_acquisition.py` added to
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` in `tests/test_demo1a_profile_boundaries.py` (8 -> 9), earned by
`tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own`.

## Per-State Counts of the Recorded Run (observed, not predicted)

Captured by running `run_live_assessment` over the pre-registered recorded-run inputs in a
throwaway temp directory (never under the repository), read through `./.venv/Scripts/python.exe`:

```
exit_code: 0
per_state_counts: {"AUTHORITY_GAP": 0, "FAIL": 0, "HUMAN_REVIEW_REQUIRED": 0,
                    "NOT_APPLICABLE": 0, "PASS": 0, "UNSUPPORTED": 21}
run_status: NO_CONTROL_RESOLVED
retained_artifact_ids: RESP-0001 .. RESP-0010 (10)
evidence_record_ids: EV-0001, EV-1001, EV-1002
```

All 21 controls resolve `UNSUPPORTED` -- consistent with
`demo1a_control_evaluators`'s own documented behaviour ("No per-control pass criterion is declared
anywhere in this milestone's source artifacts"; every clean bundle still stops at
`EVALUATION_CRITERION_UNDECLARED`), and `run_status_of` therefore reports `NO_CONTROL_RESOLVED`
(zero of the three resolved-outcome tokens). This is the same shape DEMO-1A's own healthy fixture
runs report at the current EMS pin (D22-07), now reproduced end to end over the live transport's
recorded synthetic corpus.

## Task Commits

Each task was committed atomically:

1. **Task 1: Check D30-11, then the run composition, 15 end-to-end tests, the routing exemption
   and the widened governance row, one commit** -- `8fa6efee4f` (test)
2. **Task 2: Wave-7 frozen-bytes sampling** -- `1d5b902305` (docs)

## Files Created/Modified

- `tests/test_demo1b_live_assessment_run.py` -- 15 collected tests
- `src/hayes_verify/demo1b_evidence_acquisition.py` -- `run_live_assessment` and its
  exit/refusal vocabulary, `_COLLECTORS_BY_CONTROL`, the pattern-reproduced assembly helpers,
  `RUN_CAPABILITY_CONTROL_GATES`
- `tests/test_demo1a_profile_boundaries.py` -- D30-11's `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` 8 -> 9
- `tests/test_demo1b_phase30_governance.py` -- the widened `_PHASE_30_MODULE_IMPORTS` row for
  `demo1b_evidence_acquisition.py`, and the new test file's `_SANCTIONED_TEST_HELPER_IMPORTS` entry
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` -- RED/GREEN ledger
  for both tasks

## Decisions Made

- `run_live_assessment`'s `registry` parameter is typed `Mapping[tuple[str, str, str], object]`
  rather than naming `demo1b_live_target_resolution.LiveTargetRegistration` in the annotation --
  the plan's own pre-registered reach for that submodule names only
  `LiveTargetResolutionRefusedError`, `LiveTargetResolutionUnavailableError` and
  `require_resolved_live_target`; the governance test caught the extra reach before any commit.
- The twelve `from hayes_verify import <module>` lines were combined into one parenthesised
  from-import block to satisfy ruff's `I001` -- an AST-neutral change the governance checker
  reads identically either way.

## Deviations from Plan

None beyond the two auto-fixed issues named above (both Rule 1/Rule 3, caught and fixed before any
commit, documented in the RED ledger's Task 1 section) -- the plan's own pre-registered design,
test names and counts were implemented exactly as written.

## Issues Encountered

- The full `tests/test_demo1b_*.py` glob run hit the transient shell error P30-H notes
  (`fatal error - add_item ... errno 1`, exit `5`) on its first attempt; re-run once, as
  documented, and it completed normally.

## Known Stubs

None. `run_live_assessment` is fully wired end to end: it composes real, capability-bearing live
seams (proven over the byte-pinned synthetic corpus, never a live network call), writes a genuinely
schema- and semantic-valid package, and every governed-stop path still produces a real, written,
valid package rather than a placeholder or an unwired stand-in.

## User Setup Required

None -- no external service configuration required. This plan builds only offline, recorded-corpus
code; no live GitHub credential or network access is used or required by anything committed here.
Nothing under `evidence/` was touched; no live run, live evidence acquisition, or network access
occurred at any point in this plan, consistent with CLAUDE.md's Scope section.

## Next Phase Readiness

- `run_live_assessment` is available for Phase 31's own preflight, consumption record, go/no-go
  gate and run command to compose against -- none of those four pieces is added here, per this
  plan's own scope boundary (D30-09's second half is complete; Phase 31 adds only the credential
  path and the one authorized live run).
- SEC-23-01 sits at 43 (unchanged); `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` sits at 9, both frozen
  until a fresh developer ruling.
- No blockers.

## Threat Flags

None. Every new surface this plan introduces -- the retaining-fetch write under the caller's own
run directory, the live-package write, the credential-free run-entry signature, and the routing
exemption itself -- is exactly what this plan's `<threat_model>` (T-30-63 through T-30-74) already
names and mitigates by a named test; no new endpoint, auth path, file-access pattern, or
schema-adjacent trust boundary was introduced beyond what those rows cover.

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo1b_evidence_acquisition.py`
- FOUND: `tests/test_demo1b_live_assessment_run.py`
- FOUND: `tests/test_demo1a_profile_boundaries.py`
- FOUND: `tests/test_demo1b_phase30_governance.py`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-07-SUMMARY.md`
- FOUND commit: `8fa6efee4f`
- FOUND commit: `1d5b902305`
- FOUND commit: `3542a66399`

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-29*
