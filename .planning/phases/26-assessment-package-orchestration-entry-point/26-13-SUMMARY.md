---
phase: 26-assessment-package-orchestration-entry-point
plan: 13
subsystem: demo1a-assessment-package
tags: [run-root, confinement, IN-05, R26-02, gap-closure]
requires:
  - "26-07: the hard-link publish and PACKAGE_ALREADY_SEALED in the package writer"
  - "26-08: the writer's link-following confinement walk"
  - "26-10: the stdout/stderr contract and the named exit codes"
  - "26-12: the current entry point and goldens"
provides:
  - "RUN_OUTPUT_ROOT = REPOSITORY_ROOT / evidence / demo1a_runs, read at call time via _run_output_root()"
  - "_run_root_segments(run_root, *, output_root): a lexical containment check refusing PATH_OUTSIDE_ROOT"
  - "An optional run_root on run_assessment, _run_pipeline, replay_sealed_package and --run-root, defaulting to evidence/demo1a_runs/<run_id>/"
affects:
  - src/hayes_verify/demo1a_run_entrypoint.py
  - tests/test_demo1a_run_entrypoint.py
  - tests/test_demo1a_golden_package_sweep_coverage.py
  - tests/test_demo1a_phase26_governance.py
tech-stack:
  added: []
  patterns:
    - "A module-level output root read through a call-time accessor, redirected per test by an autouse monkeypatch"
    - "A real-process test that writes to a real ignored directory snapshots it first and cleans up in a catch-nothing finally, with unlink and rmdir only"
key-files:
  created:
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-13-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_run_entrypoint.py
    - tests/test_demo1a_golden_package_sweep_coverage.py
    - tests/test_demo1a_phase26_governance.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "Planner decision 1: the confinement lives in _run_pipeline, so the library functions and the module-execution surface refuse alike."
  - "Planner decision 2: with no run root, the per-run directory is <run_id>; same-second runs over the same inputs collide and the second is refused PACKAGE_ALREADY_SEALED."
  - "Planner decision 3: the existing PATH_OUTSIDE_ROOT code and EXIT_SEAL_REFUSED are reused; no new code and no new exit."
metrics:
  duration: "about 25 minutes (22:43 to 23:08 local)"
  completed: 2026-09-24
  tasks: 3
  files: 6
---

# Phase 26 Plan 13: Every package seals under evidence/demo1a_runs/ (R26-02, IN-05)

Plan 26-13 implements R26-02, the developer's ruling recorded in `26-CLOSE-RULINGS.md` (selected
verbatim: "Gap-close IN-05 (Recommended)"). A run given no run root now seals its package at
`evidence/demo1a_runs/<run_id>/package.json`, whether it runs through the library functions or
the module-execution surface. A run root that does not resolve under `evidence/demo1a_runs/` is
refused `PATH_OUTSIDE_ROOT` with `EXIT_SEAL_REFUSED`, before anything is written. A link under
the run-output root that escapes it is refused by the writer's own confinement walk, because the
writer is now always rooted at the run-output root. The exit codes, the seal refusal vocabulary,
D3, D26-05, the stdout/stderr contract and the committed goldens are unchanged.

The three design decisions this plan follows are planner decisions under R26-02, not developer
rulings. They are listed in the frontmatter.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `ff9ba97060` | test(26-13): add failing tests for the R26-02 run-output root |
| 2 (GREEN) | `76d0e5d0dc` | feat(26-13): seal every package under the R26-02 run-output root |
| 3 (close-out) | recorded in the completion report | docs(26-13): close-out ledger section and SUMMARY |

## The new run-root contract

- `RUN_OUTPUT_ROOT: Final[Path] = REPOSITORY_ROOT / "evidence" / "demo1a_runs"`, read at call
  time through `_run_output_root()` and never bound as a default argument.
- `run_assessment`, `_run_pipeline` and `replay_sealed_package` take `run_root: Path | None =
  None`. `main`'s `--run-root` is optional, with `default=None`.
- With no run root, the seal is `writer.seal_package(package, segments=(run_id, "package.json"),
  root=_run_output_root())`.
