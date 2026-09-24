---
phase: 26-assessment-package-orchestration-entry-point
plan: 09
subsystem: assessment-package entry point
tags: [entry-01, entry-02, gap-closure, cr-01, wr-07, sec-23-01, structural-control]
requires: [26-08]
provides:
  - "_run_pipeline builds the profile seam and the target seam from the documents the two gates returned, and derives applicability from the gated profile's EMS pin (CR-01)"
  - "run_assessment and replay_sealed_package accept no profile seam, target seam, applicability records or repository root; replay has no ** catch-all"
  - "REPOSITORY_ROOT as the fixed Phase 23 authority anchor; --repository-root removed from main (WR-07)"
affects: [26-10, 26-11, 26-12]
tech-stack:
  added: []
  patterns:
    - "Derive every seam a pure stage consumes from the gate's returned document, rather than comparing a caller's seam against it"
    - "A cannot-be-supplied control asserts the TypeError names the forbidden keyword, so an unrelated TypeError cannot satisfy it"
key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_run_entrypoint.py
    - tests/test_demo1a_golden_package_sweep_coverage.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "The disagreeing-seam test's replay legs pass a minimal sealed document holding only the two content inputs replay reads. After GREEN the call is rejected at argument binding, before either input is read."
  - "The disagreeing-seam test collects all four legs' messages before asserting, so the RED record quotes every leg instead of only the first."
  - "The golden test file's now-unused applicability-resolution and target-resolution imports were removed with the helper and the target seam that used them."
metrics:
  duration: "about 35 minutes"
  completed: 2026-09-24
  tasks: 2
  files: 4
---

# Phase 26 Plan 09: The pipeline runs on what the gates approved (CR-01, WR-07) Summary

`_run_pipeline` now builds the profile seam and the target seam the collectors receive as closures
over the documents `require_approved_profile` and `require_resolved_target` returned. It derives
the applicability records the evaluators receive from the gated profile's own EMS pin and control
ids. No caller can supply any of the three. The Phase 23 gate's trust anchor is always
`REPOSITORY_ROOT`, and `main` no longer has a `--repository-root` flag.

**This plan claims no observed outcome difference.** The orchestrator measured three forgeries
sealing byte-identical packages, because every control resolves APPLICABILITY_UNRESOLVED. The
enforcing tests are structural: a disagreeing seam cannot be supplied, and the seams actually used
derive from the gated documents.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `18394f2576` | test(26-09): RED - CR-01/WR-07 structural controls and callers on the new signature |
| 2 (GREEN) | `592f10232c` | fix(26-09): GREEN - seams and applicability built from the gated documents, pinned anchor |

## New signatures

    run_assessment(*, target_contract, profile, registry, run_root, clock,
                   repository_evidence_provider, platform_evidence_provider, ems_repository_root)

    replay_sealed_package(sealed, *, registry, run_root, clock,
                          repository_evidence_provider, platform_evidence_provider,
                          ems_repository_root)

`_run_pipeline` takes the same keywords as `run_assessment`.

## RED (Task 1)

`tests/test_demo1a_run_entrypoint.py` collected 20 tests before this plan and 26 after it.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    16 failed, 9 passed, 1 skipped in 53.05s

The six new tests all failed:

- The signature test: `AssertionError: ['applicability_records', 'profile_provider',
  'repository_root', 'target_provider']`.
- The replay signature test: `AssertionError: ['providers']`.
- `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` failed on its keyword-name
  assertion. Every leg raised a `TypeError` that named `ems_repository_root`:

      E  AssertionError: {'replay_sealed_package/profile_provider': "_run_pipeline() got an unexpected keyword argument 'ems_repository_root'", 'replay_sealed_package/target_provider': "_run_pipeline() got an unexpected keyword argument 'ems_repository_root'", 'run_assessment/profile_provider': "run_assessment() got an unexpected keyword argument 'ems_repository_root'", 'run_assessment/target_provider': "run_assessment() got an unexpected keyword argument 'ems_repository_root'"}
      E  assert 'profile_provider' in "run_assessment() got an unexpected keyword argument 'ems_repository_root'"

- The collectors test and the evaluators test failed on the call shape:
  `TypeError: run_assessment() got an unexpected keyword argument 'ems_repository_root'`.
- The anchor test failed because the flag was accepted. The run then read the missing contract
  file and raised `FileNotFoundError`, not `SystemExit(2)`.

The 10 migrated callers failed with the same `TypeError`. The byte-unchanged pin test and the
stdout test passed, because neither passes the new signature.

## GREEN (Task 2)

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 85 passed, 1 skipped in 298.34s (0:04:58)

