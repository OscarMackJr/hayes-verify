---
phase: 26-assessment-package-orchestration-entry-point
plan: 10
subsystem: assessment-package entry point
tags: [entry-01, gap-closure, cr-04, wr-04, wr-05, wr-06]
requires: [26-09]
provides:
  - "The module-execution surface writes a sealed run's package to sys.stdout.buffer, byte-identical to package.json, proven through a real child process (CR-04)"
  - "An unsealed run prints nothing on stdout and one sorted-key JSON marker line on stderr (WR-05)"
  - "A stage refusal's exit code governs; a later seal refusal is reported beside it (WR-05)"
  - "EXIT_EVALUATION_INCOMPLETE = 9 for an input problem or a short result set, which still seals an empty governed record (WR-06)"
  - "EXIT_RUN_CLOCK_REFUSED = 10 with run_refusal RUN_CLOCK_INVALID for a malformed or missing instant; no package, no seal (WR-04)"
affects: [26-11, 26-12, 27]
tech-stack:
  added: []
  patterns:
    - "Write canonical bytes to the binary stdout buffer, never through text-mode print, when stdout must equal a file"
    - "Keep the governing stage's exit code apart from the seal's outcome, and report both"
key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_run_entrypoint.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "_instant_of takes the clock's reading, not the clock, so a refusal can quote what was read without a second clock call."
  - "A finish-instant clock refusal carries the governing stage_refusal in its result, if one occurred; its exit code is still 10, because nothing can be sealed."
  - "Every result dict carries run_refusal_detail, None except on a clock refusal, so the shape is uniform."
metrics:
  duration: "about 43 minutes"
  completed: 2026-09-24
  tasks: 3
  files: 3
---

# Phase 26 Plan 10: Output bytes and refusal paths (CR-04, WR-04, WR-05, WR-06) Summary

A sealed run now writes its package to `sys.stdout.buffer`, so the module-execution surface's
stdout is the sealed `package.json`, byte for byte. A real child process proves this, where the old
in-process test could not see newline translation. An unsealed run prints no package. It writes one
JSON marker line to stderr. A stage refusal keeps its own exit code when the seal also refuses. A
short or problem-reporting evaluation refuses the run with exit 9, and a malformed clock is refused
by name with exit 10.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `dc0767b74c` | test(26-10): RED - subprocess byte identity, sealed marker, governing exit codes, short results, clock |
| 2 (GREEN) | `8ebcca1d63` | fix(26-10): GREEN - clock validation, evaluation completeness, governing stage exit code, sealed flag |
| 3 (GREEN) | `959bc123fc` | fix(26-10): GREEN - binary stdout for sealed runs, stderr marker for unsealed ones (CR-04, WR-05) |

## RED (Task 1)

`tests/test_demo1a_run_entrypoint.py` collected 26 tests before this plan and 35 after it. Seven
test functions were added, one of them parametrised over three clocks.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    9 failed, 25 passed, 1 skipped in 289.85s (0:04:49)

The failing set is exactly the plan's:

- The subprocess byte-identity test:
  `AssertionError: stdout 40763 bytes with 1009 CR; sealed file 39754 bytes with 0 CR`.
- The WR-05 test, on its library leg: `assert 8 == 6`.
- Both WR-06 tests: `AttributeError` on `EXIT_EVALUATION_INCOMPLETE`, raised after the short run
  had completed without refusing.
- `[fractional-seconds]`: `ValueError: derived run_id 'RUN-20260923T000000.5Z-3cb95dbc' does not
  match ...`.
- `[no-instant]`: `AttributeError: 'NoneType' object has no attribute 'replace'`.
- `[malformed-second-instant]`: the run returned without raising, then `AttributeError` on
  `EXIT_RUN_CLOCK_REFUSED`.
- The write-failure test: `KeyError: 'sealed'`. Its exit-code assertion had already passed.
- The widened exit-code pin, observed at its old count of 4: `AttributeError` on
  `EXIT_EVALUATION_INCOMPLETE`.

`test_a_head_resolution_failure_raises_before_anything_is_written` passed, as planned.

## GREEN

After Task 2, the same command gave `2 failed, 32 passed, 1 skipped in 236.91s`. The two failures
were the subprocess test and the WR-05 test's `main` leg, whose exit-code assertion (6) passed
before stdout was found to carry the unsealed package.

After Task 3:

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 88 passed, 1 skipped in 276.11s (0:04:36)

| File | Collected before | Collected after | Result |
|------|------------------|-----------------|--------|
| `tests/test_demo1a_run_entrypoint.py` | 26 | 35 | 34 passed, 1 skipped (the existing root-commit skip) |
| `tests/test_demo1a_profile_boundaries.py` | not edited | not edited | 23 passed |
| `tests/test_demo1a_phase_governance.py` | not edited | not edited | 8 passed |
| `tests/test_demo1a_phase26_governance.py` | not edited | not edited | 17 passed |
| `tests/test_lint_line_length_regression.py` | not edited | not edited | 6 passed, 2 failed (baseline) |

- **Byte identity.** `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`
  passes. A real child process's stdout, captured as bytes, equals the sealed file and holds no CR.
- **Line-length gate.** Before the first edit and after the last run, it fails on exactly the same
  two ids: `test_no_tracked_python_file_carries_an_over_length_line` and
  `test_the_gate_surface_and_the_ruff_config_reach_agree`. Neither output names a file this plan
  edits.