- With a run root, `_run_root_segments(run_root, output_root=_run_output_root())` compares
  `os.path.abspath` forms. It uses `Path` equality or `.parents` membership, never realpath and
  never a string prefix. Outside the root it raises `PackageSealRefusedError(PATH_OUTSIDE_ROOT,
  ...)` inside the existing seal `try`. Inside the root it returns the run root's parts, and the
  writer is called with those parts plus `"package.json"`, rooted at the run-output root.
- A run root equal to the run-output root is accepted. Its package sits at
  `evidence/demo1a_runs/package.json`.
- A stage refusal still governs the exit code, and an outside-root seal refusal is reported beside
  it (WR-05).
- The default run's directory is not printed. It can be derived from the `run_id` inside the
  stdout bytes.

## Test evidence

Before this plan, the three directly edited test files collected 68 tests: the entry-point file
38, the golden file 13, and the phase-26 governance file 17. These figures come from
`26-12-SUMMARY.md` and agree with the RED arithmetic below. After this plan they collect 80:
49, 13 and 18.

- **Baselines (Task 1, before any edit):** porcelain 265; `evidence/` absent; `raising=False` 0
  and 0; the line-length gate failing on exactly `test_no_tracked_python_file_carries_an_over_length_line`
  and `test_the_gate_surface_and_the_ruff_config_reach_agree` (2 failed, 6 passed).
- **RED (Task 1):** 11 failed, 68 passed, 1 skipped in 166.79s. The failing set is exactly the
  eleven planned cases. Each failure reason is quoted in the ledger section
  `## 26-13 Task 1 -- R26-02 run-output root, RED`. The golden file passed 13 of 13, and both
  positive-control cases passed.

      ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py

- **GREEN (Task 2):** 2 failed, 169 passed, 1 skipped in 188.89s, over 172 collected. Per file:
  entry point 48 passed and 1 skipped; golden 13 of 13; phase-26 governance 18 of 18; profile
  boundaries 23 of 23; phase governance 8 of 8; writer 34 of 34; run-record sink 19 of 19;
  line-length 6 passed and 2 failed, on the baseline ids only.

      ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_assessment_package_writer.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

- **Task 3 verify, with this SUMMARY in place:** see `## Close-out` below.

## Counted pins that did not move

- `SEAL_REFUSAL_CODES` stays at 8, and the exit codes stay `(0, 6, 7, 8, 9, 10)`.
- D3 stays at 3 pointers, and `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` stays at 24.
- `_PLAN_FILES` stays at `range(1, 6)`.
- `EXPECTED_GOLDEN_FILES` stays at 4, and the ledger prefix pin stays at 39569 bytes, with sha256
  `97505d59…` re-checked after each of the three appends.
- `git diff --quiet -- tests/fixtures/demo1a/golden` exits 0, and so does
  `git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml schemas src/hayes_verify/demo1a_assessment_package_writer.py`.
- `grep -c "raising=False"` reads 0 and 0 in the two redirecting test files, matching the
  baseline.

## Close-out

- Porcelain read 265 after the Task 2 commit, equal to the baseline.
- `evidence/` was absent at the baseline and is absent now. A bound-interpreter one-liner reported
  `evidence exists: False`, so no `demo1a_runs/<run_id>` directory remains.
- `tests/fixtures/must-not-exist-26-13` does not exist.
- The ledger grew from 93480 to 101352 bytes over three appended sections, with 0 deleted lines
  and 0 CR bytes.

The Task 3 verify command, with this SUMMARY in place:

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

    2 failed, 43 passed in 4.61s