| File | Collected before | Collected after | Result |
|------|------------------|-----------------|--------|
| `tests/test_demo1a_run_entrypoint.py` | 20 | 26 | 25 passed, 1 skipped (the existing root-commit skip) |
| `tests/test_demo1a_golden_package_sweep_coverage.py` | 6 | 6 | 6 passed |
| `tests/test_demo1a_profile_boundaries.py` | not edited | not edited | 23 passed |
| `tests/test_demo1a_phase_governance.py` | not edited | not edited | 8 passed |
| `tests/test_demo1a_phase26_governance.py` | not edited | not edited | 17 passed |
| `tests/test_lint_line_length_regression.py` | not edited | not edited | 6 passed, 2 failed (baseline) |

- **Goldens.** `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` passes against the
  unchanged committed goldens, with the same stripped pointers as before.
  `git diff --quiet -- tests/fixtures/demo1a/golden` exits 0. No golden was regenerated.
- **Profile boundary.** `test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate`
  passes.
- **Line-length gate.** Before the first edit and after the last run, it fails on exactly the same
  two ids: `test_no_tracked_python_file_carries_an_over_length_line` and
  `test_the_gate_surface_and_the_ruff_config_reach_agree`. Neither output names a file this plan
  edits.
- **Frozen surface.** `grep -c '"--repository-root"' src/hayes_verify/demo1a_run_entrypoint.py`
  reads 0. `git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py
  pyproject.toml` exits 0.

## How each threat row is enforced

- **CR-01 (T-26-88, T-26-89, T-26-91).**
  - `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` calls both functions with the
    new signature plus `profile_provider` or `target_provider`, and asserts the `TypeError` names
    that keyword.
  - Two signature tests check both functions, and the replay one also checks for a `VAR_KEYWORD`
    parameter.
  - `test_the_collectors_receive_seams_built_from_the_gated_documents` records what
    `assemble_control_evidence` receives. The profile seam answers with the gated profile's
    canonical bytes, and the target seam answers with the resolved contract's name and commit and
    a `None` refusal. The two evidence seams are the caller's objects, by identity.
- **CR-01 (T-26-90).** `test_the_evaluators_receive_applicability_derived_from_the_gated_profile_pin`
  asserts that the records the evaluators receive equal an independent derivation made with
  `EMS_ROOT`. That derivation is asserted non-empty first.
- **WR-07 (T-26-92).** There is no refusal code, because the flag no longer exists. Passing
  `--repository-root` to `main` is an argparse usage error, `SystemExit` with code 2, raised before
  any file is read. `test_the_authority_anchor_is_pinned_to_this_repository` asserts that exit
  code. It also asserts that a library run's `hayes_commit` equals
  `git_reader.resolve_head_commit(repository_root=entrypoint.REPOSITORY_ROOT)`. The library
  function has no repository-root parameter, which the signature test asserts.
- **T-26-93.** Repository evidence read at another commit is refused by the existing
  `tests/test_demo1a_evidence_acquisition.py::test_a_repository_seam_bound_to_another_commit_refuses_the_acquisition`.
  Now that the target seam comes from the resolved contract, that check applies to every entry-point
  run. This plan did not re-run that file.

## Deviations from Plan

1. **[Rule 3 - Blocking] The disagreeing-seam replay legs use a minimal sealed document.** At RED,
   no sealed package can be produced through the new signature, because `run_assessment` rejects
   `ems_repository_root`. Building one through `_seal_and_seams` would have made the test error
   before the keyword-name assertion, which the acceptance criterion forbids. The legs pass
   `{"target_binding": {"target_contract": contract}, "authority_binding":
   {"supported_control_profile": profile}}`, which holds the two inputs replay reads. The
   docstring states this. Commit `18394f2576`.
2. **[Rule 1 - Unused code] Two imports were removed from the golden test file.**
   `demo1a_applicability_resolution` was used only by the deleted `_golden_applicability_records_for`.
   `demo1a_target_resolution` was used only by the removed target seam. The lint would otherwise
   report both as unused. Commit `592f10232c`.
3. **The verify command was run with `-rA` added,** so that per-file counts could be read from the
   output. It selects nothing different.

`ruff format --check` reports two pre-existing formatting differences in
`tests/test_demo1a_run_entrypoint.py`, at the platform-seam constructor and at an assertion in
`test_the_determinism_check_fires_against_an_unsorted_emission`. Both lines were formatted the same
way before this plan. They were not reformatted, because the lint contract here is `ruff check` on
the edited files only.

## Known Stubs

None.

## Threat Flags

None. This plan removes caller-controlled surface and adds none.

## Self-Check: PASSED

- `src/hayes_verify/demo1a_run_entrypoint.py`, `tests/test_demo1a_run_entrypoint.py`,
  `tests/test_demo1a_golden_package_sweep_coverage.py` and the ledger all exist and hold 0 CR
  bytes.
- Commits `18394f2576` and `592f10232c` exist on `planning/aa4-d8-milestone`.
- The ledger grew from 59364 to 67637 bytes with 0 deleted lines. Its first 59364 bytes, and so its
  reviewed 39569-byte prefix, are unchanged.
- The porcelain count is 265, the same as before the plan.