- `grep -c "print(output" src/hayes_verify/demo1a_run_entrypoint.py` reads 0.
  `git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
  exits 0. The linter reports `All checks passed!` for both edited Python files.

## The contract after this plan

**Exit codes:** `EXIT_OK = 0`, `EXIT_TARGET_REFUSED = 6`, `EXIT_PROFILE_REFUSED = 7`,
`EXIT_SEAL_REFUSED = 8`, `EXIT_EVALUATION_INCOMPLETE = 9`, `EXIT_RUN_CLOCK_REFUSED = 10`. The pin
asserts all six are distinct and equal `(0, 6, 7, 8, 9, 10)`.

**Result dict:** `package`, `seal`, `sealed`, `exit_code`, `stage_refusal`, `run_refusal`,
`run_refusal_detail`. A clock refusal returns:

    {"package": None, "seal": None, "sealed": False, "exit_code": 10,
     "stage_refusal": None, "run_refusal": "RUN_CLOCK_INVALID",
     "run_refusal_detail": "the run clock returned <repr of the reading, truncated to 500>"}

On a finish-instant refusal, `stage_refusal` carries the stage's code if a stage had refused.

**Stdout and stderr:**

- A sealed run writes the canonical bytes to `sys.stdout.buffer`, after flushing the text layer,
  and writes nothing to stderr.
- An unsealed run writes nothing to stdout. It writes one line to stderr through the text layer:
  `json.dumps(..., sort_keys=True)` of `sealed` (false), `exit_code`, `run_refusal`,
  `stage_refusal`, `seal_refusal` and `seal_refusal_detail`. For a clock refusal, both seal fields
  are `null`.

**Named pre-package failures,** which propagate before anything is written: `GitReadError` from
HEAD resolution, and `ApplicabilityPreconditionError` from the EMS pin.

## How each threat row is enforced

- **T-26-98 (CR-04):** `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`.
- **T-26-99 and T-26-100 (WR-05):**
  `test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing`.
  Its library leg asserts exit 6, `sealed` false, `PACKAGE_ALREADY_SEALED` and the planted file
  unchanged. Its `main` leg asserts 6, stdout `b""` and the one-line marker.
- **T-26-101 (WR-06):** `test_an_evaluation_input_problem_refuses_the_run_instead_of_sealing_a_short_result_set`
  and `test_a_result_count_mismatch_refuses_the_run`. Both also assert that the refused package is
  schema-valid, and that its statement reads `evaluated N-1 of N`.
- **T-26-102 (WR-04):** `test_a_malformed_run_clock_is_refused_with_its_own_exit_code`, over three
  clocks.
- **T-26-103 (WR-04):** `test_a_filesystem_write_failure_seals_nothing_and_exits_with_the_seal_code`.
- **T-26-104:** `test_a_head_resolution_failure_raises_before_anything_is_written`.
- **T-26-105:** `test_the_named_exit_codes_are_distinct_and_pinned`, now over six exact values.
- **T-26-106:** `test_the_composition_never_catches_a_bare_exception` passes.
- **T-26-107:** `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`
  passes, including after this SUMMARY was written.

## Deviations from Plan

1. **[Rule 3 - Signature] `_instant_of` takes the clock's reading, not the clock.** The plan names
   `_instant_of(clock) -> str | None`. The refusal detail has to quote what was read, and calling
   the clock a second time would change what a two-call clock returns. So `_run_pipeline` calls the
   clock once, and passes the reading to `_instant_of(reading)`. The behaviour is the one the plan
   specifies. Commit `8ebcca1d63`.
2. **[Rule 2 - Completeness] Uniform result shape.** The success and seal-refusal results also carry
   `run_refusal_detail: None`, beside the `run_refusal: None` the plan lists. A finish-instant clock
   refusal carries `stage_refusal` if one occurred, instead of always `None`, so an earlier stage
   refusal is not lost. Commit `8ebcca1d63`.
3. **The in-process test had no docstring.** The plan says its docstring "gains one line". There
   was none, so a three-line docstring was added. The test name alone makes one line exceed the
   line-length limit. The test body is unchanged. Commit `dc0767b74c`.
4. **`evidence_records` is computed after the completeness check,** only on the complete path. On a
   refused evaluation it stays empty, as the plan requires. This moves one pure call below
   `evaluate_every_control`. Commit `8ebcca1d63`.
5. **Additional assertions beyond the plan's.** Both WR-06 tests also assert
   `assessment_package_problems(package) == []`. The WR-05 `main` leg also asserts that the
   planted file is unchanged. Commit `dc0767b74c`.
6. **The `[malformed-second-instant]` RED is quoted as an `AttributeError`,** not as exit 8. The test
   reads the new constant before it reads the result's exit code. The run returned without
   raising, which is consistent with measured fact 8, but that fact's exit 8 was not re-observed
   in this run.
7. **The plan's signature assumptions held.** The plan was written against the post-26-09
   signatures (`ems_repository_root`, with no `repository_root` and no seams), so no call shape
   needed adapting.
8. **Verify commands were run with `-rA` added,** so that per-file counts could be read. It selects
   nothing different. The first Task 3 run never started, because the shell died at startup with
   an `add_item` fatal error. It was retried unchanged.

## Known Stubs

None.

## Threat Flags

None. The only new surface is the stderr marker, which carries refusal codes and details that the
old `main` already wrote to stderr as text.

## Self-Check: PASSED

- `src/hayes_verify/demo1a_run_entrypoint.py`, `tests/test_demo1a_run_entrypoint.py` and the ledger
  exist and hold 0 CR bytes.
- Commits `dc0767b74c`, `8ebcca1d63` and `959bc123fc` exist on `planning/aa4-d8-milestone`.
- The ledger grew from 67637 to 76707 bytes, with 0 deleted lines. Each append checked that the
  previous bytes and the reviewed 39569-byte prefix were unchanged.
- The porcelain count is 265, the same as before the plan.