Per file: phase-26 governance 18 of 18, with 0 new exemptions, so
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` is still 24. The run-record sink passed 19 of 19, including
its `Path("evidence").exists() is False` assertion. The line-length gate had 6 passed and 2
failed, on the baseline ids only. The exit code is 1 by construction, and it was read without a
pipe.

## Known consequence

A later re-run of plan 26-12's golden-regeneration scratch script will now get a
`PATH_OUTSIDE_ROOT` seal refusal. That script runs outside the test runner and passes a
scratchpad run root. The builder still returns the package, so regeneration is unaffected, but
whoever runs it should expect the refusal.

## Deviations from Plan

1. **An extra assertion in the stage-refused test.** The test also asserts
   `result["sealed"] is False`, which the plan did not list. That assertion is the one that failed
   at RED: the exit code was already 6, and the package was sealed outside.
2. **The outside-root test asserts `stage_refusal is None` for all three cases.** The plan asked
   for the traversal case. The other two cases also run over a registered fixture, so the stronger
   assertion holds for all three.
3. **The cleanup order when an unexpected entry is found.** If a new entry under the real run root
   is anything other than a sealed run directory, the cleanup raises `AssertionError` before trying
   to remove `evidence/demo1a_runs/` and `evidence/`. Those directories would not be empty, so
   `os.rmdir` would fail anyway, and nothing is removed for the unexpected entry. The cleanup lives
   in two helpers, `_is_sealed_run_directory` and `_remove_new_sealed_run_directories`. The first
   also rejects a link or a junction.
4. **Porcelain between the Task 1 edits and the Task 1 commit read 268.** The three edited test
   files showed as modified tracked paths. The count returned to 265 at each commit. The plan's
   "still reads the baseline" is read as holding once the plan's own files are committed, which is
   how Task 3's criterion is worded.
5. **The before count of 68 was not measured by a collection run at the starting commit.** It
   comes from the per-file figures in `26-12-SUMMARY.md` (38, 13 and 17), and it matches the RED
   result: 80 collected, less the 12 new cases, is 68.
6. **Environment.** Git Bash died once with the known `add_item ... errno 1` error during a
   read-only check. The check was re-run and gave the same state.

No deviation touched a frozen file, a golden, the ledger's reviewed prefix, or a tracking file.

## Threat register

| Threat | Enforcing check | Status |
|--------|-----------------|--------|
| T-26-126 | `test_a_run_root_outside_the_run_output_root_is_refused` (3 cases), `test_the_run_root_check_refuses_a_tracked_repository_path_without_io` | RED then GREEN |
| T-26-127 | `test_a_link_under_the_run_output_root_that_escapes_it_is_refused` | RED then GREEN |
| T-26-128 | `test_a_run_without_a_run_root_seals_under_the_run_output_root_by_run_id`, `test_main_without_a_run_root_seals_under_the_run_output_root`, `test_the_run_output_root_is_the_gitignored_run_root` | RED then GREEN |
| T-26-129 | `test_two_same_second_default_runs_collide_and_the_second_is_refused` | RED then GREEN |
| T-26-130 | `test_a_run_root_inside_the_run_output_root_is_accepted` (2 cases) | GREEN throughout |
| T-26-131 | `test_a_stage_refused_run_outside_the_run_output_root_keeps_the_stage_exit_code` | RED then GREEN |
| T-26-132 | the rewritten `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`, and `tests/test_aa4_run_record_sink.py` | GREEN; `evidence/` absent |
| T-26-133 | `test_the_run_output_root_is_the_gitignored_run_root`; `raising=False` removed | GREEN |
| T-26-134 | `test_the_seal_refusal_vocabulary_is_exactly_eight_codes`, `test_the_named_exit_codes_are_distinct_and_pinned` | GREEN, unedited |
| T-26-135 | the D3 pin, the golden reproduction test, the byte-unchanged pin, and both `git diff --quiet` commands | GREEN, exit 0 |
| T-26-136 | accept | unchanged |
| T-26-137 | `test_the_ignored_run_root_is_off_the_sweep_surface`, and the check-ignore leg of the new pin | GREEN |
| T-26-138 | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` | GREEN over this SUMMARY and the ledger suffix |

## Known Stubs

None.

## Self-Check: PASSED

- Commits `ff9ba97060` and `76d0e5d0dc` exist.
- All five modified files, and this SUMMARY, exist.
- `RUN_OUTPUT_ROOT` and the `root=_run_output_root()` key link are present in the entry point.
