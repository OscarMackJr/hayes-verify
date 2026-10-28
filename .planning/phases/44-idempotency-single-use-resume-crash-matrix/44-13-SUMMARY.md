---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 13
subsystem: run-service tests
tags: [gap-closure, WR44-08, WR44-09, R44-34, R44-35, test-only]
requires: ["44-10"]
provides:
  - "tests/test_run_service_identity.py::test_the_production_identity_is_load_bearing_end_to_end"
affects:
  - tests/test_run_service_command.py
  - tests/test_run_service_duplicate.py
  - tests/test_run_service_identity.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_command.py
    - tests/test_run_service_duplicate.py
    - tests/test_run_service_identity.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 2
  completed: 2026-10-28
---

# Phase 44 Plan 13: stale docstrings corrected, production identity disarmed end to end (summary)

WR44-08 is closed. Two "what this proves" headers now state the Phase 44 behaviour. The edit is
line-neutral and the AST comparison shows the code unchanged. WR44-09 is closed additively: a new
end-to-end test rebinds the production `request_contract.identity_of` in memory. With it disarmed,
the run id and the manifest split, and the restored leg returns the baseline.
`test_the_volatile_member_detector_is_load_bearing` is unchanged. Whether to drop or re-point it
is still a developer question, and it has not been asked.

## Baseline

- HEAD at start was `3a2a92aa98`, and N0 = 268.
- 44-12 was not committed, so the gate (a) case that applied is **681 passed**.

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `8f22e90d3e` | test(44-13): correct two stale 'what this proves' docstrings to the Phase 44 behaviour (WR44-08, R44-34) | `M tests/test_run_service_command.py`, `M tests/test_run_service_duplicate.py` | `2 2` each |
| `791fcc8406` | test(44-13): the production identity function is disarmed end to end (WR44-09, R44-35) | `M tests/suite_estimates.json`, `M tests/test_run_service_identity.py` | `2 2` estimates, `40 0` identity |

After each commit:
- the porcelain count was 268;
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`;
- the conftest/`__init__` count was `0`.

## Task 1: AST comparison (`$SP/44-13-ast.py`)

```
CODE_IDENTICAL tests/test_run_service_command.py True
CODE_IDENTICAL tests/test_run_service_duplicate.py True
```

`git diff --numstat HEAD~1 HEAD` at commit A:

```
2	2	tests/test_run_service_command.py
2	2	tests/test_run_service_duplicate.py
```

## Task 2: additive checks

- `git diff HEAD~1 HEAD -- tests/test_run_service_identity.py | grep -c "^-[^-]"` printed `0`.
- `grep -c "with .* as monkeypatch" tests/test_run_service_identity.py` printed `0`.
- The new test disarms through the existing `_plant_volatile_identity(monkeypatch)`, which rebinds
  the production `request_contract.identity_of`. It then calls `monkeypatch.undo()`. No tracked
  file was edited to disarm.

## Observed legs (scratch observation `$SP/44-13-observe.py` into `$SP/44-13-observe.txt`)

| Leg | Instant | State | Run id | Manifest sha256 |
|-----|---------|-------|--------|-----------------|
| armed (guard `set()`) | 2026-10-17T12:00:00Z | SEALED | `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09` | `570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687` |
| armed | 2026-10-17T12:00:07Z | SEALED | `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09` | `570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687` |
| disarmed (guard `{'submitted_at_utc'}`) | 2026-10-17T12:00:00Z | SEALED | `SVC-0773674a0d394dc12fc7871dfa1e50d3481bb3e74945efa66c6785c38f95a21f` | `754cb12de1ed04b199c43da6720644fb38dbf6a6433eb1d777e99cd58d620f28` |
| disarmed | 2026-10-17T12:00:07Z | SEALED | `SVC-5b3db1d1cf85006ff4fd6fe063c222daf24e49a02529400eb18aed23a7087b44` | `90916aece68d8c794cce934ce9b593058dd434be720e8db2b04651669817a835` |
| restored (guard `set()`) | 2026-10-17T12:00:07Z | SEALED | `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09` | `570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687` |

The armed and restored legs match the pre-registered run id and manifest sha256. The disarmed leg
matches its pre-registered shape: two `SVC-` ids that differ from each other and from the baseline,
two differing manifests, and a guard reading `{"submitted_at_utc"}`.

## Summary lines (verbatim)

| Run | File | Line |
|-----|------|------|
| Task 1 sweep node | `$SP/44-13-sweep1.txt` | `1 passed in 24.85s` |
| Task 1 two files | `$SP/44-13-t1.txt` | `30 passed in 11.65s` |
| Task 1 line-length (after commit A) | `$SP/44-13-ll1.txt` | `8 passed in 2.48s` |
| Task 2 sweep node | `$SP/44-13-sweep2.txt` | `1 passed in 20.67s` |
| Task 2 identity file alone | `$SP/44-13-id.txt` | `5 passed in 2.06s` |
| Task 2 line-length (after commit B) | `$SP/44-13-ll2.txt` | `8 passed in 2.34s` |
| gate (a) | `$SP/44-13-gate-a.txt` | `681 passed in 345.92s (0:05:45)` |
| purity node | `$SP/44-13-purity.txt` | `1 passed in 0.17s` |

- Lint: for both tasks, `ruff check` printed `All checks passed!` and `ruff format --check` reported
  the files as already formatted. Only the edited files were linted.
- Gate (b), `git diff --quiet -- pyproject.toml contracts .gitignore schemas`, printed `EXIT=0`.
- The final porcelain count is 268.
- The estimate for `tests/test_run_service_identity.py` was refreshed to `5 passed in 2.06s` (S14).
  The estimates for the command and duplicate files are unchanged because their counts did not
  change (the 44-10 rule).

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`.

## Deviations from Plan

1. **The library envelope has no exit code.** The plan's disarmed leg says "SEALED, exit 0", but
   `run_service_entry.run` returns the eight `ENVELOPE_KEYS`, and none of them is an exit code. The
   test asserts `terminal_state == "SEALED"` on every submission, and SEALED maps to exit 0 at the
   command. No assertion beyond the plan was added or dropped.
2. **The restored leg's instant.** The plan does not name the instant for the restored submission.
   It uses `SECOND_INSTANT`.
3. **One added observation script.** `$SP/44-13-observe.py` re-drove the three legs outside pytest
   so their ids and digests could be recorded. It wrote only under `$SP` and nothing in the
   repository.

No S15 trigger occurred. Every pre-registered figure matched: N0, the 4-to-5 count, the 30-test
count, the `2 2` numstat, the run id, the manifest sha256 and 681 passed.

## Threat register

| Threat | Evidence |
|--------|----------|
| T-44-61 | AST `CODE_IDENTICAL ... True` for both files; numstat `2 2` for each |
| T-44-62 | the new test passes in the `5 passed` run and in gate (a) |
| T-44-63 | removed-line count 0; the AST check is identical; the wrapper-disarm test still runs |
| T-44-64 | accepted, and unchanged |
| T-44-44d | sweep node `1 passed` twice; grep count 0 |
| T-44-32e | `test_suite_shard_six_tools.py` in gate (a) |
| T-44-31e | gate (b) `EXIT=0` |
| T-44-20 | the venv interpreter only; purity node `1 passed` |
| T-44-21 | porcelain 268 after each commit and after the gates; name-status exact |

## Self-Check: PASSED

- The commits `8f22e90d3e` and `791fcc8406` are present in `git log`.
- `def test_the_production_identity_is_load_bearing_end_to_end` is present in
  `tests/test_run_service_identity.py`.
